"""Exploratory QSTF analysis of supplied NANOGrav narrowband residual exports.
Run from the workspace root. Does not refit timing models or modify source files.
"""
from pathlib import Path
from collections import Counter
import hashlib, json, math
import numpy as np
import pandas as pd
from scipy.special import expit
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT=Path(__file__).parent; OUT.mkdir(parents=True,exist_ok=True)
ROOT=Path('uploads')
source_rows=[]; window_rows=[]; data={}
START,END=56312.4,56312.9
for path in sorted(ROOT.glob('*_NG15yr_nb.*.res')):
    kind='avg' if '.avg.' in path.name else 'full'
    pulsar=path.name.split('_NG15yr')[0]
    text=path.read_text()
    lines=text.splitlines()
    headers=[x for x in lines if x.startswith('#')]
    raw=[x.split() for x in lines if x.strip() and not x.startswith('#')]
    lengths={len(x) for x in raw}
    assert len(lengths)==1 and len(raw)>0,(path,lengths)
    nc=next(iter(lengths))
    rn=(nc==5 if kind=='avg' else nc==7)
    assert nc in ([4,5] if kind=='avg' else [6,7])
    assert ('white_residual' in headers[2])==rn
    nnum=nc if kind=='avg' else nc-1
    vals=np.array([[float(y) for y in x[:nnum]] for x in raw])
    assert np.isfinite(vals).all(),path
    uncidx=4 if rn else 3
    flags=Counter(x[-1] for x in raw) if kind=='full' else Counter()
    inwindow=(vals[:,0]>=START)&(vals[:,0]<=END)
    source_rows.append(dict(file=str(path),pulsar=pulsar,product=kind,rows=len(vals),columns=nc,has_white_residual=rn,mjd_min=float(vals[:,0].min()),mjd_max=float(vals[:,0].max()),nonpositive_uncertainties=int((vals[:,uncidx]<=0).sum()),duplicate_mjds=int(len(vals)-len(np.unique(vals[:,0]))),input_time_sorted=bool(np.all(np.diff(vals[:,0])>=0)),rows_in_candidate_window=int(inwindow.sum()),backend_receiver_counts=json.dumps(dict(sorted(flags.items()))),sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    if kind=='avg':
        data[pulsar]=(vals,rn)
    else:
        for i in np.flatnonzero(inwindow):
            window_rows.append(dict(pulsar=pulsar,file=str(path),source_data_row=int(i+1),mjd=vals[i,0],frequency_mhz=vals[i,1],residual_us=vals[i,2],white_residual_us=vals[i,3] if rn else None,uncertainty_us=vals[i,uncidx],backend_receiver=raw[i][-1]))

# Smoothing in physical time rather than row number; all retained rows are equally
# weighted apart from the Hann time-distance kernel. Edge windows renormalized.
def kernel_matrix(times,halfwidth):
    dt=times[:,None]-times[None,:]
    m=np.where(np.abs(dt)<halfwidth, .5*(1+np.cos(np.pi*np.clip(dt/halfwidth,-1,1))),0.)
    m/=m.sum(axis=1)[:,None]
    return m

def summarize(t,s,ref=1e-6,a=0.,quiet=1e-6,width=.2e-6,floor=1e-12):
    tt,idx=np.unique(t,return_index=True)
    ss=s[idx]
    assert len(tt)>1 and np.all(np.diff(tt)>0) and np.all(ss>=0)
    se=np.maximum(ss,floor)
    f=ref/se*(1+a*expit((quiet-se)/width))
    gaps=np.diff(tt)
    contrib=(f[:-1]+f[1:])/2*gaps
    span=tt[-1]-tt[0]
    short=gaps<=90
    supported=float(gaps[short].sum())
    full_q=float(contrib.sum()/span)
    duration=full_q*span*86400
    short_duration=float(contrib[short].sum())*86400
    return dict(ratio=full_q,T_Q_s=duration,span_days=span,span_s=span*86400,coordinate_identity_abs_error_s=abs(duration-full_q*span*86400),smoothed_min_us=float(ss.min()*1e6),floor_fraction_nodes=float(np.mean(ss<floor)),max_gap_days=float(gaps.max()),intervals_over_90d=int((~short).sum()),duration_fraction_gaps_over_90d=float(gaps[~short].sum()/span),support_days_maxgap90=supported,ratio_on_support_maxgap90=short_duration/(supported*86400) if supported else None,ratio_support_over_fullspan_maxgap90=short_duration/(span*86400))

catalog=[]; sensitivities=[]
for pulsar,(v,rn) in sorted(data.items()):
    v=v[np.argsort(v[:,0],kind='stable')]
    t=v[:,0]
    uncidx=4 if rn else 3
    groups=[('unwhitened',v[:,2])]+([('provided_white',v[:,3])] if rn else [])
    for hw in (30.,90.,180.):
        km=kernel_matrix(t,hw)
        for field,residual_us in groups:
            s=km@(np.abs(residual_us)*1e-6)
            configs=[(0.,1e-12),(9.,1e-12)]
            if hw==90: configs += [(0.,1e-9),(0.,1e-8)]
            for a,floor in configs:
                z=summarize(t,s,a=a,floor=floor)
                base=dict(pulsar=pulsar,residual_field=field,halfwidth_days=hw,added_boost=a,floor_s=floor)
                sensitivities.append({**base,**z})
                if hw==90 and a==0 and floor==1e-12:
                    cat=dict(**base,**z,n_rows=len(v),n_unique_mjd=len(np.unique(t)),mjd_start=float(t.min()),mjd_end=float(t.max()),median_abs_residual_us=float(np.median(np.abs(residual_us))),rms_residual_us=float(np.sqrt(np.mean(residual_us**2))),median_uncertainty_us=float(np.median(v[:,uncidx])),has_white_residual=rn)
                    catalog.append(cat)

inv=pd.DataFrame(source_rows); cat=pd.DataFrame(catalog); sen=pd.DataFrame(sensitivities)
wincols=['pulsar','file','source_data_row','mjd','frequency_mhz','residual_us','white_residual_us','uncertainty_us','backend_receiver']
win=pd.DataFrame(window_rows,columns=wincols)
inv.to_csv(OUT/'source_inventory.csv',index=False)
cat.to_csv(OUT/'qstf_catalog.csv',index=False)
sen.to_csv(OUT/'qstf_sensitivity.csv',index=False)
win.to_csv(OUT/'candidate_window_records.csv',index=False)
base=cat[cat.residual_field=='unwhitened'].copy()
white=cat[cat.residual_field=='provided_white'].copy()
rank=base.sort_values('ratio',ascending=False)
# Publication-independent descriptive figure. These are source summaries, not TOAs.
plt.rcParams.update({'font.size':10})
fig,axs=plt.subplots(1,2,figsize=(11,4.8),layout='constrained')
axs[0].scatter(base.median_abs_residual_us,base.ratio,s=24,color='#0072B2',alpha=.8)
for p in ['B1937+21','J2322+2057',rank.iloc[0].pulsar]:
    row=base[base.pulsar==p]
    if len(row):
        row=row.iloc[0];axs[0].annotate(p,(row.median_abs_residual_us,row.ratio),xytext=(4,4),textcoords='offset points',fontsize=8)
axs[0].set(xscale='log',yscale='log',xlabel='Median absolute residual (microseconds)',ylabel='QSTF ratio, a = 0',title='Observed narrowband exports: descriptive summary')
paired=base[['pulsar','ratio']].merge(white[['pulsar','ratio']],on='pulsar',suffixes=('_unwhitened','_white'))
if len(paired):
    axs[1].scatter(paired.ratio_unwhitened,paired.ratio_white,color='#D55E00',s=28)
    lo=min(paired.ratio_unwhitened.min(),paired.ratio_white.min())*.8
    hi=max(paired.ratio_unwhitened.max(),paired.ratio_white.max())*1.2
    axs[1].plot([lo,hi],[lo,hi],ls='--',color='gray',lw=1,label='Equal ratios')
    axs[1].set(xscale='log',yscale='log',xlim=(lo,hi),ylim=(lo,hi),xlabel='Ratio from un-whitened column',ylabel='Ratio from provided white-residual column',title=f'Processing sensitivity: {len(paired)} paired pulsars')
    axs[1].legend(frameon=False)
for ax in axs:ax.grid(alpha=.2)
fig.suptitle('QSTF exploratory test — not a physical time-dilation measurement',fontsize=12)
fig.savefig(OUT/'qstf_observed_summary.png',dpi=170)
plt.close(fig)

# Changes relative to the selected baseline, separately for each residual field.
merged=sen.merge(cat[['pulsar','residual_field','ratio']],on=['pulsar','residual_field'],suffixes=('','_baseline'))
merged['fold_vs_baseline']=merged.ratio/merged.ratio_baseline
windowfold=merged[(merged.residual_field=='unwhitened')&(merged.added_boost==0)&(merged.floor_s==1e-12)]
floorfold=merged[(merged.residual_field=='unwhitened')&(merged.halfwidth_days==90)&(merged.added_boost==0)]
fullinv=inv[inv['product']=='full'];avginv=inv[inv['product']=='avg']

def num(x):return f'{float(x):.6g}'
lines=['# QSTF: first analysis of the uploaded NANOGrav residuals','',
'**Date:** 17 November 2026. **Status:** exploratory real-residual calculation using the corrected statistic; not a reproduction of the original paper, a new timing fit, or physical validation.','',
'## Main findings','',
f'- **Data received:** {len(data)} pulsars, each with an epoch-averaged and full narrowband export ({len(inv)} files). The files contain {int(avginv.rows.sum()):,} averaged rows and {int(fullinv.rows.sum()):,} full TOA rows. These products overlap and are not independent datasets.',
f'- **Real-data execution:** finite baseline QSTF summaries were produced for all {len(base)} pulsars, plus the supplied white-residual column for {len(white)} pulsars. No numeric input rows were discarded.',
f'- **Baseline range:** un-whitened ratios range from {num(base.ratio.min())} to {num(base.ratio.max())}, with median {num(base.ratio.median())}, under the declared exploratory settings below. Values are constructed summaries, not measured physical dilation factors.',
f'- **Gap exposure:** the fraction of retained span in intervals longer than 90 days has a median of {num(100*base.duration_fraction_gaps_over_90d.median())}% and maximum of {num(100*base.duration_fraction_gaps_over_90d.max())}%. Integrals bridging those gaps depend on interpolation.',
f'- **Candidate window:** {len(win):,} full-export rows from {win.pulsar.nunique() if len(win) else 0} pulsars lie in MJD {START}–{END}. An interval alone does not identify the manuscript’s orphan.',
'', '## What was actually calculated','',
'The supplied README was used to parse each schema. Full exports have six columns without a white-residual column and seven with it. Averaged exports have four or five columns. Residual and uncertainty values are in **microseconds**, converted to seconds for the statistic. The residual column is not confused with the uncertainty or chi-squared columns. The full-file backend flag combines backend and receiver.','',
'### Primary analysis unit','',
'One summary per pulsar uses the complete supplied epoch-averaged product. This is deliberately **not** one summary per individual TOA or backend. Averaged files have no backend flag, and a full export contains multiple channel measurements per epoch; the full products were inventoried and searched for the candidate interval, not fed directly into the same pooled QSTF integral. No backend attribution was inferred from the filenames.','',
'### Explicit exploratory settings','',
'| Choice | Setting |','|---|---|',
'| Residual field | Un-whitened post-fit residual, primary; provided white-residual column, separate sensitivity |',
'| Smoothing | Time-distance Hann, half-width 90 days (180-day total support), normalized independently at each sample |',
'| Kernel | K(delta t) = 0.5[1 + cos(pi delta t / h)] for abs(delta t) < h; zero outside; normalize over available rows |',
'| Row weighting | Equal row weights before the time kernel; no uncertainty weighting, clipping, resampling, or refitting |',
'| Boundary behavior | Renormalized partial windows; no padding |',
'| Reference S_ref | 1 microsecond, shared across all sources |',
'| Added boost a | 0 primary; 9 sensitivity |',
'| Quiet threshold / width | S_q = 1 microsecond; w = 0.2 microsecond |',
'| Denominator floor | 10^-12 seconds primary; 10^-9 and 10^-8 seconds sensitivity |',
'| Integration | Trapezoid of sampled weights in actual elapsed time; primary bridges all gaps |',
'| Time scale | Numerical MJD as exported; a specific UTC/TT/TDB label is not established by the supplied README |',
'| Alternative gap summary | Exclude intervals longer than 90 days; report supported duration and ratios divided by support and by full span separately |',
'| Window sensitivity | Half-widths 30, 90, and 180 days |','',
'The physical-time kernel is an explicit operational choice for irregular sampling, not the historical code recovered from the paper. The same 90-day setting is not necessarily suitable for every source. Closely spaced multiband averaged rows contribute separately to smoothing, so sampling density can affect results. Exact duplicate MJDs have identical smoothed values and are collapsed for quadrature only. Numerical MJDs are sorted, and elapsed spans use 86,400 seconds per day without a new time-scale conversion.','',
'## Highest primary ratios','',
'Ranks are descriptive and parameter-dependent. No anomaly threshold, detection significance, or physical interpretation is assigned.','',
'| Pulsar | r_Q | T_Q (years of 365.25 days) | Span (years) | Median abs residual (microseconds) | Span in gaps >90 d |','|---|---:|---:|---:|---:|---:|']
for row in rank.head(10).itertuples():
    lines.append(f'| {row.pulsar} | {row.ratio:.6g} | {row.T_Q_s/(365.25*86400):.6g} | {row.span_days/365.25:.6g} | {row.median_abs_residual_us:.6g} | {100*row.duration_fraction_gaps_over_90d:.3g}% |')
lines += ['',
'T_Q is the time-valued integral of a chosen weight, not a separately measured number of elapsed physical years. Multiplying S_ref alone rescales every listed r_Q and T_Q.','',
'## Sensitivity findings','',
f'- **Smoothing window:** across 30/90/180-day half-widths, primary-field ratios span {num(windowfold.fold_vs_baseline.min())}–{num(windowfold.fold_vs_baseline.max())} times each source’s 90-day value. This is a descriptive range over specified settings, not an uncertainty interval.',
f'- **Floor:** at the 90-day half-width, the tested floor changes yield {num(floorfold.fold_vs_baseline.min())}–{num(floorfold.fold_vs_baseline.max())} times baseline across sources. The primary floor was active at {int((base.floor_fraction_nodes>0).sum())} of {len(base)} primary source summaries.',
f'- **Provided white residuals:** for {len(paired)} paired pulsars, the white-column/un-whitened ratio quotient has median {num((paired.ratio_white/paired.ratio_unwhitened).median())}, minimum {num((paired.ratio_white/paired.ratio_unwhitened).min())}, and maximum {num((paired.ratio_white/paired.ratio_unwhitened).max())}. These are processing variants of the same sources, not independent confirmations.',
'- **Gap policy:** catalog fields distinguish full-span interpolation, short-interval support-normalized weighting, and support contributions divided by the original full span. Their denominators differ; do not compare them as identical estimands.',
'', '## Named sources and the orphan claim','']
for p in ['J2322+2057','B1937+21','J1745+1017','J2229+2643']:
    z=base[base.pulsar==p]
    if len(z):
        z=z.iloc[0]
        lines.append(f'- **{p}** — baseline r_Q = {num(z.ratio)}, span = {num(z.span_days/365.25)} years, median absolute residual = {num(z.median_abs_residual_us)} microseconds. This is a full-record summary, not a backend-window reconstruction.')
lines += ['',
'J1803+1358, another source named in the original manuscript, is not among the uploaded files. The candidate-window export lists **all** matching full-file rows and preserves pulsar, flag, frequency, and source data-row index. It is a search result, not a set of identified orphan events. The original ratio/duration/span triple remains inconsistent; no replacement candidate was selected by matching its desired coordinates.','']
if len(win):
    lines += ['| Source with rows in stated interval | Full rows | Backend/receiver flags |','|---|---:|---|']
    for p,g in win.groupby('pulsar'):
        lines.append(f'| {p} | {len(g)} | {", ".join(sorted(g.backend_receiver.unique()))} |')
lines += ['',
'## Validation and limitations','',
f'- **Parsing and integrity:** {len(inv)} files had a consistent, README-compatible column count and finite numeric cells. The headers agreed with the presence/absence of white residuals. Nonpositive supplied uncertainties: {int(inv.nonpositive_uncertainties.sum())}. Source hashes and input sort/duplicate diagnostics are in the inventory.',
f'- **Coordinate identity:** maximum absolute difference between T_Q and ratio × span in baseline summaries is {num(cat.coordinate_identity_abs_error_s.max())} seconds. This identity is true by construction and is not external validation.',
'- **Not independent full/averaged tests:** products come from the same timing data; no significance is gained by counting both as separate observations.',
'- **No comparison among data families:** all supplied products are narrowband. Modern backend flags do not turn a narrowband product into a wideband timing product. The original narrowband/wideband/EPTA hierarchy cannot be tested from these files alone.',
'- **No physical inference:** no calibrated noise-only false-alarm distribution, uncertainty propagation, timing-model refit, or physical proper-time measurement model was performed. A high QSTF ratio is not a discovery.',
'- **No clustering claim:** no four-species taxonomy or fifth-species identification was imposed or inferred.',
'', '## Bottom line and next step','',
'The corrected statistic can now be evaluated on real exported residuals, with explicit preprocessing and sensitivity outputs. This establishes computational feasibility on this input collection, not the paper’s original conclusions.','',
'To proceed, identify the intended orphan pulsar/backend and supply the original configuration or code. Wideband and EPTA exports are required for the original three-family comparison. A defensible detection analysis also needs an appropriate fitted noise model and matched observation selections; the previous synthetic white-noise exercise is not that model.','',
'## Files and reproducibility','',
'- `qstf_catalog.csv`: one baseline row per pulsar/residual field; ratios, durations, span, residual scale, coverage diagnostics, and processing fields.',
'- `qstf_sensitivity.csv`: one row per pulsar/residual field/window/boost/floor setting, including gap-policy alternatives.',
'- `source_inventory.csv`: one row per source file; schema, counts, time range, candidate-window counts, backend/receiver composition, and SHA-256.',
'- `candidate_window_records.csv`: full-export records in the stated numerical MJD interval; not an identified orphan sample.',
'- `qstf_observed_summary.png`: baseline scale dependence and paired processing sensitivity.',
'',
'Run `python3 co-scientist-outputs/qstf-real-data/analyze_residuals.py` from the workspace root to reproduce these outputs. Source files are read-only.']
(OUT/'real-data-report.md').write_text('\n'.join(lines)+'\n')
print('Pulsars',len(base),'white',len(white),'avg_rows',int(avginv.rows.sum()),'full_rows',int(fullinv.rows.sum()))
print('baseline range/median',base.ratio.min(),base.ratio.median(),base.ratio.max())
print('candidate window',len(win),'rows',win.pulsar.nunique() if len(win) else 0,'sources')
print('sensitivity range',windowfold.fold_vs_baseline.min(),windowfold.fold_vs_baseline.max())
print(rank[['pulsar','ratio','span_days']].head(10).to_string(index=False))
print('Output files:',*[p.name for p in OUT.iterdir()])
