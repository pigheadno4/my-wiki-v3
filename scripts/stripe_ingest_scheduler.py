"""Admission, destination ordering and role deadlines for approved Stripe runs."""

import fcntl
import json
import subprocess
import time
from collections import defaultdict, deque
from contextlib import contextmanager


class CallPool:
    """All roles in a round use the same private directory and authorized limits."""

    def __init__(self, root, ceiling, fallback):
        if not 0 < fallback <= ceiling:
            raise ValueError("Invalid limits")
        self.root = root
        self.ceiling = ceiling
        self.fallback = fallback
        self.reduced = root / "fallback"

    @contextmanager
    def _guard(self):
        with (self.root / "admission.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            yield

    def _available(self):
        # Count all leases, including those with a number above the reduced limit.
        # File close (also after process death) releases the kernel lock.
        free = []
        for i in range(self.ceiling):
            stream = (self.root / f"slot{i}").open("a")
            try:
                fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                stream.close()
            else:
                free.append(stream)
        return free

    def try_acquire(self):
        """Return a lease to hold through child exit and reap, or None if full."""
        with self._guard():
            free = self._available()
            try:
                limit = self.fallback if self.reduced.exists() else self.ceiling
                if self.ceiling - len(free) < limit:
                    return free.pop(0)
            finally:
                for stream in free:
                    stream.close()
        return None

    def reduce(self):
        with self._guard():
            self.reduced.touch()

    def restore(self):
        """Only the coordinator may request recovery at a verified stage boundary."""
        with self._guard():
            free = self._available()
            for stream in free:
                stream.close()
            if len(free) != self.ceiling:
                raise RuntimeError("Active calls at recovery")
            self.reduced.unlink(missing_ok=True)


class Destinations:
    """Single coordinator. Supply resolved paths in manifest order."""

    def __init__(self, orders):
        self.queues = defaultdict(deque)
        self.busy = {}
        for job, target in orders:
            self.queues[target.casefold()].append(job)
        self.ready = deque(self.queues)

    def take(self):
        if not self.ready:
            return None
        target = self.ready.popleft()
        job = self.queues[target].popleft()
        self.busy[job] = target
        return job

    def finish(self, job, *, approved):
        target = self.busy.pop(job)
        if approved and self.queues[target]:
            self.ready.appendleft(target)


def _capacity_error(output):
    for line in (output or b"").splitlines():
        try:
            event = json.loads(line)
        except (ValueError, UnicodeError):
            continue
        if isinstance(event, dict) and event.get("type") in ("error", "turn.failed"):
            message = str(event.get("message", event.get("error", ""))).casefold()
            if "at capacity" in message or "overloaded" in message:
                return True
    return False


def run_role(cmd, cwd, prompt, *, deadline, poll=2):
    """Bound a single read-only child. Leave retry policy and evidence to its caller."""
    if min(deadline, poll) <= 0:
        raise ValueError("Positive role deadline and poll interval required")
    end = time.monotonic() + deadline
    with subprocess.Popen(cmd, cwd=cwd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE) as child:
        try:
            while True:
                try:
                    out, err = child.communicate(prompt, timeout=min(poll, max(0, end - time.monotonic())))
                except subprocess.TimeoutExpired as exc:
                    prompt = None  # communicate retains pending input and buffered output
                    if _capacity_error(exc.output):
                        raise TimeoutError("capacity") from exc
                    if time.monotonic() >= end:
                        raise TimeoutError("deadline") from exc
                    continue
                if child.returncode and _capacity_error(out):
                    raise TimeoutError("capacity")
                return subprocess.CompletedProcess(cmd, child.returncode, out, err)
        finally:
            if child.poll() is None:
                child.kill()
                child.communicate()
