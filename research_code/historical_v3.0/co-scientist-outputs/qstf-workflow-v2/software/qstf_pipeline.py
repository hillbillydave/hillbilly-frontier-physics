"""Import-safe parser -> numerical core -> deterministic exports/report workflow."""
from pathlib import Path
from collections import Counter
from datetime import datetime,timezone
from contextlib import contextmanager
import csv,hashlib,json,os,shutil,subprocess,tempfile
import numpy as np
from qstf_core import scalar,smooth,summarize,weight
from qstf_io import read_residuals,read_tim,read_par_metadata

HERE=Path(__file__).resolve().parent

def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def identity():
    files={p.name:digest(p) for p in sorted(HERE.iterdir()) if p.is_file() and (p.suffix in {'.py','.json','.md','.txt'} or p.name=='.gitignore')}
    commit=None;dirty=None
    if (HERE/'.git').exists():
        commit=subprocess.check_output(['git','-C',str(HERE),'rev-parse','HEAD'],text=True).strip()
        dirty=bool(subprocess.check_output(['git','-C',str(HERE),'status','--porcelain','--untracked-files=all'],text=True).strip())
    return {'commit':commit,'dirty':dirty,'files_sha256':files}

def config(path):
    c=json.loads(Path(path).read_text())
    required={'reference','threshold','width','max_gap_days','settings','baseline','candidate_window_mjd'}
    if set(c)!=required:raise ValueError('configuration keys must be exactly '+str(sorted(required)))
    for key in ['reference','width','max_gap_days']:c[key]=scalar(c[key],key,strict=True)
    c['threshold']=scalar(c['threshold'],'threshold')
    if not isinstance(c['settings'],list) or not c['settings']:raise ValueError('nonempty settings list required')
    seen=set()
    for item in c['settings']:
        if not isinstance(item,dict) or set(item)!={'halfwidth_days','added_boost','floor'}:raise ValueError('invalid setting keys')
        item['halfwidth_days']=scalar(item['halfwidth_days'],'halfwidth_days',strict=True)
        item['added_boost']=scalar(item['added_boost'],'added_boost')
        item['floor']=scalar(item['floor'],'floor',strict=True)
        weight([1e-6],reference=c['reference'],threshold=c['threshold'],width=c['width'],added_boost=item['added_boost'],floor=item['floor'])
        key=json.dumps(item,sort_keys=True)
        if key in seen:raise ValueError('duplicate analysis setting')
        seen.add(key)
    baseline=c['baseline']
    if not isinstance(baseline,dict) or set(baseline)!={'halfwidth_days','added_boost','floor'}:raise ValueError('invalid baseline keys')
    for name in baseline:baseline[name]=scalar(baseline[name],name,strict=name!='added_boost')
    if baseline not in c['settings']:raise ValueError('baseline must be one declared setting')
    window=c['candidate_window_mjd']
    if window is not None:
        if not isinstance(window,list) or len(window)!=2:raise ValueError('window must be null or [start,end]')
        lo=scalar(window[0],'window start');hi=scalar(window[1],'window end')
        if lo>hi:raise ValueError('window start exceeds end')
    return c

@contextmanager
def transaction(output):
    out=Path(output)
    if out.exists():raise FileExistsError('Refusing to overwrite existing output: '+str(out))
    out.parent.mkdir(parents=True,exist_ok=True)
    stage=Path(tempfile.mkdtemp(prefix='.qstf-stage-',dir=out.parent))
    try:
        yield stage
        if out.exists():raise FileExistsError('Output appeared during run: '+str(out))
        stage.rename(out)
    finally:
        if stage.exists():shutil.rmtree(stage)

def csvwrite(path,rows,fields):
    with Path(path).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n',extrasaction='raise');w.writeheader();w.writerows(rows)

def jwrite(path,obj):Path(path).write_text(json.dumps(obj,indent=2,sort_keys=True,allow_nan=False)+'\n')

