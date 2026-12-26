"""Verify the v1.1 formal bridges; no physical unification is asserted.

Run from the workspace root with Python, NumPy, SciPy and SymPy:
python3 co-scientist-outputs/unified-research-audit/v1.1/verify_bridges.py

Writes bridge_verification.json beside this script. Does not alter prior code.
"""
from pathlib import Path
import ast, hashlib, importlib.util, inspect, json, sys, subprocess
import numpy as np
import sympy as s

HERE=Path(__file__).resolve().parent
CORE=HERE.parent/'repair_core.py'
checks={}
def ck(name,value):
    checks[name]=bool(value)
    if not checks[name]:raise AssertionError(name)

mu,y=s.symbols('mu y',real=True);sig=s.symbols('sig',positive=True)
p=s.exp(-(y-mu)**2/(2*sig**2))/(s.sqrt(2*s.pi)*sig)
score=s.diff(s.log(p),mu)
ck('Gaussian_mean_information',s.simplify(s.integrate(score**2*p,(y,-s.oo,s.oo))-1/sig**2)==0)
r,N,A,Kf,KE=s.symbols('r N A Kf KE',positive=True)
u,v,V=s.symbols('u v V',real=True)
red=N*A*r*r*(Kf*u*u/(2*A*A)+KE*v*v/(2*A*A)+V)
ck('flat_static_energy_reduction',s.simplify(red.subs({N:1,A:1})-r*r*(Kf*u*u/2+KE*v*v/2+V))==0)
ck('nonunit_lapse_changes_reduction',s.simplify(red.subs(A,1)-N*r*r*(Kf*u*u/2+KE*v*v/2+V))==0)
f=s.symbols('f',positive=True);nfun=s.Function('N')(f);vf=s.Function('V')(f)
ck('field_dependent_lapse_adds_variation',s.simplify(s.diff(nfun*vf,f)-nfun*s.diff(vf,f)-s.diff(nfun,f)*vf)==0)
F,O,Ot,beta,Ft,Et=s.symbols('F O Ot beta Ft Et',real=True)
source_work=s.diff(beta*(F-O)**2/2,O)*Ot
ck('time_varying_source_work_sign',s.simplify(source_work+beta*(F-O)*Ot)==0)
ck('fixed_source_gradient_dissipation',s.expand((-Ft)*Ft+(-Et)*Et+Ft**2+Et**2)==0)
a0,q=s.symbols('a0 q',positive=True)
ck('chain_rule_with_drift',s.simplify(a0*s.diff(a0*q**2,q)-2*a0*a0*q)==0)
phi=s.symbols('phi',real=True);rate=s.Function('a')(phi);D=s.Function('D')(phi)
ck('full_QSTF_chain_rule',s.simplify(rate*s.diff(rate*s.diff(D,phi),phi)-rate**2*s.diff(D,phi,2)-rate*s.diff(rate,phi)*s.diff(D,phi))==0)
# Targeted Part II variations, with independent field-derivative symbols.
pi,e,m,pip,ep,mp,pipp,epp,mpp,g=s.symbols('pi e m pip ep mp pipp epp mpp g',real=True)
VV=s.Function('V')(pi,e,m)
ratio_prime=pip/e-pi*ep/e**2
L=r*r*(pip*pip/2-ep*ep/2+mp*mp/2-VV+g*ratio_prime**2)
def dr(expr):
    return s.diff(expr,r)+s.diff(expr,pi)*pip+s.diff(expr,e)*ep+s.diff(expr,m)*mp+s.diff(expr,pip)*pipp+s.diff(expr,ep)*epp+s.diff(expr,mp)*mpp
Q=dr(r*r*ratio_prime)
expected=[dr(r*r*pip)+r*r*s.diff(VV,pi)+2*g*Q/e,
          -dr(r*r*ep)+r*r*s.diff(VV,e)-2*g*pi*Q/e**2,
          dr(r*r*mp)+r*r*s.diff(VV,m)]
