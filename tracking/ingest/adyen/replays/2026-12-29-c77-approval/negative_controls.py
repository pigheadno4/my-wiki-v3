"""Mutate only temporary copies of the authorized C77 replacement. Never write in the campaign."""
from dataclasses import replace
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from approval_replay import (C, HERE, Batch, REPLACEMENT, bindings, check, freeze,
                             encode, packet_scan, read, record, requests, sha, EvidenceIndex)


def run():
    pins = freeze()
    b = Batch()
    index = EvidenceIndex(b.c.jobs, b.c.raw, b.c.history)
    checked, _ = packet_scan(b, index, requests(b), sha(encode(pins["live"])), read(HERE / "contracts.json"))
    ticket = bindings(b, checked)[REPLACEMENT]
    original = (C / REPLACEMENT).parent
    worker_session = read(original / "worker/call.json")["session_sha256"]
    failed_session = read(original / "reviewer/call.json")["session_sha256"]
    job = b.c.jobs[original.parent.name]
    wrong_files = replace(ticket.packet, files=ticket.packet.files[:2])
    outcomes = {}

    def reject(name, *, change=None, active=ticket, held=False, review=ticket):
        with TemporaryDirectory(prefix="c77-control-") as d:
            root = Path(d)
            folder = (root / REPLACEMENT).parent
            shutil.copytree(original, folder)
            if change is not None:
                location, fields = change
                file = folder / location
                if fields:
                    file.write_text(encode(dict(read(file), **fields)))
                else:
                    file.write_bytes(file.read_bytes() + b"\n")
            try:
                record(root, job, review, active=active, held=held, destination=root / "decisions")
            except ValueError as error:
                check(not (root / "decisions").exists(), name)
                outcomes[name] = str(error)
            else:
                raise AssertionError("Unexpected acceptance " + name)

    for title, altered in [
            ("missing extra attempt permission", replace(ticket, extension=None)),
            ("different replacement permission", replace(ticket, replacement="unknown")),
            ("missing webhook evidence", replace(ticket, packet=wrong_files))]:
        reject(title, review=altered, active=altered)
    reject("withdrawn order", active=None)
    reject("pause", held=True)
    for name in ["candidate.md", "worker/answer.json", "answers.json", "receipt.json",
                 "verified-links.json", "review-input.json", "reviewer/answer.json",
                 "reviewer-replacement/authorization.json", "reviewer-replacement/answer.json"]:
        reject("changed " + name, change=(name, {}))
    for name, mutation in [("worker session reused", dict(session_sha256=worker_session)),
                           ("failed reviewer reused", dict(session_sha256=failed_session)),
                           ("unreaped process", dict(reaped=False)),
                           ("wrong dispatch", dict(prompt_sha256="wrong"))]:
        reject(name, change=("reviewer-replacement/call.json", mutation))
    check(freeze() == pins, "control changed")
    return outcomes


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
