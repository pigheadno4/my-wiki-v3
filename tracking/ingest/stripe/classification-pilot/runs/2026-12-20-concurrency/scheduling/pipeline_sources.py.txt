"""Schedule the second Stripe replay. The coordinator retains exclusive write access."""

from collections import deque
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from dataclasses import dataclass
from pathlib import PurePosixPath

from parallel_sources import HOLDOUT_SHA256


@dataclass
class PipelineResult:
    routes: dict
    audits: dict
    targets: dict
    approved: dict
    failures: dict
    discarded: list


def canonical(path):
    p = PurePosixPath(path)
    if (p.parent != PurePosixPath("wiki/sources") or str(p) != path or
            not p.name.startswith("source-") or p.suffix != ".md"):
        raise ValueError(f"Invalid source path {path}")
    return path.casefold()


def run_pipeline(jobs, priority, candidates, classify, destination, process,
                 select, audit, *, manifest_sha256, emit, check_active):
    """Fill idle classification slots with eligible work. No merge happens here.

    jobs is in manifest order. priority is the original classification order.
    candidates bounds every possible destination for each pending route.
    The coordinator supplies the same callbacks and audit policy as staged runs.
    """
    jobs = list(jobs)
    priority = list(priority)
    if (manifest_sha256 != HOLDOUT_SHA256 or len(jobs) != len(set(jobs)) or
            len(priority) != len(jobs) or set(priority) != set(jobs) or
            set(candidates) != set(jobs) or any(j.startswith("api-") for j in jobs)):
        raise ValueError("Invalid scope or order for the pipeline")
    possible = {j: {canonical(p) for p in candidates[j]} for j in jobs}
    if any(not paths for paths in possible.values()):
        raise ValueError("Unbounded route")

    routes, targets, answers, failures, checks = {}, {}, {}, {}, {}
    running, started = {}, set()
    pending = deque(("triage", j) for j in priority)
    auditing = done = expanded = False

    def ordered(items):
        return {j: items[j] for j in jobs if j in items}

    def eligible():
        for j in jobs:
            if j in started or j in failures or j not in targets:
                continue
            key = canonical(targets[j])
            for prior in jobs:
                if prior == j:
                    return j
                if key not in possible[prior]:
                    continue
                if prior not in routes:
                    break
                if routes[prior] is not None and (
                        prior not in targets or canonical(targets[prior]) != key):
                    continue
                if prior in failures:
                    failures[j] = "predecessor"
                    break
                if prior not in answers:
                    break
        return None

    with ThreadPoolExecutor(max_workers=8) as pool:
        while True:
            check_active()
            if not auditing and len(routes) == len(jobs):
                auditing = True
                tri = ordered({j: x for j, x in routes.items() if x is not None})
                emit("triage_closed", n=len(tri))
                sample = list(dict.fromkeys(select(tri)))
                if not set(sample) <= set(tri):
                    raise ValueError("Unapproved classification in audit sample")
                emit("triage_audit_start", sample=sample)
                pending.extend(("audit", j) for j in sample)

            if auditing and not done and not pending and not any(
                    role == "audit" for role, _ in running.values()):
                failed = [j for j, verdict in checks.items()
                          if not verdict or verdict.get("verdict") != "pass"]
                if failed and not expanded:
                    expanded = True
                    pending.extend(("audit", j) for j in tri if j not in checks)
                    emit("audit_expansion", failed=failed, extra=len(pending))
                if not pending:
                    done = True
                    for j in failed:
                        failures[j] = "triage_audit"
                    emit("triage_audit_end", n=len(checks), failures=failed)

            while len(running) < 8:
                check_active()
                if pending:
                    role, j = pending.popleft()
                    future = (pool.submit(classify, j) if role == "triage" else
                              pool.submit(audit, j, routes[j]))
                else:
                    j = eligible()
                    if j is None:
                        break
                    role = "source"
                    started.add(j)
                    emit("reserve", job=j, target=targets[j], provisional=not done)
                    future = pool.submit(process, j, routes[j], targets[j])
                running[future] = (role, j)
            if not running:
                if not done:
                    raise RuntimeError("Classification audit incomplete")
                break

            for future in wait(running, return_when=FIRST_COMPLETED).done:
                role, j = running.pop(future)
                try:
                    result = future.result()
                except Exception as exc:
                    check_active()
                    emit("job_error", stage=role, job=j, reason=str(exc)[:180])
                    result = None
                if role == "triage":
                    routes[j] = result
                    if result is None:
                        failures[j] = "triage"
                    elif result["needs_summary"]:
                        path = destination(j, result)
                        if canonical(path) not in possible[j]:
                            raise ValueError(f"Unpinned destination for {j}")
                        targets[j] = path
                elif role == "audit":
                    checks[j] = result
                else:
                    emit("release", job=j, target=targets[j])
                    if result is None:
                        failures.setdefault(j, "source")
                    elif result["ordered_target"] != targets[j]:
                        raise ValueError(f"Destination drift for {j}")
                    else:
                        answers[j] = result

    # A late audit can invalidate an entire provisional same-target chain.
    blocked = set()
    for j, path in ordered(targets).items():
        key = canonical(path)
        if key in blocked:
            failures.setdefault(j, "predecessor")
        if j in failures:
            blocked.add(key)
        elif j not in answers:
            raise RuntimeError(f"Missing source handoff for {j}")
    discarded = [j for j in jobs if j in started and failures.get(j) in ("predecessor", "triage_audit")]
    accepted = {j: answers[j] for j in jobs if j in answers and j not in failures}
    return PipelineResult(ordered(routes), ordered(checks), ordered(targets),
                          accepted, ordered(failures), discarded)