def render(kind,records):
    if kind=='residuals':
        inv,cat,sen,window,c=records
        return '\n'.join(['# QSTF residual workflow: generated report','',
          '**Status:** exploratory software-reproduction run; not a held-out predictive test or measured physical time dilation.','',
          f'- Input residual exports: {len(inv)}; averaged rows: {sum(r["rows"] for r in inv if r["product"]=="avg")}; full rows: {sum(r["rows"] for r in inv if r["product"]=="full")}.',
          f'- Baseline source/field summaries: {len(cat)}. Sensitivity summaries: {len(sen)}. Candidate-window rows: {len(window)}.',
          '- Full and averaged products overlap. Provided-white columns are processing variants, not independent sources.',
          '- Only epoch-averaged residuals are integrated; full files are inventoried and optionally searched, never pooled into the averaged integral.',
          '- Residual/uncertainty columns are microseconds, converted to seconds. Integration uses elapsed seconds; numerical MJD is not newly converted between time scales.',
          '- Centered time-distance Hann smoothing renormalizes each observed boundary window. Quadrature is trapezoidal interpolation of sampled weights, not nonlinear interpolation of a continuous S.',
          '- Equal-time raw rows contribute to smoothing. Equal-time smoothed S values must agree to relative tolerance 1e-12 before quadrature deduplication; otherwise the run fails.',
          '- Missing intervals are handled only by the explicit full-span and max-gap diagnostics. No signal through an unobserved gap is established.',
          '- Frequency and uncertainty must be finite/positive; chi2 finite/nonnegative. Every active residual row must match its declared header schema.','',
          '## Exact configuration','', '```json',json.dumps(c,sort_keys=True,indent=2),'```','',
          '## Validation boundary','',
          'Parsing/export/report integrity is not a timing-model fit, calibrated noise model, false-alarm estimate, physical clock measurement or predictive advantage.',
          'report.md and CSV outputs are deterministic for fixed input bytes/configuration/environment. Only the manifest execution timestamp changes across identical runs.',
          'Source/configuration hashes, complete code identity and exported-file hashes are in manifest.json. Errors abort before the output directory is published.',''])
    inv=records
    return '\n'.join(['# Wideband FORMAT 1 metadata: generated report','',
       '**Status:** strict supported-format inspection only. No timing residuals, model evaluation or QSTF ratios are computed from .tim files.','',
       f'- Timing files: {len(inv)}; active TOAs: {sum(r["active_toas"] for r in inv)}; commented TOA-shaped rows: {sum(r["commented_toas"] for r in inv)}.',
       f'- NTOA metadata matches: {sum(r["ntoa_matches_active"] for r in inv)} of {len(inv)}.',
       '- File variants can overlap. NTOA agreement is not timing-model compatibility or independent-source validation.',
       '- FORMAT 1 and paired flags are supported. INCLUDE, selection/time-changing directives and other unsupported active syntax fail explicitly; they are not silently ignored or executed.',
       '- MJD is preserved as a finite Decimal string. TOA uncertainty and dispersion measure are NOT residuals.',
       '- .par support is selected metadata only, not the full timing-engine grammar. Model-date differences are recorded and not silently certified.',
       '- Actual wideband residual production still requires a validated timing engine, model conventions, ephemerides and clock resources.',
       '- All parser errors identify file and source line. No output directory is published after failure.',''])

def finish(stage,kind,inputs,settings,ident):
    files={p.name:digest(p) for p in sorted(stage.iterdir()) if p.is_file()}
    jwrite(stage/'manifest.json',{'schema_version':2,'workflow':kind,
      'execution_utc':datetime.now(timezone.utc).isoformat(),'code':ident,'inputs':inputs,
      'configuration':settings,'numpy_version':np.__version__,'outputs_sha256':files,
      'notices':['Software validation only, no held-out predictive test.','No physical-clock inference or timing-model fitting.']})

def require_identity(frozen):
    ident=identity()
    if frozen and (not ident['commit'] or ident['dirty']):raise ValueError('A clean local git commit is required')
    return ident

