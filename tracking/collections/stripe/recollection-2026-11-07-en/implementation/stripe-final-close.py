from pathlib import Path
import sys,json,re,difflib,hashlib
from collections import Counter,defaultdict
sys.path.insert(0,str(Path.cwd()))
from scripts import fetch_stripe as s
P=Path('tracking/collections/stripe/recollection-2026-11-07-en');R=Path.cwd();inv=json.loads((P/'inventory.json').read_text());selected={r['canonical_url']:r for r in inv['records']if r['selected']};assert inv['discovery_complete'];assert json.loads((P/'sample-validation.json').read_text())['status']=='PASS'
assert (P/'summary.json').exists(),'Collection still running';base=json.loads((P/'baseline-raw-hashes.json').read_text());assert all(s.sha(Path(k).read_bytes())==h for k,h in base.items())
# Revalidate retained rejected captures with the tested HTML-code-example correction.
body_corrections=[]
priors,_=s.prior_index()
for f in sorted((P/'pages').glob('*/outcome.json')):
 result=json.loads(f.read_text())
 if result['status']!='failed' or result['error']not in {'HTML-shell','empty-or-not-document-markdown','error-document','challenge-document'}:continue
 folder=f.parent;response=json.loads((folder/'response.json').read_text())['attempts'][-1];body=Path(response['body_path']).read_bytes()
 if response['http_status']!=200 or s.validate_body(body,result['fetch_url'],response['final_url'],response['safe_headers'].get('content-type',''))is not None:continue
 (folder/'original-rejected-outcome.json').write_bytes(f.read_bytes());prior=priors.get(result['canonical_url']);status,target=s.accept_raw(R/'raw',result['canonical_url'],body,'2026-11-07',prior)
 result.update(status=status,error=None,raw_path=str(target.relative_to(R)),raw_sha256=s.sha(target.read_bytes()),prior_raw=str(prior.relative_to(R))if prior else None,validation_correction='Valid Markdown code example or CLI heading; tested body validation correction; retained response reused')
 if status=='changed':
  diff=''.join(difflib.unified_diff(s.comparable(prior.read_text()).splitlines(True),body.decode().strip().splitlines(True),fromfile=result['prior_raw'],tofile=result['raw_path']));(folder/'content.diff').write_text(diff);result['diff_path']=str(folder/'content.diff')
 s.write_json(f,result);body_corrections.append({'canonical_url':result['canonical_url'],'status':status})
s.write_json(P/'body-validation-corrections.json',body_corrections)

# Compare exact identities recovered from explicit historical URL evidence, never titles or filenames.
legacy=json.loads((P/'legacy-identity-resolution.json').read_text());by_url=defaultdict(list)
for r in legacy['resolved']:by_url[s.canonical(r['canonical_url'])].append(r)
repairs=[]
for url,old in by_url.items():
 folder=P/'pages'/s.sha(url.encode())[:24];f=folder/'outcome.json'
 if not f.exists():continue
 result=json.loads(f.read_text())
 if result['status']!='new':continue
 old.sort(key=lambda r:(re.search(r'<!-- Fetched:\s*(.*?)\s*-->',Path(r['prior_raw']).read_text())[1],r['prior_raw']))
 prior=Path(old[-1]['prior_raw']);response=json.loads((folder/'response.json').read_text())['attempts'][-1];body=Path(response['body_path']).read_bytes();candidate=Path(result['raw_path']);assert str(candidate)not in base
 (folder/'original-outcome.json').write_bytes(f.read_bytes());equal=s.comparable(prior.read_text())==body.decode().strip()
 if equal:
  quarantine=P/'unchanged-capture-quarantine';quarantine.mkdir(exist_ok=True);target=quarantine/candidate.name;assert not target.exists();candidate.rename(target);result.update(status='unchanged',raw_path=str(prior),raw_sha256=s.sha(prior.read_bytes()),quarantined_duplicate=str(target))
 else:
  result['status']='changed';diff=''.join(difflib.unified_diff(s.comparable(prior.read_text()).splitlines(True),body.decode().strip().splitlines(True),fromfile=str(prior),tofile=str(candidate)));(folder/'content.diff').write_text(diff);result['diff_path']=str(folder/'content.diff')
 result.update(prior_raw=str(prior),identity_resolution=old[-1]['evidence']);s.write_json(f,result);repairs.append({'canonical_url':url,'status':result['status'],'prior_raw':str(prior),'evidence':old[-1]['evidence']})
