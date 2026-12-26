"""Numerically corrected ODIM feature geometry; no physical-time or causal claim.

Reference units: x dimensionless, q in GeV^2, sigma in mb/GeV. Derived
features retain the original numerical conventions for comparability.
The default surface path interpolates U=(x,q,sigma), then rebuilds F(U).
It is an analyst-selected path through bins, NOT an event history.
"""
from dataclasses import dataclass
from pathlib import Path
import json
import heapq
import hashlib
import warnings
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad, IntegrationWarning
from scipy.optimize import minimize
from scipy.spatial.distance import cdist
from scipy.sparse.csgraph import shortest_path

FEATURES = ('x','Q2','sigma','curvature','projection_capacity','collapse_metric')
COMMIT = '17d42ab6bdc7b8f73e602de9b0ddccfebcb70652'


def finite_array(value, last_dim=None):
    arr = np.asarray(value, dtype=float)
    if arr.ndim == 0 or not np.all(np.isfinite(arr)):
        raise ValueError('Expected a finite array, not scalars or NaNs/infinities')
    if last_dim is not None and arr.shape[-1] != last_dim:
        raise ValueError(f'Expected final dimension {last_dim}')
    return arr


def validate_u(U):
    U = finite_array(U, 3)
    if np.any(U[..., :2] <= 0) or np.any(U[..., 2] < 0):
        raise ValueError('x and q must be positive; sigma must be nonnegative')
    return U


def features(U, x_offset=1e-12):
    U = validate_u(U)
    if not np.isfinite(x_offset) or x_offset <= 0:
        raise ValueError('x_offset must be positive and finite')
    x,q,sigma = np.moveaxis(U,-1,0)
    k = np.log1p(q)/(x+x_offset)
    p = k*sigma/(1+q)
    return np.stack([x,q,sigma,k,p,p/1e5],axis=-1)


def jacobian(U, x_offset=1e-12):
    """Exact dF/d(x,q,sigma); vectorized over any leading dimensions."""
    U = validate_u(U)
    X = features(U,x_offset)
    x,q,sigma = np.moveaxis(U,-1,0)
    k,p = X[...,3],X[...,4]
    J = np.zeros(U.shape[:-1]+(6,3))
    J[...,:3,:] = np.eye(3)
    dkx = -k/(x+x_offset)
    dkq = 1/((1+q)*(x+x_offset))
    J[...,3,0] = dkx; J[...,3,1] = dkq
    J[...,4,0] = dkx*sigma/(1+q)
    J[...,4,1] = sigma*(dkq/(1+q)-k/(1+q)**2)
    J[...,4,2] = k/(1+q)
    J[...,5,:] = J[...,4,:]/1e5
    return J


@dataclass(frozen=True)
class Metric:
    coefficients: tuple
    inverse_square: tuple
    epsilon: tuple = (1e-12,)*6
    name: str = 'custom'

    def __post_init__(self):
        a = finite_array(self.coefficients)
        e = finite_array(self.epsilon)
        mask = np.asarray(self.inverse_square)
        if a.shape!=(6,) or e.shape!=(6,) or mask.shape!=(6,):
            raise ValueError('Metric requires six coefficients, masks and regulators')
        if np.any(a<0) or np.any(e<=0):
            raise ValueError('Coefficients must be nonnegative; regulators positive')
        if mask.dtype != np.bool_:
            raise ValueError('inverse_square must contain booleans')

    @property
    def positive_definite(self):
        return all(v>0 for v in self.coefficients)

    def weights(self,X):
        X=finite_array(X,6)
        a=np.asarray(self.coefficients); e=np.asarray(self.epsilon)
        mask=np.asarray(self.inverse_square)
        return a / np.where(mask,X*X+e,1.)

    def transform(self,X):
        if not self.positive_definite:
            raise ValueError('Exact ambient metric transform requires strictly positive weights')
        X=finite_array(X,6); a=np.asarray(self.coefficients); e=np.asarray(self.epsilon)
        mask=np.asarray(self.inverse_square)
        return np.sqrt(a)*np.where(mask,np.arcsinh(X/np.sqrt(e)),X)

    def inverse_transform(self,Z):
        if not self.positive_definite:
            raise ValueError('Inverse transform requires strictly positive weights')
        Z=finite_array(Z,6)/np.sqrt(np.asarray(self.coefficients))
        mask=np.asarray(self.inverse_square)
        # Mask before sinh to avoid overflow on untransformed coordinates.
        out=Z.copy()
        out[...,mask]=np.sqrt(np.asarray(self.epsilon)[mask])*np.sinh(Z[...,mask])
        return out

    def scaled(self,c):
        if not np.isfinite(c) or c<=0:
            raise ValueError('Metric scale must be positive and finite')
        return Metric(tuple(c*np.asarray(self.coefficients)),self.inverse_square,self.epsilon,self.name+'_scaled')

    def change_units(self,scales):
        """Y_i=scales_i X_i; transforms BOTH constant weights and epsilon."""
        scales=finite_array(scales)
        if scales.shape!=(6,) or np.any(scales<=0):
            raise ValueError('Six finite positive unit scales required')
        mask=np.asarray(self.inverse_square)
        coeff=np.asarray(self.coefficients)/np.where(mask,1.,scales**2)
        return Metric(tuple(coeff),self.inverse_square,tuple(np.asarray(self.epsilon)*scales**2),self.name+'_units')


