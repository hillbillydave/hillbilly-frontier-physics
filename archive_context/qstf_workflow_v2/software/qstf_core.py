"""Validated numerical contract. Time arguments are elapsed seconds.

This is a residual-weighted statistic, not physical time dilation.
"""
import numpy as np
from scipy.special import expit

def scalar(x,name,minimum=0.,strict=False):
    a=np.asarray(x)
    if a.ndim or a.dtype.kind not in 'iuf' or not np.isfinite(a):raise ValueError(name+' must be a finite real numeric scalar')
    v=float(a)
    if v<minimum or (strict and v==minimum):raise ValueError(name+' outside allowed range')
    return v

def vector(x,name,nonnegative=False):
    a=np.asarray(x,dtype=float)
    if a.ndim!=1 or not np.isfinite(a).all() or (nonnegative and np.any(a<0)):
        raise ValueError(name+' must be a finite valid vector')
    return a

def weight(s,*,reference=1e-6,added_boost=0.,threshold=1e-6,width=.2e-6,floor=1e-12):
    s=np.asarray(s,dtype=float)
    if not np.isfinite(s).all() or np.any(s<0):raise ValueError('invalid S')
    ref=scalar(reference,'reference',strict=True);a=scalar(added_boost,'added_boost')
    quiet=scalar(threshold,'threshold');w=scalar(width,'width',strict=True)
    eps=scalar(floor,'floor',strict=True);safe=np.maximum(s,eps)
    with np.errstate(over='ignore',divide='ignore',invalid='ignore'):
        result=ref/safe*(1+a*expit((quiet-safe)/w))
    if not np.isfinite(result).all():raise ValueError('nonfinite output weight')
    return result

def smooth(t,absolute_residual_s,halfwidth_s):
    t=vector(t,'time');r=vector(absolute_residual_s,'absolute residual',True)
    h=scalar(halfwidth_s,'halfwidth_s',strict=True)
    if len(t)<2 or r.shape!=t.shape or np.any(np.diff(t)<0):raise ValueError('sorted matching arrays with >=2 rows required')
    out=np.empty(t.size)
    for i,ti in enumerate(t):
        lo=np.searchsorted(t,ti-h,'left');hi=np.searchsorted(t,ti+h,'right')
        phase=np.clip((t[lo:hi]-ti)/h,-1,1)
        w=.5*(1+np.cos(np.pi*phase))
        out[i]=np.dot(w,r[lo:hi])/w.sum()
    if not np.isfinite(out).all():raise ValueError('nonfinite smoothed output')
    return out

def summarize(t,s,*,max_gap_s=90*86400.,**kw):
    t=vector(t,'time');s=vector(s,'S',True)
    gap_limit=scalar(max_gap_s,'max_gap_s',strict=True)
    if len(t)<2 or s.shape!=t.shape:raise ValueError('matching arrays with >=2 rows required')
    order=np.argsort(t,kind='stable');t=t[order];s=s[order]
    unique,first,inverse=np.unique(t,return_index=True,return_inverse=True)
    if not np.allclose(s,s[first][inverse],rtol=1e-12,atol=0):raise ValueError('conflicting duplicate-time S values')
    t=unique;s=s[first]
    if len(t)<2:raise ValueError('zero observation span')
    f=weight(s,**kw);gaps=np.diff(t);contrib=.5*(f[:-1]+f[1:])*gaps
    span=float(t[-1]-t[0]);duration=float(contrib.sum());keep=gaps<=gap_limit
    supported=float(gaps[keep].sum());partial=float(contrib[keep].sum())
    values={'ratio':duration/span,'T_Q_s':duration,'span_s':span,'support_s':supported,
       'ratio_on_support':partial/supported if supported else None,
       'support_ratio_fullspan':partial/span,'max_gap_s':float(gaps.max()),
       'gap_fraction':float(gaps[~keep].sum()/span),'intervals_excluded':int((~keep).sum()),
       'unique_times':len(t),'smoothed_min_s':float(s.min()),
       'floor_fraction':float(np.mean(s<kw.get('floor',1e-12)))}
    if any(isinstance(v,float) and not np.isfinite(v) for v in values.values()):raise ValueError('nonfinite summary')
    return values
