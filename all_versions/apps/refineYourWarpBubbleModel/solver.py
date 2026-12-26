"""Periodic zero-shift limit of Blackwell & Beardsley (2026), Appendix A.
NumPy Fourier diagonalisation of the second-order 7-point FD Laplacian.
Velocity-first Euler reproduces the appendix update, not the prose leapfrog.
"""
import json, os, csv, math
from pathlib import Path
import numpy as np

C=299792458.0
INTEGRATORS={
    'appendix': {'label':'Appendix A · velocity-first Euler','order':1,'description':'Explicit velocity damping followed by field drift; first-order baseline.'},
    'verlet': {'label':'Verlet · split damping','order':2,'description':'Exact damping half-steps around a velocity-Verlet step (Strang splitting).'},
    'leapfrog': {'label':'Leapfrog · centered damping','order':2,'description':'Centered displacement recurrence with centered damping, second-order Taylor startup, and synchronized centered velocity for energy.'},
    'rk2': {'label':'RK2 · implicit midpoint','order':2,'description':'Implicit midpoint Runge–Kutta, solved exactly per Fourier mode. A-stable for this linear damped-wave system; no CFL restriction, but accuracy still requires refinement.'}
}

def advance(g,v,w2,beta,dt,scheme,previous=None):
    """One modal step; leapfrog additionally returns the previous displacement."""
    if scheme=='verlet':
        vhalf=np.exp(-beta*dt/2)*v-.5*dt*w2*g
        gn=g+dt*vhalf
        vn=np.exp(-beta*dt/2)*(vhalf-.5*dt*w2*gn)
    elif scheme=='leapfrog':
        if previous is None:
            # Match g1=g0+dt*v0+dt²*a0/2 and solve recurrence for ghost g[-1].
            gn=g+dt*v-.5*dt*dt*(w2*g+beta*v)
        else:
            gn=((2-dt*dt*w2)*g-(1-beta*dt/2)*previous)/(1+beta*dt/2)
        # Central velocity at t[n+1], using the recurrence's next displacement.
        vn=((1-.5*dt*dt*w2)*gn-g)/(dt*(1+beta*dt/2))
    elif scheme=='rk2':
        # Cayley transform (I-dt*A/2)^(-1)(I+dt*A/2), A=[[0,1],[-w2,-beta]].
        den=1+beta*dt/2+w2*dt*dt/4
        gn=((1+beta*dt/2-w2*dt*dt/4)*g+dt*v)/den
        vn=(-dt*w2*g+(1-beta*dt/2-w2*dt*dt/4)*v)/den
    elif scheme=='appendix':
        vn=v+dt*(-w2*g-beta*v);gn=g+dt*vn
    else:
        raise ValueError('Unknown time integrator: '+str(scheme))
    return gn,vn,g

def oscillator(w2,beta,t):
    # Stable exact solution u(0)=1, v(0)=0, including over/critical damping.
    d=w2-beta*beta/4
    g=np.empty_like(d); v=np.empty_like(d)
    mask=d>1e-18
    om=np.sqrt(np.maximum(d,1e-30)); e=np.exp(-beta*t/2)
    g[mask]=e*(np.cos(om[mask]*t)+beta/(2*om[mask])*np.sin(om[mask]*t))
    v[mask]=-e*w2[mask]/om[mask]*np.sin(om[mask]*t)
    om=np.sqrt(np.maximum(-d,1e-30)); mask2=d < -1e-18
    rp=-beta/2+om[mask2]; rm=-beta/2-om[mask2]
    g[mask2]=(-rm*np.exp(rp*t)+rp*np.exp(rm*t))/(2*om[mask2])
    v[mask2]=w2[mask2]*(np.exp(rm*t)-np.exp(rp*t))/(2*om[mask2])
    critical=~(mask|mask2)
    g[critical]=e*(1+beta*t/2);v[critical]=-e*w2[critical]*t
    return g,v