def observers(o2_a=20.,o2_b=10.):
    return {
      'O1':Metric((1.,1.,1.,10.,5.,1.),(True,)*6,name='O1'),
      'O2':Metric((o2_a,o2_b,1.,.1,.1,.1),(True,True,False,False,False,False),name='O2'),
      'O3':Metric((.1,.1,20.,1.,1.,15.),(False,False,True,False,False,True),name='O3')}


def yield_metric():
    return Metric((0.,0.,20.,0.,0.,10.),(False,False,True,False,False,True),name='yield_seminorm')


def legacy_cumulative(X,metric):
    """Original LEFT-ENDPOINT functional, retained for comparison only."""
    X=finite_array(X,6)
    if X.ndim!=2 or len(X)==0: raise ValueError('Nonempty feature matrix required')
    d=np.diff(X,axis=0)
    return np.r_[0,np.cumsum(np.sqrt(np.sum(d*d*metric.weights(X[:-1]),axis=-1)))]


def ambient_distances(X,metric):
    return cdist(metric.transform(X),metric.transform(X))


def induced_speed(U,V,metric,x_offset=1e-12):
    U=validate_u(U); V=finite_array(V,3)
    dF=np.einsum('...ij,...j->...i',jacobian(U,x_offset),V)
    return np.sqrt(np.sum(metric.weights(features(U,x_offset))*dF*dF,axis=-1))


def induced_segment(a,b,metric,rtol=1e-9,atol=1e-9):
    a=validate_u(a); b=validate_u(b)
    if a.shape!=(3,) or b.shape!=(3,): raise ValueError('Two three-vectors required')
    if rtol<=0 or atol<=0: raise ValueError('Positive quadrature tolerances required')
    v=b-a
    if np.all(v==0): return 0.,0.
    with warnings.catch_warnings():
        warnings.simplefilter('error',IntegrationWarning)
        value,error=quad(lambda t:float(induced_speed(a+t*v,v,metric)),0.,1.,
                         epsabs=atol,epsrel=rtol,limit=200)
    return float(value),float(error)


def induced_cumulative(U,metric,rtol=1e-9,atol=1e-9):
    U=validate_u(U)
    if U.ndim!=2 or len(U)==0: raise ValueError('Nonempty U matrix required')
    vals=[induced_segment(a,b,metric,rtol,atol) for a,b in zip(U[:-1],U[1:])]
    return np.r_[0,np.cumsum([v[0] for v in vals])],float(sum(v[1] for v in vals))


