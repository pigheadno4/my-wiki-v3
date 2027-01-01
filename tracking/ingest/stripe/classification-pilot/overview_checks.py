"""Evidence checks for the second Stripe replay. No decisions by page or question ID."""
import re
from urllib.parse import urlsplit


def overview_candidate(url):
    """Only a signal to look more closely, after API, directory and refresh checks."""
    parts = urlsplit(url).path.strip("/").split("/")
    return bool(parts[0]) and (len(parts) == 1 or parts[-1] == "overview")


def route_choices(routes):
    return ("Only these exact concept slugs are available: " + ", ".join(routes["concepts"])
            + ". Source targets: " + ", ".join(routes["sources"])
            + ". Use new only for a distinct new source. Links in historical prose "
              "are not additional choices. Keep an adjacent concept navigation-only.")


def coverage_order(routes, policy):
    return (policy + "\n" + route_choices(routes)
            + "\nCompare the complete historical source below with the new opening prose. "
              "Summarize any differences in q2. For a navigation-only decision, "
              "return an extra coverage array of short verbatim substrings, one per "
              "consequential step, in that historical source. A heading or broad "
              "topic match cannot establish equivalence. Review the coverage independently.")


def verify_coverage(result, slug, prior):
    """Check anchors mechanically. The independent reviewer checks their meaning."""
    if result["needs_summary"]:
        return
    quotes = result.get("coverage")
    if (not prior or result["target"] != slug or not isinstance(quotes, list)
            or not quotes or any(not isinstance(q, str) or not q.strip() or q not in prior
                                 for q in quotes)):
        raise ValueError("Equivalent coverage needs exact passages in the full historical target")


def verify_formal_actor(question):
    """High-precision extra trigger. The reader can still request raw for any gap."""
    who = r"\b(who|which (party|institution|entity|actor)|responsible for|filed by)\b"
    formal = r"\b(formal(ly)?|fil(e[sd]?|ing)|initiates?|opens?|starts?|lodges?|executes?)\b"
    money = (r"\b(payments?|transactions?|charges?|chargebacks?|disputes?|balances?|"
             r"debits?|credits?|transfers?|payouts?|refunds?|reversals?|funds?)\b")
    return all(re.search(pattern, question, re.I) for pattern in (who, formal, money))
