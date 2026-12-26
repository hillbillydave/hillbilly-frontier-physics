"""Assemble v3.0 from its authored core and the frozen v2.3 technical checkpoint."""
from pathlib import Path
import re,json,zipfile,hashlib,difflib
P=Path(__file__).resolve().parent.parent
BASE=Path('co-scientist-outputs/full-program-paper-2026-11-19-v2.3/full_program_paper_and_code_v2.3.zip')
ROOT='hillbilly_frontier_full_program/'
if BASE.exists():
 with zipfile.ZipFile(BASE) as z:old=z.read(ROOT+'paper/full_paper.md').decode()
else:old=Path('history/v2.3/paper/full_paper.md').read_text()
def chapter(n):
 m=re.search(r'^## '+str(n)+r'\. .*\n',old,re.M);start=m.end();end=re.search(r'^## (?:\d+\.|Authorship)',old[start:],re.M)
 return old[start:start+end.start() if end else len(old)].split('\n# Part ')[0].strip()
def between(start,end):return old.split(start,1)[1].split(end,1)[0].strip()
chapmap={3:'2',4:'12',5:'18',6:'C',7:'3',8:'A',9:'B',11:'6',12:'7',13:'13',14:'12',15:'15',16:'14'}
def relocate(s,n,new=None):
 new=new or chapmap[n]
 s=re.sub(r'^(#{3,6} )'+str(n)+r'(?=\.)',lambda m:m[1]+new,s,flags=re.M)
 s=s.replace('Appendix A','Chapter 16')
 def reference(m):
  n=int(m[1]);suffix=m[2]
  if n==12 and suffix=='.4':return 'Section 9.3'
  if n not in chapmap:return m[0]
  v=chapmap[n]
  return ('Appendix ' if v.isalpha() else 'Section ')+v+suffix
 return re.sub(r'\bSection (\d+)((?:\.\d+)*)',reference,s)
