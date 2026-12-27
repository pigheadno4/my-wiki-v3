"""Read-only Stripe startup checks. Never submit a turn, edit a route or grant slots."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import select
import subprocess
import tempfile
import time
from collections import defaultdict


INDEX = Path(__file__).resolve().parents[1] / "wiki/stripe-index.md"
# Match the leading catalogue link only. A heading or block is a different route.
ENTRY = re.compile(
    r"^ {0,3}[-*+] +\[\[(?:(?:wiki/)?sources/)?"
    r"(source-stripe-[^\]#|/\\]+?)(?:\.md)?(?:\\?\|[^\]]*)?\]\]", re.I)
INITIALIZE = {"id": 1, "method": "initialize", "params": {
    "clientInfo": {"name": "stripe_preflight", "title": "Stripe ingestion readiness", "version": "1.0"}
}}


def scan_index(content):
    """Capture line numbers once at startup. Never collapse distinct section routes."""
    locations = defaultdict(list)
    for number, line in enumerate(content.decode("utf-8").splitlines(), 1):
        match = ENTRY.match(line)
        if match:
            locations[match[1].strip().casefold()].append(number)
    if not locations:
        raise ValueError("No whole-page Stripe source entries in index")
    return {"index_sha256": hashlib.sha256(content).hexdigest(),
            "duplicates": {k: v for k, v in locations.items() if len(v) > 1}}


def conflicts(scan, routes, current):
    """Apply the pinned scan to all current routes, including raw-reference parents."""
    if scan["index_sha256"] != hashlib.sha256(current).hexdigest():
        raise ValueError("Stripe index changed. Refresh the scan and recheck affected routes.")
    if not routes["entries"]:
        raise ValueError("Empty routing input")
    names = set()
    for row in routes["entries"]:
        target = row["target"]
        if target == "wiki/stripe-index.md":
            continue
        if not re.fullmatch(r"wiki/sources/source-stripe-[^/#|]+\.md", target):
            raise ValueError("Unresolved Stripe source target")
        names.add(Path(target).stem.casefold())
    return {k: rows for k, rows in scan["duplicates"].items() if k in names}


def launch_failure(stderr):
    """Keep diagnostics local and retain only a coarse reason."""
    text = stderr.lower()
    if any(msg in text for msg in ("readonly database", "read-only database", "permission denied",
                                   "operation not permitted")):
        return "local_permissions"
    if "failed to initialize" in text:
        return "initialization"
    return None


def handshake(cmd, cwd, timeout=10):
    """Start one disposable local server. Send only initialize and close stdin on reply."""
    start = time.monotonic()
    end = start + timeout
    reason = None
    try:
        with tempfile.TemporaryFile() as errors, subprocess.Popen(
            cmd, cwd=cwd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=errors
        ) as child:
            try:
                child.stdin.write(json.dumps(INITIALIZE).encode() + b"\n")
                child.stdin.flush()
                data = bytearray()
                while b"\n" not in data:
                    if not select.select([child.stdout], [], [], max(0, end - time.monotonic()))[0]:
                        raise TimeoutError
                    block = os.read(child.stdout.fileno(), 8192)
                    if not block or len(data) + len(block) > 65536:
                        break
                    data.extend(block)
                response = json.loads(data.split(b"\n", 1)[0])
                if (not isinstance(response, dict) or response.get("id") != INITIALIZE["id"]
                        or "error" in response or not isinstance(response.get("result"), dict)
                        or not response["result"].get("userAgent")):
                    reason = "invalid_handshake"
            except (ValueError, BrokenPipeError):
                reason = "invalid_handshake"
            except TimeoutError:
                reason = "timeout"
            finally:
                try:
                    child.communicate(timeout=max(0, end - time.monotonic()))
                except subprocess.TimeoutExpired:
                    child.kill()
                    child.communicate()
                    reason = "timeout"
            errors.seek(0)
            reason = launch_failure(errors.read().decode(errors="replace")) or reason
            if child.returncode and not reason:
                reason = "launcher_exit"
    except OSError as error:
        reason = launch_failure(str(error)) or "launcher_unavailable"
    return {"ready": reason is None, "failure": reason,
            "seconds": round(time.monotonic() - start, 6)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    launch = sub.add_parser("launcher")
    launch.add_argument("--cwd", type=Path, required=True, help="Neutral working directory used by roles")
    launch.add_argument("--binary", default="codex")
    scan = sub.add_parser("scan")
    check = sub.add_parser("check")
    for action in (scan, check):
        action.add_argument("--index", type=Path, default=INDEX, help="Existing or staged Stripe index")
    check.add_argument("scan", type=Path)
    check.add_argument("routes", type=Path)
    args = parser.parse_args()
    if args.action == "launcher":
        result = handshake([args.binary, "app-server", "--stdio", "--disable", "memories",
                            "-c", 'sandbox_mode="read-only"'], args.cwd)
    elif args.action == "scan":
        result = scan_index(args.index.read_bytes())
    else:
        rows = conflicts(json.loads(args.scan.read_bytes()), json.loads(args.routes.read_bytes()),
                         args.index.read_bytes())
        result = {"ready": not rows, "affected_duplicates": rows}
    print(json.dumps(result, indent=2))
    return 0 if result.get("ready", True) else 1


if __name__ == "__main__":
    raise SystemExit(main())
