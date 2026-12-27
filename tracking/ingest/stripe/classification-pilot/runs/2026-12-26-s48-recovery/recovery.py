"""Local POSIX process probe, no Stripe documents or model service."""
import argparse
from contextlib import ExitStack
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
sys.path.insert(0, str(ROOT / "scripts"))
from stripe_ingest_scheduler import CallPool, RoleTimeout, run_role
from stripe_ingest_merge import require

# The exact same process and payload succeed on retry. The first invocation
# emits a partial answer and both it and its helper ignore graceful shutdown.
FIXTURE = """
from hashlib import sha256
from pathlib import Path
import json, os, signal, subprocess, sys, time
digest = sha256(sys.stdin.buffer.read()).hexdigest()
if Path("called").exists():
    print(json.dumps(dict(answer="complete", prompt=digest)))
else:
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
    helper = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(" + sys.argv[1] + ")"])
    Path("called").write_text(json.dumps([os.getpid(), helper.pid, digest]))
    print('{"answer":"partial"}', flush=True)
    time.sleep(float(sys.argv[1]))
"""


def probe(seconds):
    incident = json.loads((HERE.parents[2] / "stripe-campaign-48/overdue-review.json").read_bytes())
    size = incident["review"]["bytes"]
    data = b"R" * size
    digest = sha256(data).hexdigest()
    cmd = [sys.executable, "-B", "-c", FIXTURE, str(seconds + 5)]
    with TemporaryDirectory() as d, ExitStack() as stack:
        root = Path(d)
        pool = CallPool(root, 10, 8)
        peer = CallPool(root, 10, 8)
        reserved = [stack.enter_context(peer.try_acquire()) for _ in range(9)]
        sibling = subprocess.Popen([sys.executable, "-c", "import sys; sys.stdin.read()"],
                                   cwd=root, stdin=subprocess.PIPE)
        stack.callback(sibling.wait, timeout=2)
        stack.callback(sibling.stdin.close)
        with pool.try_acquire():
            require(peer.try_acquire() is None, "Eleventh admission")
            started = monotonic()
            try:
                run_role(cmd, root, data, deadline=seconds, pool=pool)
            except RoleTimeout as exc:
                receipt = exc.recovery
            else:
                raise RuntimeError("Stalled call was accepted")
            elapsed = monotonic() - started
            pid, helper, first = json.loads((root / "called").read_bytes())
            require(first == digest and receipt["pid"] == pid and receipt["reason"] == "deadline",
                    "Wrong call stopped")
            require(seconds <= elapsed < seconds + 2 and receipt["reaped"] and receipt["group_gone"],
                    "Late or incomplete cleanup")
            try:
                os.waitpid(pid, os.WNOHANG)
            except ChildProcessError:
                pass
            else:
                raise RuntimeError("Leader not reaped")
            for process in (pid, helper):
                try:
                    os.kill(process, 0)
                except ProcessLookupError:
                    continue
                raise RuntimeError("Live process after expiry")
            require(peer.reduced.exists() and peer.try_acquire() is None, "Late fallback")
        require(peer.try_acquire() is None, "Admission with nine active")
        reserved[-1].close()
        require(peer.try_acquire() is None, "Admission with eight active")
        reserved[-2].close()
        with peer.try_acquire():
            require(pool.try_acquire() is None, "Admission exceeded eight")
            result = run_role(cmd, root, data, deadline=390, pool=peer)
            require(result.returncode == 0 and json.loads(result.stdout) == dict(answer="complete", prompt=first),
                    "Pinned retry drift or partial output")
        require(sibling.poll() is None, "Unrelated process was affected")
        for slot in reserved:
            slot.close()
        sibling.stdin.close()
        sibling.wait(timeout=2)
        pool.restore()
        with ExitStack() as idle:
            for _ in range(10):
                idle.enter_context(pool.try_acquire())
            require(pool.try_acquire() is None, "Pool failed to return to ten")
        return dict(deadline_seconds=seconds, prompt_bytes=size, synthetic_sha256=digest,
                    elapsed_seconds=round(elapsed, 6), cleanup_seconds=round(receipt["cleanup"], 6),
                    overrun_seconds=round(elapsed - seconds, 6), exit_code=receipt["exit_code"],
                    leader_reaped=True, helper_gone=True, sibling_survived=True, partial_discarded=True,
                    fallback_before_release=True, admissions_above_limit=0, identical_retries=1,
                    idle_slots_restored=10, model_calls=0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=.4)
    args = parser.parse_args()
    print(json.dumps(probe(args.seconds), indent=2))
