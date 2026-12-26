"""Package the checked C-1 results and test a fresh extracted copy."""
from pathlib import Path
import json,csv,hashlib,zipfile,shutil,tempfile,subprocess,sys,math
P=Path(__file__).resolve().parent.parent;h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
base=P.parent/'full-program-paper-2026-11-20-v4.8.1'
assert h(base/'full_paper.md')=='980dac23df0773d20f61e4fbfd4fa5cae1ae0821911bd2c8f05a14f713d8bc5d'
assert h(base/'full_paper.pdf')=='945027822349df9c6d9a480dc11deb3cb54d1ad92511290463b009ef48c29319'
r=json.loads((P/'results.json').read_text());v=json.loads((P/'verification_checks.json').read_text());assert v['check_count']==185 and v['all_passed']
rows=[]
for source in [r['homogeneous_results'],r['synthetic_results']]:
 for row in source:
  item=dict(row);item.setdefault('profile','homogeneous');rows.append(item)
keys=['fixture','profile','case','coefficients','raw_r2','projected_r2','retained_fraction','discarded_fraction','a','raw_variance','projected_variance','orthogonal_variance','eta_geometry','projection_gram_rank','commutator_frobenius','degeneracy']
with (P/'covariance_results.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
(P/'requirements-observed.txt').write_text('numpy=='+v['environment']['numpy']+'\nscipy=='+v['environment']['scipy']+'\n')
(P/'README.md').write_text('''# Candidate C-1 verification v1 — synthetic/model calculations

**Author and Framework Developer: David E. Blackwell.** Read verification_report.md and corrected_specification.md first. The corrected scientific specification is proposed, not silently author-adopted. Computational inputs were fixed at **2026-11-20 05:00:34 UTC**, before first evaluation. This local record is not public preregistration or an independently certified timestamp.

## Reproduce

Provide Python 3, NumPy and SciPy; observed versions are in requirements-observed.txt. No installer runs automatically. Dependencies are separately provisioned and retain their own licenses.

Verify SHA256SUMS.json, then run `python3 scripts/run_verification.py` from the extracted root. The script checks the fixed input bytes/hash before evaluation, runs 185 finite checks and regenerates CSV/JSON reports. Do not use Python optimization flags that disable assertions. Changing the fixed inputs requires a new version/directory. The included original computational timestamp is retained on replay; verification_checks.json records the replay’s own execution time in UTC.

The expected/results.json file is a copy of this local run, not independent experimental ground truth. The archive was freshly extracted and re-executed using installed dependencies, with derived JSON compared at relative 1e-10 / absolute 1e-12 tolerances. These are computational tolerances, not physical or empirical acceptance thresholds. Clean installation, cross-platform execution and independent analyst replication were not tested.

## Files

- covariance_results.csv: 18 homogeneous/synthetic channel cases, including explicit signed coefficients, variances, geometric contamination and degeneracy flags.
- homogeneous_3L_results.csv / synthetic_3x3_results.csv: component versions of the same results.
- smearing_ranges.csv: finite-three-profile score ranges, not bounds over all spatial profiles.
- overdamped_results.csv: corrected two-regime bound/error summary.
- overdamped_timeseries.csv: 10,001 time points per regime, including t=0; model time is dimensionless, not a UTC clock.
- supplied_claims_comparison.csv: 61 comparisons; 51 static entries agree at quoted precision and 10 ODE entries do not.
- frozen_computational_inputs.json / computational_lock.json: fixed settings and UTC input hash record.
- results.json / verification_checks.json: detailed results and checks.
- corrected_specification.md / verification_report.md: scope, mathematical corrections and remaining author decision.

CSV empty numeric cells mean undefined, not zero; consult the degeneracy column. JSON uses null explicitly. Last-bit deviations such as retention 1+8e-15 are floating-point residuals and are not silently clipped. The true zero source and a nonzero source with zero projection are different cases.

## Boundaries and rights

The supplied 3x3 extension is verified as synthetic matrices, not a derived two-mode scalar-field stress compression. Its optional three-cell kernel interpretation is also synthetic. The separate scalar ODE is supplied, not derived from alignment. No state reconstruction, noncommuting entropy theorem, bath/action/gravity completion, empirical test, outcome access or public deposit is claimed. The base monograph is unchanged.

The author’s existing peaceful-use instrument IBPUL-X.1 and the v4.8.1 rights notice are included unchanged under licensing_context/ for context. No license amendment, new signature, blanket third-party relicense, legal clearance or public-release authorization is supplied. The prior notice’s edition-specific description remains historical context, not a newly executed contract. Dependencies are not vendored in this archive.
''')
expected=P/'expected';expected.mkdir(exist_ok=True);shutil.copy2(P/'results.json',expected/'results.json')
context=P/'licensing_context';context.mkdir(exist_ok=True)
for source,target in [('LICENSE_IBPUL-X.1_original.pdf','LICENSE_IBPUL-X.1_original.pdf'),('RIGHTS_NOTICE.md','RIGHTS_NOTICE_v4.8.1.md')]:shutil.copy2(base/source,context/target)
# Explicit membership: no data from a reserved cohort and no historical full-program archive.
files=['README.md','verification_report.md','corrected_specification.md','requirements-observed.txt','frozen_computational_inputs.json','computational_lock.json','results.json','verification_checks.json','covariance_results.csv','homogeneous_3L_results.csv','synthetic_3x3_results.csv','smearing_ranges.csv','supplied_claims_comparison.csv','overdamped_results.csv','overdamped_timeseries.csv','scripts/run_verification.py','expected/results.json','licensing_context/LICENSE_IBPUL-X.1_original.pdf','licensing_context/RIGHTS_NOTICE_v4.8.1.md']
manifest={name:h(P/name) for name in files};(P/'SHA256SUMS.json').write_text(json.dumps(manifest,indent=2)+'\n')
archive=P/'candidate_c1_reproducibility_v1.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for name in files+['SHA256SUMS.json']:z.write(P/name,Path('candidate-c1-verification-v1')/name)

def compare(a,b,path=''):
 if isinstance(a,(int,float)) and not isinstance(a,bool):
  assert isinstance(b,(int,float)) and math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-12),(path,a,b)
 elif isinstance(a,dict):
  assert a.keys()==b.keys(),path
  for k in a:compare(a[k],b[k],path+'/'+k)
 elif isinstance(a,list):
  assert len(a)==len(b),path
  for i,(x,y) in enumerate(zip(a,b)):compare(x,y,path+'/'+str(i))
 else:assert a==b,(path,a,b)
