"""Admission, destination ordering and role deadlines for approved Stripe runs."""

import fcntl
import json
import os
import selectors
import signal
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
        self.hold = root / "HOLD"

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
            if self.hold.exists():
                return None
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

    def pause(self):
        with self._guard():
            self.hold.touch()

    def restore(self):
        """Only the coordinator may request recovery at a verified stage boundary."""
        with self._guard():
            if self.hold.exists():
                raise RuntimeError("Recovery requires resolving the hold")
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


class CleanupError(RuntimeError):
    """Cleanup was not confirmed. Keep dispatch paused for the coordinator."""


class RoleTimeout(TimeoutError):
    """No output from this attempt is usable. Its isolated process group is gone."""

    def __init__(self, reason, recovery):
        super().__init__(reason)
        self.recovery = recovery


def _group_alive(group):
    try:
        os.killpg(group, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        # A dying helper can still exist but be unsignalable. Wait for
        # ESRCH within the cleanup bound. A persistent denial blocks retry.
        return True
    return True


def _stop_group(child, timeout):
    # Only signal the new session owned by this invocation. A launcher may
    # already have exited while its helpers still hold our pipe descriptors.
    until = time.monotonic() + timeout
    try:
        os.killpg(child.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    child.wait(timeout=max(0, until - time.monotonic()))
    while _group_alive(child.pid):
        remaining = until - time.monotonic()
        if remaining <= 0:
            raise CleanupError("Process group still active")
        time.sleep(min(.01, remaining))


def _exchange(child, prompt, end, poll):
    """Use bounded, nonblocking operations even on a busy or inherited pipe."""
    pending = memoryview(prompt)
    out, err = bytearray(), bytearray()
    scanned = 0
    with selectors.DefaultSelector() as io:
        for stream, buffer in ((child.stdout, out), (child.stderr, err)):
            os.set_blocking(stream.fileno(), False)
            io.register(stream, selectors.EVENT_READ, buffer)
        if pending:
            os.set_blocking(child.stdin.fileno(), False)
            io.register(child.stdin, selectors.EVENT_WRITE)
        else:
            child.stdin.close()
        while io.get_map():
            remaining = end - time.monotonic()
            if remaining <= 0:
                raise TimeoutError("deadline")
            for key, _ in io.select(min(remaining, poll)):
                try:
                    if key.fileobj is child.stdin:
                        try:
                            pending = pending[os.write(key.fd, pending[:65536]):]
                        except BrokenPipeError:
                            pending = None
                        if not pending:
                            io.unregister(key.fd)
                            child.stdin.close()
                        continue
                    chunk = os.read(key.fd, 65536)
                except BlockingIOError:
                    continue
                if not chunk:
                    io.unregister(key.fd)
                    continue
                key.data.extend(chunk)
                if key.data is out and b"\n" in chunk:
                    stop = out.rfind(b"\n") + 1
                    if _capacity_error(out[scanned:stop]):
                        raise TimeoutError("capacity")
                    scanned = stop
    if _capacity_error(out[scanned:]):
        raise TimeoutError("capacity")
    try:
        child.wait(timeout=max(0, end - time.monotonic()))
    except subprocess.TimeoutExpired as exc:
        raise TimeoutError("deadline") from exc
    if time.monotonic() >= end:
        raise TimeoutError("deadline")
    return subprocess.CompletedProcess(child.args, child.returncode, bytes(out), bytes(err))


def run_role(cmd, cwd, prompt, *, deadline, poll=2, cleanup_timeout=2, pool=None):
    """Run inside a caller-held lease. Never retry here. Only RoleTimeout permits timeout retry."""
    if min(deadline, poll, cleanup_timeout) <= 0:
        raise ValueError("Positive deadline, poll and cleanup intervals required")
    start = time.monotonic()
    child = subprocess.Popen(cmd, cwd=cwd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE, start_new_session=True, bufsize=0)
    try:
        return _exchange(child, prompt, start + deadline, poll)
    except BaseException as exc:
        stopped = time.monotonic()
        try:
            if pool is not None:
                pool.reduce()
        finally:
            try:
                _stop_group(child, cleanup_timeout)
            except (OSError, subprocess.TimeoutExpired, CleanupError) as failure:
                if pool is not None:
                    pool.pause()
                raise CleanupError(f"Unconfirmed cleanup of group {child.pid}, pause dispatch") from failure
        if isinstance(exc, TimeoutError):
            ended = time.monotonic()
            raise RoleTimeout(str(exc), dict(pid=child.pid, deadline=deadline, reason=str(exc),
                                             stopped=stopped-start, cleanup=ended-stopped, elapsed=ended-start,
                                             exit_code=child.returncode, reaped=True, group_gone=True)) from exc
        raise
    finally:
        # Popen.__exit__ and a second communicate() can both wait without a bound.
        for stream in (child.stdin, child.stdout, child.stderr):
            stream.close()