def gauss_cumulative(U,metric,nodes=128):
    """Fast fixed-order quadrature; caller must compare orders for convergence.
    Supports (..., n_rows, 3), including uncertainty replicas.
    """
    U=validate_u(U)
    if U.ndim<2 or U.shape[-2]<1: raise ValueError('At least one path row required')
    if not isinstance(nodes,int) or nodes<2: raise ValueError('nodes must be integer >=2')
    z,w=leggauss(nodes); t=(z+1)/2; w=w/2
    a=U[...,:-1,:]; v=U[...,1:,:]-a
    points=a[...,None,:]+v[...,None,:]*t[:,None]
    speeds=induced_speed(points,np.broadcast_to(v[...,None,:],points.shape),metric)
    lengths=np.sum(speeds*w,axis=-1)
    zeros=np.zeros(U.shape[:-2]+(1,))
    return np.concatenate([zeros,np.cumsum(lengths,axis=-1)],axis=-1)


def turning_angles(U,metric):
    """Angles of one-sided surface tangents; undefined entries are NaN."""
    U=validate_u(U)
    if U.ndim!=2: raise ValueError('U matrix required')
    out=np.full(len(U),np.nan)
    for k in range(1,len(U)-1):
        J=jacobian(U[k]); vm=J@(U[k]-U[k-1]); vp=J@(U[k+1]-U[k])
        w=metric.weights(features(U[k])); nm=np.sqrt(np.dot(w,vm*vm)); np_=np.sqrt(np.dot(w,vp*vp))
        if nm>0 and np_>0:
            out[k]=np.arccos(np.clip(np.dot(w,vm*vp)/(nm*np_),-1,1))
    return out


def second_difference(T,grid):
    T=finite_array(T); grid=finite_array(grid)
    if T.ndim!=1 or grid.shape!=T.shape or len(T)<3 or np.any(np.diff(grid)<=0):
        raise ValueError('Matching 1D arrays, at least 3 points, increasing grid required')
    hm=np.diff(grid)[:-1]; hp=np.diff(grid)[1:]
    return 2/(hm+hp)*(np.diff(T)[1:]/hp-np.diff(T)[:-1]/hm)


def disagreement_mask(a,b,fraction=.5,zero_tol=1e-12):
    a=finite_array(a); b=finite_array(b)
    if a.shape!=b.shape or a.ndim!=1 or len(a)==0: raise ValueError('Matching nonempty time series required')
    if not np.isfinite(fraction) or not 0<fraction<=1 or not np.isfinite(zero_tol) or zero_tol<0:
        raise ValueError('fraction in (0,1], zero_tol nonnegative')
    d=np.abs(a-b); maximum=d.max()
    return np.zeros(d.shape,dtype=bool) if maximum<=zero_tol else d>=fraction*maximum


def index_yield_integral(sigma,grid):
    sigma=finite_array(sigma); grid=finite_array(grid)
    if sigma.ndim!=1 or grid.shape!=sigma.shape or np.any(np.diff(grid)<=0) or np.any(sigma<0):
        raise ValueError('Nonnegative yields and an explicitly increasing grid required')
    return np.r_[0,np.cumsum((sigma[1:]+sigma[:-1])/2*np.diff(grid))]


def binned_cross_section(rows):
    """Integral over the UNION of published bins; not a physical clock.
    The input normalization is unchanged (including D0/anti-D0 average).
    Overlapping bins raise rather than silently double counting.
    """
    if not rows: raise ValueError('At least one bin required')
    values=[]; areas=[]
    for i,r in enumerate(rows):
        vals=np.array([r[k] for k in ('pt_low','pt_high','y_low','y_high','sigma')],dtype=float)
        if not np.all(np.isfinite(vals)) or vals[1]<=vals[0] or vals[3]<=vals[2] or vals[4]<0:
            raise ValueError('Invalid bin or cross section')
        for s in rows[:i]:
            if min(r['pt_high'],s['pt_high'])>max(r['pt_low'],s['pt_low']) and min(r['y_high'],s['y_high'])>max(r['y_low'],s['y_low']):
                raise ValueError('Overlapping bins would double count')
        areas.append((r['pt_high']-r['pt_low'])*(r['y_high']-r['y_low']))
        values.append(r['sigma'])
    return float(np.dot(areas,values)),np.asarray(areas)


