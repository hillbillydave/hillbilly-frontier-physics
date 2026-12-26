"""Fresh extraction checks using the existing sandbox dependencies."""
from pathlib import Path
import tempfile,zipfile,subprocess,sys,json,os,hashlib
p=Path(__file__).resolve().parent.parent.parent/'v4.8-supporting-materials';results=[]
for name,folder,cmd in [('verification_supplement_v4.8.zip','verification_supplement',['run_verification.py']),('source_format_build_kit_v4.8.zip','source_format_build_kit',['scripts/build_documents.py'])]:
 with tempfile.TemporaryDirectory(prefix='v48-extraction-') as t:
  with zipfile.ZipFile(p/name) as z:z.extractall(t)
  root=Path(t)/folder
  for f,h in json.loads((root/'SHA256SUMS.json').read_text()).items():assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h,f
  env=os.environ.copy();env['COS_MATHJAX_PACKAGE']=str(Path('apps/manuscript-export-support/package.json').resolve());env['COS_WORD_VALIDATOR']='/tmp/v48-optional-validator-not-present.py'
  run=subprocess.run([sys.executable,*cmd],cwd=root,env=env,capture_output=True,text=True);(p/(folder+'_extraction_test.log')).write_text(run.stdout+run.stderr)
  assert run.returncode==0,run.stderr[-3000:]
  report=json.loads((root/('verification_run.json' if folder=='verification_supplement' else 'document_checks.json')).read_text())
  if folder=='source_format_build_kit':assert report['Word_schema_validation_pass'] is None and report['original_license_pages']==23 and report['appended_page_content_streams_unchanged']
  results.append(dict(archive=name,archive_SHA256=hashlib.sha256((p/name).read_bytes()).hexdigest(),returncode=run.returncode,manifest_verified=True,existing_dependencies_used=True,clean_install_tested=False,sibling_manuscript_present=False,report=report))
(p/'fresh_extraction_tests.json').write_text(json.dumps(results,indent=2)+'\n');print('Both v4.8 archives passed fresh extraction and execution.')
