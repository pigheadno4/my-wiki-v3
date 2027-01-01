"""Adyen reciprocal rows, reviewed in their pinned destination before source sign-off.

Questions are advisory. Missing, duplicate or changed projections are route errors.
No selection by campaign, source id or past reviewer outcome.
"""
from copy import deepcopy
from dataclasses import dataclass
import re

if __package__:
    from .adyen_routes import RouteError, digest, slug, HEADING
else:
    from adyen_routes import RouteError, digest, slug, HEADING


@dataclass(frozen=True)
class Check:
    rule: str
    anchor: str
    evidence: str
    risky: str
    question: str


CHECKS = (
    Check("request_object", "payment methods", r"request (?:to add )?payment methods\b.*merchant account",
          r"\brequest(?:s|ing)? (?:for |to (?:add|open) )?(?:(?:the|a|your|whole|selected) )*(?:merchant accounts?|stores?)\b",
          "Is the request for payment methods? Distinguish what is requested from the merchant account or stores it covers."),
    Check("start_actor", "staff", r"\bstaff\s+(?:selects? a button|starts? the payment|initiates? the payment)",
          r"\bterminal[- ](?:initiated|started) (?:staff|employee|operator)|\bterminal (?:starts?|initiates?) (?:the )?(?:pay[ -]at|staff|interaction)",
          "Who starts the flow on the terminal? Distinguish staff input from the terminal's subsequent notification."),
    Check("tip_sequence", "tip", r"(?:customer|shopper) has responded.{0,80}sends? the request.{0,100}\btip\b",
          r"\b(?:tips?|tipping|gratuity|totals?)\b.{0,95}\b(?:during|after|while|at)\b.{0,22}\bauthori[sz](?:ation|ing|ed)\b",
          "Does the shopper enter the tip or total before the terminal submits the amount for authorization?"),
    Check("close_object", "close a store", r"\bclose a store (?:using|through|via) (?:the )?(?:management )?api\b",
          r"\b(?:management )?api closure\b|\bclos(?:e|ing) the (?:management )?api\b",
          "Which object is closed? Distinguish the store from the API used to close it."),
    Check("batch_availability", "settlement delay", r"settles a settlement batch after its sales day ends.*settlement delay",
          r"\bcapture(?: timing)? (?:determines?|sets?|controls?) (?:when|availability)|\bavailable (?:upon|on|at) capture\b",
          "Check capture for batch assignment separately from sales-day close, configured delay and bank holidays for availability."),
)
PRODUCTS = (
    ("netsuite", r"\bnetsuite\b"),
    ("salesforce", r"\b(?:salesforce|sfcc|sfra)\b"),
    ("cegid", r"\bcegid\b"),
    ("adobe", r"\b(?:adobe commerce|magento)\b"),
)
FIX = re.compile(r"\bv?(\d+\.\d+\.\d+)\b.{0,100}?\bfix(?:ed)?\b.{0,32}?\bv?(\d+\.\d+\.\d+)\b", re.I)


def _line(lines, pattern):
    rx = re.compile(pattern, re.I)
    return next((i for i, text in enumerate(lines, 1) if rx.search(text)), None)


def neighborhood(lines, route):
    """Small reading aid only. Preserve the exact prior row and full-page pin."""
    i = route.row_line - 1
    if lines[i] != route.row or lines[route.heading_line-1] != route.heading:
        raise RouteError("Wrong placement context")
    result = []
    for step in (-1, 1):
        for n in range(i+step, i+step*5, step):
            if not 0 <= n < len(lines) or HEADING.match(lines[n]):
                break
            if lines[n].strip():
                result.append(dict(line=n+1, excerpt=lines[n][:180]))
                break
    return dict(prior=route.packet(), around=result)