def merge_bins(*datasets):
    """Set union by bin identity. Exact duplicate values/errors removed;
    conflicting estimates rejected (no unsupported statistical averaging).
    Output canonical bin order; this changes no cross-section integral.
    """
    merged={}
    for dataset in datasets:
        for r in dataset:
            key=tuple(r[k] for k in ('pt_low','pt_high','y_low','y_high'))
            if key in merged:
                for field in ('sigma','stat','syst'):
                    if not np.isclose(merged[key][field],r[field],rtol=1e-12,atol=0):
                        raise ValueError('Conflicting duplicate bin; covariance/combination model needed')
            else: merged[key]=dict(r)
    rows=[merged[k] for k in sorted(merged)]
    binned_cross_section(rows)
    return rows


def graph_surface_path(U,metric,start=0,end=None):
    """Shortest path in complete UNDIRECTED graph with feasible surface edges.
    Every edge is F((1-t)Ua+tUb); graph path is an upper bound, not a
    globally minimizing continuous surface geodesic.
    """
    U=validate_u(U); n=len(U)
    if U.ndim!=2 or n<2: raise ValueError('At least two U rows required')
    end=n-1 if end is None else end
    W=np.zeros((n,n))
    for i in range(n):
        for j in range(i+1,n): W[i,j]=W[j,i]=induced_segment(U[i],U[j],metric)[0]
    if not (0<=start<n and 0<=end<n): raise ValueError('Endpoint index out of range')
    # Explicit adjacency preserves genuine zero-length duplicate edges.
    dist=np.full(n,np.inf); pred=np.full(n,-1,dtype=int); dist[start]=0.
    queue=[(0.,start)]
    while queue:
        value,i=heapq.heappop(queue)
        if value>dist[i]: continue
        if i==end: break
        for j in range(n):
            if j==i: continue
            new=value+W[i,j]
            if new<dist[j]:
                dist[j]=new; pred[j]=i; heapq.heappush(queue,(new,j))
    if not np.isfinite(dist[end]): raise ValueError('Disconnected graph')
    path=[end]
    while path[-1]!=start:
        prev=int(pred[path[-1]])
        if prev<0: raise ValueError('Cannot reconstruct path')
        path.append(prev)
    return list(reversed(path)),float(dist[end]),W


def classical_mds(D,dimensions=2):
    D=finite_array(D)
    if D.ndim!=2 or D.shape[0]!=D.shape[1] or np.any(D<0) or not np.allclose(D,D.T) or not np.allclose(np.diag(D),0):
        raise ValueError('Symmetric nonnegative distance matrix with zero diagonal required')
    n=len(D); H=np.eye(n)-np.ones((n,n))/n
    vals,vecs=np.linalg.eigh(-.5*H@(D*D)@H)
    order=np.argsort(vals)[::-1]; vals=vals[order]; vecs=vecs[:,order]
    Y=vecs[:,:dimensions]*np.sqrt(np.maximum(vals[:dimensions],0))
    fitted=cdist(Y,Y); denom=np.sum(D*D)
    stress=float(np.sqrt(np.sum((D-fitted)**2)/denom)) if denom else 0.
    return Y,stress,vals


def surface_candidate(a,b,metric,elements=4,nodes=32,initial='log',maxiter=300):
    """Experimental local finite-element energy minimizer in log(U).
    Domain is the endpoint log-coordinate box, an EXPLICIT modeling choice.
    Never certifies a global geodesic. Returns diagnostics even on failure.
    """
    a=validate_u(a); b=validate_u(b)
    if np.any(a<=0) or np.any(b<=0): raise ValueError('Candidate solver requires positive endpoints')
    if not isinstance(elements,int) or elements<2: raise ValueError('At least two elements required')
    if initial not in ('log','linear'): raise ValueError('initial must be log or linear')
    va,vb=np.log(a),np.log(b); t=np.linspace(0,1,elements+1)[:,None]
    initial_v=(1-t)*va+t*vb if initial=='log' else np.log((1-t)*a+t*b)
    lo=np.minimum(va,vb); hi=np.maximum(va,vb)
    z,w=leggauss(nodes); tt=(z+1)/2; ww=w/2
    norm=max(np.linalg.norm(metric.transform(features(a))-metric.transform(features(b)))**2,1.)
    def eval_path(flat,energy=True):
        V=np.vstack([va,np.reshape(flat,(elements-1,3)),vb]); dv=np.diff(V,axis=0)
        Q=np.exp(V[:-1,None,:]+dv[:,None,:]*tt[:,None])
        speed=induced_speed(Q,Q*dv[:,None,:],metric)
        return float(.5*elements*np.sum(speed*speed*ww)/norm if energy else np.sum(speed*ww))
    solution=minimize(eval_path,initial_v[1:-1].ravel(),method='L-BFGS-B',
                      bounds=list(zip(np.tile(lo,elements-1),np.tile(hi,elements-1))),
                      options={'maxiter':maxiter,'ftol':1e-12,'gtol':1e-7})
    return {'elements':elements,'initial':initial,'success':bool(solution.success),
            'message':str(solution.message),'iterations':int(solution.nit),
            'length':eval_path(solution.x,False),'scaled_energy':float(solution.fun),
            'U_vertices':np.exp(np.vstack([va,solution.x.reshape(elements-1,3),vb])).tolist(),
            'domain':'endpoint log-coordinate bounding box; not a measured manifold domain',
            'certification':'local candidate only, not a certified global geodesic'}