def modes(n,L,sigma,amp,c,omega):
    k=2*np.pi*np.fft.fftfreq(n,d=L/n)
    k2=k[:,None,None]**2+k[None,:,None]**2+k[None,None,:]**2
    kd=4/(L/n)**2*np.sin(k*(L/n)/2)**2
    lam=kd[:,None,None]+kd[None,:,None]+kd[None,None,:]
    norm=np.exp(-.5*sigma**2*(2*np.pi*np.arange(-100,101)/L)**2).sum()**3
    a=amp*np.exp(-.5*sigma**2*k2)/norm
    return a,c*c*k2+omega*omega,c*c*lam+omega*omega,lam

def richardson(rows):
    rows=sorted(rows,key=lambda r:r['spacing'],reverse=True)
    if len(rows)<3:raise ValueError('Each study needs at least three distinct spacings.')
    h=np.array([r['spacing'] for r in rows]);q=np.array([r['q'] for r in rows]);
    ratios=h[:-1]/h[1:]
    if np.any(h<=0) or not np.allclose(ratios,ratios[0],rtol=.01) or ratios[0]<=1:raise ValueError('Use positive spacings with a constant refinement ratio (>1), within 1%.')
    d0=q[-3]-q[-2];d1=q[-2]-q[-1];ratio=float(ratios[-1])
    p=None;ext=None;estimate=None;gci=None
    status='Non-monotonic or unresolved: extrapolation withheld'
    if d0*d1>0 and abs(d1)>1e-14*max(1,float(np.max(np.abs(q)))):
        p=float(np.log(abs(d0/d1))/np.log(ratio))
        if 0<p<10:
            estimate=float(abs(d1)/(ratio**p-1));ext=float(q[-1]+(q[-1]-q[-2])/(ratio**p-1))
            gci=float(1.25*estimate/abs(q[-1])*100) if q[-1]!=0 else None
            status='Monotonic sequence; check asymptotic range'
        else:status='Non-asymptotic order: extrapolation withheld';p=None
    for row in rows:
        row['extrapolation_distance']=abs(row['q']-ext) if ext is not None else None
    return {'rows':rows,'p':p,'extrapolated':ext,'estimate':estimate,'gci_pct':gci,'status':status,'ratio':ratio}

