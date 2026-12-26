"""Reduced informational-coordinate model; NOT a propulsion or Einstein-equation solver.
Run: python3 co-scientist-outputs/informational-oscillator-model/model.py
Outputs are written beside this script. Python >=3.10; numpy scipy pandas matplotlib.
The paper supplies free oscillators. Damping, forcing and uncertainty are assumptions.
"""
from pathlib import Path
import json, platform
import numpy as np
import pandas as pd
import scipy
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent
W0 = 2*np.pi
TARGET = np.array([0.01, 0.005])
PAPER = 'https://doi.org/10.5281/zenodo.19864167'
MECH = 'https://phys.libretexts.org/Bookshelves/Classical_Mechanics/Classical_Mechanics_(Dourmashkin)/23%3A_Simple_Harmonic_Motion/23.06%3A_Forced_Damped_Oscillator'
plt.rcParams.update({'font.size':10, 'axes.spines.top':False, 'axes.spines.right':False, 'figure.dpi':140})

def extrema(z, r):
    """Exact extrema of dimensionless response denominator over n in [.98,1.02]."""
    n = np.array([.98, 1.02, np.sqrt(np.clip(r*r*(1-2*z*z), .98**2, 1.02**2))])
    d = np.sqrt((n*n-r*r)**2+(2*z*n*r)**2)
    return d.min(), d.max()

def envelope_bound(z, r):
    # Conservative zero-start transient bound for either drive phase, relative to target.
    return 1.05*np.sqrt(1+((r+z*1.02)/(.98*np.sqrt(1-z*z)))**2)*np.exp(-z*.98*W0*20)

def search():
    def objective(v): return .951*extrema(*v)[1]
    cons=[{'type':'ineq', 'fun':lambda v:1.049*extrema(*v)[0]-.951*extrema(*v)[1]},
          {'type':'ineq', 'fun':lambda v:.02-envelope_bound(*v)}]
    fits=[minimize(objective, [z,r], bounds=[(.001,.3),(.95,1.05)], constraints=cons,
                   method='SLSQP', options={'ftol':1e-13,'maxiter':1000})
          for z in [.04,.08,.15] for r in [.98,1,1.02]]
    valid=[f for f in fits if f.success and all(c['fun'](f.x)>-1e-9 for c in cons)]
    if not valid: raise RuntimeError('No feasible design')
    best=min(valid,key=lambda f:f.fun)
    z,r=best.x
    # Tiny upward damping margin avoids rounding a feasibility boundary.
    z+=1e-7
    dmin,dmax=extrema(z,r)
    a=(.951*dmax+1.049*dmin)/2
    return float(z),float(r),float(a),len(valid)

def simulate(z=0,r=1,a=0,n=(1,1),eta=0,eps=0,free=False,tight=False):
    n=np.array(n)
    def rhs(t,y):
        x=y[:2]; v=y[2:]
        drive=W0**2*a*np.cos(W0*r*t+np.array([0,-np.pi/2]))
        acc=drive-2*z*W0*n*v-(W0*n)**2*(x+eta*x**3)-eps*W0**2*np.array([x[0]-x[1],x[1]-x[0]])
        return np.r_[v,acc]
    y0=[1,0,0,W0] if free else [0,0,0,0]
    t=np.linspace(0,40,8001)
    sol=solve_ivp(rhs,(0,40),y0,t_eval=t,method='DOP853',rtol=1e-11 if tight else 1e-9,
                  atol=1e-13 if tight else 1e-11,max_step=.02 if tight else .05)
    if not sol.success: raise RuntimeError(sol.message)
    return t,sol.y

def harmonic_metrics(t,y,r):
    m=t>=30
    b=np.column_stack([np.cos(W0*r*t[m]),np.sin(W0*r*t[m]),np.ones(m.sum())])
    coeff=np.linalg.lstsq(b,y[:2,m].T,rcond=None)[0]
    amps=np.hypot(coeff[0],coeff[1])
    phases=np.arctan2(-coeff[1],coeff[0])
    phase_error=np.angle(np.exp(1j*(phases[1]-phases[0]+np.pi/2)))*180/np.pi
    residual=y[:2,m].T-b@coeff
    return amps,phase_error,float(np.sqrt(np.mean(residual**2)))

