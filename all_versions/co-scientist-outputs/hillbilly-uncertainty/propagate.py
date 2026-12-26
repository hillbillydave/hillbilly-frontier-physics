#!/usr/bin/env python3
"""Reproducible prior/stress propagation; NOT a posterior or validation of the paper.
Run: python3 propagate.py --n 100000 --out results
Dependencies: numpy scipy pandas matplotlib. See report.md for provenance and limits.
All downloads are pinned; downloaded source is inspected via import, never run as main.
"""
import argparse, hashlib, importlib.util, json
from pathlib import Path
from urllib.request import urlopen
import numpy as np
import pandas as pd
from scipy.optimize import minimize, differential_evolution
from scipy.stats import truncnorm, spearmanr, beta
from numpy.polynomial.legendre import leggauss
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

COMMIT='2e9c3c87797fd6d3aabc2b96d618601b46935c91'
BASE=f'https://raw.githubusercontent.com/hillbillydave/dark_matter/{COMMIT}/'
NAMES=['rho_star','Pi0','r_P','Pi1','r_Q','alpha','eta','r_H','p','r_T','epsE','r_E','v_f','R_f']
BOUNDS=np.array([[.5,2],[.3,2],[.5,15],[0,2],[.5,15],[1,4],[0,2],[3,30],[.5,2],[20,120],[0,.8],[5,40],[100,230],[2,8.]])
THETA0=np.array([1,1,3,.5,3,3,.5,10,1,80,.3,20,170,4.5])
G=4.30091e-6 # kpc (km/s)^2 / solar mass

def halo2(theta,r):
    """Exact algebra of source halo_capacity_term, batched. r broadcastable to (n,k)."""
    t=np.asarray(theta); t=t[None,:] if t.ndim==1 else t
    rho,P,rP,Q,rQ,a,eta,rH,p,rT,e,rE,vf,Rf=[t[:,i,None] for i in range(14)]
    r=np.maximum(np.asarray(r),1e-4)
    core=P*(1-np.exp(-(r/rP)**a))+Q*(1-np.exp(-(r/rQ)**a))
    return np.maximum(rho*core*(1+eta*(r/rH)**p)*.5*(1-np.tanh((r-rT)/rH))*(1+e*np.exp(-(r/rE)**2)),0)

def predict(theta,r,mw=False):
    t=np.atleast_2d(theta); h=halo2(t,r)
    b2=(t[:,12,None]*np.maximum(r,1e-3))**2/(np.maximum(r,1e-3)**2+t[:,13,None]**2) if mw else 0
    return np.sqrt(h+b2)

def chis(theta,mw,d):
    cm=(((predict(theta,mw[:,0],True)-mw[:,1])/mw[:,2])**2).sum(axis=1)
    cd=(((predict(theta,d[:,0])-d[:,1])/d[:,2])**2).sum(axis=1)
    return cm,cd

def tnorm(rng,mu,sd,n,lo=0,hi=np.inf):
    return truncnorm.rvs((lo-mu)/sd,(hi-mu)/sd,loc=mu,scale=sd,size=n,random_state=rng)