def lognormal_uncertainty_model(rows,scenario):
    """Exploratory positive surrogate with exact supplied marginal variances.
    Shared systematic latent is an assumption, NOT published covariance.
    Returns log covariance and the implied ordinary covariance.
    """
    mu=np.array([r['sigma'] for r in rows],dtype=float)
    stat=np.array([r['stat'] for r in rows],dtype=float)
    syst=np.array([r['syst'] for r in rows],dtype=float)
    if np.any(mu<=0) or not np.all(np.isfinite([mu,stat,syst])) or np.any(stat<0) or np.any(syst<0):
        raise ValueError('Positive central values and nonnegative finite errors required')
    ls=np.log1p((stat/mu)**2)
    lt=np.log1p((stat/mu)**2+(syst/mu)**2)
    if scenario=='stat_only': covlog=np.diag(ls)
    elif scenario=='independent_stat_and_total_syst': covlog=np.diag(lt)
    elif scenario=='independent_stat_shared_syst_latent':
        residual=np.sqrt(np.maximum(lt-ls,0.))
        covlog=np.diag(ls)+np.outer(residual,residual)
    else: raise ValueError('Unknown covariance scenario')
    return covlog,np.outer(mu,mu)*np.expm1(covlog)


def build_u(rows,charm_pt_multiplier=1.,mass=1.3,energy=5360.):
    if not np.all(np.isfinite([charm_pt_multiplier,mass,energy])) or charm_pt_multiplier<=0 or mass<=0 or energy<=0:
        raise ValueError('Positive finite mapping parameters required')
    pt=np.array([(r['pt_low']+r['pt_high'])/2 for r in rows])*charm_pt_multiplier
    y=np.array([(r['y_low']+r['y_high'])/2 for r in rows])
    q=pt*pt+mass*mass
    return validate_u(np.column_stack([np.exp(-y)*np.sqrt(q)/energy,q,[r['sigma'] for r in rows]]))


def load_tables(data_dir):
    data_dir=Path(data_dir)
    manifest=json.loads((data_dir/'provenance.json').read_text())
    expected={entry['table']:entry['sha256'] for entry in manifest['tables']}
    rows=[]
    for table,pt in [(2,(2.,5.)),(3,(5.,8.)),(4,(8.,12.))]:
        content=(data_dir/f'hepdata_table_{table}.json').read_bytes()
        if hashlib.sha256(content).hexdigest()!=expected[table]:
            raise ValueError('HEPData snapshot checksum mismatch')
        obj=json.loads(content)
        if obj['keywords']['cmenergies'] != ['5360']: raise ValueError('Unexpected collision energy')
        for v in obj['values']:
            lo,hi=float(v['x'][0]['low']),float(v['x'][0]['high'])
            y=v['y'][0]; errors={e['label']:float(e['symerror']) for e in y['errors']}
            rows.append({'pt_low':pt[0],'pt_high':pt[1],'y_low':lo,'y_high':hi,
                         'sigma':float(y['value']),'stat':errors['Stat.'],'syst':errors['Syst.'],
                         'table_doi':obj['doi']})
    return merge_bins(rows)
