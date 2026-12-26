import unittest
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve
import repair_core as f

class RepairTests(unittest.TestCase):
    def test_01_constant_weight(self):self.assertAlmostEqual(float(f.quiet_weight(1e-6)),1.)
    def test_02_weight_decreasing(self):self.assertTrue(np.all(np.diff(f.quiet_weight(np.geomspace(1e-9,1e-3,100),added_boost=4))<0))
    def test_03_negative_reference(self):
        with self.assertRaises(ValueError):f.quiet_weight([1],reference=-1)
    def test_04_negative_boost(self):
        with self.assertRaises(ValueError):f.quiet_weight([1],added_boost=-3)
    def test_05_zero_width(self):
        with self.assertRaises(ValueError):f.quiet_weight([1],width=0)
    def test_06_infinite_reference(self):
        with self.assertRaises(ValueError):f.quiet_weight([1],reference=np.inf)
    def test_07_zero_floor(self):
        with self.assertRaises(ValueError):f.quiet_weight([0],floor=0)
    def test_08_negative_magnitude(self):
        with self.assertRaises(ValueError):f.quiet_weight([-1])
    def test_09_nan_magnitude(self):
        with self.assertRaises(ValueError):f.quiet_weight([np.nan])
    def test_10_extreme_logistic(self):self.assertTrue(np.isfinite(f.quiet_weight([0,1e100],width=1e-100)).all())
    def test_11_smoothing_constant(self):self.assertTrue(np.allclose(f.smooth_time_hann(np.arange(10.),np.ones(10),3),1))
    def test_12_zero_halfwidth(self):
        with self.assertRaises(ValueError):f.smooth_time_hann([0,1],[1,1],0)
    def test_13_unsorted_smoother(self):
        with self.assertRaises(ValueError):f.smooth_time_hann([1,0],[1,1],1)
    def test_14_bad_length(self):
        with self.assertRaises(ValueError):f.integrate_quiet([0,1],[1])
    def test_15_constant_duration(self):self.assertAlmostEqual(f.integrate_quiet([0,1,2],[1e-6]*3)['weighted_duration'],2)
    def test_16_identical_duplicate(self):self.assertAlmostEqual(f.integrate_quiet([0,0,1],[1e-6]*3)['weighted_duration'],1)
    def test_17_conflicting_duplicate(self):
        with self.assertRaises(ValueError):f.integrate_quiet([0,0,1],[1e-6,2e-6,1e-6])
    def test_18_zero_span(self):
        with self.assertRaises(ValueError):f.integrate_quiet([0,0],[1e-6,1e-6])
    def test_19_reference_scaling(self):self.assertAlmostEqual(f.integrate_quiet([0,1],[1e-6]*2,reference=2e-6)['weighted_duration'],2)
    def test_20_gap_denominators(self):
        z=f.integrate_quiet([0,1,100],[1e-6]*3,max_gap=10)
        self.assertEqual(z['support'],1);self.assertEqual(z['span'],100)
        self.assertEqual(z['support_ratio'],1);self.assertEqual(z['full_span_ratio'],.01)
    def test_21_no_support(self):self.assertIsNone(f.integrate_quiet([0,100],[1e-6]*2,max_gap=10)['support_ratio'])
    def test_22_zero_boost_not_zero_weight(self):self.assertEqual(float(f.quiet_weight(2e-6,added_boost=0)),.5)
    def test_23_roundtrip_inverse(self):
        v=f.inverse_superconducting_map(295,2.5e7);a=v['A'];ce=v['Ceff']
        self.assertAlmostEqual(195+245*a+38*a*a+28*a*ce,295)
        self.assertAlmostEqual((6.075e6+9.5e6*a)*ce,2.5e7)
    def test_24_printed_point_discrepancy(self):
        v=f.superconducting_map(.1826,-.038,23.6,.49)
        self.assertAlmostEqual(v['Tc'],299.3518710930644)
        self.assertAlmostEqual(v['Jc'],29461485.04894542)
    def test_25_unavailable_inverse_branch(self):
        with self.assertRaises(ValueError):f.inverse_superconducting_map(100,1e7)
    def test_26_fv_equilibrium(self):
        r,m,H,b=f.radial_fv_system();self.assertTrue(np.allclose(spsolve(H,b),1))
    def test_27_fv_symmetry(self):
        r,m,H,b=f.radial_fv_system();self.assertLess(np.max(abs((H-H.T).toarray())),1e-12)
    def test_28_fv_positive_hessian(self):
        r,m,H,b=f.radial_fv_system(n=30);self.assertGreater(np.linalg.eigvalsh(H.toarray()).min(),0)
    def test_29_fv_volume(self):
        r,m,H,b=f.radial_fv_system(rmax=7);self.assertAlmostEqual(m.sum(),7**3/3)
    def test_30_fv_manufactured_radial_square(self):
        r,m,H,b=f.radial_fv_system(n=40,kappa=1,restoring=1)
        # Origin no flux; outer boundary handled separately, so omit last row.
        K=H-diags(m);lap=-(K@(r*r))/m
        self.assertTrue(np.allclose(lap[:-1],6,atol=1e-10))
    def test_31_fv_dissipation_small_step(self):self.assertTrue(np.all(np.diff(f.relax_observer(dt=.01,steps=50)['energy'])<=1e-10))
    def test_32_fv_dissipation_large_step(self):self.assertTrue(np.all(np.diff(f.relax_observer(dt=100,steps=10)['energy'])<=1e-10))
    def test_33_fv_positive_field(self):self.assertGreater(f.relax_observer(dt=1,steps=10)['field'].min(),0)
    def test_34_negative_dt(self):
        with self.assertRaises(ValueError):f.relax_observer(dt=-1)
    def test_35_invalid_grid(self):
        with self.assertRaises(ValueError):f.radial_fv_system(n=2)
    def test_36_negative_kappa(self):
        with self.assertRaises(ValueError):f.radial_fv_system(kappa=-1)
    def test_37_invalid_source(self):
        with self.assertRaises(ValueError):f.radial_fv_system(source=[1,2])
    def test_38_bad_observer_name(self):
        with self.assertRaises(ValueError):f.part3_appendix_reconstruction('missing')
    def test_39_sort_invariance(self):
        x=f.integrate_quiet([0,2,1],[1e-6,3e-6,2e-6]);y=f.integrate_quiet([0,1,2],[1e-6,2e-6,3e-6]);self.assertEqual(x,y)
    def test_40_scalar_nonfinite(self):
        with self.assertRaises(ValueError):f.superconducting_map(np.nan,0,0,0)

if __name__=='__main__':unittest.main(verbosity=2)