results=[];accepted=set()
for f in sorted((P/'pages').glob('*/outcome.json')):
 result=json.loads(f.read_text());url=result['canonical_url'];assert url in selected;assert result['fetch_url']==selected[url]['fetch_url'];response=json.loads((f.parent/'response.json').read_text())['attempts'];assert 1<=len(response)<=3
 for a in response:
  body=Path(a['body_path']).read_bytes();assert s.sha(body)==a['body_sha256'] and len(body)==a['body_bytes'];assert not any(k.lower().startswith('set-cookie')for k in a['safe_headers']);assert a['request_accept_language']=='en-US,en;q=0.9'
 last=response[-1];body=Path(last['body_path']).read_bytes()
 if result['status']=='failed':assert result['error']
 else:
  assert last['http_status']==200 and s.validate_body(body,result['fetch_url'],last['final_url'],last['safe_headers'].get('content-type',''))is None;raw=Path(result['raw_path']);assert s.sha(raw.read_bytes())==result['raw_sha256'];assert s.comparable(raw.read_text())==body.decode().strip()
  if result['status']in {'new','changed'}:assert raw.read_bytes().endswith(body);assert str(raw)not in base;accepted.add(str(raw))
 results.append(result)
assert len(results)==len(selected)and {r['canonical_url']for r in results}==set(selected)
assert len(accepted)==sum(r['status']in {'new','changed'}for r in results)
actual_new={str(f)for f in Path('raw').glob('stripe-*.md')}-set(base);assert actual_new==accepted,(len(actual_new),len(accepted),list(actual_new-accepted)[:5])
counts=Counter(r['status']for r in results);s.write_json(P/'page-results.json',results);s.write_json(P/'legacy-comparison-corrections.json',repairs)
summary={'status':'COMPLETE_WITH_FAILURES'if counts['failed']else'COMPLETE','discovered_unique_identities':len(inv['records']),'selected':len(selected),'groups':inv['groups'],'counts':dict(counts),'remaining_unattempted':0,'new_raw_snapshots':len(accepted),'baseline_raw_files_unchanged':len(base),'excluded':inv['excluded'],'meaningful_query_variants_preserved':sum('?'in u for u in selected),'explicit_legacy_identities_resolved':len(legacy['resolved']),'legacy_comparison_corrections':len(repairs),'legacy_raw_identities_needing_review':legacy['unresolved'],'ingestion_executed':False,'publication':'uncommitted_unpushed'};s.write_json(P/'summary.json',summary)
lines=['# Stripe raw recollection manifest','',f"**{summary['status']}** — English canonical llms + sitemap union; collection only.",'',f"- Selected: {len(selected)}. New: {counts['new']}; changed: {counts['changed']}; unchanged: {counts['unchanged']}; failed: {counts['failed']}; unattempted: 0.",f"- All {len(base)} baseline raw files remain byte-identical; {len(accepted)} new immutable snapshots accepted.",f"- {summary['meaningful_query_variants_preserved']} meaningful query variants retain separate identities. External/non-document discovery entries remain recorded in inventory.",f"- {len(legacy['unresolved'])} legacy raw identities remain ambiguous because their captures lack explicit canonical URL evidence. No filename/title guesses or historical edits were made.",'- Initial Japanese sample was rejected and quarantined; corrected English smoke passed before bulk.','- Endpoint-body failures are retained as capture evidence, not accepted raw. No ingestion or commit/push.','', '## Page outcomes','', '| Canonical URL | Outcome | Raw | Prior | Failure |','|---|---|---|---|---|']
for r in sorted(results,key=lambda x:x['canonical_url']):lines.append('| '+' | '.join(str(r.get(k)or'').replace('|','\\|')for k in ['canonical_url','status','raw_path','prior_raw','error'])+' |')
(P/'manifest.md').write_text('\n'.join(lines)+'\n');s.write_json(P/'close-validation.json',{'status':'PASS','inventory_and_terminal_URL_sets_equal':True,'all_response_hashes_verified':True,'accepted_raw_hashes_and_exact_body_bytes_verified':True,'rejected_bodies_not_saved_as_raw':True,'baseline_raw_hashes_unchanged':len(base),'selected':len(selected),'terminal_outcomes':len(results),'new_snapshot_count':len(accepted),'failures':counts['failed'],'no_ingestion_runtime':True})
print(json.dumps({k:v for k,v in summary.items()if k!='legacy_raw_identities_needing_review'},indent=2))
