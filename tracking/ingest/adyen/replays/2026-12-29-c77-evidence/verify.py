"""Read-only replay verification. Later providers can prepend their own log entries."""
import argparse
from pathlib import Path
import runpy

from evidence import BASE, HERE, ROOT, check, digest, frozen, read, sha
from replay import Batch
from score import grade, lead_time, reports, verify_source
from timing import summarize


def installation():
    installed = read(BASE / 'promotion/installed.json')['installed']
    queue = BASE.parent / 'refresh-2026-12-27'
    extra = []
    for path, required in installed.items():
        if path == 'wiki/log.md':
            heading = b'# Wiki Log\n\n'
            start = b'## [2026-12-28] ingest | Adyen C77 website refresh\n'
            content = (ROOT / path).read_bytes()
            check(content.startswith(heading) and content.count(start) == 1, path)
            check(sha(heading + content[content.index(start):]) == required, 'C77 log and all earlier bytes')
            extra = [s for s in content[:content.index(start)].decode().splitlines() if s.startswith('## ')]
        else:
            check(digest(ROOT / path) == required, path)
    for change in read(BASE / 'prior-corrections/installed.json')['changes'].values():
        check(digest(ROOT / change['target']) == change['after'], change['target'])
    coverage = read(BASE / 'shortlist-check.json')
    for target, expected in coverage['owner_pins'].items():
        check(digest(ROOT / target) == expected, target)
    check(digest(queue / 'shortlist.csv') == coverage['selection'], 'shortlist')
    for name in ('progress.json', 'remaining.csv'):
        check(digest(queue / name) == digest(BASE / 'queue-after' / name), name)
    for row in read(BASE / 'final-routes.json')['placements']:
        lines = (ROOT / row['target_path']).read_text().splitlines()
        check(lines[row['row_line']-1] == row['row'] and lines.count(row['row']) == 1 and
              lines[row['heading_line']-1] == row['heading'], row['job'])
    return dict(exact_files=len(installed)-1, original_log=True,
                later_entries=len(extra), owner_pins=len(coverage['owner_pins']))


def verify(calls=None, live=True):
    controls = frozen()
    batch = Batch(calls)
    original = read(HERE / 'initial-scan.json')
    scan = read(HERE / 'scan.json')
    check(scan == batch.run(), 'second scan')
    check(original == dict(control=scan['control'], evidence=scan['evidence'],
                           **batch.semantic(expanded=False)), 'initial scan')
    saved = runpy.run_path(str(BASE / 'verify_results.py'))['verify'](False)
    records = list(reports(batch, scan))
    first = grade(original, records)[0]
    expanded, _, reopenings, prompts = grade(scan, records)
    expanded['draft_to_affected_proposal'] = lead_time(batch.c.events, reopenings, prompts)
    for k, where in scan['final_sources'].items():
        verify_source(batch, k, where, BASE / 'decisions' / (k + '.json'))
    summary = read(HERE / 'quality.json')
    check(summary['initial'] == first and summary['exploratory'] == expanded and
          summary['evidence'] == scan['evidence'] and summary['baseline_seconds'] == saved['C77']['elapsed_s'],
          'quality results')
    check(summarize(read(HERE / 'trials-ns.json')) == read(HERE / 'timing.json'), 'timing results')
    proof = read(HERE / 'tests.json')
    check(proof['before'] == proof['after'] and
          proof['dated_caption']['proof_sha256'] == digest(BASE / 'supplements/webhook-date.txt'), 'controls')
    result = dict(control_files=controls, changes=len(records), answers=summary['retained']['answers'],
                  prompts_reverified=bool(calls))
    if live:
        result['live'] = installation()
    check(frozen() == controls, 'control after replay')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive-only', action='store_true', help='Skip the live files and queue')
    parser.add_argument('--calls', type=Path, help='Optional original prompt directory')
    args = parser.parse_args()
    for name, pin in read(HERE / 'checksums.json').items():
        check(digest(HERE / name) == pin, name)
    print(verify(args.calls, not args.archive_only))
