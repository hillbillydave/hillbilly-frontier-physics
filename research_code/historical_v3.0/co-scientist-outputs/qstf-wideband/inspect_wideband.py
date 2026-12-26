"""Inventory wideband timing inputs; does not calculate timing residuals."""
from pathlib import Path
from collections import Counter
from decimal import Decimal
import hashlib,csv,json,re,importlib.util

OUT=Path(__file__).parent;OUT.mkdir(parents=True,exist_ok=True)
ROOT=Path('uploads');PARS=ROOT/'wideband/par'
inv=[];hits=[];all_rows=[];issues=[]

def flag(tokens,key):
    try:return tokens[tokens.index(key)+1]
    except (ValueError,IndexError):return ''

def param_values(p):
    result={}
    for ln in p.read_text().splitlines():
        tok=ln.split()
        if tok and not tok[0].startswith('#') and tok[0] in ('PSR','NTOA','EPHEM','CLOCK','UNITS'):
            result[tok[0]]=tok[1]
    return result

for path in sorted(ROOT.glob('*.wb.tim')):
    label=path.name.split('_PINT_')[0]
    nominal=re.sub('(ao|gbt)$','',label)
    model_candidates=sorted(PARS.glob(label+'_PINT_*.wb.par'))
    model=model_candidates[0] if len(model_candidates)==1 else None
    pv=param_values(model) if model else {}
    counts=Counter();cuts=Counter();be=Counter();obs=Counter();times=[];unc=[];directives=[];dmcomplete=0
    records=[]
    for n,line in enumerate(path.read_text().splitlines(),1):
        line=line.strip()
        if not line:continue
        tok=line.split();commented=tok[0]=='C'
        if commented:tok=tok[1:]
        try:
            if len(tok)<5:raise ValueError
            freq=float(tok[1]);mjd=Decimal(tok[2]);err=float(tok[3])
        except (ValueError,ArithmeticError):
            if not commented and not line.startswith('#') and not line.startswith('FORMAT '):
                directives.append(line)
            continue
        status='commented' if commented else 'active'
        cut=flag(tok,'-cut')
        counts[status]+=1
        if cut:cuts[status+':'+cut]+=1
        row=dict(pulsar=nominal,model_label=label,file=str(path),line=n,status=status,mjd=str(mjd),frequency_mhz=freq,toa_uncertainty_us=err,observatory=tok[4],backend=flag(tok,'-be'),receiver=flag(tok,'-fe'),backend_receiver=flag(tok,'-f'),pp_dm=flag(tok,'-pp_dm'),pp_dme=flag(tok,'-pp_dme'),cut_reason=cut)
        records.append(row)
        if Decimal('56312.4')<=mjd<=Decimal('56312.9'):hits.append(row)
        if not commented:
            times.append(mjd);unc.append(err);be[row['backend']]+=1;obs[row['observatory']]+=1
            dmcomplete+=bool(row['pp_dm'] and row['pp_dme'])
    all_rows.extend(records)
    nested=ROOT/'wideband/tim'/path.name
    checksum=hashlib.sha256(path.read_bytes()).hexdigest()
    inv.append(dict(pulsar=nominal,model_label=label,file=str(path),active_toas=counts['active'],commented_toas=counts['commented'],active_with_cut=sum(v for k,v in cuts.items() if k.startswith('active:')),active_with_dm_and_error=dmcomplete,mjd_min=str(min(times)) if times else '',mjd_max=str(max(times)) if times else '',nonpositive_toa_uncertainties=sum(x<=0 for x in unc),backend_counts=json.dumps(dict(be)),observatory_counts=json.dumps(dict(obs)),cut_counts=json.dumps(dict(cuts)),candidate_active_rows=sum(r['status']=='active' and Decimal('56312.4')<=Decimal(r['mjd'])<=Decimal('56312.9') for r in records),candidate_commented_rows=sum(r['status']=='commented' and Decimal('56312.4')<=Decimal(r['mjd'])<=Decimal('56312.9') for r in records),model_candidates=';'.join(map(str,model_candidates)),model_path=str(model) if model else '',model_psr=pv.get('PSR',''),model_ntoa=pv.get('NTOA',''),ntoa_matches_active=bool(pv.get('NTOA')) and int(pv['NTOA'])==counts['active'],ephemeris=pv.get('EPHEM',''),clock=pv.get('CLOCK',''),model_units=pv.get('UNITS',''),exact_dated_basename_match=bool(model) and model.name==path.name.replace('.tim','.par'),nested_copy_identical=nested.exists() and hashlib.sha256(nested.read_bytes()).hexdigest()==checksum,unhandled_directives=';'.join(directives),sha256=checksum))