def run(params,outdir,input_path=None):
    os.makedirs(outdir,exist_ok=True)
    L=float(params.get('domain',300));sigma=float(params.get('sigma',30));amp=float(params.get('amplitude',1e-7));beta=float(params.get('beta',300));omega=2*np.pi
    c=float(params.get('speed',.3))*C;T=float(params.get('duration',1))*1e-6;n0=int(params.get('grid',16));unc=float(params.get('uncertainty',1))/100
    nt0=int(params.get('steps',64));scheme=params.get('scheme','appendix')
    if not (100<=L<=1000 and 10<=sigma<=100 and 0<amp<=1 and 0<=beta<=10000 and .01*C<=c<=.5*C and .05e-6<=T<=3e-6 and n0 in (8,16) and nt0 in (32,64,128) and 0<=unc<=.2):raise ValueError('Parameters are outside the supported short-time verification range.')
    if sigma/(L/n0)<0.75:raise ValueError('The initial Gaussian is under-resolved: require sigma / coarse h >= 0.75. Increase sigma or reduce domain size.')
    N=n0*4;h=L/N
    if scheme not in INTEGRATORS:raise ValueError('Choose Appendix A, Verlet, Leapfrog, or RK2.')
    # Conservative highest-frequency bound, evaluated at the coarsest temporal step.
    dt=T/nt0;wmax2=12*c*c/h**2+omega**2
    stability=None if scheme=='rk2' else (dt*dt*wmax2+(2*beta*dt if scheme=='appendix' else 0))/4
    if stability is not None and stability>=1:raise ValueError(f'{INTEGRATORS[scheme]["label"]}: coarsest time step exceeds the 3D stability bound. Increase coarse steps or reduce duration / wave speed.')
    ar,wr,_,_=modes(96,L,sigma,amp,c,omega);weights=ar*ar;norm=float(weights.sum())
    gr,vr=oscillator(wr,beta,T);qref=float(np.sum(weights*gr)/norm)
    def q_cont(cv):
        g,_=oscillator((wr-omega**2)*(cv/c)**2+omega**2,beta,T)
        return float(np.sum(weights*g)/norm)
    input_spread=abs(q_cont(c*(1+unc))-q_cont(c*(1-unc)))/2
    spatial=[]
    for n in (n0,2*n0,4*n0):
        a,w,wd,lam=modes(n,L,sigma,amp,c,omega);g,v=oscillator(wd,beta,T);gc,_=oscillator(w,beta,T)
        q=float(np.sum(a*a*g)/np.sum(a*a))
        l2=float(np.sqrt(np.sum((a*(g-gc))**2)/np.sum(a*a)))
        spatial.append(dict(study='grid',spacing=L/n,q=q,n=n,steps=0,abs_error=abs(q-qref),l2_error=l2))
    a,w,wd,lam=modes(N,L,sigma,amp,c,omega);norm_f=float(np.sum(a*a));gsemi,vsemi=oscillator(wd,beta,T);qsemi=float(np.sum(a*a*gsemi)/norm_f)
    time_rows=[];history=None
    def integrate(steps,keep=False):
        dt=T/steps;g=np.ones_like(wd);v=np.zeros_like(wd);hist=[];previous=None
        def sample(t):
            gc,vc=oscillator(w,beta,t)
            eng=.5*L**3*float(np.sum(a*a*(v*v+wd*g*g)))
            eref=.5*L**3*float(np.sum(a*a*(vc*vc+w*gc*gc)))
            hist.append({'t_us':t*1e6,'q':float(np.sum(a*a*g)/norm_f),'exact':float(np.sum(a*a*gc)/norm_f),'energy':eng,'energy_exact':eref})
        if keep:sample(0)
        for i in range(steps):
            g,v,previous=advance(g,v,wd,beta,dt,scheme,previous)
            if keep and ((i+1)%max(1,steps//64)==0 or i+1==steps):sample((i+1)*dt)
        return g,v,hist
    for steps in (nt0,nt0*2,nt0*4):
        g,v,hist=integrate(steps,steps==nt0*4)
        q=float(np.sum(a*a*g)/norm_f)
        l2=float(np.sqrt(np.sum((a*(g-gsemi))**2)/norm_f))
        time_rows.append(dict(study='time',spacing=T/steps,q=q,n=N,steps=steps,abs_error=abs(q-qsemi),l2_error=l2))
        if hist:history=hist
    numeric=np.fft.fftshift(np.fft.ifftn(a*g*N**3).real)
    exact=np.fft.fftshift(np.fft.ifftn(a*oscillator(w,beta,T)[0]*N**3).real)
    coords=(np.arange(N)-N//2)*h
    built_grid=richardson(spatial);built_time=richardson(time_rows)
    budget=[{'source':'Spatial discretization','value':abs(qsemi-qref),'basis':'|Q_FD, exact-time − Q_continuum|'},
      {'source':'Time discretization','value':abs(time_rows[-1]['q']-qsemi),'basis':'|Q_fine-time − Q_FD, exact-time|'},
      {'source':'Combined numerical discrepancy','value':abs(time_rows[-1]['q']-qref),'basis':'|Q_fine − Q_continuum|; not sum of absolute errors'},
      {'source':'Wave-speed input sensitivity','value':input_spread,'basis':f'Half-range of exact Q at c_I ± {unc*100:g}%; scenario, not statistical uncertainty'},
      {'source':'Model-form / omitted shift coupling','value':None,'basis':'Not quantified: no independent physical reference or calibrated closure'}]
    studies={'grid':built_grid,'time':built_time};mode='reference'
    if not params.get('useDemoData',True):
        if not input_path:raise ValueError('Select a refinement file or use the built-in computed study.')
        with open(input_path,newline='') as f:
            reader=csv.DictReader(f)
            if not {'study','spacing','q'}.issubset(reader.fieldnames or []):raise ValueError('Required CSV columns: study,spacing,q. Optional: reference.')
            imported=list(reader)
        if not 3<=len(imported)<=200:raise ValueError('Supply 3–200 rows, at least three per study.')
        groups={}
        for r in imported:
            study=r['study'].strip()
            if not study:raise ValueError('Study names cannot be empty.')
            spacing=float(r['spacing']);val=float(r['q']);ref=float(r['reference']) if r.get('reference','').strip() else None
            if not np.isfinite(spacing) or not np.isfinite(val) or (ref is not None and not np.isfinite(ref)):raise ValueError('All numeric values must be finite.')
            groups.setdefault(study,[]).append({'study':study,'spacing':spacing,'q':val,'abs_error':abs(val-ref) if ref is not None else None,'l2_error':None})
        studies={name:richardson(rows) for name,rows in groups.items()};mode='imported';budget=[]
        for name,study in studies.items():
            budget.append({'source':name+' Richardson estimate','value':study['estimate'],'basis':'Last three levels; assumes identical physical inputs and asymptotic convergence'})
        budget.append({'source':'Input and model-form errors','value':None,'basis':'Not identifiable from a refinement sequence alone'})
    result={'mode':mode,'params':params,'studies':studies,'budget':budget,'qref':qref,'qfine':time_rows[-1]['q'],'qsemi':qsemi,'stability':stability,'history':history if mode=='reference' else [],'coords':coords.tolist() if mode=='reference' else [],'slice':(numeric[:,:,N//2]/amp).T.tolist() if mode=='reference' else [],'exact_slice':(exact[:,:,N//2]/amp).T.tolist() if mode=='reference' else [],'gridN':N,'damping_ratio':beta/(2*omega),'published_displacement':5*C*.0625,'duration_us':T*1e6,'scheme':scheme,'scheme_label':INTEGRATORS[scheme]['label'],'expected_time_order':INTEGRATORS[scheme]['order'],'integrator_description':INTEGRATORS[scheme]['description']}
    with open(Path(outdir)/'results.json','w') as f:json.dump(result,f,allow_nan=False)
    rows=[r for s in studies.values() for r in s['rows']]
    with open(Path(outdir)/'refinement.csv','w',newline='') as f:
        fields=['study','spacing','q','abs_error','l2_error','extrapolation_distance','n','steps'];writer=csv.DictWriter(f,fields,extrasaction='ignore');writer.writeheader();writer.writerows(rows)
    with open(Path(outdir)/'error_budget.csv','w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=['source','value','basis']);writer.writeheader();writer.writerows(budget)
    with open(Path(outdir)/'study_summary.md','w') as f:
        f.write('# Warp-bubble refinement study\n\nSource: Blackwell & Beardsley (2026), DOI 10.5281/zenodo.20028584, Appendix A.\n\n')
        f.write('This is a zero-shift periodic damped-wave verification case, not a reproduction of the published long run, a GR solution, or physical validation.\n\n')
        f.write('Q = initial-field projection <I(t),I(0)> / <I(0),I(0)>. All tabulated Q errors are absolute dimensionless differences. Field L2 errors are normalized by initial field norm. Imported Q may use any consistent units; its meaning is supplied by the user.\n\n')
        for name,s in studies.items():f.write(f"## {name}\n\np={s['p']}; extrapolated Q={s['extrapolated']}; fine estimate={s['estimate']}; GCI (%)={s['gci_pct']}. {s['status']}.\n\n")
        f.write('## Time integration\n\n'+INTEGRATORS[scheme]['label']+'. Expected order: '+str(INTEGRATORS[scheme]['order'])+'. '+INTEGRATORS[scheme]['description']+'\n\n')
        f.write('The stability utilization applies to the coarsest time step and the highest supported mesh frequency. RK2 uses implicit midpoint, not explicit midpoint/Heun: explicit RK2 has no nonzero stable interval for undamped imaginary eigenvalues.\n\n')
        f.write('## Settings\n\n```json\n'+json.dumps(params,indent=2)+'\n```\n\n')
        f.write('## Limits\n\nAppendix uses velocity-first Euler, not the claimed leapfrog; its advection gradient is centered, not the claimed upwind scheme. Periodic coordinates here exclude the duplicated endpoint. Initial data are a centered periodized Gaussian (not the truncated off-center published initial condition). The advection/shift coupling and prescribed 5c trajectory are excluded from the field solver. Energy uses the positive semidiscrete quadratic functional and has no independently calibrated SI energy scale. beta=300 s^-1 is overdamped for the uniform omega=2pi rad/s mode; 2pi rad/s = 1 Hz. Published energy/power values are not used as calibration. Richardson uses the last three levels and is withheld for non-monotonic or unresolved sequences. GCI uses safety factor 1.25, not a confidence interval.\n')
    return result
