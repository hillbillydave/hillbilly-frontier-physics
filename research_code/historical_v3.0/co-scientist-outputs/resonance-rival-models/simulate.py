#!/usr/bin/env python3
"""Conditional rival-model experiments; not a numerical-relativity solver.
Run: python simulate.py --output results
Only numpy/scipy/pandas/matplotlib and the standard library are required.
"""
import argparse
import json
import platform
from pathlib import Path
import numpy as np
import pandas as pd
import scipy
from scipy.integrate import solve_ivp, simpson
from scipy.signal import find_peaks
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

W0 = 2*np.pi
MODELS = ['P_universal', 'T_tuned', 'C_size', 'G_product', 'D_duffing']

def coefficients(model, radius=1., stiffness=1., tau=1.):
    """K has units s^-2 for dimensionless q; D adds alpha*q**3."""
    if model == 'G_product':
        return np.zeros((2, 2)), 0.
    if model == 'C_size':
        k = (W0/radius)**2
    elif model == 'T_tuned':
        k = W0**2*stiffness
    else:
        k = (W0/tau)**2
    alpha = .5*W0**2/.1**2 if model == 'D_duffing' else 0.
    return np.eye(2)*k, alpha

def run(model, radius=1., stiffness=1., tau=1., amplitude=.01,
        duration=20., dt=.005, gamma=0., drive_frequency=None,
        drive_amplitude=.001, rest=False, rtol=1e-10, atol=1e-12,
        max_step=.025):
    K, alpha = coefficients(model, radius, stiffness, tau)
    # y=(q_R,q_B,v_R,v_B); Appendix B phase relation, with normalized q.
    y0 = np.zeros(4) if rest else np.array([amplitude, 0., 0., .5*amplitude*W0])
    def rhs(t, y):
        F = np.zeros(2)
        if drive_frequency is not None:
            F[0] = drive_amplitude*np.cos(2*np.pi*drive_frequency*t)
        return np.r_[y[2:], F-2*gamma*y[2:]-K@y[:2]-alpha*y[:2]**3]
    t = np.linspace(0., duration, round(duration/dt)+1)
    sol = solve_ivp(rhs, (0., duration), y0, method='DOP853',
                    t_eval=t, rtol=rtol, atol=atol, max_step=max_step)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.t, sol.y.T

def frequency(t, q):
    # Interpolate descending zero crossings; avoids FFT bin quantization.
    i = np.where((q[:-1] > 0) & (q[1:] <= 0))[0]
    if len(i) < 3:
        return float('nan')
    z = t[i]-q[i]*(t[i+1]-t[i])/(q[i+1]-q[i])
    return 1./np.mean(np.diff(z))

def gain(model, f, radius=1., stiffness=1., gamma=.1):
    K, a = coefficients(model, radius, stiffness)
    assert a == 0
    w = 2*np.pi*f
    return 1/abs(K[0,0]-w*w+2j*gamma*w)