with tempfile.TemporaryDirectory(prefix='c1-extraction-') as temporary:
 with zipfile.ZipFile(archive) as z:z.extractall(temporary)
 root=Path(temporary)/'candidate-c1-verification-v1'
 for name,sha in json.loads((root/'SHA256SUMS.json').read_text()).items():assert h(root/name)==sha,name
 run=subprocess.run([sys.executable,'scripts/run_verification.py'],cwd=root,capture_output=True,text=True)
 (P/'fresh_extraction_run.log').write_text(run.stdout+run.stderr);assert run.returncode==0,run.stderr[-3000:]
 compare(json.loads((root/'expected/results.json').read_text()),json.loads((root/'results.json').read_text()))
 replay=json.loads((root/'verification_checks.json').read_text());assert replay['all_passed'] and replay['check_count']==185
 record=dict(archive=archive.name,archive_SHA256=h(archive),fresh_extraction_manifest_pass=True,fresh_extraction_execution_pass=True,all_185_checks_pass=True,numerical_results_match_local_expected=True,existing_dependencies_used=True,clean_install_tested=False,external_registration=False,base_monograph_MD_unchanged=True,base_monograph_PDF_unchanged=True,UTC_input_lock=r['computational_lock']['timestamp_utc'],replay_recorded_at_UTC=replay['recorded_at_utc'])
 (P/'fresh_extraction_checks.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
