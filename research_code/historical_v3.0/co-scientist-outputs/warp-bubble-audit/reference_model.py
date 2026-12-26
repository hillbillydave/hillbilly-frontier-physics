"""Reproducible 3-D periodic zero-shift verification, Python 3 + NumPy/SciPy/Matplotlib.
Run: python3 reference_model.py --out results
The Fourier basis diagonalizes a SECOND-ORDER FINITE-DIFFERENCE Laplacian;
this is not a spectral spatial discretization. No propulsion/GR validation.
"""
from pathlib import Path
import argparse, csv, json, hashlib, platform
import numpy as np
import scipy
from scipy.linalg import expm
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

C=299792458.; L=300.; SIGMA=30.; AMP=1e-7; SPEED=.3*C
BETA=300.; OMEGA=2*np.pi; T=1e-6

def exact(w2,beta,t):
    """Unit displacement, zero initial velocity; stable at all damping ratios."""
    w2=np.asarray(w2,dtype=float); d=w2-beta**2/4
    g=np.empty_like(d); v=np.empty_like(d)
    under=d>1e-18; over=d < -1e-18; crit=~(under|over)
    s=np.sqrt(d[under]); e=np.exp(-beta*t/2)
    g[under]=e*(np.cos(s*t)+beta/(2*s)*np.sin(s*t))
    v[under]=-e*w2[under]*np.sin(s*t)/s
    s=np.sqrt(-d[over]); rp=-beta/2+s; rm=-beta/2-s
    g[over]=(-rm*np.exp(rp*t)+rp*np.exp(rm*t))/(2*s)
    v[over]=w2[over]*(np.exp(rm*t)-np.exp(rp*t))/(2*s)
    g[crit]=e*(1+beta*t/2); v[crit]=-e*w2[crit]*t
    return g,v

def modes(n,sigma=SIGMA,amp=AMP,speed=SPEED):
    k=2*np.pi*np.fft.fftfreq(n,d=L/n)
    k2=k[:,None,None]**2+k[None,:,None]**2+k[None,None,:]**2
    kd=4*np.sin(k*(L/n)/2)**2/(L/n)**2
    lam=kd[:,None,None]+kd[None,:,None]+kd[None,None,:]
    # Infinite periodized Gaussian, peak normalized to amp. Truncation at 100
    # in each direction is negligible at the specified sigma/L.
    norm=np.exp(-.5*sigma**2*(2*np.pi*np.arange(-100,101)/L)**2).sum()**3
    a=amp*np.exp(-.5*sigma**2*k2)/norm
    return a,speed**2*k2+OMEGA**2,speed**2*lam+OMEGA**2

def advance(g,v,w2,beta,dt,scheme):
    if scheme=='appendix':
        vn=v-dt*(w2*g+beta*v); return g+dt*vn,vn
    if scheme=='verlet':
        damp=np.exp(-beta*dt/2)
        vh=damp*v-.5*dt*w2*g; gn=g+dt*vh
        return gn,damp*(vh-.5*dt*w2*gn)
    if scheme=='midpoint':
        den=1+beta*dt/2+w2*dt**2/4
        return ((1+beta*dt/2-w2*dt**2/4)*g+dt*v)/den,(-dt*w2*g+(1-beta*dt/2-w2*dt**2/4)*v)/den
    raise ValueError(scheme)

def diagnostics(a,g,v,w2):
    norm=np.sum(a*a)
    return dict(q=float(np.sum(a*a*g)/norm),energy=float(.5*L**3*np.sum(a*a*(v*v+w2*g*g))))

def rich(rows):
    r=2.; q=np.array([x['q'] for x in rows[-3:]])
    d0=q[0]-q[1]; d1=q[1]-q[2]
    if d0*d1<=0 or abs(d1)<1e-14: return {'status':'extrapolation withheld'}
    p=float(np.log(abs(d0/d1))/np.log(r))
    if not 0<p<10: return {'status':'non-asymptotic; extrapolation withheld'}
    ext=float(q[2]+(q[2]-q[1])/(r**p-1)); est=float(abs(ext-q[2]))
    return dict(status='monotone; last three levels',order=p,extrapolated_q=ext,fine_error_estimate=est,gci_percent=1.25*est/abs(q[2])*100)