def warp_integrals(radius, beta, n):
    # Unit lapse, flat spatial slices, beta_x=-beta*f(r), x^0=ct.
    # wall thickness Delta=R/10; tail cut at R+20*Delta.
    c, G = 299792458., 6.67430e-11
    delta = radius/10
    r = np.linspace(0., radius+20*delta, n)
    sigma = 1/delta
    sech2 = lambda x: 1/np.cosh(x)**2
    fp = sigma*(sech2(sigma*(r+radius))-sech2(sigma*(r-radius)))/(2*np.tanh(sigma*radius))
    J = simpson(r*r*fp*fp, x=r)
    E = -c**4/G*beta**2*J/12
    wallrho = -c**4/(32*np.pi*G)*beta**2*np.interp(radius, r, fp)**2
    return E, wallrho, J

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', default='results', help='Output directory (default results)')
    args = parser.parse_args()
    out = Path(args.output); out.mkdir(parents=True, exist_ok=True)
    checks = {}
    # Shared release, time grid, observation operator and initial state.
    traces = []; base = {}
    for m in MODELS:
        t, y = run(m)
        base[m] = (t,y)
        frame = pd.DataFrame({'model':m, 't_s':t, 'q_R':y[:,0], 'q_B':y[:,1],
                              'v_R_per_s':y[:,2], 'v_B_per_s':y[:,3]})
        traces.append(frame)
    pd.concat(traces, ignore_index=True).to_csv(out/'baseline_traces.csv', index=False)
    exact = .01*np.cos(W0*base['P_universal'][0])
    checks['baseline_max_abs_error_qR'] = float(np.max(np.abs(base['P_universal'][1][:,0]-exact)))
    checks['P_T_max_abs_state_difference'] = float(np.max(np.abs(base['P_universal'][1]-base['T_tuned'][1])))
    # Size and independently controlled conventional stiffness interventions.
    rows = []
    for axis, vals in [('radius_m',[.5,1.,2.,4.]), ('stiffness_ratio',[.25,1.,4.])]:
        for val in vals:
            for m in MODELS:
                opts = {'radius':val} if axis == 'radius_m' else {'stiffness':val}
                t,y = run(m, duration=32., **opts)
                rows.append(dict(intervention=axis, value=val, model=m,
                                 measured_frequency_Hz=frequency(t,y[:,0]),
                                 oscillatory=bool(np.ptp(y[:,0])>1e-10)))
    sweep = pd.DataFrame(rows); sweep.to_csv(out/'intervention_sweep.csv',index=False)
    amp = []
    for A in [.001,.01,.05,.1,.2]:
        for m in ['P_universal','T_tuned','D_duffing']:
            t,y = run(m, amplitude=A, duration=20.)
            K,alpha=coefficients(m)
            e=.5*np.sum(y[:,2:]**2,axis=1)+.5*np.einsum('ni,ij,nj->n',y[:,:2],K,y[:,:2])+alpha/4*np.sum(y[:,:2]**4,axis=1)
            amp.append(dict(model=m,amplitude=A, measured_frequency_Hz=frequency(t,y[:,0]),
                            relative_energy_drift=float(np.max(np.abs(e-e[0]))/e[0])))
    amps=pd.DataFrame(amp); amps.to_csv(out/'amplitude_sweep.csv',index=False)
    # Harmonic drive: equal force per normalized inertia, damping, and zero initial state.
    # Linear response grid is exact; selected points are independently integrated.
    fs=np.linspace(.1,2.5,961)
    response=[]
    for R in [1.,2.]:
        for m in MODELS[:-1]:
            response.extend(dict(radius_m=R, model=m, drive_frequency_Hz=f,
                                 gain_s2=gain(m,f,radius=R)) for f in fs)
    resp=pd.DataFrame(response); resp.to_csv(out/'linear_frequency_response.csv',index=False)
    driven=[]
    for m,R,f in [('P_universal',2.,1.),('C_size',2.,1.),('C_size',2.,.5),('G_product',2.,1.)]:
        t,y=run(m,radius=R,duration=120.,dt=.01,gamma=.1,
                drive_frequency=f,rest=True)
        mask=t>=100.; w=2*np.pi*f
        X=np.column_stack([np.cos(w*t[mask]),np.sin(w*t[mask]),np.ones(mask.sum())])
        coef=np.linalg.lstsq(X,y[mask,0],rcond=None)[0]
        measured=np.hypot(*coef[:2])/.001
        theory=gain(m,f,radius=R)
        driven.append(dict(model=m,radius_m=R,drive_frequency_Hz=f,
                           integrated_gain_s2=measured,exact_gain_s2=theory,
                           relative_error=abs(measured/theory-1)))
    pd.DataFrame(driven).to_csv(out/'driven_checks.csv',index=False)
    checks['driven_max_relative_gain_error']=float(max(r['relative_error'] for r in driven))
    # Refined integration and sampling, independent of baseline max_step.
    refinement=[]
    for m in ['P_universal','D_duffing']:
        t,y=run(m,duration=20.,dt=.0025,rtol=2e-12,atol=2e-14,max_step=.0125)
        baseline=base[m][1]
        refinement.append(dict(model=m,max_abs_state_change=float(np.max(np.abs(y[::2]-baseline))),
                               frequency_change_Hz=abs(frequency(t,y[:,0])-frequency(base[m][0],baseline[:,0]))))
    checks['refinement']=refinement
    checks['max_relative_oscillator_energy_drift']=float(amps.relative_energy_drift.max())
    # GR is a separate metric-constraint diagnostic, not an oscillator evolution model.
    energy=[]
    for R in [1.,2.]:
        for beta in [0.,.01,.1]:
            E,rho,J=warp_integrals(R,beta,10001)
            E2,_,_=warp_integrals(R,beta,20001)
            energy.append(dict(radius_m=R,wall_thickness_m=R/10,beta=beta,
                               integrated_E_J=E,equatorial_wall_energy_density_J_m3=rho,
                               radial_integral_m=J,
                               refinement_relative_change=abs(E2/E-1) if E else 0.))
    eng=pd.DataFrame(energy); eng.to_csv(out/'metric_energy_diagnostic.csv',index=False)
    # Compact, directly machine-readable discriminating prediction table.
    preds=[]
    def add(test,condition,observable,unit,P,T,C,G,D,status):
        preds.append(dict(test=test,condition=condition,observable=observable,unit=unit,
                          P_universal=P,T_tuned=T,C_size=C,G_product=G,D_duffing=D,
                          interpretation=status))
    def measured(axis,val,m):
        a=sweep[(sweep.intervention==axis)&(sweep.value==val)&(sweep.model==m)]
        v=float(a.iloc[0].measured_frequency_Hz)
        return round(v,8) if np.isfinite(v) else 'no oscillation'
    add('baseline_release','R=1 m; A=.01; gamma=0','free frequency','Hz',
        *[measured('radius_m',1.,m) for m in MODELS],
        'P and T are exactly observationally equivalent; G has constant radius, drifting shift')
    add('size_change','R=2 m; A=.01; all else fixed','free frequency','Hz',
        *[measured('radius_m',2.,m) for m in MODELS],
        'Conditional test of universal versus assumed size-dependent stiffness')
    add('stiffness_change','s=4; R=1 m; P coupling held fixed','free frequency','Hz',
        *[measured('stiffness_ratio',4.,m) for m in MODELS],
        'Requires a real intervention changing ordinary stiffness but not informational curvature')
    av={m:float(amps[(amps.model==m)&(amps.amplitude==.1)].measured_frequency_Hz.iloc[0]) for m in ['P_universal','T_tuned','D_duffing']}
    add('amplitude_change','A=.1; eta=.5 in D only','free frequency','Hz',av['P_universal'],av['T_tuned'],1.,'no oscillation',av['D_duffing'],
        'D is a sensitivity completion, not a coefficient estimated from the paper')
    add('forced_response','R=2 m; drive=1 Hz; gamma=.1/s; F=.001/s^2','q_R amplitude','dimensionless',
        *[round(.001*gain(m,1.,radius=2.),9) for m in MODELS[:-1]],'not simulated',
        'Linear steady-state result; common damping is an added measurement protocol')
    add('radial_force_from_rest','F_R=.001/s^2 constant; t=.25 s; zero initial state','q_R','dimensionless',
        .001/W0**2,.001/W0**2,.001/W0**2,.5*.001*.25**2,'not simulated',
        'P/T/C harmonic vs G free; exact fixed-norm reading instead gives zero response')
    add('unit_reference','Change seconds to milliseconds without physical change','physical free frequency','Hz',
        1.,1.,1.,'no oscillation','amplitude dependent',
        'All coherent models are unit invariant; changing tau physically is not changing units')
    for row in preds:
        row['N_fixed_norm'] = (0. if row['test'] in ['forced_response','radial_force_from_rest']
                               else 'no radial mode' if row['test']=='unit_reference'
                               else 'nonzero radial release inadmissible')
    pd.DataFrame(preds).to_csv(out/'discriminating_predictions.csv',index=False)
    # Assertions are validation gates, not claims of physical truth.
    assert checks['baseline_max_abs_error_qR'] < 1e-9
    assert checks['P_T_max_abs_state_difference'] == 0.
    assert checks['driven_max_relative_gain_error'] < 1e-4
    assert checks['max_relative_oscillator_energy_drift'] < 1e-7
    assert max(r['max_abs_state_change'] for r in refinement)<1e-8
    assert float(eng.refinement_relative_change.max())<1e-6
    checks['versions']={ 'python':platform.python_version(),'numpy':np.__version__,
                         'scipy':scipy.__version__,'pandas':pd.__version__,
                         'matplotlib':matplotlib.__version__ }
    checks['solver']={'method':'DOP853','rtol':1e-10,'atol':1e-12,'max_step_s':.025,
                      'observation_dt_s':.005,'deterministic':True}
    (out/'validation.json').write_text(json.dumps(checks,indent=2))
    # Four-panel summary.
    fig,ax=plt.subplots(2,2,figsize=(11,8),layout='constrained')
    colors=dict(zip(MODELS,['#0072B2','#555555','#D55E00','#009E73','#CC79A7']))
    for m in MODELS:
        t,y=base[m]; mask=t<=4
        ax[0,0].plot(t[mask],y[mask,0],label=m, color=colors[m],
                     ls='--' if m=='T_tuned' else '-', lw=1.5)
        z=sweep[(sweep.intervention=='radius_m')&(sweep.model==m)]
        if m!='G_product': ax[0,1].plot(z.value,z.measured_frequency_Hz,'o--' if m=='T_tuned' else 'o-',color=colors[m],label=m)
    ax[0,0].set(xlabel='Time (s)',ylabel='Normalized radius perturbation',title='Shared initial perturbation; tuned model overlaps P')
    ax[0,1].set(xlabel='Equilibrium radius (m)',ylabel='Free frequency (Hz)',title='Size intervention (conditional constitutive laws)')
    for m in MODELS[:-1]:
        z=resp[(resp.radius_m==2)&(resp.model==m)]
        ax[1,0].semilogy(z.drive_frequency_Hz,z.gain_s2,color=colors[m],label=m,ls='--' if m=='T_tuned' else '-')
    ax[1,0].set(xlabel='Drive frequency (Hz)',ylabel='Steady-state gain (s²)',title='Same forcing and damping; radius = 2 m')
    for m in ['P_universal','T_tuned','D_duffing']:
        z=amps[amps.model==m]
        ax[1,1].plot(z.amplitude,z.measured_frequency_Hz,'o--' if m=='T_tuned' else 'o-',color=colors[m],label=m)
    ax[1,1].set(xlabel='Initial normalized amplitude',ylabel='Free frequency (Hz)',title='Nonlinear coefficient is illustrative, not inferred')
    for a in ax.flat: a.grid(alpha=.2); a.legend(fontsize=7)
    fig.suptitle('Conditional rival accounts of the claimed 1 Hz bubble resonance',fontsize=13)
    fig.savefig(out/'model_comparison.png',dpi=180); plt.close(fig)
    print(json.dumps(checks,indent=2))
    print(pd.DataFrame(preds).to_string(index=False))

if __name__=='__main__': main()