def main():
    z,r,a,nvalid=search()
    scenarios={
      'paper_free':dict(free=True),
      'damped_free':dict(free=True,z=.05),
      'resonant_no_damping':dict(a=.04),
      'nominal_tuned':dict(z=.02,a=.04),
      'selected_design':dict(z=z,r=r,a=a),
      'design_low_frequency':dict(z=z,r=r,a=a,n=(.98,.98)),
      'design_high_frequency':dict(z=z,r=r,a=a,n=(1.02,1.02)),
      'design_hardening':dict(z=z,r=r,a=a,eta=.2),
      'design_mode_split':dict(z=z,r=r,a=a,n=(.98,1.02)),
      'design_coupled':dict(z=z,r=r,a=a,eps=.05)}
    sims={}; metrics=[]; traces=[]
    for name,kw in scenarios.items():
        t,y=simulate(**kw); sims[name]=(t,y)
        amps,phase,resid=harmonic_metrics(t,y,kw.get('r',1))
        metrics.append(dict(scenario=name,zeta=kw.get('z',0),drive_frequency_Hz=kw.get('r',1),
           normalized_drive=kw.get('a',0),frequency_ratio_R=kw.get('n',(1,1))[0],frequency_ratio_B=kw.get('n',(1,1))[1],
           eta=kw.get('eta',0),epsilon=kw.get('eps',0),amplitude_R=amps[0]*TARGET[0],amplitude_B=amps[1]*TARGET[1],
           phase_error_deg=phase,harmonic_fit_RMS_normalized=resid,peak_R=np.max(np.abs(y[0]))*TARGET[0],
           peak_B=np.max(np.abs(y[1]))*TARGET[1],steady_amplitude_pass=bool(np.all(np.abs(amps-1)<=.05+1e-6)),
           phase_pass=bool(abs(phase)<=5)))
        traces.append(pd.DataFrame(dict(scenario=name,t_s=t,q_R=y[0]*TARGET[0],q_B=y[1]*TARGET[1],
           dq_R_dt=y[2]*TARGET[0],dq_B_dt=y[3]*TARGET[1])))
    pd.DataFrame(metrics).to_csv(OUT/'scenario_metrics.csv',index=False)
    pd.concat(traces,ignore_index=True).to_csv(OUT/'time_series.csv',index=False)
    # Validate linear response on a dense uncertainty grid and transient bound analytically.
    ns=np.linspace(.98,1.02,2001)
    H=a/(ns**2-r*r+1j*2*z*ns*r)
    ratios=np.abs(H)
    env=[]
    for phi in [0,-np.pi/2]:
        h=H*np.exp(1j*phi); C=-h.real
        S=(-np.real(1j*r*h)+z*ns*C)/(ns*np.sqrt(1-z*z))
        env.append(np.hypot(C,S)*np.exp(-z*ns*W0*20))
    audit=dict(zeta=z,drive_frequency_Hz=r,normalized_drive=a,
      generalized_drive_R_per_s2=W0**2*a*TARGET[0],generalized_drive_B_per_s2=W0**2*a*TARGET[1],
      min_steady_amplitude_ratio=float(ratios.min()),max_steady_amplitude_ratio=float(ratios.max()),
      transient_at_20s_bound=float(np.max(env)),conservative_transient_bound=envelope_bound(z,r),
      successful_multistarts=nvalid,uncertainty_grid_points=len(ns))
    # Analytic free solution and independent tolerance run.
    t,y=sims['paper_free']; exact=np.array([np.cos(W0*t),np.sin(W0*t)])
    audit['free_analytic_max_error_normalized']=float(np.max(np.abs(y[:2]-exact)))
    energy=.5*np.sum(y[2:]**2/W0**2+y[:2]**2,axis=0)
    audit['free_normalized_energy_max_drift']=float(np.max(np.abs(energy-energy[0])))
    _,yt=simulate(z=z,r=r,a=a,tight=True)
    audit['tight_solver_max_difference_normalized']=float(np.max(np.abs(yt-sims['selected_design'][1])))
    h=6.62607015e-34; c=299792458.
    audit['Fn_equation_1_N']=h/c
    audit['hc_over_tau2_units_not_force']=h*c
    audit['Fn_over_omega2_kg_m']=h/c/W0**2
    audit['hc_over_4pi2_units_J_m']=h*c/W0**2
    assert audit['free_analytic_max_error_normalized']<1e-7
    assert ratios.min()>=.95-1e-7 and ratios.max()<=1.05+1e-7
    assert audit['transient_at_20s_bound']<=.02
    audit['environment']={'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'pandas':pd.__version__,'matplotlib':matplotlib.__version__}
    (OUT/'design_and_checks.json').write_text(json.dumps(audit,indent=2))
    # Scenario figure, normalized traces keep arbitrary coordinate units explicit.
    fig,axs=plt.subplots(3,2,figsize=(11,9),constrained_layout=True)
    groups=[('paper_free','damped_free'),('resonant_no_damping','nominal_tuned'),
            ('selected_design','design_low_frequency','design_high_frequency')]
    for row,group in enumerate(groups):
        for col in range(2):
            ax=axs[row,col]
            for name in group:
                tt,yy=sims[name]; ax.plot(tt,yy[col],lw=1,label=name.replace('_',' '))
            ax.axhline(1,c='grey',ls=':',lw=.7); ax.axhline(-1,c='grey',ls=':',lw=.7)
            ax.set(xlabel='Time (s)',ylabel=f'q_{"R" if col==0 else "B"} / target amplitude',xlim=(0,40))
            ax.legend(fontsize=7,loc='upper right')
    fig.suptitle('Reduced coordinate dynamics — no propulsion prediction')
    fig.savefig(OUT/'scenarios.png'); plt.close(fig)
    fig,axs=plt.subplots(1,2,figsize=(11,4),constrained_layout=True)
    for zz,label in [(.02,'Nominal tuning'),(z,'Selected design')]:
        aa=.04 if zz==.02 else a; rr=1 if zz==.02 else r
        response=aa/np.sqrt((ns**2-rr**2)**2+(2*zz*ns*rr)**2)
        axs[0].plot(ns,response,label=label)
    axs[0].axhspan(.95,1.05,color='green',alpha=.13,label='±5% target')
    axs[0].set(xlabel='Natural frequency (Hz)',ylabel='Steady amplitude / target'); axs[0].legend()
    zs=np.linspace(.015,.15,160); rs=np.linspace(.95,1.05,180)
    costs=np.full((len(zs),len(rs)),np.nan)
    for i,zz in enumerate(zs):
        for j,rr in enumerate(rs):
            lo,hi=extrema(zz,rr)
            if .951*hi<=1.049*lo and envelope_bound(zz,rr)<=.02: costs[i,j]=.951*hi
    im=axs[1].pcolormesh(rs,zs,np.ma.masked_invalid(costs),shading='auto',cmap='viridis')
    axs[1].plot(r,z,'r*',ms=13,label='Selected'); axs[1].legend()
    axs[1].set(xlabel='Drive frequency (Hz)',ylabel='Damping ratio',title='Feasible region; white = fails constraints')
    fig.colorbar(im,ax=axs[1],label='Minimum normalized drive a')
    fig.savefig(OUT/'design_search.png'); plt.close(fig)
    fig,axs=plt.subplots(1,2,figsize=(11,4),constrained_layout=True)
    for name in ['selected_design','design_hardening','design_mode_split','design_coupled']:
        tt,yy=sims[name]; m=tt>=35
        axs[0].plot(tt[m],yy[0,m],label=name.replace('_',' '))
        axs[1].plot(yy[0,m],yy[1,m],label=name.replace('_',' '))
    axs[0].set(xlabel='Time (s)',ylabel='q_R / target amplitude')
    axs[1].set(xlabel='q_R / target amplitude',ylabel='q_B / target amplitude',title='Quadrature target is the unit circle')
    for ax in axs: ax.legend(fontsize=7)
    fig.suptitle('Model-form stress tests: coefficients are assumed, not measured')
    fig.savefig(OUT/'stress_tests.png'); plt.close(fig)
    params=[
      ('tau0',1,'s','Paper choice, not a measured universal constant','Section 2.1; Eq. 4',PAPER),
      ('omega0',W0,'rad/s','Derived from chosen tau0','Eq. 4; f0=1 Hz, not 2pi Hz',PAPER),
      ('A_R',.01,'coordinate units','Paper example','Appendix B.3-B.4; units unresolved',PAPER),
      ('A_B',.005,'coordinate units','Paper example','Appendix B.3-B.5; units unresolved',PAPER),
      ('phase_B_minus_R',-90,'deg','Paper example','cosine radius; sine bubble coordinate',PAPER),
      ('h',h,'J s','Exact SI constant','NIST 2022 CODATA','https://physics.nist.gov/cgi-bin/cuu/Value?h'),
      ('c',c,'m/s','Exact SI constant','NIST 2022 CODATA','https://physics.nist.gov/cgi-bin/cuu/Value?c'),
      ('Fn_equation_1',h/c,'N','Audit only; excluded from dynamics','Eq. 1 differs from abstract hc/tau0^2',PAPER),
      ('Fn_over_omega0_squared',h/c/W0**2,'kg m','Audit only; not an inferred mass','Does not determine ell and effective mass separately',PAPER),
      ('zeta_selected',z,'dimensionless','Assumed tunable loss; optimized','Search range .001-.3; standard viscous damping form',MECH),
      ('f_drive_selected',r,'Hz','Assumed drive; optimized','Search range .95-1.05; sinusoidal generalized drive',MECH),
      ('a_selected',a,'dimensionless','Optimized normalized generalized drive','RHS = omega0^2 A_j a cos(omega_d t+phi_j)','This analysis'),
      ('frequency_uncertainty',.02,'fraction','Assumed bounded uncertainty','Natural frequency .98-1.02 Hz; not a confidence interval','This analysis'),
      ('amplitude_tolerance',.05,'fraction','Assumed design requirement','Steady amplitude within ±5% of Appendix B targets','This analysis'),
      ('settling_time',20,'s','Assumed design requirement','Transient envelope <=2% of target at t>=20 s','This analysis'),
      ('transient_tolerance',.02,'fraction of target','Assumed design requirement','Separate from steady-state amplitude error','This analysis'),
      ('eta_baseline',0,'dimensionless','Uncalibrated; zero in search','Duffing term omega_j^2 eta x_j^3; Appendix B.9 structure',PAPER),
      ('eta_stress',.2,'dimensionless','Assumed stress test','Cubic/linear force ratio .2 at x=1; not paper estimate','This analysis'),
      ('epsilon_stress',.05,'dimensionless','Assumed stress test','Positive spring coupling omega0^2 epsilon(x_j-x_k)','This analysis'),
      ('t_end',40,'s','Numerical choice','0.005 s output spacing; DOP853 max internal step .05 s','This analysis'),
      ('rtol',1e-9,'dimensionless','Numerical choice','DOP853 atol=1e-11; tightened rerun in checks','This analysis')]
    pd.DataFrame(params,columns=['parameter','value','units','status','source_detail','source_url']).to_csv(OUT/'parameters.csv',index=False)
    print(json.dumps(audit,indent=2))
    print(pd.DataFrame(metrics)[['scenario','amplitude_R','amplitude_B','phase_error_deg','steady_amplitude_pass']].to_string(index=False))

if __name__=='__main__': main()