def dispersion(theta,a,nodes=512):
    """Global luminosity-weighted LOS dispersion squared, spherical Plummer tracer.
    Projected virial identity: integral x^2(1+x^2)^(-5/2) vc^2(a*x) dx.
    Integrated exactly in angular coordinates x=tan(u), u in (0,pi/2).
    This is NOT the source Draco circular-speed fit, and not an aperture fit.
    """
    z,w=leggauss(nodes); u=(z+1)*np.pi/4; x=np.tan(u)
    weights=w*np.pi/4*x*x/(1+x*x)**1.5
    return (halo2(theta,a[:,None]*x)*weights).sum(axis=1)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=100000);ap.add_argument('--seed',type=int,default=19531294);ap.add_argument('--out',default='results')
    args=ap.parse_args(); out=Path(args.out);out.mkdir(parents=True,exist_ok=True); src=out/'source_snapshot';src.mkdir(exist_ok=True)
    hashes={}
    for f in ['capacity_regime_hybrid_v3_3.py','mw_rotation_data.csv','draco_rotation_data.csv','README.md']:
        p=src/f
        if not p.exists(): p.write_bytes(urlopen(BASE+f).read())
        hashes[f]=hashlib.sha256(p.read_bytes()).hexdigest()
    spec=importlib.util.spec_from_file_location('upstream',src/'capacity_regime_hybrid_v3_3.py'); upstream=importlib.util.module_from_spec(spec);spec.loader.exec_module(upstream)
    mw=np.loadtxt(src/'mw_rotation_data.csv',delimiter=',',skiprows=1); d=np.loadtxt(src/'draco_rotation_data.csv',delimiter=',',skiprows=1)
    assert np.array_equal(BOUNDS,upstream.get_prior_bounds())
    objective=lambda t: sum(x[0] for x in chis(t,mw,d))
    nm=minimize(lambda t: objective(t) if upstream.enforce_priors(t) else 1e9,THETA0,method='Nelder-Mead',options=dict(maxiter=8000,maxfev=12000,xatol=1e-6,fatol=1e-6))
    # Bounded search is a diagnostic, not a proof of a global optimum.
    de=differential_evolution(objective,BOUNDS,seed=args.seed,popsize=12,maxiter=800,tol=1e-9,polish=True)
    center=nm.x # Local stress is centered on the REPRODUCED headline fit, not the improved search.
    pd.DataFrame({'parameter':NAMES,'lower':BOUNDS[:,0],'upper':BOUNDS[:,1],'initial':THETA0,'source_Nelder_Mead':nm.x,'bounded_search':de.x}).to_csv(out/'model_inputs.csv',index=False)
    rng=np.random.default_rng(args.seed)
    test=BOUNDS[:,0]+rng.random((30,14))*np.ptp(BOUNDS,axis=1)
    maxerr=0.
    for t in test:
        for data,ismw in [(mw,True),(d,False)]:
            b=upstream.vc_baryon_foundry(data[:,0],t) if ismw else np.zeros(len(data))
            ref=upstream.vc_total(data[:,0],b,t)
            maxerr=max(maxerr,float(np.max(np.abs(ref-predict(t,data[:,0],ismw)[0]))))
    assert maxerr<1e-10
    # Analytic self-gravitating Plummer global LOS result checks quadrature.
    zz,ww=leggauss(256);uu=(zz+1)*np.pi/4;xx=np.tan(uu)
    integral=np.sum(ww*np.pi/4*xx**4/(1+xx**2)**3)
    assert abs(integral-np.pi/32)<1e-12
    summaries=[]; probs=[]; sens=[]; curves=[]; ensemble_outputs={}; qerr=0.
    for mode in ['source_uniform','log_scale_stress','local_10pct_range_stress']:
        n=args.n
        if mode=='source_uniform': t=rng.uniform(BOUNDS[:,0],BOUNDS[:,1],(n,14))
        elif mode=='log_scale_stress':
            t=rng.uniform(BOUNDS[:,0],BOUNDS[:,1],(n,14))
            # Only positive scale/amplitude variables; exponents stay linear-uniform.
            for j in [0,1,2,4,7,9,11,12,13]: t[:,j]=np.exp(rng.uniform(np.log(BOUNDS[j,0]),np.log(BOUNDS[j,1]),n))
        else:
            sd=.1*np.ptp(BOUNDS,axis=1)
            t=truncnorm.rvs((BOUNDS[:,0]-center)/sd,(BOUNDS[:,1]-center)/sd,loc=center,scale=sd,size=(n,14),random_state=rng)
        # Literature: corrected Walker+2009/2010 table 1. Independent truncated normals are assumptions.
        a=tnorm(rng,.196,.012,n); sigma_obs=tnorm(rng,9.1,1.2,n)
        lum=tnorm(rng,2.7e5,.4e5,n); ml=rng.uniform(1,3,n) # explicitly analyst-assumed stellar M/L
        sigma_h2=np.empty(n)
        cm,cd=chis(t,mw,d)
        for i in range(0,n,2000): sigma_h2[i:i+2000]=dispersion(t[i:i+2000],a[i:i+2000])
        h1024=dispersion(t[:1000],a[:1000],1024)
        qerr=max(qerr,float(np.max(np.abs(np.sqrt(h1024)-np.sqrt(sigma_h2[:1000])))))
        sigma_star2=np.pi*G*lum*ml/(32*a)
        outputs={'chi2_MW':cm,'chi2_Draco_code_circular':cd,'chi2_joint':cm+cd,
                 'MW_v8_kms':predict(t,np.array([8.]),True)[:,0],
                 'Draco_v0208_code_kms':predict(t,np.array([.208]))[:,0],
                 'Draco_global_sigma_halo_kms':np.sqrt(sigma_h2),
                 'Draco_global_sigma_halo_stars_kms':np.sqrt(sigma_h2+sigma_star2),
                 'Draco_sigma_reference_draw_kms':sigma_obs,
                 'Draco_sigma_gap_kms':sigma_obs-np.sqrt(sigma_h2+sigma_star2)}
        np.savez_compressed(out/f'draws_{mode}.npz',theta=t,parameter_names=np.array(NAMES),Draco_Rhalf_kpc=a,Draco_L_Lsun=lum,Draco_ML=ml,**outputs)
        for key,v in outputs.items():
            qs=np.quantile(v,[.025,.05,.5,.95,.975]);summaries.append(dict(ensemble=mode,output=key,mean=float(v.mean()),sd=float(v.std(ddof=1)),q025=qs[0],q05=qs[1],median=qs[2],q95=qs[3],q975=qs[4]))
        events={'joint_chi2_le_362p54':cm+cd<=362.54,'joint_chi2_lt_725p08':cm+cd<725.08,
                'joint_chi2_ge_725p08_failure':cm+cd>=725.08,
                'MW_v8_gt_250kms':outputs['MW_v8_kms']>250,
                'Draco_global_sigma_lt_6p7kms':outputs['Draco_global_sigma_halo_stars_kms']<6.7,
                'Draco_model_sigma_ge_reference_draw':outputs['Draco_global_sigma_halo_stars_kms']>=sigma_obs,
                'nonfinite_output':~np.isfinite(cm+cd+sigma_h2)}
        for key,mask in events.items():
            k=int(mask.sum()); lo=0 if k==0 else beta.ppf(.025,k,n-k+1); hi=1 if k==n else beta.ppf(.975,k+1,n-k)
            probs.append(dict(ensemble=mode,event=key,count=k,n=n,probability=k/n,mc_se=np.sqrt(k/n*(1-k/n)/n),mc95_lower=lo,mc95_upper=hi,zero_event_one_sided95_upper=1-.05**(1/n) if k==0 else np.nan))
        for j,name in enumerate(NAMES):
            for key in ['chi2_joint','Draco_global_sigma_halo_kms']:
                sens.append(dict(ensemble=mode,parameter=name,output=key,spearman_rho=spearmanr(t[:,j],outputs[key]).statistic))
        for data,ismw,label in [(mw,True,'MW'),(d,False,'Draco_code')]:
            vs=predict(t,data[:,0],ismw); qs=np.quantile(vs,[.025,.5,.975],axis=0)
            for j,r in enumerate(data[:,0]): curves.append(dict(ensemble=mode,galaxy=label,r_kpc=r,observed_kms=data[j,1],error_kms=data[j,2],q025_kms=qs[0,j],median_kms=qs[1,j],q975_kms=qs[2,j]))
        ensemble_outputs[mode]=outputs
    pd.DataFrame(summaries).to_csv(out/'output_summary.csv',index=False)
    pd.DataFrame(probs).to_csv(out/'event_probabilities.csv',index=False)
    pd.DataFrame(sens).to_csv(out/'sensitivity.csv',index=False)
    pd.DataFrame(curves).to_csv(out/'curve_bands.csv',index=False)
    # Analytic upper envelope across the entire code prior: rH>=3; taper<=1; core<=4.
    upper=np.sqrt(2*4*1.8*(1+2*np.maximum((d[:,0]/3)**.5,(d[:,0]/3)**2)))
    draco_lower=float(np.sum((np.maximum(d[:,1]-upper,0)/d[:,2])**2))
    metadata={'commit':COMMIT,'seed':args.seed,'n_each':args.n,'source_sha256':hashes,'source_default_baryons':'foundry',
              'source_initial_chi2':objective(THETA0),'source_nm_chi2':objective(nm.x),'source_nm_success':bool(nm.success),
              'source_nm_chi2_components':[float(v[0]) for v in chis(nm.x,mw,d)],
              'bounded_search_chi2':objective(de.x),'bounded_search_success':bool(de.success),'center':center.tolist(),
              'max_velocity_equivalence_error_kms':maxerr,'max_quadrature_512_vs_1024_error_kms_first1000_each':qerr,
              'Draco_code_analytic_min_chi2_lower_bound':draco_lower,
              'Draco_code_v_upper_each_kms':upper.tolist(),
              'interpretation':'Prior predictive/stress ensembles, not a posterior. Paper and repository formulas differ.'}
    (out/'run_metadata.json').write_text(json.dumps(metadata,indent=2))
    fig,ax=plt.subplots(2,2,figsize=(11,8),layout='constrained'); colors=['#176b91','#d17a19','#6c4d94']
    for (mode,o),c in zip(ensemble_outputs.items(),colors):
        ax[0,0].hist(o['chi2_joint'],bins=np.geomspace(100,20000,90),histtype='step',density=True,label=mode,color=c)
        ax[0,1].hist(o['MW_v8_kms'],bins=80,histtype='step',density=True,color=c)
        ax[1,0].hist(o['Draco_v0208_code_kms'],bins=80,histtype='step',density=True,color=c)
        ax[1,1].hist(o['Draco_global_sigma_halo_stars_kms'],bins=80,histtype='step',density=True,color=c)
    ax[0,0].axvline(362.54,color='black',ls='--');ax[0,0].axvline(725.08,color='black',ls=':');ax[0,0].set_xscale('log');ax[0,0].set_title('Repository joint chi-square');ax[0,0].set_xlabel('chi-square (log axis)');ax[0,0].legend(fontsize=7)
    ax[0,1].axvspan(230,238,color='gray',alpha=.2);ax[0,1].set_title('MW speed at 8 kpc (km/s)');ax[0,1].set_xlabel('shading: repository datum 234 +/- 4')
    ax[1,0].axvspan(15.5,20.5,color='gray',alpha=.2);ax[1,0].set_title('Draco code speed at 0.208 kpc (km/s)');ax[1,0].set_xlabel('Not a LOS dispersion; datum 18 +/- 2.5')
    ax[1,1].axvspan(6.7,11.5,color='gray',alpha=.2);ax[1,1].set_title('Draco global LOS dispersion extension (km/s)');ax[1,1].set_xlabel('shading: literature 9.1 +/- 2.4; halo + stars')
    for a in ax.flat:a.set_ylabel('Probability density')
    fig.suptitle('Conditional uncertainty propagation — not a reproduced paper fit',fontsize=13)
    fig.savefig(out/'output_distributions.png',dpi=180);plt.close(fig)
    print(json.dumps(metadata,indent=2))
    print(pd.DataFrame(summaries).query("ensemble == 'source_uniform'").to_string(index=False))
    print(pd.DataFrame(probs).to_string(index=False))

if __name__=='__main__':main()