class Captions:
    """Once per owner. Use resolved routes and frozen concept lines in the same order."""
    def __init__(self, evidence, routes, concepts):
        self.routes = {r.target_path: r for r in routes}
        if not routes or len(self.routes) != len(routes) or len({r.source_target for r in routes}) != 1:
            raise RouteError("Inconsistent caption owners or destinations")
        self.context = {p: neighborhood(concepts[p], r) for p, r in self.routes.items()}
        self.tests, self.products, self.fixes = [], {}, {}
        current = evidence.lines
        previous = evidence.previous_lines
        text = "\n".join(current).casefold()
        for c in CHECKS:
            if c.anchor in text and (n := _line(current, c.evidence)):
                self.tests.append((c, n, _line(previous, c.evidence)))
        for p, route in self.routes.items():
            old = route.row.partition("]]")[2]
            if len(routes) > 1:
                for name, pattern in PRODUCTS:
                    if re.search(pattern, old, re.I):
                        heading = "^#+ .*?" + pattern
                        if n := _line(current, heading):
                            self.products[p] = (name, pattern, n, _line(previous, heading))
                            break
            if match := FIX.search(old):
                bad, fixed = match.groups()
                repair = rf"\bfix(?:ed)?\b.*?\bv?{re.escape(bad)}\b"
                heading = r"^#+ .*?\b" + re.escape(fixed) + r"\b"
                n, section = _line(current, repair), _line(current, heading)
                if n and section and section < n and not any(re.match(r"^#{1,2} ", s) for s in current[section:n-1]):
                    self.fixes[p] = (bad, fixed, n, _line(previous, repair), section)

    def hints(self):
        return [dict(rule=c.rule, question=c.question, current_line=n, previous_line=prev)
                for c, n, prev in self.tests]

    def packet(self, projections, *, caption=None):
        """Pass the full result into the first review and any fixed audit."""
        by_target = {e["target_path"]: e for e in projections}
        if len(by_target) != len(projections) or by_target.keys() != self.routes.keys():
            raise RouteError("Expected every projected destination exactly once")
        result = []
        for p, route in self.routes.items():
            edit = by_target[p]
            route.check(edit)
            row = edit["proposed_markdown"]
            if caption is not None and (not caption.strip() or not row.endswith(" · " + caption)):
                raise RouteError("Caption differs from submitted text")
            result.append(dict(**deepcopy(self.context[p]), proposed=row, proposed_sha256=digest(row)))
        return result

    def review(self, packet, chapter):
        """Check each exact row alone. A related claim elsewhere cannot clear its risk."""
        hits = []
        if len(packet) != len(self.routes):
            raise RouteError("Missing caption context")
        for p, item in zip(self.routes, packet, strict=True):
            hits.extend(self._row(p, item, chapter))
        return hits

    def _row(self, p, item, chapter):
        hits = []
        route = self.routes[p]
        row = item["proposed"]
        route.check(dict(target_path=p, update_kind="reciprocal_source_link",
                         anchor=route.heading, proposed_markdown=row))
        if (item["prior"] != self.context[p]["prior"] or item["around"] != self.context[p]["around"]
                or item["proposed_sha256"] != digest(row)):
            raise RouteError("Changed reciprocal evidence")
        text = row.partition("]]")[2]

        def warn(rule, question, line, earlier, field="caption"):
            hits.append(dict(rule=rule, question=question, field=field, current_line=line,
                             previous_line=earlier, target=p, row_line=route.row_line,
                             owner=route.source_target, proposed_sha256=item["proposed_sha256"]))

        for check, n, prev in self.tests:
            if re.search(check.risky, text, re.I):
                warn(check.rule, check.question, n, prev)
                if re.search(check.risky, chapter, re.I):
                    warn(check.rule, check.question, n, prev, "current")
        if p in self.products:
            name, pattern, n, prev = self.products[p]
            if not re.search(pattern, text, re.I):
                warn("destination_product", f"Can a reader still locate the {name} release notes from this row?", n, prev)
        return hits

    def shared(self, target, row, lines):
        """The exact row must be on the proposed page. Check historical locators there."""
        route = self.routes[target]
        if lines.count(row) != 1:
            raise RouteError("Missing or duplicate caption on shared page")
        item = dict(**self.context[target], proposed=row, proposed_sha256=digest(row))
        # Only the contributor named on this row can support its claim.
        hits = self._row(target, item, "")
        if target in self.fixes:
            bad, fixed, n, prev, section = self.fixes[target]
            linked = "[[" + slug(route.source_target) + "]]"
            if not any(linked in s and bad in s and fixed in s for s in lines):
                hits.append(dict(rule="release_locator", field="caption", current_line=n, previous_line=prev,
                                 fixed_heading=section, target=target, row_line=route.row_line,
                                 owner=route.source_target, proposed_sha256=digest(row),
                                 question=f"Where can a reader still trace the {bad} issue and its {fixed} fix?"))
        return hits
