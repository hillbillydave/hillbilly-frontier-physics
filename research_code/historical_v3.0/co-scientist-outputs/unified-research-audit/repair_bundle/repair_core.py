"""Checked numerical components for a proposed ODIM/QSTF consolidation.

All functions are import-safe. This is a descriptive diagnostic/simulation core,
not a physical clock, gravity solver, material predictor or hardware controller.
"""
import numpy as np
from scipy.special import expit
from scipy.optimize import brentq
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve


def finite_scalar(value, name, minimum=None, strict=False):
    a=np.asarray(value)
    if a.ndim!=0 or not np.isfinite(a):
        raise ValueError(name+' must be a finite scalar')
    x=float(a)
    if minimum is not None and (x<=minimum if strict else x<minimum):
        raise ValueError(name+' outside its allowed range')
    return x


def vector(value,name,nonnegative=False):
    a=np.asarray(value,dtype=float)
    if a.ndim!=1 or not np.isfinite(a).all() or (nonnegative and np.any(a<0)):
        raise ValueError(name+' must be a finite valid one-dimensional vector')
    return a


def quiet_weight(s,reference=1e-6,added_boost=0.,threshold=1e-6,width=2e-7,floor=1e-12):
    s=np.asarray(s,dtype=float)
    if not np.isfinite(s).all() or np.any(s<0):raise ValueError('invalid residual magnitude')
    ref=finite_scalar(reference,'reference',0,True)
    a=finite_scalar(added_boost,'added_boost',0)
    q=finite_scalar(threshold,'threshold',0)
    w=finite_scalar(width,'width',0,True)
    eps=finite_scalar(floor,'floor',0,True)
    safe=np.maximum(s,eps)
    result=ref/safe*(1+a*expit((q-safe)/w))
    if not np.isfinite(result).all():raise ValueError('nonfinite weight')
    return result


def smooth_time_hann(times,absolute_residuals,halfwidth):
    t=vector(times,'times');r=vector(absolute_residuals,'residual magnitude',True)
    h=finite_scalar(halfwidth,'halfwidth',0,True)
    if t.size!=r.size or t.size<2:raise ValueError('length mismatch or insufficient samples')
    if np.any(np.diff(t)<0):raise ValueError('smoother requires sorted times')
    out=np.empty(t.size)
    for i,ti in enumerate(t):
        lo=np.searchsorted(t,ti-h,'left');hi=np.searchsorted(t,ti+h,'right')
        weights=.5*(1+np.cos(np.pi*(t[lo:hi]-ti)/h))
        out[i]=np.dot(weights,r[lo:hi])/weights.sum()
    return out


def integrate_quiet(times,smoothed,*,max_gap=None,**weight_parameters):
    """Trapezoid of sampled weights; reject conflicting equal-time S values.

    Time arguments are elapsed seconds. max_gap excludes longer intervals but
    never silently changes the full-span denominator.
    """
    t=vector(times,'times');s=vector(smoothed,'smoothed',True)
    if t.size!=s.size or t.size<2:raise ValueError('length mismatch or insufficient samples')
    order=np.argsort(t,kind='stable');t=t[order];s=s[order]
    unique,first,inverse=np.unique(t,return_index=True,return_inverse=True)
    if not np.allclose(s,s[first][inverse],rtol=1e-12,atol=0):
        raise ValueError('conflicting duplicate-time values')
    t=unique;s=s[first]
    if t.size<2:raise ValueError('zero observation span')
    gap=np.diff(t)
    keep=np.ones(gap.size,dtype=bool) if max_gap is None else gap<=finite_scalar(max_gap,'max_gap',0,True)
    weights=quiet_weight(s,**weight_parameters)
    duration=float(np.sum(.5*(weights[:-1]+weights[1:])*gap*keep))
    support=float(np.sum(gap*keep));span=float(t[-1]-t[0])
    return {'weighted_duration':duration,'span':span,'support':support,
            'full_span_ratio':duration/span,'support_ratio':duration/support if support>0 else None}


def superconducting_map(doping,strain,pressure_gpa,disorder):
    x=finite_scalar(doping,'doping');s=finite_scalar(strain,'strain')
    p=finite_scalar(pressure_gpa,'pressure');d=finite_scalar(disorder,'disorder')
    loss=4.2*d-2.4*x;coherence=15*x+.032*p-1.2*d
    unused_I=42*s+.025*p;A=3.8*x+.95*s-.55*d
    ce=coherence*(1+.35*A)
    tc=max(195+245*A+38*A*A+28*A*ce-20*loss,0.)
    jc=max(4.5e6*(1.35*ce-.38*loss)+9.5e6*A*ce,0.)
    return {'L':loss,'C':coherence,'unused_I':unused_I,'A':A,'Ceff':ce,'Tc':tc,'Jc':jc}


def inverse_superconducting_map(tc,jc,loss=0.):
    """Solve two phenomenological equations at fixed L, not material physics.

    Only the nonnegative-A branch is requested. There need not be a solution.
    """
    tc=finite_scalar(tc,'target Tc',0,True);jc=finite_scalar(jc,'target Jc',0,True)
    loss=finite_scalar(loss,'L')
    def ce(a):return (jc+1.71e6*loss)/(6.075e6+9.5e6*a)
    def equation(a):return 195+245*a+38*a*a+28*a*ce(a)-20*loss-tc
    if equation(0)>0:raise ValueError('no root on the requested nonnegative branch')
    upper=1.
    while equation(upper)<0:
        upper*=2
        if upper>1e6:raise ValueError('root not bracketed')
    a=brentq(equation,0,upper,xtol=1e-14)
    return {'A':a,'Ceff':ce(a),'C':ce(a)/(1+.35*a),'L':loss}


