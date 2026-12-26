"""Reproduce repaired numerical results from the three bundled HEPData tables.

Usage: python run_audit.py --output results.json [--runs 200] [--skip-optimizer]
No network, hidden state, overwritten source files or working-directory changes.
"""
from pathlib import Path
import argparse
import hashlib
import io
import json
import platform
import sys
import unittest
import numpy as np
import scipy
import sympy
from scipy.integrate import quad
from scipy.spatial.distance import cdist
import odim_fixed as f

HERE=Path(__file__).resolve().parent


def summarize(samples,central):
    a=np.asarray(samples); central=np.asarray(central)
    return {'mean':a.mean(axis=0).tolist(),'std':a.std(axis=0,ddof=1).tolist(),
            'q025':np.quantile(a,.025,axis=0).tolist(),'q975':np.quantile(a,.975,axis=0).tolist(),
            'max_relative_change':np.max(np.abs(a/central-1),axis=0).tolist()}


def null_safe(obj):
    if isinstance(obj,dict): return {k:null_safe(v) for k,v in obj.items()}
    if isinstance(obj,(list,tuple)): return [null_safe(v) for v in obj]
    if isinstance(obj,np.ndarray): return null_safe(obj.tolist())
    if isinstance(obj,(float,np.floating)): return float(obj) if np.isfinite(obj) else None
    if isinstance(obj,(np.integer,)): return int(obj)
    if isinstance(obj,(np.bool_,)): return bool(obj)
    return obj


