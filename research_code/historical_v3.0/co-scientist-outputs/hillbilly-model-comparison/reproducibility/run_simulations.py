#!/usr/bin/env python3
"""Offline, deterministic forward comparison; no inference from observational fits.
Run: python run_simulations.py --output results
Units: kpc, Msun, km/s. Signed g is inward-positive; invalid v^2 is never clipped.
"""
from pathlib import Path
import argparse, json, platform, importlib.util
import numpy as np
import pandas as pd
import scipy
from scipy.integrate import quad
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

G = 4.30091e-6
C = 299792.458
KPC_KM = 3.085677581491367e16
A0 = 1.2e-13 * KPC_KM  # 1.2e-10 m/s^2 -> (km/s)^2/kpc
THETA = np.array([1.719,1.462,0.5,0.9258,1.872,1.,0.748,14.09,1.672,54.04,0.3062,14.85,229.9,2.002])
MODELS = ['Newton_baryons','NFW','MOND_isolated','Hybrid_paper_literal','Hybrid_code_fixed_baryons']
SYSTEMS = {'spiral_toy':{'M':6e10,'a':3.,'rs':20.,'r_anchor':10.,'v_anchor':200.},
           'dwarf_toy':{'M':3e5,'a':0.22,'rs':1.,'r_anchor':0.3,'v_anchor':18.}}
PAPER = {'alpha':0.5,'rc':10.,'rs':10.,'gamma':2.,'delta':0.5,'eta':2.,'zeta':0.5,
         'lambda':1.,'s':0.,'M0':6e10,'r0':10.}

def mass(r,M,a):
    return M*np.asarray(r)**3/(np.asarray(r)**2+a*a)**1.5

def baryon_g(r,M,a):
    return G*M*np.asarray(r)/(np.asarray(r)**2+a*a)**1.5

def nfw_f(x):
    x=np.asarray(x)
    # avoid cancellation when Jeans projection samples very small radii
    return np.where(x<1e-4,x*x/2-2*x**3/3+3*x**4/4,np.log1p(x)-x/(1+x))

def nfw_rho(sys,rs=None):
    rs=sys['rs'] if rs is None else rs
    r=sys['r_anchor']; v=sys['v_anchor']
    extra=v*v-r*baryon_g(r,sys['M'],sys['a'])
    if extra<=0: raise ValueError('Anchor cannot require negative dark density')
    return extra*r/(4*np.pi*G*rs**3*nfw_f(r/rs))

def code_halo_v2(r,theta=THETA):
    """Algebraically identical to author's halo_capacity_term squared."""
    rho,P0,rP,P1,rQ,alpha,eta,rH,p,rT,eps,rE,vf,Rf=theta
    r=np.maximum(np.asarray(r),1e-4)
    core=P0*(-np.expm1(-(r/max(rP,1e-3))**alpha))+P1*(-np.expm1(-(r/max(rQ,1e-3))**alpha))
    taper=0.5*(1-np.tanh((r-max(rT,1e-3))/max(rH,1e-3)))
    return np.maximum(rho*core*(1+eta*(r/max(rH,1e-3))**p)*taper*(1+eps*np.exp(-(r/max(rE,1e-3))**2)),0.)

def paper_shape(r,M,a,p=PAPER):
    r=np.asarray(r)
    x=(r/p['rc'])**p['gamma']; y=(r/p['rs'])**p['eta']
    q=(mass(r,M,a)/p['M0'])**p['alpha']*(1+x)**(-p['delta'])*(1+y)**(-p['zeta'])*(r/p['r0'])**(-p['lambda']*p['s'])
    slope=p['alpha']*3*a*a/(r*r+a*a)-p['gamma']*p['delta']*x/(1+x)-p['eta']*p['zeta']*y/(1+y)-p['lambda']*p['s']
    return q,slope

def paper_amplitude(p=PAPER):
    sys=SYSTEMS['spiral_toy']; r=sys['r_anchor']
    q,L=paper_shape(r,sys['M'],sys['a'],p)
    if L>=0: return np.nan
    return -2*sys['v_anchor']**2/(C*C*q*L)

AMP=paper_amplitude()

