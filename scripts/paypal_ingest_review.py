"""Fail-closed PayPal coordinator checks. No dispatch, approval or wiki writes."""
from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json
import re


def digest(text):
    return sha256(text.encode("utf-8")).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def fingerprint(obj):
    return digest(json.dumps(obj, sort_keys=True, ensure_ascii=False, allow_nan=False))


@dataclass(frozen=True)
class PartnerPassage:
    """A coordinator-confirmed exclusion for exactly one peer edit and consumer."""
    consumer: str
    partner: str
    before: str
    after: str
    reason: str

    def project(self, text):
        require(self.reason.strip() and self.consumer != self.partner, "invalid scope")
        # No crossing a section, a code fence or a structured warning. Verify
        # the complete peer before AND after, not a fuzzy text match.
        for part in (self.before, self.after):
            require(part.strip() and len(part.splitlines()) == 1 and not part.endswith(("\r", "\n"))
                    and not re.search(r"^\s*(?:#|>|~~~|\x60{3}|---)", part),
                    "invalid passage")
        require(self.before != self.after, "empty edit")
        hits = [part for part in (self.before, self.after) if text.count(part) == 1]
        require(len(hits) == 1 and text.count(self.before) + text.count(self.after) == 1,
                "missing or ambiguous passage")
        prefix, suffix = text.split(hits[0])
        require(prefix.endswith("\n") and (not suffix or suffix.startswith("\n")),
                "passage must cover complete lines")
        # Preserve position, surrounding section, links and all other text.
        marker = "\x00" + fingerprint(self.__dict__) + "\x00"
        require(marker not in text, "ambiguous marker")
        return prefix + marker + suffix


def review_key(order, documents, *, scopes, policy):
    """Compute an exact *scoped* key, never a whole-page approval.

    Supply the full validated order and current partner pages. All fields except
    the explicitly partitioned peer hashes stay inside the key. Unknown edits
    require a new review. A caller must gate the partner's final approval too.
    """
    mandatory = {"target", "baseline", "staged", "direct", "jobs", "receipts", "related",
                 "sources", "concepts", "merged_files", "rules", "support_sha256",
                 "rows_sha256", "delta_sha256", "feedback", "scans", "full_source_review"}
    require(mandatory <= order.keys() and policy and order["full_source_review"], "incomplete order")
    target = order["target"]
    pins = dict(order["concepts"])
    require(pins.get(target) == order["staged"] == order["merged_files"].get(target)
            and order["direct"] and set(order["direct"]) <= set(order["jobs"]), "unbound owner")
    require(set(pins) == set(documents), "missing concept")
    for path, text in documents.items():
        require(digest(text) == pins[path], "stale concept " + path)
    projected = dict(documents)
    for scope in scopes:
        path = scope.partner
        require(scope.consumer == target and path in pins
                and path not in order["merged_files"] and path not in order["sources"]
                and path not in order["related"], "not a distinct context-only peer")
        projected[path] = scope.project(projected[path])
        pins[path] = digest(projected[path])
    return fingerprint([policy, dict(order, concepts=pins)])


def reusable(prior_key, current_key, *, verdict, pending, ownership_verified):
    """Only independently approved scoped receipts may cross a pass boundary."""
    return (verdict == "approved" and pending is False and ownership_verified is True
            and isinstance(prior_key, str) and re.fullmatch("[a-f0-9]{64}", prior_key) is not None
            and current_key == prior_key)


# Exact failures seen before an agent message. Never discard arbitrary errors
# that merely contain 'marketplace', 'timeout', a URL or a plugin name.
_PREFIX = r"Codex could not update marketplace \x60claude-mem-local\x60: git "
_DIAGNOSTICS = {
    "marketplace_tls": re.compile(_PREFIX +
        r"ls-remote marketplace source failed with status exit status: 128: fatal: unable to access "
        r"'https://github\.com/thedotmack/claude-mem\.git/': LibreSSL SSL_connect: SSL_ERROR_SYSCALL "
        r"in connection to github\.com:443"),
    "marketplace_clone": re.compile(_PREFIX +
        r"clone marketplace source timed out after 30s: Cloning into "
        r"'/Users/[\w.-]+/\.codex/\.tmp/marketplaces/\.staging/marketplace-macos-[\w-]+/checkout'"
        r"\.\.\.\nfatal: early EOF"),
}


def _unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON property")
    return obj


def completed_answer(records, *, exit_code, reaped, expected_session, expected_prompt,
                     actual_prompt, blocked, validate):
    """Parse a no-tool response. validate must check the role-specific pinned result.

    Reject anything outside this narrow path. The caller retains all records
    and applies ordinary failure, hold, fallback and retry policy on failure.
    """
    require(type(exit_code) is int and exit_code == 0 and reaped is True and blocked is False,
            "unresolved transport")
    require(re.fullmatch("[a-f0-9]{64}", expected_prompt) and actual_prompt == expected_prompt,
            "stale prompt")
    require(len(records) >= 4 and all(isinstance(r, dict) for r in records), "incomplete turn")
    first, start, *stream, end = records
    require(first.get("type") == "thread.started" and first.get("thread_id")
            and digest(first["thread_id"]) == expected_session and start == {"type": "turn.started"}
            and end.get("type") == "turn.completed" and isinstance(end.get("usage"), dict)
            and not any("error" in r for r in records), "incomplete or foreign turn")
    answer = None
    warning = None
    for index, row in enumerate(stream):
        item = row.get("item")
        require(row.get("type") == "item.completed" and isinstance(item, dict)
                and answer is None, "unexpected action or extra output")
        kind = item.get("type")
        if kind == "error":
            require(index == 0, "late or repeated diagnostic")
            warning = next((tag for tag, pattern in _DIAGNOSTICS.items()
                            if pattern.fullmatch(item.get("message", ""))), None)
            require(warning, "unrecognized error")
        elif kind == "agent_message":
            require(item.get("phase") in (None, "final_answer"), "nonfinal message")
            answer = json.loads(item["text"], object_pairs_hook=_unique)
            require(isinstance(answer, dict), "expected JSON object")
        else:
            require(kind == "reasoning", "unexpected tool")
    require(answer is not None and validate(answer) is True, "invalid role result")
    return answer, warning
