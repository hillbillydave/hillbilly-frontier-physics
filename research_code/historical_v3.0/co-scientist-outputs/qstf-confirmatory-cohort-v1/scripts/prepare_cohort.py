"""Prepare a metadata-selected, digest-only external cohort; never parse measurements.
Run from the original workspace. Requires the pre-selection snapshots named below.
The frozen snapshots and resulting records are preserved in the audit bundle.
"""
from pathlib import Path
from datetime import datetime,timezone
from concurrent.futures import ThreadPoolExecutor
import json,hashlib,requests,sys
P=Path('co-scientist-outputs/qstf-confirmatory-cohort-v1');P.mkdir(parents=True,exist_ok=True)
if (P/'cohort_manifest.json').exists() or (P/'selection_before_transfer.json').exists():
 raise FileExistsError('This version already has a selection record; use a new version rather than overwrite history')
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
prior=json.loads(Path('/tmp/qstf_prior_source_hits.json').read_text())
raw=json.loads(Path('/tmp/ppta_csiro_file_listing_private.json').read_text())
collection=json.loads(Path('/tmp/ppta_csiro_collection.json').read_text())
private={r['filename']:r for r in raw['files']}
meta=[{k:r.get(k) for k in ['id','filename','path','lastUpdated','fileSize']} for r in raw['files']]
meta=sorted(meta,key=lambda x:x['filename'])
sources=sorted(r['filename'][:-4] for r in meta if r['filename'].endswith('.par') and '_singlePsrNoise_fit' not in r['filename'])
rows=[]
for s in sources:
 reasons=[]
 if prior['hits'].get(s):reasons.append('prior_local_source_identifier_evidence')
 if s+'.tim' not in private:reasons.append('no_primary_tim_in_selected_distribution')
 rows.append({'source':s,'decision':'excluded' if reasons else 'provisional_candidate','reasons':reasons,
   'local_evidence_paths':prior['hits'].get(s,[]),'primary_tim_available':s+'.tim' in private})
selected=[r['source'] for r in rows if r['decision']=='provisional_candidate']
if len(sources)!=32 or len(selected)!=13:raise ValueError('Metadata or exclusion census changed; review a new version rather than silently reselection')
events=[{'event':'prior_development','executed_at':None,'time_basis':'Before this task; summaries, not a complete historical session log',
 'description':'Existing narrowband summaries, candidate search, wideband inspection and prototype work involved the local collection; do not reuse it as untouched confirmation.',
 'measurement_exposure':'known in development; exact per-person/per-observation history incomplete'},
 {'event':'initial_local_scan_attempts','executed_at':None,'description':'Two broad local identifier scans timed out/interrupted. May have consumed existing development/noise text; not treated as complete audits. No new external measurement content was requested by those scans.'},
 {'event':'completed_bounded_local_census','recorded_at':now(),'executed_at':datetime.fromtimestamp(Path('/tmp/qstf_prior_source_hits.json').stat().st_mtime,timezone.utc).isoformat(),
 'description':prior['scope'],'files_in_path_census':len(prior['paths']),'selected_text_files_read':len(prior['text_scanned']),
 'note':'No raw uploaded measurements were read in the completed pass. Source-identifier matches are conservative exclusions, not proof that every matched file was analyzed.'},
 {'event':'existing_document_review','executed_at':None,'recorded_at':now(),'description':'Read the complete 35-page uploaded QSTF v2 PDF; its named-source examples introduced no additional candidate source IDs. Also read pages1-11 of the existing ODIM/weather Math2 5 PDF; no completeness claim. Other PDF/archive contents remain uncertified.'},
 {'event':'metadata_discovery','executed_at':None,'recorded_at':now(),'description':'Delegated GitHub/CSIRO/DataCite/Zenodo metadata discovery. Manifests, README links and institutional descriptions only; no measurement-file, plot or outcome-table URLs followed. Exact per-request times not preserved. Repository commit API returned a README-only patch. General release descriptions may contain published high-level scientific context; these were not used for source selection.'}]