def run(runs=200,optimize=True):
    if runs<2: raise ValueError('At least two Monte Carlo runs required')
    rows=f.load_tables(HERE/'data'); U=f.build_u(rows); X=f.features(U); M=f.observers()
    result={'definition_version':'ODIM numerical repair 1.0',
        'source_commit':f.COMMIT,'seed':20261117,'runs_per_uncertainty_scenario':runs,
        'units':'Reference-feature information length; not seconds',
        'path_definition':'Given row order; piecewise linear in U=(x,q,sigma); derived features rebuilt continuously',
        'important':'Model-defined paths through nine cross-section bins are not measured event histories',
        'data_provenance':json.loads((HERE/'data/provenance.json').read_text()),
        'environment':{'python':platform.python_version(),'numpy':np.__version__,
                       'scipy':scipy.__version__,'sympy':sympy.__version__},'rows':rows,'independent_coordinates':U}
    old=np.column_stack([f.legacy_cumulative(X,m) for m in M.values()])
    print('Phase 1: baseline path quadrature',flush=True)
    corrected=[]; errors=[]; ambient=[]; exact_chain=[]; original_poly=[]
    for m in M.values():
        t,e=f.induced_cumulative(U,m);corrected.append(t);errors.append(e)
        D=f.ambient_distances(X,m);ambient.append(D[0,-1]);exact_chain.append(np.diag(D,1).sum())
        total=0.
        for a,b in zip(X[:-1],X[1:]):
            v=b-a;total+=quad(lambda s:float(np.sqrt(np.sum(m.weights(a+s*v)*v*v))),0,1,epsabs=1e-8,epsrel=1e-10)[0]
        original_poly.append(total)
    T=np.column_stack(corrected)
    result['baseline']={'legacy_totals':old[-1],'corrected_surface_path_totals':T[-1],
        'corrected_cumulative':T,'quadrature_error_estimates':errors,
        'ambient_endpoint_distances':ambient,'ambient_shortest_segment_sum':exact_chain,
        'original_coordinate_ambient_polyline_integrals':original_poly,
        'surface_path_reversed_totals':[f.induced_cumulative(U[::-1],m)[0][-1] for m in M.values()]}
    result['quadrature_convergence']={str(n):np.array([f.gauss_cumulative(U,m,n)[-1] for m in M.values()]) for n in [16,32,64,128,256]}
    result['thresholds']={'raw':{},'unit_final_normalized':{},'calibration_note':'Normalizing each final time removes arbitrary constant clock scales; no causal interpretation'}
    for i,j in [(0,1),(0,2),(1,2)]:
        result['thresholds']['raw'][f'O{i+1}_O{j+1}']=np.flatnonzero(f.disagreement_mask(T[:,i],T[:,j]))
        result['thresholds']['unit_final_normalized'][f'O{i+1}_O{j+1}']=np.flatnonzero(f.disagreement_mask(T[:,i]/T[-1,i],T[:,j]/T[-1,j]))
    result['turning_angles_radians']={k:f.turning_angles(U,m) for k,m in M.items()}
    result['second_derivative_index_grid']={k:f.second_difference(T[:,i],np.arange(9.)) for i,k in enumerate(M)}
    result['clocks']={'yield_seminorm_path_total':f.induced_cumulative(U,f.yield_metric())[0][-1],
        'explicit_index_sigma_integral':f.index_yield_integral(U[:,2],np.arange(9.)),
        'note':'Index integral is retained only as a labeled diagnostic; neither quantity is a calibrated physical clock'}
    cross,area=f.binned_cross_section(rows)
    stat=np.array([r['stat'] for r in rows]);syst=np.array([r['syst'] for r in rows]); sigma=U[:,2]
    result['binned_cross_section']={'value_mb':cross,'area_weights':area,
        'stat_uncorrelated_error_mb':np.linalg.norm(area*stat),
        'syst_independent_scenario_error_mb':np.linalg.norm(area*syst),
        'syst_single_linear_common_nuisance_scenario_error_mb':np.sum(area*syst),
        'note':'Integral over the disjoint measured bin union, preserving published D0/anti-D0 average and event-selection normalization. Exact systematic covariance is unavailable.'}
    result['metric_sweep']=[{'a':a,'b':b,'O2_surface_path_total':f.gauss_cumulative(U,f.observers(a,b)['O2'])[-1]} for a,b in [(5.,2.5),(10.,5.),(20.,10.),(40.,20.),(80.,40.)]]
    rng=np.random.default_rng(20261117)
    weights=rng.uniform([5,2.5],[80,40],size=(100,2))
    result['random_metric_sweep']=[{'a':a,'b':b,'O2_surface_path_total':f.gauss_cumulative(U,f.observers(a,b)['O2'])[-1]} for a,b in weights]
    # Positive lognormal surrogates exactly match supplied marginal means/variances.
    # Shared systematic LATENT variable does not assert rank-one linear covariance.
    print('Phase 2: uncertainty replicas',flush=True)
    result['uncertainty']={}
    for scenario in ['stat_only','independent_stat_and_total_syst','independent_stat_shared_syst_latent']:
        covlog,covlinear=f.lognormal_uncertainty_model(rows,scenario)
        draws=rng.multivariate_normal(-.5*np.diag(covlog),covlog,size=runs)
        values=sigma*np.exp(draws)
        batch=np.broadcast_to(U,(runs,)+U.shape).copy();batch[:,:,2]=values
        arr=np.column_stack([f.gauss_cumulative(batch,m,128)[:,-1] for m in M.values()])
        hi=np.column_stack([f.gauss_cumulative(batch,m,256)[:,-1] for m in M.values()])
        discrepancy=np.max(np.abs(arr-hi)/np.maximum(np.abs(hi),1e-100))
        if discrepancy>1e-6: raise RuntimeError('Uncertainty quadrature failed order-convergence check')
        result['uncertainty'][scenario]={'lengths':summarize(hi,T[-1]),
            'binned_cross_section':summarize(values@area,cross),
            'max_relative_quadrature_128_256':discrepancy,
            'assumed_log_covariance':covlog,'implied_cross_section_covariance':covlinear,
            'distribution':'Positive lognormal surrogate with exact supplied marginal mean/variance; exploratory assumption, not official CMS likelihood or covariance'}
    # Preserve published covariance limitation explicitly, rather than synthesizing an official matrix.
    result['uncertainty_covariance_limit']='HEPData gives aggregate stat/syst errors only. CMS treats individual systematic sources as correlated; per-source binwise vectors are absent. Independent-total and shared-latent cases are scenarios, not confidence intervals.'
    print('Phase 3: ordering, mapping and regulator sensitivities',flush=True)
    permutation_times=[]
    for i in range(200):
        perm=rng.permutation(9)
        permutation_times.append([f.gauss_cumulative(U[perm],m)[-1] for m in M.values()])
    result['order_sensitivity']={'permutations':200,'min':np.min(permutation_times,axis=0),
        'median':np.median(permutation_times,axis=0),'max':np.max(permutation_times,axis=0),
        'interpretation':'Path order changes the chosen path. This is not failure of distance-matrix permutation invariance.'}
    groups=[[0],list(range(1,5)),list(range(5,9))]
    result['within_pt_blocks_only']={'summed_lengths':[sum(f.induced_cumulative(U[g],m)[0][-1] for g in groups) for m in M.values()],
        'interpretation':'Excludes connections across pT blocks; another chosen path policy, not a substitute chronology'}
    result['proxy_mapping_sensitivity']={}
    for alpha in [1.,2.]:
        Um=f.build_u(rows,charm_pt_multiplier=alpha)
        result['proxy_mapping_sensitivity'][str(alpha)]={'q_GeV2':Um[:,1],
            'surface_path_totals':[f.induced_cumulative(Um,m)[0][-1] for m in M.values()],
            'label':'original D0 pT proxy' if alpha==1 else 'illustrative parent-charm pT approximately twice D0 pT; not eventwise unfolding'}
    result['regulator_sensitivity']={}
    for eps in [1e-16,1e-14,1e-12,1e-10,1e-8]:
        result['regulator_sensitivity'][str(eps)]=[f.induced_cumulative(U,f.Metric(m.coefficients,m.inverse_square,(eps,)*6,m.name))[0][-1] for m in M.values()]
    D=f.ambient_distances(X,M['O2'])
    result['ambient_mds']={}
    for dim in [2,3,6]:
        Y,stress,eigs=f.classical_mds(D,dim)
        result['ambient_mds'][str(dim)]={'coordinates':Y,'normalized_distance_stress':stress,'gram_eigenvalues':eigs,
                                        'interpretation':'Projection of exact flat ambient distances, not proof of intrinsic surface curvature'}
    path,length,W=f.graph_surface_path(U,M['O2'])
    result['geodesics']={'ambient_O2_exact_endpoint':D[0,-1],
        'feasible_U_straight_surface_length':f.induced_segment(U[0],U[-1],M['O2'])[0],
        'complete_graph_surface_path':path,'complete_graph_surface_length':length,
        'graph_edge_lengths':W,'note':'Graph result and local candidates are feasible surface-path upper bounds, not global geodesic certificates.'}
    if optimize:
        print('Phase 4: local surface-path optimization (not global certification)',flush=True)
        result['geodesics']['local_log_surface_candidates']=[]
        for e in [2,4,8]:
            for initial in ['linear','log']:
                candidate=f.surface_candidate(U[0],U[-1],M['O2'],elements=e,nodes=32,initial=initial,maxiter=300)
                result['geodesics']['local_log_surface_candidates'].append(candidate)
                print('  elements',e,initial,'length',candidate['length'],'converged',candidate['success'],flush=True)
        # Re-evaluate optimized log paths with four times the quadrature order.
        z,w=np.polynomial.legendre.leggauss(128); t=(z+1)/2;w=w/2
        for candidate in result['geodesics']['local_log_surface_candidates']:
            V=np.log(candidate['U_vertices']);dv=np.diff(V,axis=0)
            pts=np.exp(V[:-1,None,:]+dv[:,None,:]*t[:,None])
            verified=np.sum(f.induced_speed(pts,pts*dv[:,None,:],M['O2'])*w)
            candidate['length_reintegrated_128']=float(verified)
    result['merge_tests']={'same_input_union_rows':len(f.merge_bins(rows,rows)),
        'two_disjoint_inputs_union_rows':len(f.merge_bins(rows[:5],rows[5:])),
        'policy':'union of exact compatible bins; reject conflicting duplicates or overlap; not statistical averaging'}
    # Small-data null check: permute sigma across fixed kinematic bins.
    null_times=[]
    for i in range(200):
        Up=U.copy();Up[:,2]=rng.permutation(U[:,2])
        null_times.append([f.gauss_cumulative(Up,m)[-1] for m in M.values()])
    result['yield_shuffle_diagnostic']={'runs':200,'summary':summarize(null_times,T[-1]),
        'interpretation':'Sensitivity null only; swapping heteroscedastic/nonexchangeable bins is not a calibrated hypothesis test'}
    print('Phase 5: regression suite',flush=True)
    suite=unittest.defaultTestLoader.discover(str(HERE),pattern='test_*.py')
    stream=io.StringIO(); runner=unittest.TextTestRunner(stream=stream,verbosity=2)
    test_result=runner.run(suite)
    result['regression_tests']={'run':test_result.testsRun,'failures':len(test_result.failures),
        'errors':len(test_result.errors),'success':test_result.wasSuccessful(),'log':stream.getvalue()}
    if not test_result.wasSuccessful(): raise RuntimeError('Repair regression suite failed')
    result['hashes']={str(p.relative_to(HERE)):hashlib.sha256(p.read_bytes()).hexdigest()
        for p in [HERE/'odim_fixed.py',HERE/'test_odim_fixed.py',HERE/'run_audit.py',*sorted((HERE/'data').glob('*.json'))]}
    return null_safe(result)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',required=True,type=Path)
    parser.add_argument('--runs',type=int,default=200)
    parser.add_argument('--skip-optimizer',action='store_true')
    args=parser.parse_args()
    result=run(args.runs,not args.skip_optimizer)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print('Regression tests:',result['regression_tests']['run'],'passed')
    print('Corrected surface-path totals:',result['baseline']['corrected_surface_path_totals'])
    print('Result:',args.output)

if __name__=='__main__':main()