def acceleration(r,model,sys,p=PAPER,amp=AMP,a0=A0,rs=None,rho=None):
    r=np.asarray(r); gb=baryon_g(r,sys['M'],sys['a'])
    if model=='Newton_baryons': return gb
    if model=='MOND_isolated': return (gb+np.sqrt(gb*gb+4*a0*gb))/2
    if model=='NFW':
        rs=sys['rs'] if rs is None else rs
        rho=nfw_rho(sys,rs) if rho is None else rho
        return gb+4*np.pi*G*rho*rs**3*nfw_f(r/rs)/(r*r)
    if model=='Hybrid_paper_literal':
        q,L=paper_shape(r,sys['M'],sys['a'],p)
        return -C*C*amp*q*L/(2*r)
    if model=='Hybrid_code_fixed_baryons': return gb+code_halo_v2(r)/r
    raise ValueError(model)

def velocity(r,model,sys,**kw):
    v2=np.asarray(r)*acceleration(r,model,sys,**kw)
    return np.sqrt(np.where(v2>=0,v2,np.nan))

def sigma_los(R,model,sys):
    """Isotropic spherical Jeans projection, pressure zero at infinity.
    Refuse the printed hybrid here: it has outward force in part of the tracer.
    This is a domain flag, not a claim that every signed Jeans integral is negative.
    """
    if model=='Hybrid_paper_literal': return np.nan
    a=sys['a']
    def fun(u):
        if u>=1: return 0.
        z=a*u/(1-u); r=np.sqrt(R*R+z*z)
        nu=(1+(r/a)**2)**(-2.5)
        return nu*float(acceleration(r,model,sys))*z*z/r*a/(1-u)**2
    numerator=2*quad(fun,0,1,epsabs=1e-9,epsrel=2e-9,limit=200)[0]
    Sigma=4*a/3*(1+(R/a)**2)**(-2)
    return np.sqrt(numerator/Sigma)

