"""Reconstruct the two unreviewed handoffs and test the real validator."""
from pathlib import Path

from capture import CONTROL, ROOT, check, read
from stripe_ingest_merge import insert
from stripe_section_review import chapter_title
from ingest_pilot.validator import ValidationError, validate_worker_result


def project(j, order, old, body):
    """The original coordinator stopped these attempts before saving the receipt.

    This restricted renderer also has to reproduce each saved second receipt.
    It cannot promote or mark the first worker output as reviewed.
    """
    raw, title, k = j["raw_path"], j["title"], j["id"]
    fm, text = old.split("\n---\n",1)
    check(j["prior_raw"] and j["prior_raw"][4:] in fm and raw[4:] not in fm
          and "canonical_url:" in fm and "date_updated: 2026-12-29" in fm
          and text.lstrip().startswith("## December 29, 2026 · "), k+" legacy predecessor")
    fm = fm.replace("\nraw_files:\n", '\nraw_files:\n  - "'+raw[4:]+'"\n',1)
    label = chapter_title(j)
    section = "## "+label+"\n\n"+body["summary"].strip()+"\n\n"+body["details"].strip()+"\n"
    if body["change"]:
        section += "\n"+body["change"].strip()+"\n"
    section += "\nEvidence — [["+raw[:-3]+"|"+title+", December 29]] · "+body["locator"]+"\n"
    page = fm+"\n---\n\n"+section+"\n"+text.lstrip("\n")
    page = insert(page, "Raw Sources","- [["+raw[:-3]+"|"+label+"]]")
    link = "- [["+Path(j["source_target"]).stem+"#"+label+"|"+title+"]] — "+body["caption"]
    quote_rows = [dict(text=q["text"],location="L"+str(q["line"])) for q in body["quotes"]]
    heading=read(CONTROL/"placement-orders.json")[k]["heading"]
    row = dict(update_id=k+"-route",target_path=j["concept_path"],update_kind="reciprocal_source_link",
               anchor="## "+heading, proposed_markdown=link, quote_indexes=list(range(len(quote_rows))),warnings=[])
    return dict(job_id=k,attempt=order["attempt"],source_page=page,quotes=quote_rows,
                suggestions=dict(company=[], index=[], log=[], concepts=[row]),
                raw_path=raw,raw_sha256=j["raw_sha256"],status="candidate_ready")


def validate(j, order, receipt, page_url, rebuilt):
    job = dict(j,attempt=order["attempt"],contract_version=2)
    if rebuilt:
        try:
            validate_worker_result(ROOT, job, receipt)
        except ValidationError as e:
            check("canonical_url" in str(e),str(e))
        else:
            raise ValueError("single-URL check did not reproduce failure")
    validate_worker_result(ROOT,dict(job,canonical_url=page_url),receipt)


def compare(p, records, predicted):
    cases = {}
    for k, flag in predicted.items():
        r, j = records[k], p["jobs"][k]
        if "source/1/receipt.json" in r:
            check(not r["source/1/validation.json"],k)
            cases[k] = "dependent held then checked on corrected order"
            continue
        old = p["approvals"][flag["predecessor"]]["receipt"]["source_page"]
        check(project(j,r["source/2/input.json"],old,r["source/2/worker/answer.json"]) ==
              r["source/2/receipt.json"] and r["source/2/handoff-resume.json"]["owner_url"]==flag["page"]
              and r["source/2/handoff-resume.json"]["capture_url"]==flag["chapter"],k+" control")
        cases[k] = "original failure reproduced and isolated projection passed both URL checks"
    check(set(cases)=={"S4231","S4260","S4265"}, "legacy cases")
    return cases
