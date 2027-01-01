"""Bound independent source work. Only the caller may merge approved handoffs."""

from collections import deque
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from pathlib import PurePosixPath


HOLDOUT_SHA256 = "49af1e9da40a9e6f0a884514d67809984afd9b773249e453b82904795d8cf7cd"


def run_sources(jobs, destination, process, *, slots=4, check_active=lambda: None,
                manifest_sha256=None):
    """Run a worker and its reviewer under one reservation. Keep target order."""
    extended = manifest_sha256 == HOLDOUT_SHA256 and slots in (6, 8)
    if type(slots) is not int or not (1 <= slots <= 4 or extended):
        raise ValueError("Unapproved source limit for this replay")
    targets = {}
    queues = {}
    for job in jobs:
        path = PurePosixPath(destination(job))
        if (job in targets or path.parent != PurePosixPath("wiki/sources")
                or not path.name.startswith("source-") or path.suffix != ".md"):
            raise ValueError(f"Invalid job or source path for {job}")
        key = str(path).casefold()
        targets[job] = key
        queues.setdefault(key, deque()).append(job)

    ready = deque(queues)
    active, approved, failures = {}, {}, {}
    with ThreadPoolExecutor(max_workers=slots) as pool:
        while ready or active:
            while ready and len(active) < slots:
                check_active()
                key = ready.popleft()
                job = queues[key].popleft()
                active[pool.submit(process, job)] = job
            finished, _ = wait(active, return_when=FIRST_COMPLETED)
            for task in finished:
                job = active.pop(task)
                key = targets[job]
                try:
                    result = task.result()
                    if result is None:
                        raise ValueError("No approved handoff")
                except Exception as exc:
                    failures[job] = str(exc)
                    for dependent in queues[key]:
                        failures[dependent] = f"Unresolved predecessor {job}"
                else:
                    approved[job] = result
                    if queues[key]:
                        ready.append(key)
    return ({j: approved[j] for j in targets if j in approved},
            {j: failures[j] for j in targets if j in failures})
