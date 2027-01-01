"""Coordinator-only recording of an existing independent full review after role release."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

if __package__:
    from .adyen_evidence import Dispatch, digest, require
else:
    from adyen_evidence import Dispatch, digest, require


SUBMISSION = ("worker/answer.json", "candidate.md", "answers.json", "review-input.json",
              "receipt.json", "verified-links.json")


def read(path):
    return json.loads(path.read_bytes())


def pin(path):
    return digest(path.read_bytes())


@dataclass(frozen=True)
class Review:
    packet: Dispatch
    request: str
    worker_call: str
    replacement: str | None = None
    extension: str | None = None

    @classmethod
    def bind(cls, folder, packet, *, replacement=None, extension=None):
        """Use the preauthorized hashes from the coordinator's active reservation."""
        folder = Path(folder)
        review = cls(packet, pin(folder / "review-input.json"), pin(folder / "worker/call.json"),
                     replacement, extension)
        review.validate(folder)
        return review

    def validate(self, folder):
        job = folder.parent.name
        n = int(folder.name)
        kind = "reviewer-replacement" if self.replacement else "reviewer"
        require(self.packet.order == f"attempts/{job}/{n}/{kind}" and n > 0, "Wrong attempt or role")
        require(self.request == pin(folder / "review-input.json")
                and self.worker_call == pin(folder / "worker/call.json"), "Changed review inputs")
        order = read(folder / "review-input.json")
        require(order["job_id"] == job and order["attempt"] == n and order["role"] == "reviewer"
                and order["review_scope"] == "full", "Wrong owner or review scope")
        if n > 3:
            extra = read(folder / "authority.json")
            require(self.extension and extra["exception"] == self.extension and extra["job"] == job
                    and extra["attempt"] == n and extra["raw"] == order["raw_sha256"]
                    and extra["previous"] == order["previous_sha256"], "Missing attempt authority")
        if self.replacement:
            proof = folder / kind / "authorization.json"
            require(pin(proof) == self.replacement, "Unapproved replacement")
            authority = read(proof)
            old = folder / "reviewer"
            previous = read(old / "answer.json")
            prior = read(old / "call.json")
            require(authority["authority"] and authority["prior"] == pin(old / "answer.json")
                    == prior["answer_sha256"] and authority["previous_input"] == prior["prompt_sha256"]
                    and previous["verdict"] == "changes_requested"
                    and previous["required_changes"] == authority["reason"]
                    and authority["files"] == dict(self.packet.files)
                    and authority["unchanged"] == {name: pin(folder / name) for name in SUBMISSION},
                    "Replacement differs from its authority")
        return order


def decision(root, job, review):
    """Recheck the exact candidate and completed role. A return produces no approval."""
    path = Path(root) / review.packet.order
    folder = path.parent
    order = review.validate(folder)
    key, n = order["job_id"], order["attempt"]
    call, worker = read(path / "call.json"), read(folder / "worker/call.json")
    sessions = [worker["session_sha256"], call["session_sha256"]]
    if review.replacement:
        sessions.append(read(folder / "reviewer/call.json")["session_sha256"])
    require(all(sessions) and len(sessions) == len(set(sessions)), "Independent sessions required")
    for result, role, file in ((call, path.name, path), (worker, "worker", folder / "worker")):
        require(result["phase"] == "source" and result["kind"] == role and result["job"] == key
                and result["order"] == file.relative_to(root).as_posix() and result["reaped"] is True
                and result["exit_code"] == 0 and not result.get("failed")
                and result["answer_sha256"] == pin(file / "answer.json"), "Incomplete or stale role")
    require(call["prompt_sha256"] == review.packet.prompt_sha256, "Different prompt")
    response = read(path / "answer.json")
    require(response["job_id"] == key == job["job_id"] and response["attempt"] == n
            and response["review_scope"] == "full" and response["reason"].strip(), "Wrong review")
    if response["verdict"] in ("changes_requested", "rejected"):
        return None
    require(response["verdict"] == "approved" and response["required_changes"] == []
            and response["retry_review_scope"] is None, "Unresolved review")
    receipt = read(folder / "receipt.json")
    draft = read(folder / "worker/answer.json")
    answers = read(folder / "answers.json")
    owner = "[[" + Path(job["source_target"]).stem + "]]"
    sources = [job["raw_path"]] + ([job["previous_path"]] if job.get("previous_path") else [])
    links = read(folder / "verified-links.json")
    changes = receipt["suggestions"]["concepts"]
    ids = [x["update_id"] for x in changes]
    require(ids and len(set(ids)) == len(ids) and response["shared_update_decisions"] == ids,
            "Incomplete shared approval")
    facts = dict(review.packet.files)
    for tag in ("raw", "previous"):
        if job.get(tag + "_path"):
            require(facts.get(job[tag + "_path"]) == job[tag + "_sha256"] == order[tag + "_sha256"],
                    "Wrong source evidence")
    require(receipt["status"] == "candidate_ready" and receipt["job_id"] == key and receipt["attempt"] == n
            and receipt["raw_path"] == job["raw_path"] and receipt["raw_sha256"] == job["raw_sha256"]
            and pin(folder / "receipt.json") == order["receipt_sha256"]
            and digest(receipt["source_page"]) == order["candidate_sha256"] == pin(folder / "candidate.md")
            and pin(folder / "answers.json") == order["answers_sha256"] and len(answers) == 2
            and [x["question"] for x in answers] == list(job["questions"])
            and [x["answer"] for x in answers] == draft["answers"]
            and all(x["owner"] == owner and x["canonical_url"] == job["canonical_url"]
                    and x["raw"] == sources for x in answers)
            and pin(folder / "caption-context.json") == order["caption_proof"]
            and links == order["verified_links"] and len(links) == len(job["dependencies"])
            and {x["target_path"] for x in links} == set(job["dependencies"])
            and order["precheck"]["draft"] == worker["answer_sha256"]
            and not order["precheck"]["mechanical"], "Submission changed or incomplete")
    result = dict(job_id=key, state="approved", attempt=n, receipt=str(folder / "receipt.json"),
                  receipt_sha256=order["receipt_sha256"], review_sha256=call["answer_sha256"],
                  candidate_sha256=order["candidate_sha256"], pair_sha256=order["answers_sha256"],
                  raw_sha256=job["raw_sha256"], source_target=job["source_target"])
    if review.replacement:
        result.update(review_path=str(path / "answer.json"), review_authority=review.replacement)
    return result


def record(root, job, review, *, active, destination, held=False):
    """Run under the coordinator's state lock. Return (existing or new decision, created).

    Only a live reservation may write. A crash after the atomic link can be recovered by
    replaying the same release and reconciling the event log and private contributions.
    """
    require(not held and active == review, "Paused, changed or withdrawn reservation")
    result = decision(root, job, review)
    if result is None:
        return None, False
    target = Path(destination) / (job["job_id"] + ".json")
    target.parent.mkdir(exist_ok=True, parents=True)
    stamped = dict(result, approved_at=datetime.now(timezone.utc).isoformat(timespec="milliseconds"))
    with NamedTemporaryFile(dir=target.parent, mode="w", encoding="utf-8") as tmp:
        json.dump(stamped, tmp, ensure_ascii=False, indent=2)
        tmp.write("\n")
        tmp.flush()
        os.fsync(tmp.fileno())
        try:
            os.link(tmp.name, target)
        except FileExistsError:
            existing = read(target)
            require(existing == dict(result, approved_at=existing["approved_at"]), "Different decision exists")
            return existing, False
    return stamped, True
