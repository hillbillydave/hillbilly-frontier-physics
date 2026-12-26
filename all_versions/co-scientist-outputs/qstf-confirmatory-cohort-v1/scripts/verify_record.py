"""Offline integrity/consistency checks only. Never requests or opens measurements."""
from pathlib import Path
import hashlib,json
P=Path(__file__).resolve().parent.parent
sha=lambda b:hashlib.sha256(b).hexdigest()
m=json.loads((P/'cohort_manifest.json').read_text());a=json.loads((P/'outcome_access_history.json').read_text());l=json.loads((P/'local_source_audit.json').read_text());i=json.loads((P/'selection_before_transfer.json').read_text())
checks={}
def check(name,value):
 checks[name]=bool(value)
 if not value:raise ValueError(name)
check('parent_has_32_sources',m['parent_source_count']==32 and len(m['selection_decisions'])==32)
check('13_unique_sorted_sources',len(m['selected_sources'])==13 and m['selected_sources']==sorted(set(m['selected_sources'])))
check('selection_unchanged_after_transfers',m['selected_sources']==i['selected_sources'])
check('pretransfer_intent_digest',sha((P/'selection_before_transfer.json').read_bytes())==m['selection_intent_sha256_before_transfer'])
check('local_snapshot_digest',sha((P/'local_source_audit.json').read_bytes())==m['local_census_sha256'])
check('parent_metadata_digest',sha(json.dumps(m['parent_file_manifest'],sort_keys=True).encode())==m['sanitized_parent_manifest_sha256'])
expected=sorted(r['source'] for r in m['selection_decisions'] if not r['reasons'])
check('cohort_matches_metadata_rule',expected==m['selected_sources'])
check('no_selected_local_identifier_hits',not(set(m['selected_sources'])&set(l['hits'])))
check('19_local_overlap_exclusions',sum('prior_local_source_identifier_evidence' in r['reasons'] for r in m['selection_decisions'])==19)
check('26_unique_input_files',len(m['inputs'])==26 and len({r['filename'] for r in m['inputs']})==26)
check('each_source_has_tim_and_par',{r['filename'] for r in m['inputs']}=={s+e for s in m['selected_sources'] for e in ['.tim','.par']})
check('all_input_digest_records_complete',m['all_selected_file_digests_complete'] and all(r['status']=='digest_verified_length' and r['bytes_consumed']==r['expected_bytes'] and len(r['sha256'])==64 for r in m['inputs']))
t=[e for e in a['events'] if e['event']=='opaque_digest_transfer']
check('26_successful_logged_transfers',len(t)==26 and all(e['http_status']==200 and e['status']=='digest_verified_length' for e in t))
check('ledger_digests_equal_manifest',{e['filename']:e['sha256'] for e in t}=={r['filename']:r['sha256'] for r in m['inputs']})
check('byte_count_agrees',sum(e['bytes_consumed'] for e in t)==m['total_opaque_bytes_consumed']==15262386)
check('no_parsing_or_saved_bodies_recorded',all(not e['values_parsed'] and not e['values_displayed'] and not e['body_saved'] for e in t))
check('no_certification_or_analysis_permission',not m['cohort_is_certified_untouched'] and not m['author_signoff_received'] and not m['confirmatory_analysis_permitted'] and not a['predictive_scores_computed'])
lock=[e for e in a['events'] if e['event']=='source_selection_locked_before_transfer'][0]
from datetime import datetime
check('source_lock_precedes_every_transfer',all(datetime.fromisoformat(e['started_at'])>=datetime.fromisoformat(lock['executed_at']) for e in t))
print(json.dumps({'status':'PASS','scope':'Record integrity, not independent historical exposure certification','checks':checks},indent=2))