for name,field,deriv,target in zip(['Pi','E','M'],[pi,e,m],[pip,ep,mp],expected):
    ck('Part_II_exact_variation_'+name,s.simplify(dr(s.diff(L,deriv))-s.diff(L,field)-target)==0)
ck('Part_II_gradient_indefinite',s.simplify(s.Matrix([[1+2*g,-2*g],[-2*g,-1+2*g]]).det())==-1)
# Instrument only the return value of the existing appendix reconstruction.
# Its integration loop is unchanged; verify all original outputs against it.
spec=importlib.util.spec_from_file_location('unification_core_v11_check',CORE)
core=importlib.util.module_from_spec(spec);spec.loader.exec_module(core)
src=inspect.getsource(core.part3_appendix_reconstruction)
tree=ast.parse(src);node=tree.body[0];ret=node.body[-1]
assert isinstance(ret,ast.Return)
extra=ast.parse('''
mask=(r>=10)&(r<=25)
terminal_c1,terminal_c0=np.polynomial.polynomial.polyfit(r[mask],(f*r)[mask],1)
density=(.125*(f-1)**2+.06*(f-O)**2+.075*D(f)**2+.05*D(E)**2+.1*(E-1)**2)*r*r
terminal_record={'time':updates*.001,'C0':float(terminal_c0),'C1':float(terminal_c1),
 'energy':float(np.sum(.5*(density[1:]+density[:-1])*np.diff(r))),
 'maxdev':float(np.max(np.abs(f-1))),'minE':float(np.min(E))}
''').body
assert isinstance(ret.value,ast.Dict)
ret.value.keys.append(ast.Constant(value='terminal'));ret.value.values.append(ast.Name(id='terminal_record',ctx=ast.Load()))
node.body[-1:]=extra+[ret];ast.fix_missing_locations(tree)
ns={'np':np};exec(compile(tree,'<return-only appendix instrumentation>','exec'),ns)
terminals=[]
for name in ['Gaussian','PowerLaw','Exponential','Flat']:
    historical=core.part3_appendix_reconstruction(name)
    measured=ns['part3_appendix_reconstruction'](name)
    ck('unchanged_appendix_history_'+name,{k:v for k,v in measured.items() if k!='terminal'}==historical)
    ck('terminal_time_consistency_'+name,measured['terminal']['time']==historical['field_final_time'])
    terminals.append({'observer':name,'last_logged':historical['last_logged'],'terminal':measured['terminal']})
result={'revision':'1.1','scope':'Formal and numerical checks only; not physical validation',
 'check_count':len(checks),'checks':checks,'Part_III_appendix_terminal_diagnostics':terminals,
 'repair_core_sha256':hashlib.sha256(CORE.read_bytes()).hexdigest(),
 'manuscript_sha256':hashlib.sha256((CORE.parent/'unified_manuscript.md').read_bytes()).hexdigest(),
 'verification_script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'versions':{'python':sys.version,'numpy':np.__version__,'sympy':s.__version__},
 'limits':['Existing 44-check notebook is a prior verification record, not replaced by this supplement.',
 'Formal radial host is on a fixed background; coupling the lapse or observer source needs further variations.',
 'QSTF information-distance statistic is optional and is not the observed residual by definition.',
 'Terminal coefficients are from the legacy appendix operator, not the conservative replacement.']}
result['regression_rerun']={}
cms=CORE.parent/'repair_bundle'/'prior_cms_repair'
if not cms.exists():cms=CORE.parent/'prior_cms_repair'
for label,directory,pattern in [('core_40',CORE.parent,'test_repair_core.py'),('CMS_56',cms,'test_odim_fixed.py')]:
    run=subprocess.run([sys.executable,'-m','unittest','discover','-s',str(directory),'-p',pattern],capture_output=True,text=True)
    if run.returncode:raise AssertionError(run.stderr)
    result['regression_rerun'][label]={'success':True,'log':run.stdout+run.stderr}
(HERE/'bridge_verification.json').write_text(json.dumps(result,indent=2)+'\n')
print('PASS:',len(checks),'checks')
for row in terminals:print(row['observer'],row['terminal'])
