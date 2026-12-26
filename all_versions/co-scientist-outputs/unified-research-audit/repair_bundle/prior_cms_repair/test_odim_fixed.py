"""Regression/property tests. Run: python -m unittest discover -s PACKAGE_PATH -v"""
from pathlib import Path
import unittest
import tempfile
import shutil
import numpy as np
from numpy.testing import assert_allclose
import sympy as sp
from scipy.integrate import quad
from scipy.spatial.distance import cdist
import odim_fixed as f

HERE=Path(__file__).resolve().parent

class RepairTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows=f.load_tables(HERE/'data'); cls.U=f.build_u(cls.rows)
        cls.X=f.features(cls.U); cls.M=f.observers()

    def test_01_exact_data_match(self):
        assert_allclose(self.U[:,2],[2.15,.181,.197,.104,.041,.0325,.030,.0158,.004],rtol=0,atol=0)
        self.assertEqual(len(self.rows),9)

    def test_02_published_uncertainties_retained(self):
        assert_allclose([r['stat'] for r in self.rows],[.15,.007,.005,.004,.002,.0014,.0009,.0007,.0005])
        assert_allclose([r['syst'] for r in self.rows],[.58,.059,.055,.029,.018,.0087,.0076,.0042,.0012])

    def test_03_mapping_legacy_units(self):
        assert_allclose(self.U[:,1],[13.94]+[43.94]*4+[101.69]*4)

    def test_04_derived_constraints(self):
        assert_allclose(self.X[:,5],self.X[:,4]/1e5)
        assert_allclose(self.X[:,4],self.X[:,3]*self.X[:,2]/(1+self.X[:,1]))

    def test_05_jacobian_finite_difference(self):
        for u in self.U:
            J=f.jacobian(u)
            for i in range(3):
                step=1e-5*u[i]; plus=u.copy();minus=u.copy();plus[i]+=step;minus[i]-=step
                num=(f.features(plus)-f.features(minus))/(2*step)
                assert_allclose(J[:,i],num,rtol=1e-7,atol=1e-6)

    def test_06_jacobian_rank_three(self):
        for u in self.U:
            assert_allclose(f.jacobian(u)[:3,:],np.eye(3))

    def test_07_pullback_positive(self):
        for u in self.U:
            J=f.jacobian(u)
            for m in self.M.values():
                self.assertGreater(np.linalg.eigvalsh(J.T@np.diag(m.weights(f.features(u)))@J).min(),0)

    def test_08_legacy_totals_reproduced(self):
        actual=[f.legacy_cumulative(self.X,m)[-1] for m in self.M.values()]
        assert_allclose(actual,[74.09855207722111,12674.443519455548,40071.8975709454],rtol=1e-11)

    def test_09_ambient_symmetry(self):
        for m in self.M.values():
            D=f.ambient_distances(self.X,m); assert_allclose(D,D.T,atol=1e-12)

    def test_10_ambient_triangle_inequality(self):
        for m in self.M.values():
            D=f.ambient_distances(self.X,m)
            self.assertLessEqual(np.max(D[:,None,:]-D[:,:,None]-D[None,:,:]),1e-9)

    def test_11_ambient_order_invariance(self):
        p=np.array([8,1,6,3,0,2,4,7,5]); inv=np.argsort(p)
        for m in self.M.values():
            D=f.ambient_distances(self.X,m)
            DP=f.ambient_distances(self.X[p],m)[np.ix_(inv,inv)]
            assert_allclose(D,DP)

    def test_12_transform_inverse(self):
        for m in self.M.values(): assert_allclose(m.inverse_transform(m.transform(self.X)),self.X,rtol=1e-12)

    def test_13_transform_isometry_symbolic(self):
        x,e,a=sp.symbols('x e a',positive=True)
        self.assertEqual(sp.simplify(sp.diff(sp.sqrt(a)*sp.asinh(x/sp.sqrt(e)),x)**2-a/(x*x+e)),0)

    def test_14_logarithmic_limit(self):
        a,b,e=sp.symbols('a b e',positive=True)
        value=sp.limit(sp.asinh(b/sp.sqrt(e))-sp.asinh(a/sp.sqrt(e)),e,0,dir='+')
        self.assertEqual(sp.simplify(value-sp.log(b/a)),0)

    def test_15_zero_endpoint_limit_diverges(self):
        b,e=sp.symbols('b e',positive=True)
        self.assertEqual(sp.limit(sp.asinh(b/sp.sqrt(e)),e,0,dir='+'),sp.oo)

    def test_16_negative_weights_rejected(self):
        with self.assertRaises(ValueError): f.Metric((-1.,)*6,(True,)*6)

    def test_17_nonfinite_weights_rejected(self):
        with self.assertRaises(ValueError): f.Metric((float('nan'),)*6,(True,)*6)

    def test_18_zero_regulator_rejected(self):
        with self.assertRaises(ValueError): f.Metric((1.,)*6,(True,)*6,(0.,)*6)

    def test_19_bad_inputs_rejected(self):
        for u in [[0.,1.,1.],[1.,-1.,1.],[1.,1.,-1.],[float('nan'),1.,1.]]:
            with self.assertRaises(ValueError): f.features(u)

    def test_20_surface_length_reversal(self):
        for m in self.M.values():
            a=f.induced_cumulative(self.U,m)[0][-1]
            b=f.induced_cumulative(self.U[::-1],m)[0][-1]
            assert_allclose(a,b,rtol=1e-10)

    def test_21_surface_refinement_invariance(self):
        mid=(self.U[:-1]+self.U[1:])/2
        refined=np.empty((17,3));refined[::2]=self.U;refined[1::2]=mid
        for m in self.M.values():
            assert_allclose(f.induced_cumulative(refined,m)[0][-1],f.induced_cumulative(self.U,m)[0][-1],rtol=1e-9)

    def test_22_gauss_adaptive_agreement(self):
        for m in self.M.values():
            assert_allclose(f.gauss_cumulative(self.U,m,128),f.induced_cumulative(self.U,m)[0],rtol=2e-8)

    def test_23_metric_scaling(self):
        for m in self.M.values():
            assert_allclose(f.gauss_cumulative(self.U,m.scaled(16),128),4*f.gauss_cumulative(self.U,m,128),rtol=1e-12)

    def test_24_unit_covariance(self):
        scales=np.array([1e3,1e-2,1e6,.01,100.,1e4])
        for m in self.M.values():
            changed=m.change_units(scales)
            assert_allclose(f.ambient_distances(self.X*scales,changed),f.ambient_distances(self.X,m),rtol=1e-12,atol=1e-9)

    def test_25_sweep_reaches_computation(self):
        lo=f.gauss_cumulative(self.U,f.observers(5,2.5)['O2'])[-1]
        hi=f.gauss_cumulative(self.U,f.observers(80,40)['O2'])[-1]
        self.assertGreater(hi,lo)

    def test_26_identical_observer_no_threshold(self):
        t=np.arange(9.)
        self.assertFalse(f.disagreement_mask(t,t).any())

    def test_27_invalid_threshold_rejected(self):
        with self.assertRaises(ValueError): f.disagreement_mask([0,1],[0,2],fraction=0)

    def test_28_nonuniform_second_derivative(self):
        grid=np.array([0,.2,.7,1.2,3.]); values=3*grid**2+2*grid+4
        assert_allclose(f.second_difference(values,grid),6,rtol=1e-12)

    def test_29_grid_must_increase(self):
        with self.assertRaises(ValueError): f.second_difference([0,1,2],[0,1,1])

    def test_30_yield_integral_subdivision(self):
        self.assertEqual(f.index_yield_integral(np.full(5,2.),np.linspace(0,1,5))[-1],2)
        self.assertEqual(f.index_yield_integral(np.full(9,2.),np.linspace(0,1,9))[-1],2)

    def test_31_yield_clock_is_semidefinite(self):
        self.assertFalse(f.yield_metric().positive_definite)
        self.assertEqual(np.count_nonzero(f.yield_metric().weights(self.X[0])),2)

    def test_32_undefined_angles_nan(self):
        U=np.tile(self.U[0],(3,1))
        self.assertTrue(np.isnan(f.turning_angles(U,self.M['O1'])).all())

    def test_33_angle_valid_range(self):
        a=f.turning_angles(self.U,self.M['O1'])
        self.assertTrue(np.all((a[1:-1]>=0)&(a[1:-1]<=np.pi)))

    def test_34_integrated_cross_section(self):
        total,area=f.binned_cross_section(self.rows)
        assert_allclose(total,14.7982)
        assert_allclose(area,[6,3,3,3,3,4,4,4,4])

    def test_35_overlapping_bins_rejected(self):
        with self.assertRaises(ValueError): f.binned_cross_section(self.rows+self.rows)

    def test_36_duplicate_merge_idempotent(self):
        self.assertEqual(f.merge_bins(self.rows,self.rows),self.rows)

    def test_37_conflicting_merge_rejected(self):
        r=[dict(v) for v in self.rows];r[0]['sigma']*=2
        with self.assertRaises(ValueError): f.merge_bins(self.rows,r)

    def test_38_disjoint_merge_valid(self):
        self.assertEqual(f.merge_bins(self.rows[:1],self.rows[1:]),self.rows)

    def test_39_bin_integral_order_independent(self):
        assert_allclose(f.binned_cross_section(self.rows[::-1])[0],f.binned_cross_section(self.rows)[0])

    def test_40_surface_edge_exceeds_ambient_distance(self):
        for m in self.M.values():
            ambient=np.linalg.norm(m.transform(self.X[-1])-m.transform(self.X[0]))
            self.assertGreaterEqual(f.induced_segment(self.U[0],self.U[-1],m)[0]+1e-8,ambient)

    def test_41_graph_symmetric_feasible(self):
        p,d,W=f.graph_surface_path(self.U[:3],self.M['O1'])
        assert_allclose(W,W.T)
        self.assertEqual(p[0],0);self.assertEqual(p[-1],2)
        self.assertLessEqual(d,W[0,2]+1e-10)

    def test_42_zero_weight_graph_edges(self):
        U=np.tile(self.U[0],(3,1));p,d,W=f.graph_surface_path(U,self.M['O1'])
        self.assertEqual(d,0.)

    def test_43_classical_mds_distance_fidelity(self):
        D=f.ambient_distances(self.X,self.M['O2'])
        Y,stress,vals=f.classical_mds(D,6)
        assert_allclose(cdist(Y,Y),D,rtol=1e-9,atol=1e-6)
        self.assertLess(stress,1e-9)

    def test_44_broken_distance_matrix_rejected(self):
        with self.assertRaises(ValueError): f.classical_mds([[0,1],[2,0]])

    def test_45_kinematic_proxy_choice_changes_result(self):
        changed=f.build_u(self.rows,charm_pt_multiplier=2.)
        self.assertFalse(np.allclose(changed,self.U))
        self.assertGreater(np.min(changed[:,1]/self.U[:,1]),3.)

    def test_46_bad_mapping_parameters(self):
        with self.assertRaises(ValueError): f.build_u(self.rows,energy=float('nan'))

    def test_47_duplicate_insertion_zero_length(self):
        U=np.repeat(self.U,2,axis=0)
        assert_allclose(f.gauss_cumulative(U,self.M['O1'])[-1],f.gauss_cumulative(self.U,self.M['O1'])[-1])

    def test_48_empty_data_rejected(self):
        with self.assertRaises(ValueError): f.binned_cross_section([])

    def test_49_induced_speed_uses_rebuilt_features(self):
        u=self.U[0];v=np.array([.0001,10.,.1]);h=1e-5
        numeric=(self.M['O1'].transform(f.features(u+h*v))-self.M['O1'].transform(f.features(u-h*v)))/(2*h)
        assert_allclose(f.induced_speed(u,v,self.M['O1']),np.linalg.norm(numeric),rtol=1e-6)

    def test_50_induced_single_row(self):
        t,e=f.induced_cumulative(self.U[:1],self.M['O1'])
        assert_allclose(t,[0.]);self.assertEqual(e,0.)

    def test_51_statistical_covariance_exact(self):
        covlog,cov=f.lognormal_uncertainty_model(self.rows,'stat_only')
        assert_allclose(cov,np.diag([r['stat']**2 for r in self.rows]),atol=1e-15)

    def test_52_independent_total_variances_exact(self):
        covlog,cov=f.lognormal_uncertainty_model(self.rows,'independent_stat_and_total_syst')
        assert_allclose(cov,np.diag([r['stat']**2+r['syst']**2 for r in self.rows]),atol=1e-15)

    def test_53_shared_latent_covariance_positive(self):
        covlog,cov=f.lognormal_uncertainty_model(self.rows,'independent_stat_shared_syst_latent')
        self.assertGreater(np.linalg.eigvalsh(covlog).min(),0)
        assert_allclose(np.diag(cov),[r['stat']**2+r['syst']**2 for r in self.rows])

    def test_54_unknown_covariance_rejected(self):
        with self.assertRaises(ValueError): f.lognormal_uncertainty_model(self.rows,'official_CMS_covariance')

    def test_55_seeded_positive_draws(self):
        covlog,_=f.lognormal_uncertainty_model(self.rows,'independent_stat_shared_syst_latent')
        a=np.random.default_rng(42).multivariate_normal(-.5*np.diag(covlog),covlog,size=10)
        b=np.random.default_rng(42).multivariate_normal(-.5*np.diag(covlog),covlog,size=10)
        assert_allclose(a,b,rtol=0,atol=0)
        self.assertTrue(np.all(self.U[:,2]*np.exp(a)>0))

    def test_56_tampered_input_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            target=Path(directory)/'data';shutil.copytree(HERE/'data',target)
            with (target/'hepdata_table_2.json').open('ab') as handle:handle.write(b' ')
            with self.assertRaises(ValueError):f.load_tables(target)

if __name__=='__main__': unittest.main(verbosity=2)