def analyze(input_dir,output,configuration,*,frozen=False):
    c=config(configuration);ident=require_identity(frozen)
    paths=sorted(Path(input_dir).glob('*_NG15yr_nb.*.res'))
    if not paths:raise ValueError('no supported residual exports')
    inv=[];cat=[];sen=[];win=[];inputs=[];seen=set()
    for path in paths:
        obj=read_residuals(path);v=obj.values;key=(obj.pulsar,obj.product)
        if key in seen:raise ValueError('duplicate source/product '+str(key))
        seen.add(key);inputs.append({'file':path.name,'sha256':obj.sha256})
        inv.append({'file':path.name,'pulsar':obj.pulsar,'product':obj.product,'rows':len(v),'has_white_residual':obj.white,
          'mjd_min':float(v[:,0].min()),'mjd_max':float(v[:,0].max()),
          'duplicate_mjds':len(v)-len(np.unique(v[:,0])),'input_sorted':bool(np.all(np.diff(v[:,0])>=0)),
          'backend_counts':json.dumps(dict(sorted(Counter(x for x in obj.flags if x).items())),sort_keys=True),'sha256':obj.sha256})
        if obj.product=='full':
            if c['candidate_window_mjd'] is not None:
                lo,hi=c['candidate_window_mjd']
                for i in np.flatnonzero((v[:,0]>=lo)&(v[:,0]<=hi)):
                    erridx=4 if obj.white else 3
                    win.append({'pulsar':obj.pulsar,'file':path.name,'source_data_row':int(i+1),'source_line':obj.source_lines[i],
                      'mjd':float(v[i,0]),'frequency_mhz':float(v[i,1]),'residual_us':float(v[i,2]),
                      'white_residual_us':float(v[i,3]) if obj.white else None,'uncertainty_us':float(v[i,erridx]),'backend_receiver':obj.flags[i]})
            continue
        v=v[np.argsort(v[:,0],kind='stable')];t=(v[:,0]-v[0,0])*86400.
        groups=[('unwhitened',v[:,2])]+([('provided_white',v[:,3])] if obj.white else [])
        for field,residual in groups:
            cache={}
            for setting in c['settings']:
                h=setting['halfwidth_days']
                if h not in cache:cache[h]=smooth(t,np.abs(residual)*1e-6,h*86400.)
                stats=summarize(t,cache[h],max_gap_s=c['max_gap_days']*86400.,reference=c['reference'],threshold=c['threshold'],
                  width=c['width'],added_boost=setting['added_boost'],floor=setting['floor'])
                row={'pulsar':obj.pulsar,'residual_field':field,**setting,**stats};sen.append(row)
                if setting==c['baseline']:cat.append(dict(row))
    if not cat:raise ValueError('no averaged source summaries; full TOAs are not substituted')
    # Stable tables and report are all generated from the exact same validated records.
    with transaction(output) as stage:
        csvwrite(stage/'source_inventory.csv',inv,list(inv[0]));csvwrite(stage/'qstf_catalog.csv',cat,list(cat[0]))
        csvwrite(stage/'qstf_sensitivity.csv',sen,list(sen[0]))
        fields=['pulsar','file','source_data_row','source_line','mjd','frequency_mhz','residual_us','white_residual_us','uncertainty_us','backend_receiver']
        csvwrite(stage/'candidate_window_records.csv',win,fields)
        (stage/'report.md').write_text(render('residuals',(inv,cat,sen,win,c)))
        finish(stage,'residuals',inputs,{'file_sha256':digest(configuration),'values':c},ident)
    return {'files':len(inv),'baseline_rows':len(cat),'sensitivity_rows':len(sen),'averaged_rows':sum(r['rows'] for r in inv if r['product']=='avg'),
      'full_rows':sum(r['rows'] for r in inv if r['product']=='full'),'candidate_rows':len(win)}

def inspect_wideband(input_dir,par_dir,output,*,frozen=False):
    ident=require_identity(frozen);paths=sorted(Path(input_dir).glob('*.wb.tim'))
    if not paths:raise ValueError('no supported timing files')
    inv=[];all_rows=[];inputs=[]
    for path in paths:
        timing=read_tim(path);label=path.name.split('_PINT_')[0]
        candidates=sorted(Path(par_dir).glob(label+'_PINT_*.wb.par'))
        if len(candidates)!=1:raise ValueError(f'{path}: exactly one label-matched .par required, found {len(candidates)}')
        model=read_par_metadata(candidates[0]);active=sum(r['status']=='active' for r in timing['rows'])
        if model['metadata'].get('NTOA')!=active:raise ValueError(f'{path}: NTOA/active-row mismatch')
        inputs.extend([{'file':path.name,'sha256':timing['sha256']},{'file':candidates[0].name,'sha256':model['sha256']}])
        inv.append({'file':path.name,'model_file':candidates[0].name,'model_label':label,'active_toas':active,
          'commented_toas':len(timing['rows'])-active,'ntoa_matches_active':True,
          'exact_dated_basename_match':candidates[0].name==path.name.replace('.tim','.par'),
          'model_metadata':json.dumps(model['metadata'],sort_keys=True),'sha256':timing['sha256']})
        all_rows.extend({'file':path.name,**r} for r in timing['rows'])
    with transaction(output) as stage:
        csvwrite(stage/'wideband_input_inventory.csv',inv,list(inv[0]));csvwrite(stage/'wideband_metadata_rows.csv',all_rows,list(all_rows[0]))
        (stage/'report.md').write_text(render('wideband',inv));finish(stage,'wideband_metadata',inputs,None,ident)
    return {'tim_files':len(inv),'active_toas':sum(r['active_toas'] for r in inv),'commented_toas':sum(r['commented_toas'] for r in inv),'ntoa_matches':len(inv)}