def radial_fv_system(n=100,rmax=30.,kappa=.15,restoring=.37,source=None,outer=1.):
    """Cell-centered conservative radial operator: origin no flux, outer Dirichlet.

    M is exact shell-volume/4pi; K uses shared face fluxes. Energy is
    .5*u.T@H@u - b.T@u + an irrelevant constant. Units are declared model units.
    """
    if not isinstance(n,(int,np.integer)) or n<3:raise ValueError('n must be an integer >=3')
    rmax=finite_scalar(rmax,'rmax',0,True);kap=finite_scalar(kappa,'kappa',0,True)
    restoring=finite_scalar(restoring,'restoring',0,True);outer=finite_scalar(outer,'outer')
    h=rmax/n;faces=np.linspace(0,rmax,n+1);r=(faces[:-1]+faces[1:])/2
    mass=(faces[1:]**3-faces[:-1]**3)/3
    conductance=faces[1:-1]**2/h
    diagonal=np.zeros(n);diagonal[:-1]+=conductance;diagonal[1:]+=conductance
    boundary=2*rmax*rmax/h;diagonal[-1]+=boundary
    K=diags([-conductance,diagonal,-conductance],[-1,0,1],format='csc')
    H=kap*K+diags(restoring*mass,format='csc')
    src=np.full(n,restoring) if source is None else vector(source(r) if callable(source) else source,'source')
    if src.size!=n:raise ValueError('source size mismatch')
    b=mass*src;b[-1]+=kap*boundary*outer
    return r,mass,H,b


def relax_observer(n=100,rmax=30.,dt=.05,steps=100,observer=None,lam=.25,beta=.12,kappa=.15):
    dt=finite_scalar(dt,'dt',0,True)
    if not isinstance(steps,(int,np.integer)) or steps<1:raise ValueError('positive integer steps required')
    lam=finite_scalar(lam,'lam',0,True);beta=finite_scalar(beta,'beta',0)
    observer=(lambda r:1+.05*np.exp(-r*r/72)) if observer is None else observer
    r,mass,H,b=radial_fv_system(n,rmax,kappa,lam+beta,lambda r:lam+beta*observer(r))
    u=1+.025*np.exp(-r*r/32)
    def energy(x):return float(.5*x@(H@x)-b@x)
    energies=[energy(u)];matrix=diags(mass,format='csc')+dt*H
    for _ in range(steps):
        u=spsolve(matrix,mass*u+dt*b);energies.append(energy(u))
    residual=H@u-b
    return {'r':r,'field':u,'energy':np.array(energies),'weighted_residual_norm':float(np.sqrt(np.sum(residual**2/mass)))}


def part3_appendix_reconstruction(name):
    """Numerical transcription of Part III pp.12-16, excluding plot code.

    Retains the published double-centered derivative, boundary copying,
    clipping, sample interval and early-exit condition. Not the repaired solver.
    """
    r=np.linspace(0,30,250);dr=r[1]-r[0];safe=np.maximum(r,.5*dr)
    def D(a):
        out=np.zeros_like(a);out[1:-1]=(a[2:]-a[:-2])/(2*dr)
        out[0]=(a[1]-a[0])/dr;out[-1]=(a[-1]-a[-2])/dr
        return out
    def L(a):return D(safe**2*D(a))/np.maximum(safe**2,1e-12)
    observers={'Gaussian':1+.05*np.exp(-r*r/72),'PowerLaw':1+.08/(1+r*r),
               'Exponential':1+.06*np.exp(-r/8),'Flat':np.ones_like(r)}
    if name not in observers:raise ValueError('unknown observer')
    O=observers[name];eps=.025*np.exp(-r*r/32);f=1+eps;E=1-.30*eps
    logs=[];updates=0
    for i in range(5001):
        if i%200==0:
            density=(.125*(f-1)**2+.06*(f-O)**2+.075*D(f)**2+.05*D(E)**2+.1*(E-1)**2)*r*r
            energy=float(np.sum(.5*(density[1:]+density[:-1])*np.diff(r)))
            mask=(r>=10)&(r<=25)
            c1,c0=np.polynomial.polynomial.polyfit(r[mask],(f*r)[mask],1)
            logs.append({'time':i*.001,'C0':float(c0),'C1':float(c1),'energy':energy,
                         'maxdev':float(np.max(np.abs(f-1))),'minE':float(np.min(E))})
        if i>1500 and logs[-1]['maxdev']<.015 and logs[-1]['minE']>.9:break
        fc=f.copy();ec=E.copy();fc[0]=fc[1];ec[0]=ec[1];fc[-1]=ec[-1]=1
        np.clip(ec,.001,10,out=ec)
        f=f+.001*(-.25*(fc-1)-.12*(fc-O)+.15*L(fc))
        E=E+.001*(-.20*(ec-1)+.10*L(ec))
        np.clip(E,.001,10,out=E);f[-1]=E[-1]=1;updates+=1
    return {'observer':name,'field_final_time':updates*.001,'last_logged':logs[-1],
            'max_sampled_energy_increment':float(np.max(np.diff([v['energy'] for v in logs]))),'log':logs}