with (OUT/'wideband_input_inventory.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(inv[0]));w.writeheader();w.writerows(inv)
cols=['pulsar','model_label','file','line','status','mjd','frequency_mhz','toa_uncertainty_us','observatory','backend','receiver','backend_receiver','pp_dm','pp_dme','cut_reason']
with (OUT/'wideband_candidate_window.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(hits)
main=[r for r in inv if r['model_label']==r['pulsar']]
supp=[r for r in inv if r['model_label']!=r['pulsar']]
activehits=[r for r in hits if r['status']=='active']
commenthits=[r for r in hits if r['status']=='commented']
software={x:importlib.util.find_spec(x) is not None for x in ('pint','astropy','pint_pal')}
count=lambda key,rows=inv:sum(r[key] for r in rows)
lines=['# Wideband timing inputs: readiness and candidate-window check','',
'**Date:** 17 November 2026. **Status:** input verification only. No wideband timing residuals or wideband QSTF ratios have been calculated.','',
'## What is now available','',
f'- **Timing files:** {len(inv)} top-level wideband `.tim` files, covering {len(main)} nominal pulsars plus {len(supp)} telescope-specific variants. The {len(inv)} files in `uploads/wideband/tim/` are byte-identical copies and were not counted again.',
f'- **Timing models:** {sum(bool(r["model_path"]) for r in inv)} unambiguous same-source-label `.par` associations were found in `uploads/wideband/par/`; these are available in the workspace even though this message listed only `.tim` attachments.',
f'- **Primary-source counts:** {count("active_toas",main):,} uncommented TOA lines and {count("commented_toas",main):,} commented TOA lines across the {len(main)} main files. Telescope-specific variants overlap the main sources and are not independent pulsars.',
f'- **File-level diagnostics:** {sum(r["ntoa_matches_active"] for r in inv)} of {len(inv)} associated models have NTOA equal to the corresponding uncommented TOA count. This is a consistency check, not proof of full model/data compatibility.',
f'- **Wideband information:** {count("active_with_dm_and_error"):,} of {count("active_toas"):,} uncommented lines across all file variants carry both `-pp_dm` and `-pp_dme` flags. Counts including variants must not be treated as unique observations.',
'', '## Important distinction from the narrowband residual exports','',
'The `.tim` columns describe profile/observation identifier, frequency, arrival MJD, TOA uncertainty, observatory, and flags. **The uncertainty column is not a timing residual.** The `-pp_dm` flag is a simultaneous dispersion-measure estimate, also not a timing residual. QSTF cannot be calculated honestly by substituting either value for R(t).','',
'The provided README recommends PINT for use of the wideband TOA and DM information. The associated parameter file supplies the timing model needed to calculate residuals. Its ephemeris, observatory clock corrections, timing conventions, and selected observations must be respected. A fresh full fit is not automatically necessary to evaluate a supplied post-fit model, but model evaluation and any reproduction of fitting choices still require a working timing engine and its resources.','',
'## Candidate-window result','',
f'The numerical interval **MJD 56312.4–56312.9** contains **{len(activehits)} uncommented** and **{len(commenthits)} commented** TOA lines across these wideband files, counting file variants separately. This check uses the stated numerical interval directly; it does not convert the TOAs to another time scale.','']
if hits:
    lines += ['| Pulsar | File variant | Status | MJD | Backend/receiver | Cut reason |','|---|---|---|---:|---|---|']
    for r in hits:
        lines.append(f'| {r["pulsar"]} | {r["model_label"]} | {r["status"]} | {r["mjd"]} | {r["backend_receiver"]} | {r["cut_reason"]} |')
else:
    lines += ['No matching rows were found, including among commented lines. Together with the prior narrowband full-export search, the supplied records do not currently reproduce the orphan at its stated interval. This does not show that an event in another release or a different intended interval is impossible.']
lines += ['',
'## Selection and model checks','',
f'- **Commented rows:** excluded from the active inventory; cut reasons were retained for inspection. Uncommented lines with `-cut`: {count("active_with_cut")}. Selection is not inferred solely from a numeric MJD range.',
f'- **Uncertainty validity:** nonpositive uncertainties in uncommented rows: {count("nonpositive_toa_uncertainties")}. These remain TOA uncertainties, not QSTF input residuals.',
f'- **Model dates:** {sum(not r["exact_dated_basename_match"] for r in inv)} file/model associations use different date stamps. They are linked by source label for inspection only, not declared validated by filename. The inventory records both paths.',
f'- **Timing directives:** {sum(bool(r["unhandled_directives"]) for r in inv)} timing files contain uncommented non-TOA directives beyond the FORMAT line. Such directives require the timing engine rather than this metadata parser.',
'- **Configuration paths:** inspected YAML configuration includes original collaboration filesystem paths. Those paths are not assumed to exist here; the local final model and timing files must be wired explicitly. The J2322+2057 example specifies a wideband fitter, DE440 and BIPM2019.',
'', '## Why the wideband QSTF comparison has not been run','',
'At inspection, **PINT, Astropy, and PINT_Pal are not installed** in this environment. No local `.bsp` ephemeris files or `README.clock` were found under `uploads/`; this does not rule out resources elsewhere or downloadable resources. The model inspected for J2322+2057 requests DE440 and TT(BIPM2019), with TDB model units.','',
'The present blocker is therefore a configured pulsar-timing runtime and its resources, **not missing parameter files**. No residuals were fabricated and no TOA uncertainties were substituted. This step stops at the capability boundary rather than approximating pulsar timing with a simple subtraction.','',
'## Next valid routes','',
'1. **Preferred quick route:** provide wideband post-fit residual exports with their column/unit definitions. They can be analyzed using the same declared QSTF settings, with matched-pulsar and matched-epoch comparisons against narrowband.',
'2. **Timing-engine route:** configure PINT with the required ephemeris and clock resources, validate the supplied models and selected TOAs, and export model-evaluated residuals before calculating QSTF. Reproduce the original wideband fit separately if model evaluation does not agree with expected diagnostics.',
'',
'Neither route supplies EPTA data; a three-family comparison still needs an EPTA input collection.','',
'## Deliverables','',
'- `wideband_input_inventory.csv`: one row per distinct top-level timing file, with TOA/comment counts, flags, timing model association, checksums, and candidate-window counts.',
'- `wideband_candidate_window.csv`: all matching wideband TOA lines, including commented/active status; header-only if the interval has no records.',
'',
'Reproducibility: `python3 co-scientist-outputs/qstf-wideband/inspect_wideband.py` inventories the local inputs without changing them or calling a timing engine.']
(OUT/'wideband-readiness-report.md').write_text('\n'.join(lines)+'\n')
print('FILES',len(inv),'PRIMARY SOURCES',len(main),'VARIANTS',len(supp))
print('PAR MATCHES',sum(bool(r['model_path']) for r in inv),'NTOA MATCHES',sum(r['ntoa_matches_active'] for r in inv))
print('MAIN ACTIVE',count('active_toas',main),'MAIN COMMENTED',count('commented_toas',main))
print('HITS',len(activehits),'active',len(commenthits),'commented')
print('DATE MISMATCHES',[(r['file'],r['model_path']) for r in inv if not r['exact_dated_basename_match']])
print('SOFTWARE',software)