def main(out):
    out.mkdir(parents=True,exist_ok=True)
    rows=[]
    for name,sys in SYSTEMS.items():
        rr=np.geomspace(0.003 if name=='dwarf_toy' else 0.03,30 if name=='dwarf_toy' else 300,800)
        for mod in MODELS:
            gg=acceleration(rr,mod,sys); vv=velocity(rr,mod,sys)
            for r,g,v in zip(rr,gg,vv):
                rows.append(dict(system=name,model=mod,r_kpc=r,g_inward_kms2_per_kpc=g,v2_kms2=r*g,v_c_kms=v,valid_circular_orbit=bool(g>=0)))
    curves=pd.DataFrame(rows);curves.to_csv(out/'rotation_curves.csv',index=False)
    jr=[]
    for R in np.geomspace(.02,2.,60):
        for mod in MODELS:
            jr.append(dict(system='dwarf_toy',R_kpc=R,model=mod,sigma_los_kms=sigma_los(R,mod,SYSTEMS['dwarf_toy']),status='not_evaluated_outward_force_in_tracer' if mod=='Hybrid_paper_literal' else 'isotropic_isolated'))
    jeans=pd.DataFrame(jr);jeans.to_csv(out/'dispersion_curves.csv',index=False)
    # Compact, machine-readable discriminants. Fixed-parameter separations, not evidence.
    predictions=[]
    def add(test,system,observable,unit,A,B,a,b,condition,qualification):
        ok=np.isfinite(a) and np.isfinite(b)
        gap=abs(a-b) if ok else np.nan
        predictions.append(dict(test=test,system=system,observable=observable,unit=unit,model_A=A,prediction_A=a,model_B=B,prediction_B=b,absolute_gap=gap,sigma_of_difference_for_3sigma=gap/3 if ok else np.nan,condition=condition,qualification=qualification))
    for r in [0.1,30.,40.,100.]:
        for A,B in [('Hybrid_paper_literal','NFW'),('Hybrid_paper_literal','MOND_isolated'),('Hybrid_code_fixed_baryons','MOND_isolated')]:
            add('rotation_'+str(r),'spiral_toy','v_c','km/s',A,B,float(velocity(r,A,SYSTEMS['spiral_toy'])),float(velocity(r,B,SYSTEMS['spiral_toy'])),f'r={r} kpc','Frozen toy parameters; NaN means negative v^2, not zero speed')
    for A,B in [('Hybrid_paper_literal','NFW'),('Hybrid_paper_literal','MOND_isolated'),('NFW','MOND_isolated'),('Hybrid_code_fixed_baryons','MOND_isolated')]:
        def ratio(mod): return float(velocity(40.,mod,SYSTEMS['spiral_toy'])/velocity(30.,mod,SYSTEMS['spiral_toy']))
        add('outer_ratio','spiral_toy','v_c(40)/v_c(30)','dimensionless',A,B,ratio(A),ratio(B),'30-40 kpc; finite-mass baryons; constant estrangement','Not asymptotic slopes; nuisance choices can change ratios')
    for R in [.1,.4,1.]:
        for A,B in [('NFW','MOND_isolated'),('Hybrid_code_fixed_baryons','MOND_isolated')]:
            add('dispersion_'+str(R),'dwarf_toy','sigma_los','km/s',A,B,sigma_los(R,A,SYSTEMS['dwarf_toy']),sigma_los(R,B,SYSTEMS['dwarf_toy']),f'R={R} kpc; beta=0; isolated','Not a fit to Draco; external field and anisotropy excluded')
    # Baryonic mass intervention: frozen amplitude/halo density, same size and r=30.
    for mod in MODELS:
        s=SYSTEMS['spiral_toy']; ss={**s,'M':s['M']*4}
        kw={'rho':nfw_rho(s)} if mod=='NFW' else {}
        ratio=float(velocity(30.,mod,ss,**kw)/velocity(30.,mod,s,**kw))
        add('mass_intervention','spiral_toy','v_c(4M)/v_c(M)','dimensionless',mod,'deep_MOND_limit',ratio,4**.25,'r=30 kpc; fixed scale radius; amplitudes and halos frozen','Exact MOND at finite acceleration need not equal deep-limit 4^(1/4)')
    pred=pd.DataFrame(predictions);pred.to_csv(out/'discriminating_predictions.csv',index=False)
    # Clearly bounded sensitivity experiments; not posterior samples.
    rng=np.random.default_rng(20261117);sens=[]
    for i in range(512):
        alpha=rng.uniform(.1,1.5); n=rng.uniform(1.,3.)
        p={**PAPER,'alpha':alpha,'delta':n/4,'zeta':n/4,'rc':np.exp(rng.uniform(np.log(.1),np.log(20.))), 'rs':np.exp(rng.uniform(np.log(.1),np.log(40.)))}
        amp=paper_amplitude(p)
        if not np.isfinite(amp):
            sens.append(dict(family='paper_shape_scan',draw=i,alpha=alpha,n=n,rc=p['rc'],rs=p['rs'],admissible_anchor=False,outer_ratio=np.nan,inner_v2=np.nan));continue
        v30=velocity(30.,'Hybrid_paper_literal',SYSTEMS['spiral_toy'],p=p,amp=amp)
        v40=velocity(40.,'Hybrid_paper_literal',SYSTEMS['spiral_toy'],p=p,amp=amp)
        iv=.03*acceleration(.03,'Hybrid_paper_literal',SYSTEMS['spiral_toy'],p=p,amp=amp)
        sens.append(dict(family='paper_shape_scan',draw=i,alpha=alpha,n=n,rc=p['rc'],rs=p['rs'],admissible_anchor=True,outer_ratio=float(v40/v30),inner_v2=float(iv)))
    for i,rs in enumerate(np.geomspace(5.,50.,64)):
        v30=velocity(30.,'NFW',SYSTEMS['spiral_toy'],rs=rs);v40=velocity(40.,'NFW',SYSTEMS['spiral_toy'],rs=rs)
        sens.append(dict(family='NFW_rs_scan',draw=i,rs=rs,admissible_anchor=True,outer_ratio=float(v40/v30)))
    for i,a0 in enumerate(np.linspace(.8e-13*KPC_KM,1.5e-13*KPC_KM,64)):
        v30=velocity(30.,'MOND_isolated',SYSTEMS['spiral_toy'],a0=a0);v40=velocity(40.,'MOND_isolated',SYSTEMS['spiral_toy'],a0=a0)
        sens.append(dict(family='MOND_a0_scan',draw=i,a0_kms2_per_kpc=a0,admissible_anchor=True,outer_ratio=float(v40/v30)))
    sensitivity=pd.DataFrame(sens);sensitivity.to_csv(out/'sensitivity.csv',index=False)
    # Re-evaluate author repository tables using printed, rounded joint theta.
    base=Path(__file__).resolve().parent
    mw=pd.read_csv(base/'inputs/mw_rotation_data.csv');d=pd.read_csv(base/'inputs/draco_rotation_data.csv')
    r=mw.r_kpc.to_numpy();vf,Rf=THETA[-2:];vb=vf*r/np.sqrt(r*r+Rf*Rf)
    vm=np.sqrt(vb*vb+code_halo_v2(r));vd=np.sqrt(code_halo_v2(d.r_kpc.to_numpy()))
    cm=float(np.sum(((mw.v_obs_kms-vm)/mw.v_err_kms)**2));cd=float(np.sum(((d.v_obs_kms-vd)/d.v_err_kms)**2))
    # Identity, derivative, quadrature and asymptotic checks.
    r=np.geomspace(.05,200,400);sys=SYSTEMS['spiral_toy'];h=1e-5
    def phi(r): return C*C/2*(1-AMP*paper_shape(r,sys['M'],sys['a'])[0])
    # Differentiate q rather than subtracting nearly equal order-c^2 potentials.
    qp=paper_shape(r*np.exp(h),sys['M'],sys['a'])[0];qm=paper_shape(r*np.exp(-h),sys['M'],sys['a'])[0]
    numeric=-C*C*AMP/2*(qp-qm)/(2*h*r)
    analytic=acceleration(r,'Hybrid_paper_literal',sys)
    err=float(np.max(abs(numeric-analytic))/np.max(abs(analytic)))
    spec=importlib.util.spec_from_file_location('author_v33',base/'inputs/author_v3_3.py')
    author=importlib.util.module_from_spec(spec);spec.loader.exec_module(author)
    audit_r=np.geomspace(.001,300,1000)
    source_err=float(np.max(abs(code_halo_v2(audit_r)-author.halo_capacity_term(audit_r,THETA)**2)))
    th=THETA.copy();th[0]*=1.1;th[1]/=1.1;th[3]/=1.1
    deg_err=float(np.max(abs(code_halo_v2(audit_r,th)-code_halo_v2(audit_r))))
    roots={k:brentq(lambda r:float(acceleration(r,'Hybrid_paper_literal',s)),.00001,100) for k,s in SYSTEMS.items()}
    vm_csv=np.sqrt(mw.v_bar_kms.to_numpy()**2+code_halo_v2(mw.r_kpc.to_numpy()))
    checks={
      'author_function_v2_max_abs_difference':source_err,
      'author_rho_Pi_rescaling_max_abs_difference':deg_err,
      'paper_force_zero_kpc':roots,
      'author_theta_with_CSV_baryons_chi2_MW':float(np.sum(((mw.v_obs_kms-vm_csv)/mw.v_err_kms)**2)),
      'paper_analytic_derivative_relative_max_error':err,
      'spiral_paper_anchor_kms':float(velocity(10.,'Hybrid_paper_literal',sys)),
      'spiral_NFW_anchor_kms':float(velocity(10.,'NFW',sys)),
      'dwarf_NFW_anchor_kms':float(velocity(.3,'NFW',SYSTEMS['dwarf_toy'])),
      'paper_asymptotic_speed_ratio_2r_over_r':float(velocity(2e6,'Hybrid_paper_literal',sys)/velocity(1e6,'Hybrid_paper_literal',sys)),
      'Newton_Plummer_sigma_R04_numeric':sigma_los(.4,'Newton_baryons',SYSTEMS['dwarf_toy']),
      'Newton_Plummer_sigma_R04_analytic':float(np.sqrt(3*np.pi*G*3e5/(64*.22)*(1+(.4/.22)**2)**(-.5))),
      'rounded_author_theta_chi2_MW':cm,'rounded_author_theta_chi2_Draco':cd,'rounded_author_theta_chi2_joint':cm+cd,
      'author_code_peak_halo_speed_003_to_300_kms':float(np.sqrt(code_halo_v2(np.geomspace(.03,300,10000))).max()),
      'paper_A_Pi0_over_E0':AMP,
      'paper_scan_admissible':int(sum(sensitivity.query("family=='paper_shape_scan'").admissible_anchor)),
      'paper_scan_total':512,
      'NFW_rho_s_Msun_kpc3':{k:float(nfw_rho(v)) for k,v in SYSTEMS.items()},
      'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'pandas':pd.__version__,
      'systems':SYSTEMS,'paper_parameters':PAPER,'code_theta':THETA.tolist(),
      'warnings':['Printed potential and lapse have opposite Newtonian weak-field signs.', 'Code halo formula differs from printed Pi/E formula.', 'Jeans comparison uses toy spherical isolated isotropic systems, not observed galaxies.']}
    assert source_err<1e-12
    assert deg_err<1e-12
    assert err<1e-7
    assert abs(checks['paper_asymptotic_speed_ratio_2r_over_r']-.5)<1e-7
    assert abs(checks['Newton_Plummer_sigma_R04_numeric']/checks['Newton_Plummer_sigma_R04_analytic']-1)<1e-6
    assert abs(checks['spiral_paper_anchor_kms']-200)<1e-8
    (out/'validation.json').write_text(json.dumps(checks,indent=2))
    # Figure: fixed shared inputs; domain problems are not hidden by clipping.
    colors=dict(zip(MODELS,['#777777','#2457a7','#278550','#b33232','#9a55a0']))
    labels={'Newton_baryons':'Newton: baryons','NFW':'Baryons + NFW','MOND_isolated':'MOND: isolated','Hybrid_paper_literal':'Hybrid: printed law','Hybrid_code_fixed_baryons':'Hybrid: code halo + shared baryons'}
    fig,axs=plt.subplots(2,2,figsize=(12,9))
    for model in MODELS:
        df=curves.query("system=='spiral_toy' and model==@model")
        axs[0,0].plot(df.r_kpc,df.v_c_kms,label=labels[model],color=colors[model])
        axs[0,1].plot(df.r_kpc,df.v2_kms2/1e4,color=colors[model])
        dj=jeans.query('model==@model')
        axs[1,0].plot(dj.R_kpc,dj.sigma_los_kms,color=colors[model])
    axs[0,0].set(xscale='log',xlim=(.1,150),ylim=(0,320),xlabel='r [kpc]',ylabel='Circular speed [km/s]',title='Shared spherical spiral toy; no galaxy data fitted')
    axs[0,0].legend(fontsize=8)
    axs[0,1].axhline(0,color='black',lw=.7)
    axs[0,1].set(xscale='log',xlim=(.03,30),ylim=(-10,10),xlabel='r [kpc]',ylabel='Signed v² / 10⁴ [(km/s)²]',title='Negative printed-law v² means no circular orbit')
    axs[1,0].set(xscale='log',xlabel='Projected R [kpc]',ylabel='Line-of-sight dispersion [km/s]',title='Shared dwarf toy; isolated, isotropic Jeans',ylim=(0,20))
    axs[1,0].text(.04,.93,'Printed law omitted: outward force in tracer region',transform=axs[1,0].transAxes,fontsize=8,color=colors['Hybrid_paper_literal'])
    for fam,col,label in [('paper_shape_scan','#b33232','Printed law: shape scan'),('NFW_rs_scan','#2457a7','NFW: scale-radius scan'),('MOND_a0_scan','#278550','MOND: a₀ scan')]:
        vals=sensitivity.query('family==@fam').outer_ratio.dropna().to_numpy()
        axs[1,1].hist(vals,bins=25,histtype='step',density=True,color=col,label=label,lw=1.7)
    axs[1,1].axvline(221/230,color='black',ls=':',label='Paper prose: 221/230')
    axs[1,1].set(xlabel='v(40 kpc) / v(30 kpc)',ylabel='Scan density (not probability)',title='Parameter sensitivity; not observational evidence')
    axs[1,1].legend(fontsize=8)
    for ax in axs.flat: ax.grid(alpha=.2)
    fig.tight_layout();fig.savefig(out/'comparison.png',dpi=180);plt.close(fig)
    print(json.dumps(checks,indent=2))

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--output',type=Path,default=Path('results'));args=ap.parse_args();main(args.output)
