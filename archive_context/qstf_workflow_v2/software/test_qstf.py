"""Regressions of the actual exported modules, realistic synthetic fixtures only."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
import unittest,copy,hashlib,json,subprocess,sys
import numpy as np
import qstf_core as core
from qstf_io import ParseError,read_residuals,read_tim,read_par_metadata,SCHEMAS
from qstf_pipeline import analyze,inspect_wideband,config

HERE=Path(__file__).parent

def fixture_config():
    c=json.loads((HERE/'legacy_reproduction.json').read_text());c['settings']=[c['baseline']];c['candidate_window_mjd']=None;return c

def put_res(root,product='avg',white=False,rows=None,name='J0000+0000'):
    p=root/(name+'_NG15yr_nb.'+product+'.res')
    if rows is None:
        vals=['56000 1400 2 0.2','56001 1400 -2 0.3','56002 1400 2 0.2']
        if white:vals=['56000 1400 2 1 0.2','56001 1400 -2 -1 0.3','56002 1400 2 1 0.2']
        if product=='full':vals=[r+' 1.5 TEST_BACKEND' for r in vals]
    else:vals=rows
    p.write_text('# fictitious test source\n# '+SCHEMAS[(product,white)]+'\n'+'\n'.join(vals)+'\n');return p

def put_tim(root,body=None):
    p=root/'J0000+0000_PINT_20230131.wb.tim'
    if body is None:body='toa 1400 56000.123456789012345678 0.2 obs -pp_dm 3 -pp_dme 0.01 -be TEST -to -1e-6\nC toa 1400 56001 0.3 obs -pp_dm 3 -pp_dme 0.01 -cut test\n'
    p.write_text('FORMAT 1\nC realistic synthetic fixture, not observations\n'+body);return p

def put_par(root,body='PSR J0000+0000\nNTOA 1\nEPHEM DE440\nCLOCK TT(BIPM2019)\nUNITS TDB\nF0 123.45\n'):
    p=root/'J0000+0000_PINT_20230131.wb.par';p.write_text(body);return p

class Numerical(TestCase):
    def test_constant(self):
        z=core.summarize([0,10],[2e-6,2e-6]);self.assertAlmostEqual(z['T_Q_s'],5);self.assertEqual(z['ratio'],.5)
    def test_floor(self):self.assertAlmostEqual(float(core.weight(0,floor=1e-9)),1000.,places=10)
    def test_negative_S_not_fixed_by_floor(self):
        with self.assertRaises(ValueError):core.weight([-1],floor=1)
    def test_hann_center_and_boundary(self):
        z=core.smooth(np.array([0.,1.,2.]),[0.,4.,0.],2.)
        np.testing.assert_allclose(z,[4/3,2,4/3],rtol=1e-14)
    def test_smooth_irregular_constant(self):np.testing.assert_allclose(core.smooth([0,1,50,200],[2e-6]*4,10),2e-6)
    def test_duplicate_conflict(self):
        with self.assertRaisesRegex(ValueError,'conflicting'):core.summarize([0,0,1],[1e-6,100e-6,1e-6])
    def test_duplicate_agreement(self):self.assertEqual(core.summarize([0,0,1],[1e-6]*3)['ratio'],1)
    def test_zero_span(self):
        with self.assertRaises(ValueError):core.summarize([1,1],[1e-6]*2)
    def test_unsorted_pairing(self):self.assertEqual(core.summarize([1,0],[2e-6,1e-6])['ratio'],.75)
    def test_gap_denominators(self):
        z=core.summarize([0,1,100],[1e-6]*3,max_gap_s=2)
        self.assertEqual(z['support_s'],1);self.assertEqual(z['ratio_on_support'],1);self.assertEqual(z['support_ratio_fullspan'],.01)
    def test_no_support_is_none(self):self.assertIsNone(core.summarize([0,100],[1e-6]*2,max_gap_s=2)['ratio_on_support'])
    def test_quadrature_convergence(self):
        errs=[]
        for n in [17,33,65]:
            t=np.linspace(0,1000,n);errs.append(abs(core.summarize(t,1e-6*(1+t/1000))['T_Q_s']-1000*np.log(2)))
        self.assertTrue(all(3.9<errs[i]/errs[i+1]<4.1 for i in range(2)))
    def test_reference_scaling(self):np.testing.assert_allclose(core.weight([1e-6,2e-6],reference=3e-6),3*core.weight([1e-6,2e-6]))
    def test_time_unit_conversion(self):
        z=core.summarize([0,10],[2e-6]*2);w=core.summarize([0,10/86400],[2e-6/86400]*2,reference=1e-6/86400,threshold=1e-6/86400,width=2e-7/86400,floor=1e-12/86400)
        self.assertAlmostEqual(z['ratio'],w['ratio']);self.assertAlmostEqual(z['T_Q_s'],w['T_Q_s']*86400)
    def test_output_overflow_rejected(self):
        with self.assertRaises(ValueError):core.weight([0],reference=1e308,floor=1e-300)
    def test_sigmoid_extremes(self):self.assertTrue(np.isfinite(core.weight([0.,1.],width=1e-300)).all())

class Readers(TestCase):
    def setUp(self):self.temp=TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.root=Path(self.temp.name)
    def test_four_residual_schemas(self):
        for product in ['avg','full']:
            for white in [False,True]:
                p=put_res(self.root,product,white);o=read_residuals(p)
                self.assertEqual(o.white,white);self.assertEqual(o.product,product);self.assertEqual(len(o.values),3)
    def test_header_required(self):
        p=put_res(self.root);p.write_text('56000 1400 2 0.2\n')
        with self.assertRaisesRegex(ParseError,':1:'):read_residuals(p)
    def test_header_units_not_guessed(self):
        p=put_res(self.root);p.write_text(p.read_text().replace('residual(us)','residual(s)'))
        with self.assertRaises(ParseError):read_residuals(p)
    def test_header_field_mismatch(self):
        p=put_res(self.root);p.write_text(p.read_text().replace('avg_MJD','MJD'))
        with self.assertRaises(ParseError):read_residuals(p)
    def test_residual_hash_and_lines(self):
        p=put_res(self.root);o=read_residuals(p);self.assertEqual(o.sha256,hashlib.sha256(p.read_bytes()).hexdigest());self.assertEqual(o.source_lines,[3,4,5])
    def test_residual_nonnumeric(self):
        with self.assertRaisesRegex(ParseError,':3:'):read_residuals(put_res(self.root,rows=['bad 1400 1 0.1']))
    def test_residual_empty(self):
        with self.assertRaises(ParseError):read_residuals(put_res(self.root,rows=[]))
    def test_residual_nonfinite_cells(self):
        for row in ['56000 nan 1 .1','56000 1400 inf .1','nan 1400 1 .1']:
            with self.subTest(row=row),self.assertRaises(ParseError):read_residuals(put_res(self.root,rows=[row]))
    def test_residual_nonpositive_uncertainty(self):
        for value in ['0','-1']:
            with self.subTest(value=value),self.assertRaises(ParseError):read_residuals(put_res(self.root,rows=['56000 1400 1 '+value]))
    def test_residual_negative_chi2(self):
        with self.assertRaises(ParseError):read_residuals(put_res(self.root,'full',rows=['56000 1400 1 .1 -1 B']))
    def test_residual_wrong_columns(self):
        with self.assertRaises(ParseError):read_residuals(put_res(self.root,rows=['56000 1400 1 2 3']))
    def test_tim_precision_comments_and_flags(self):
        o=read_tim(put_tim(self.root));self.assertEqual(len(o['rows']),2)
        self.assertEqual(o['rows'][0]['mjd'],'56000.123456789012345678');self.assertEqual(o['rows'][1]['status'],'commented')
    def test_tim_not_a_residual(self):self.assertNotIn('residual_s',read_tim(put_tim(self.root))['rows'][0])
    def test_tim_invalid_mjd_not_ignored(self):
        with self.assertRaisesRegex(ParseError,':3:'):read_tim(put_tim(self.root,'toa 1400 broken 0.1 obs\n'))
    def test_tim_nan_frequency(self):
        with self.assertRaises(ParseError):read_tim(put_tim(self.root,'toa nan 56000 .1 obs\n'))
    def test_tim_infinite_mjd(self):
        with self.assertRaises(ParseError):read_tim(put_tim(self.root,'toa 1400 Infinity .1 obs\n'))
    def test_missing_flag_not_next_option(self):
        with self.assertRaises(ParseError):read_tim(put_tim(self.root,'toa 1400 56000 .1 obs -pp_dm -pp_dme .1\n'))
    def test_missing_trailing_flag(self):
        with self.assertRaises(ParseError):read_tim(put_tim(self.root,'toa 1400 56000 .1 obs -be\n'))
    def test_duplicate_flag(self):
        with self.assertRaises(ParseError):read_tim(put_tim(self.root,'toa 1400 56000 .1 obs -be X -be Y\n'))
    def test_numeric_dm_validity(self):
        with self.assertRaises(ParseError):read_tim(put_tim(self.root,'toa 1400 56000 .1 obs -pp_dm nan -pp_dme 1\n'))
    def test_dm_error_positive(self):
        with self.assertRaises(ParseError):read_tim(put_tim(self.root,'toa 1400 56000 .1 obs -pp_dm 3 -pp_dme 0\n'))
    def test_dm_pair(self):
        with self.assertRaises(ParseError):read_tim(put_tim(self.root,'toa 1400 56000 .1 obs -pp_dm 3\n'))
    def test_active_uncertainty_positive(self):
        with self.assertRaises(ParseError):read_tim(put_tim(self.root,'toa 1400 56000 0 obs\n'))
    def test_unsupported_directive(self):
        with self.assertRaisesRegex(ParseError,'unsupported'):read_tim(put_tim(self.root,'INCLUDE missing.tim\n'))
    def test_missing_format(self):
        p=put_tim(self.root);p.write_text(p.read_text().replace('FORMAT 1\n',''))
        with self.assertRaises(ParseError):read_tim(p)
    def test_par_metadata(self):
        o=read_par_metadata(put_par(self.root));self.assertEqual(o['metadata']['NTOA'],1);self.assertNotIn('F0',o['metadata'])
    def test_par_invalid_ntoa(self):
        with self.assertRaises(ParseError):read_par_metadata(put_par(self.root,'PSR X\nNTOA nan\n'))
    def test_par_duplicate(self):
        with self.assertRaises(ParseError):read_par_metadata(put_par(self.root,'PSR X\nPSR Y\n'))

class Workflow(TestCase):
    def setUp(self):
        self.temp=TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.root=Path(self.temp.name);self.inp=self.root/'inputs';self.inp.mkdir()
        self.cfg=self.root/'config.json';self.cfg.write_text(json.dumps(fixture_config()));self.out=self.root/'result'
    def test_analyze_end_to_end(self):
        p=put_res(self.inp);put_res(self.inp,'full');before=p.read_bytes()
        r=analyze(self.inp,self.out,self.cfg);self.assertEqual(r['baseline_rows'],1);self.assertEqual(p.read_bytes(),before)
        manifest=json.loads((self.out/'manifest.json').read_text())
        for name,h in manifest['outputs_sha256'].items():self.assertEqual(hashlib.sha256((self.out/name).read_bytes()).hexdigest(),h)
        self.assertIn('not a held-out', (self.out/'report.md').read_text())
    def test_reports_and_csvs_reproduce(self):
        put_res(self.inp,white=True);analyze(self.inp,self.out,self.cfg);other=self.root/'other';analyze(self.inp,other,self.cfg)
        for p in self.out.iterdir():
            if p.name!='manifest.json':self.assertEqual(p.read_bytes(),(other/p.name).read_bytes(),p.name)
    def test_bad_input_no_partial_outputs(self):
        put_res(self.inp,rows=['56000 nan 1 .1'])
        with self.assertRaises(ParseError):analyze(self.inp,self.out,self.cfg)
        self.assertFalse(self.out.exists())
    def test_existing_output_not_overwritten(self):
        put_res(self.inp);self.out.mkdir();(self.out/'sentinel').write_text('keep')
        with self.assertRaises(FileExistsError):analyze(self.inp,self.out,self.cfg)
        self.assertEqual((self.out/'sentinel').read_text(),'keep')
    def test_full_not_substituted_for_avg(self):
        put_res(self.inp,'full')
        with self.assertRaisesRegex(ValueError,'averaged'):analyze(self.inp,self.out,self.cfg)
    def test_wideband_end_to_end(self):
        put_tim(self.inp);put_par(self.inp);r=inspect_wideband(self.inp,self.inp,self.out)
        self.assertEqual(r['active_toas'],1);self.assertIn('No timing residuals',(self.out/'report.md').read_text())
    def test_par_ambiguity(self):
        put_tim(self.inp);p=put_par(self.inp);(self.inp/p.name.replace('20230131','20221021')).write_text(p.read_text())
        with self.assertRaisesRegex(ValueError,'exactly one'):inspect_wideband(self.inp,self.inp,self.out)
    def test_ntoa_mismatch(self):
        put_tim(self.inp);put_par(self.inp,'PSR X\nNTOA 2\n')
        with self.assertRaisesRegex(ValueError,'NTOA'):inspect_wideband(self.inp,self.inp,self.out)
    def test_unknown_config_fails(self):
        c=fixture_config();c['typo']=1;self.cfg.write_text(json.dumps(c))
        with self.assertRaises(ValueError):config(self.cfg)
    def test_equivalent_duplicate_settings_fail(self):
        c=fixture_config();extra=dict(c['settings'][0]);extra['halfwidth_days']=int(extra['halfwidth_days']);c['settings'].append(extra)
        self.cfg.write_text(json.dumps(c))
        with self.assertRaisesRegex(ValueError,'duplicate'):config(self.cfg)
    def test_invalid_baseline_fails(self):
        c=fixture_config();c['baseline']['floor']=0;self.cfg.write_text(json.dumps(c))
        with self.assertRaises(ValueError):config(self.cfg)
    def test_cli_errors_have_nonzero_status(self):
        run=subprocess.run([sys.executable,str(HERE/'qstf_cli.py'),'analyze','--input-dir',str(self.inp),'--config',str(self.cfg),'--output',str(self.out)],capture_output=True,text=True)
        self.assertEqual(run.returncode,2);self.assertIn('no supported',run.stderr);self.assertFalse(self.out.exists())
    def test_optimized_python_still_validates(self):
        put_res(self.inp);c=fixture_config();c['reference']=-1;self.cfg.write_text(json.dumps(c))
        run=subprocess.run([sys.executable,'-O',str(HERE/'qstf_cli.py'),'analyze','--input-dir',str(self.inp),'--config',str(self.cfg),'--output',str(self.out)],capture_output=True,text=True)
        self.assertEqual(run.returncode,2);self.assertFalse(self.out.exists())
    def test_import_has_no_analysis_or_output_side_effect(self):
        before={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in HERE.iterdir() if p.is_file()}
        code='import sys;sys.path.insert(0,'+repr(str(HERE.resolve()))+');import qstf_core,qstf_io,qstf_pipeline,qstf_cli'
        run=subprocess.run([sys.executable,'-B','-c',code],capture_output=True,text=True)
        self.assertEqual(run.returncode,0,run.stderr);self.assertEqual(run.stdout,'')
        after={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in HERE.iterdir() if p.is_file()};self.assertEqual(before,after)

# Separate named tests execute each invalid-input contract in the actual module.
BAD={
 'negative_reference':lambda:core.weight([1e-6],reference=-1),
 'zero_reference':lambda:core.weight([1e-6],reference=0),
 'infinite_reference':lambda:core.weight([1e-6],reference=np.inf),
 'negative_boost':lambda:core.weight([1e-6],added_boost=-3),
 'zero_width':lambda:core.weight([1e-6],width=0),
 'negative_floor':lambda:core.weight([1e-6],floor=-1),
 'zero_floor':lambda:core.weight([0],floor=0),
 'nan_S':lambda:core.weight([np.nan]),
 'negative_threshold':lambda:core.weight([1e-6],threshold=-1),
 'vector_parameter':lambda:core.weight([1e-6],reference=[1e-6]),
 'zero_smoothing_width':lambda:core.smooth([0,1],[1,1],0),
 'boolean_parameter':lambda:core.weight([1e-6],reference=True),
 'string_parameter':lambda:core.weight([1e-6],reference='bad'),
 'negative_smoothing_input':lambda:core.smooth([0,1],[-1,1],1),
 'unsorted_smoothing_times':lambda:core.smooth([1,0],[1,1],1),
 'mismatched_arrays':lambda:core.summarize([0,1],[1e-6]),
 'infinite_times':lambda:core.summarize([0,np.inf],[1e-6,1e-6]),
 'zero_max_gap':lambda:core.summarize([0,1],[1e-6,1e-6],max_gap_s=0)}
def bad_test(fn):
    def test(self):
        with self.assertRaises(ValueError):fn()
    return test
for name,fn in BAD.items():setattr(Numerical,'test_reject_'+name,bad_test(fn))

if __name__=='__main__':unittest.main(verbosity=2)