selection={'record_type':'PROVISIONAL_SOURCE_SELECTION_NOT_PREREGISTRATION','created_at':now(),
 'dataset':{'title':collection['title'],'doi':collection['doi'],'collection':'csiro:59374v2','internal_collection_id':59423,'version':collection['versionNumber'],'data_version':collection['dataVersionNumber'],'licence':collection['licence'],'licence_metadata_url':collection['licenceLink']['href'],
 'listing_url':'https://data.csiro.au/dap/api/v2/collections/59423/files?folder=%2Fppta_dr3%2Ftoas_and_parameters%2Fall&size=100&page=1',
 'directory':'/ppta_dr3/toas_and_parameters/all/','distribution_policy':'Use this institutional version only. Do not merge with GitHub or CSIRO part2 by filename.'},
 'rule':'All sources with a primary SOURCE.par and SOURCE.tim in the selected directory, excluding any normalized source ID in the frozen prior-local identifier census. No performance, residual magnitude, noise ranking or QSTF statistic used.',
 'alias_map':prior['aliases'],'parent_source_count':len(sources),'selected_sources':selected,'selection_decisions':rows,
 'local_census_sha256':sha(Path('/tmp/qstf_prior_source_hits.json').read_bytes()),'sanitized_parent_manifest_sha256':sha(json.dumps(meta,sort_keys=True).encode()),
 'cohort_is_certified_untouched':False,'external_human_access_status':'UNKNOWN_PENDING_DECLARATIONS',
 'model_pretraining_exposure':'Not observable/certified; blinding claims are procedural for this task, not model-wide historical ignorance.',
 'selection_revisions':'Any change requires a new version, eligibility reason and access disclosure; no performance-based replacement/backfilling.',
 'hash_custody_plan':'Stream complete selected .tim/.par bytes through SHA256; never decode/parse/display/save the bodies. Log byte access honestly. Re-download must match these digests before use. Full-span fitted par files are provenance only, not authorized forecast inputs.'}
intent=json.dumps(selection,indent=2)+'\n'
(P/'selection_before_transfer.json').write_text(intent)
intent_hash=sha(intent.encode())
events.append({'event':'source_selection_locked_before_transfer','executed_at':now(),'selection_sha256':intent_hash,'selected_count':13,'outcome_file_values_parsed':False})
work=[private[s+ext] for s in selected for ext in ['.tim','.par']]
def opaque_hash(record):
 e={'event':'opaque_digest_transfer','started_at':now(),'source':record['filename'].rsplit('.',1)[0],'filename':record['filename'],'repository_file_id':record['id'],
 'expected_bytes':record['fileSize'],'values_parsed':False,'values_displayed':False,'body_saved':False,'url_policy':'Ephemeral signed download URL deliberately not retained'}
 n=0;h=hashlib.sha256()
 try:
  with requests.get(record['downloadUrl'],stream=True,timeout=(30,120)) as r:
   e['http_status']=r.status_code;r.raise_for_status()
   typ=r.headers.get('Content-Type','');e['content_type']=typ
   if any(t in typ.lower() for t in ['text/html','application/json','text/xml','application/xml']):raise ValueError('nonmeasurement_response_type')
   for chunk in r.iter_content(1024*1024):
    if chunk:n+=len(chunk);h.update(chunk)
  if n!=record['fileSize']:raise ValueError('byte_count_mismatch')
  e['sha256']=h.hexdigest();e['status']='digest_verified_length'
 except Exception as err:
  e['status']='FAILED';e['error_type']=type(err).__name__
 e['bytes_consumed']=n;e['finished_at']=now();return e
with ThreadPoolExecutor(max_workers=4) as pool:
 transfers=list(pool.map(opaque_hash,work))
events.extend(transfers)
fail=[e['filename'] for e in transfers if e['status']=='FAILED']
selection['selection_intent_sha256_before_transfer']=intent_hash
selection['inputs']=[{k:e[k] for k in ['source','filename','repository_file_id','expected_bytes','bytes_consumed','status','sha256'] if k in e} for e in transfers]
selection['all_selected_file_digests_complete']=not fail
selection['parent_file_manifest']=meta
selection['total_opaque_bytes_consumed']=sum(e['bytes_consumed'] for e in transfers)
selection['author_signoff_received']=False
selection['confirmatory_analysis_permitted']=False
selection['unknowns']=['Private/off-workspace author and collaborator history','Other PDF/archive identifier coverage','External registration and full protocol','Forecast timing/model/training eligibility','Source/statistical dependence and power']
(P/'cohort_manifest.json').write_text(json.dumps(selection,indent=2)+'\n')
(P/'local_source_audit.json').write_bytes(Path('/tmp/qstf_prior_source_hits.json').read_bytes())
access={'scope':'Task-local access log plus explicitly incomplete earlier summaries; not an exhaustive human history',
 'candidate_outcome_file_bytes_consumed':any(e['bytes_consumed'] for e in transfers),'candidate_measurement_values_parsed_or_displayed':False,
 'candidate_model_parameters_interpreted':False,'candidate_file_bodies_saved':False,'predictive_scores_computed':False,
 'human_or_collaborator_history_verified':False,'events':events}
(P/'outcome_access_history.json').write_text(json.dumps(access,indent=2)+'\n')
print(json.dumps({'sources':selected,'excluded':len(sources)-len(selected),'hash_files_complete':len(transfers)-len(fail),'hash_files_failed':fail,'bytes_consumed_digest_only':selection['total_opaque_bytes_consumed'],'bodies_saved':False,'untouched_certified':False},indent=2))
if fail:sys.exit(2)