fixed=relocate(chapter(11),11)
fixed=fixed.replace('T3 complete for the unified framework','Universal physical/state-reduction completion of T3 for the framework')
responsive=chapter(12)
start=responsive.index('### 12.4');end=responsive.index('### 12.5')
responsive=responsive[:start]+'''### 12.4 State reconstruction is the additional test

Exact closure does not imply small discarded entropy. Chapter 9 proves the weak-static alignment formula and explains the inherited source's limiting ratio near 48.778. The positive result below instead assumes an aligned Gibbs-segment source and proves a uniform history-domain bound. Its source selection remains an input.

'''+responsive[end:]
needle='Thus the operator-affinity condition holds for every J, every finite N and every diagonal M in this family.'
responsive=responsive.replace(needle,'''**Proof.** With jumps $L_{mn}=\\sqrt{\\gamma\\pi_{J,m}}|m\\rangle\\langle n|$ for every pair, the gain sum is $\\gamma\\pi_J\\operatorname{Tr}\\rho$ and $\\sum_{mn}L_{mn}^\\dagger L_{mn}=\\gamma I$. Hence the adjoint acts on any observable as $\\mathcal L_J^\\dagger(A)=i[H_J,A]+\\gamma[\\operatorname{Tr}(\\pi_JA)I-A]$. For $A=K$, commutation removes the Hamiltonian term, proving the displayed identity.

'''+needle)
responsive=responsive.replace('At small J around the bare reference,','''**Susceptibility theorem and proof.** Here $\\sigma=\\pi_0$, $K=\\beta_TH$, $\\beta_T>0$, $\\gamma>0$, $g_J\\ne0$, and $H,M$ commute. Differentiating the normalized Gibbs exponential gives $\\partial_J\\pi_J|_0=-\\beta_Tg_J\\sigma[M-\\langle M\\rangle_\\sigma I]$. Taking its $K$ expectation yields, at small J around the bare reference,''')
responsive=responsive.replace('For Fourier convention exp(−iωt),','Substitute this expansion into the exact scalar equation and take Fourier convention exp(−iωt). The stable linear response is')
responsive=responsive.replace('For nonzero β_Tg_J, nonzero linear source response is therefore equivalent to nonzero covariance.','For nonzero β_Tg_J, nonzero linear source response is therefore equivalent to nonzero covariance. This is an iff statement about linear susceptibility at the bare reference, not a claim that zero covariance excludes every higher-order response.')
responsive=relocate(responsive,12)
qstf=relocate(chapter(4),4)
software=chapter(14)
software=re.sub(r'^(### )14\.([123])',lambda m:m[1]+'12.'+str(int(m[2])+3),software,flags=re.M)
qstf+='\n\n'+software
space=relocate(chapter(5),5)
space=space.replace('The next section supplies the later independent-scalar bulk variation of its original nonminimal sector,','Appendix C supplies the independent-scalar bulk variation of its original nonminimal sector,')
space=space.replace('The following section supplies a source-normalized branch under explicit independent-scalar assumptions;','Appendix C supplies a source-normalized branch under explicit independent-scalar assumptions;')
a=relocate(chapter(8),8);b=relocate(chapter(9),9);c=relocate(chapter(6),6)
b=b.replace('A new counterexample within D1 is important:','A counterexample within D1 shows that,').replace('Finally, stable-mode elimination can produce memory, initial-slip terms and colored noise rather than a unique local action. the action-emergence proposal','Stable-mode elimination can produce memory, initial-slip terms and colored noise rather than a unique local action. The action-emergence proposal').replace('| the action-emergence proposal unique local scalar action |','| Unique local scalar action from the action-emergence proposal |')
c=c.replace('The gravity track is now the primary research priority; QSTF confirmation and new applications are not substituted for it.','The gravity-matching track remains a future target beyond the present T4 source-selection frontier. QSTF confirmation remains a separately gated empirical track.')
c=c.replace('No author approval of that choice is inferred.','This branch assumption is not a measurement of the physical matter metric.')
c=c.replace('This is the next central closure problem, not a minor correction to the exterior coefficient.','This is a remaining physical closure problem for T6–T7, not a minor correction to the exterior coefficient.')
c=c.replace('the minimal replacement action in the synthesis paper','the explicitly postulated replacement action in Chapter 18')
d=between('## Appendix B. Additional short derivations','## References')
d=d.replace('### B.','### D.').replace('Indefinite Part II gradient block','Indefinite Frontier II gradient block')
apps='\n\n'.join(['## Appendix A. Exact thermal benchmark supporting T1',a,'## Appendix B. Controlled transverse reduction supporting T2',b,'## Appendix C. Conditional independent-scalar gravity record',c,'## Appendix D. Additional short derivations',d])
repro=chapter(18)
repro=repro.replace('The 19 November revisions clarify authorship, framework scope, the certificate assumptions and error-reporting convention without changing the benchmark dynamics or executable research code.','The earlier 19 November v2.x revisions clarified authorship, framework scope, certificate assumptions and the error-reporting convention. The v3.0 monograph reorganizes the argument and expands proofs; the inherited benchmark dynamics and executable scientific payload remain unchanged.')
corpus=between('### 2.1. Source corpus and version control','### 2.2.')
repro='### 16.1. Source corpus and coverage\n\n'+corpus+'\n\n### 16.2. Historical test execution\n\n'+repro
execution=between('## Appendix A. Complete archive and execution map','## Appendix B.')
execution=execution.replace('version 2.3 manuscript','version 3.0 monograph')
execution='### 16.3. Archive and execution map\n\n'+execution
emp=chapter(17).split('The proposed target is',1)[1];emp='The proposed target is'+emp
emp=emp.replace('this paper','this monograph')
declarations=between('## Authorship, development history, tool use and declarations','## Appendix A.')
declarations='## Authorship, development history, tool use and declarations\n\n'+declarations
refs='## References'+old.split('## References',1)[1]
fragments={'FOUNDATIONS':relocate(chapter(3),3),'SIGNED':relocate(chapter(7),7),'FIXED':fixed,'RESPONSIVE':responsive,'QSTF':qstf,'RADIAL':relocate(chapter(13),13),'APPLICATIONS':relocate(chapter(16),16),'COHORT':relocate(chapter(15),15),'REPRODUCIBILITY':repro,'EXECUTION_MAP':execution,'SPACETIME':space,'EMPIRICAL':emp,'DECLARATIONS':declarations.replace('Appendix A','Chapter 16'),'APPENDICES':apps,'REFERENCES':refs}
text=(P/'sections/monograph_core.md').read_text()
for k,s in fragments.items():text=text.replace('[[_'+k+'_]]',s)
assert '[[_' not in text
text=text[:text.index('## References')]+refs
# Equation labels inherited from the checkpoint are reordered with the argument.
labels=re.findall(r'^\((\d+)\)$',text,re.M);assert len(labels)==32 and len(set(labels))==32
number_map={n:str(i+1) for i,n in enumerate(labels)}
text=re.sub(r'^\((\d+)\)$',lambda m:'('+number_map[m[1]]+')',text,flags=re.M)
text=re.sub(r'((?:Eq\.|Equation|Equations) )\((\d+)\)(?:–\((\d+)\))?',lambda m:m[1]+'('+number_map[m[2]]+')'+('–('+number_map[m[3]]+')' if m[3] else ''),text)
text=text.replace('Here M is the third field of Part II,','Here M is the third field of the Frontier II model,').replace('The distinct quadratic energy used in Part III','The distinct quadratic energy used in Frontier III').replace('The printed Part III stencil','The printed Frontier III stencil')
# Normalize legacy-style TeX font switches for the native Word math parser.
text=re.sub(r'\{\\rm\s+([A-Za-z]+)\}',lambda m:r'{\mathrm{'+m[1]+'}}',text)
# No invented external contributors or new empirical outcomes are introduced.
(P/'full_paper.md').write_text(text)
(P/'revision_v3.0.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),text.splitlines(True),fromfile='v2.3/full_paper.md',tofile='v3.0/full_paper.md')))
record={'revision':'3.0','base_manuscript_sha256':hashlib.sha256(old.encode()).hexdigest(),'revised_manuscript_sha256':hashlib.sha256(text.encode()).hexdigest(),'six_part_monograph':len(re.findall(r'^# Part [IVX]+\.',text,re.M))==6,'chapters':len(re.findall(r'^## \d+\.',text,re.M)),'bibliography_unchanged':text.split('## References',1)[1]==old.split('## References',1)[1],'historical_equation_label_map':number_map,'historical_numbered_equations_retained':len(labels),'display_equation_count':text.count('$$')//2,'equations_and_proofs_reorganized_and_expanded':True,'physical_source_selection':'OPEN','alignment_tiers_are_not_certificates':True,'instantaneous_rate_scope_retained':True,'historical_science_rerun_date':'2026-11-18','LaTeX_compiled':False}
record['cross_reference_checks']={'reset_certificate_points_to_model': 'generator of Section 7.1' in text,'alignment_threshold_points_to_T4B': 'directional threshold of Section 9.3' in text,'derivation_target_points_to_history_certificate': 'stated in Section 7.5' in text}
assert all(record['cross_reference_checks'].values())
assert record['six_part_monograph'] and record['chapters']==20 and record['bibliography_unchanged']
(P/'revision_checks.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