def savecsv(path,rows):
    with open(path,'w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)

def run(out):
    out.mkdir(parents=True,exist_ok=True)
    # Independent closed-form solution check against matrix exponentials.
    checks=[]
    for w2,b,t in [(40.,300.,.0625),(40.,1.,.1),(4.,4.,.2),(1e13,300.,1e-6)]:
        g,v=exact(np.array([w2]),b,t)
        ref=expm(np.array([[0.,1.],[-w2,-b]])*t)@np.array([1.,0.])
        err=float(np.linalg.norm(np.array([g[0],v[0]])-ref)/max(1.,np.linalg.norm(ref)))
        assert err<1e-11
        checks.append(dict(test='exact vs scipy.expm',w2=w2,beta=b,time=t,relative_error=err))
    a,wr,_=modes(128); gr,vr=exact(wr,BETA,T)
    reference=diagnostics(a,gr,vr,wr)
    a96,w96,_=modes(96); g96,v96=exact(w96,BETA,T)
    truncation=abs(reference['q']-diagnostics(a96,g96,v96,w96)['q'])
    spatial=[]
    for n in [16,32,64,128]:
        a,w,wd=modes(n); g,v=exact(wd,BETA,T); gc,vc=exact(w,BETA,T)
        diag=diagnostics(a,g,v,wd)
        spatial.append(dict(study='grid',scheme='exact_time',n=n,steps=0,spacing=L/n,q=diag['q'],reference_q=reference['q'],abs_q_error=abs(diag['q']-reference['q']),normalized_l2_error=float(np.sqrt(np.sum((a*(g-gc))**2)/np.sum(a*a))),energy=diag['energy']))
    temporal=[]; history=[]; results={}
    n=64; a,w,wd=modes(n); gs,vs=exact(wd,BETA,T); semi=diagnostics(a,gs,vs,wd)
    for scheme in ['appendix','verlet','midpoint']:
        rows=[]
        for steps in [64,128,256,512]:
            dt=T/steps;g=np.ones_like(wd);v=np.zeros_like(wd)
            stability=(dt**2*(12*SPEED**2/(L/n)**2+OMEGA**2)+(2*BETA*dt if scheme=='appendix' else 0))/4
            if scheme!='midpoint': assert stability<1
            for i in range(steps):
                g,v=advance(g,v,wd,BETA,dt,scheme)
                if steps==512 and (i+1)%8==0:
                    tm=(i+1)*dt; gx,vx=exact(w,BETA,tm)
                    num=diagnostics(a,g,v,wd); con=diagnostics(a,gx,vx,w)
                    history.append(dict(scheme=scheme,t_s=tm,q=num['q'],exact_q=con['q'],energy=num['energy'],exact_energy=con['energy']))
            diag=diagnostics(a,g,v,wd)
            row=dict(study='time',scheme=scheme,n=n,steps=steps,spacing=dt,q=diag['q'],reference_q=semi['q'],abs_q_error=abs(diag['q']-semi['q']),normalized_l2_error=float(np.sqrt(np.sum((a*(g-gs))**2)/np.sum(a*a))),energy=diag['energy'])
            rows.append(row)
        temporal+=rows;results[scheme]=rich(rows)
    # Independent real-space rolling stencil confirms the modal implementation.
    nn=16; aa,ww,wwd=modes(nn); u0=np.fft.ifftn(aa*nn**3).real
    u=u0.copy(); v=np.zeros_like(u);gm=np.ones_like(wwd);vm=np.zeros_like(wwd)
    dt=T/128;h=L/nn
    for _ in range(128):
        lap=sum((np.roll(u,1,ax)-2*u+np.roll(u,-1,ax))/h**2 for ax in range(3))
        v+=dt*(SPEED**2*lap-BETA*v-OMEGA**2*u);u+=dt*v
        gm,vm=advance(gm,vm,wwd,BETA,dt,'appendix')
    stencil_error=float(np.linalg.norm(u-np.fft.ifftn(aa*gm*nn**3).real)/np.linalg.norm(u0))
    assert stencil_error<1e-11
    checks.append(dict(test='real-space stencil vs modal appendix',w2=None,beta=BETA,time=T,relative_error=stencil_error))
    # Uniform mode on the paper's full time scale: no spatial propagation error.
    gu,vu=exact(np.array([OMEGA**2]),BETA,.0625)
    # Exact undamped oscillator has constant continuum energy.
    ag,wg,_=modes(32); g0,v0=exact(wg,0,0);g1,v1=exact(wg,0,T)
    e0=diagnostics(ag,g0,v0,wg)['energy'];e1=diagnostics(ag,g1,v1,wg)['energy']
    energy_check=abs(e1/e0-1);assert energy_check<1e-12
    checks.append(dict(test='undamped analytic energy conservation',w2=None,beta=0,time=T,relative_error=energy_check))
    sensitivities=[]
    def cont_q(speed=SPEED,sigma=SIGMA,amp=AMP,beta=BETA):
        ax,wx,_=modes(64,sigma=sigma,amp=amp,speed=speed);gx,vx=exact(wx,beta,T)
        return diagnostics(ax,gx,vx,wx)
    for key,val in [('speed',SPEED),('sigma',SIGMA),('amp',AMP),('beta',BETA)]:
        lo=cont_q(**{key:val*.99});hi=cont_q(**{key:val*1.01})
        sensitivities.append(dict(parameter=key,nominal=val,relative_perturbation=.01,q_minus=lo['q'],q_plus=hi['q'],q_half_range=abs(hi['q']-lo['q'])/2,energy_minus=lo['energy'],energy_plus=hi['energy'],energy_half_range=abs(hi['energy']-lo['energy'])/2))
    budget=[]
    def add(source,value,basis):budget.append(dict(source=source,absolute_q=value,basis=basis))
    add('space_N64',abs(semi['q']-reference['q']),'Exact-time 7-point FD vs continuum')
    for scheme in results:
        row=[r for r in temporal if r['scheme']==scheme][-1]
        add('time_'+scheme+'_512',row['abs_q_error'],'Against exact-time N64 semidiscrete solution')
        add('combined_'+scheme,abs(row['q']-reference['q']),'Direct fine numerical minus continuum; not sum of bounds')
    for s in sensitivities:add('input_'+s['parameter']+'_1pct',s['q_half_range'],'One-at-a-time +/-1% assumed scenario, not measured uncertainty')
    add('continuum_series_96_vs_128',truncation,'Absolute Q difference, truncation check only')
    add('model_form_omitted_shift',None,'Unidentified: advection closure and units require specification; no physical benchmark')
    add('physical_energy_scale',None,'Unidentified: no independently calibrated field-energy conversion')
    savecsv(out/'refinement.csv',spatial+temporal)
    savecsv(out/'error_budget.csv',budget)
    savecsv(out/'input_sensitivity.csv',sensitivities)
    summary=dict(parameters=dict(L_m=L,sigma_m=SIGMA,amplitude=AMP,cI_m_per_s=SPEED,beta_per_s=BETA,omega_rad_per_s=OMEGA,T_s=T),continuum=reference,semidiscrete_N64=semi,richardson={'grid':rich(spatial),**results},checks=checks,uniform_mode_at_paper_duration=dict(g=float(gu[0]),v=float(vu[0]),damping_ratio=BETA/(2*OMEGA)),series_check=truncation,versions=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,matplotlib=matplotlib.__version__))
    (out/'verification.json').write_text(json.dumps(summary,indent=2))
    fig,axs=plt.subplots(1,3,figsize=(14,4.1),layout='constrained')
    axs[0].loglog([r['spacing'] for r in spatial],[r['abs_q_error'] for r in spatial],'o-',label='exact-time FD')
    axs[0].set(xlabel='Grid spacing h (m)',ylabel='Absolute Q error',title='Spatial refinement')
    for scheme in results:
        rr=[r for r in temporal if r['scheme']==scheme]
        axs[1].loglog([r['spacing'] for r in rr],[r['abs_q_error'] for r in rr],'o-',label=scheme)
    axs[1].set(xlabel='Time step (s)',ylabel='Absolute Q error vs semidiscrete',title='Independent time refinement');axs[1].legend()
    hh=[r for r in history if r['scheme']=='appendix']
    axs[2].plot([r['t_s']*1e6 for r in hh],[r['q'] for r in hh],label='Appendix, N=64, 512 steps')
    axs[2].plot([r['t_s']*1e6 for r in hh],[r['exact_q'] for r in hh],'--',label='Continuum analytic')
    axs[2].set(xlabel='Time (microseconds)',ylabel='Initial-field projection Q',title='Analytic comparison');axs[2].legend(fontsize=8)
    for ax in axs:ax.grid(True,alpha=.25)
    fig.savefig(out/'convergence.png',dpi=180);plt.close(fig)
    print(json.dumps(summary,indent=2))

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,default=Path('results'))
    run(parser.parse_args().out)
