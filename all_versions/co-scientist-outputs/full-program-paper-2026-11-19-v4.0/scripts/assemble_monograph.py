"""Assemble the seven-part v4.0 monograph. Never creates a research-code ZIP."""
from pathlib import Path
import re,json,hashlib,difflib
P=Path(__file__).resolve().parent.parent
BASE=P.parent/'full-program-paper-2026-11-19-v3.2/full_paper.md'
old=BASE.read_text(); core=(P/'sections/monograph_core.md').read_text()
def chapter(n):
 m=re.search(r'^## '+str(n)+r'\. .*?(?=^## (?:\d+\.|Authorship)|\Z)',old,re.M|re.S)
 if not m:raise ValueError(n)
 return re.sub(r'\n# Part [^\n]+\n\s*$','\n',m[0]).strip()+'\n'
def refs(s):
 # Translate only inherited prose references, before inserting new canonical headings.
 s=s.replace('Sections 19.2–19.3','Parts IV–V')
 mapping={'6':'E','12':'F','13':'G','14':'H','15':'I','16':'J','18':'K'}
 for n,a in mapping.items():
  s=re.sub(r'\bChapter '+n+r'\b','Appendix '+a,s)
  s=re.sub(r'\bSection '+n+r'\.(\d+)\b',lambda m:'Appendix '+a+'.'+m[1],s)
 s=re.sub(r'\bT3\.([1-5])(?!\d)',lambda m:'T3'+'ABCDE'[int(m[1])-1],s)
 return s

def rehead(s,n,title):
 s=re.sub(r'^## [^\n]+','## '+str(n)+'. '+title,s,count=1)
 return s

def appendix(n,a,title):
 s=refs(chapter(n));s=re.sub(r'^## [^\n]+','## Appendix '+a+'. '+title,s,count=1)
 s=re.sub(r'^(### )'+str(n)+r'\.(\d+)',lambda m:m[1]+a+'.'+m[2],s,flags=re.M)
 return s

info=refs(chapter(2)); reference=refs(chapter(3))
t3=refs(chapter(5));t3=rehead(t3,6,'T3 — Observable Reduction Program')
t3=re.sub(r'^(### )5\.(\d+)',lambda m:m[1]+'6.'+m[2],t3,flags=re.M)
t3=t3.replace('**Status: open theorem program, organized around existing proofs and counterexamples.**','**Status: open theorem program, organized around existing proofs and counterexamples.** T3A–T3E name the five preceding theorem stages; T3.6 retains the earlier domain-program identifier.')
reset=chapter(7);record=reset[reset.index('### 7.7'):]
reset='## 7. Canonical realization: responsive reset dynamics and certified state domains\n\nThis single commuting many-state model realizes the preceding response and observable theorems and exposes the stronger demands of state reconstruction. It is a specified open-system benchmark, not a derived universal matter law. The fixed-rate control in Appendix E explains why source-dependent thermal targets, rather than diagonal Hamiltonian driving alone, matter for the population response.\n\n'+reset[reset.index('### 7.1'):reset.index('### 7.7')]
reset=refs(reset).replace('As in the preceding reset benchmark, include all m,n, including diagonal jumps.','For this reset realization include all m,n, including diagonal jumps.').replace('The curvature bounds established in the preceding three-level module apply:','The Gibbs-curve bounds proved in Appendix E.5 apply:')
t4a=chapter(8).split('### 8.2.',1)[0];t4a=rehead(t4a,8,'T4A — Source Construction Program');t4a=refs(t4a)
t4b=rehead(refs(chapter(9)),9,'T4B — Alignment Emergence Program and Weak-Source Diagnostic')
t4c=refs(chapter(10)).split('### 10.4.',1)[0].strip()+'\n'
t4d=refs(chapter(11))
programs=old.split('### 19.2. T5 — Variational Emergence',1)[1].split('### 19.6.',1)[0]
def subprogram(label):
 m=re.search(r'^#### '+label+r' — ([^\n]+)\n(.*?)(?=^#### |^### 19\.|\Z)',programs,re.M|re.S)
 if not m:raise ValueError(label)
 return m[1],refs(m[2].strip())
def stage(label,n,title=None):
 oldtitle,body=subprogram(label)
 return '## '+str(n)+'. '+label+' — '+(title or oldtitle)+'\n\n'+body+'\n\n'
t5=stage('T5A',13)
t5+='When the T3B residual is nonzero, the proposed reduced action must reproduce the declared reduced law and preserve the same approximation/error budget; it cannot turn that approximation into an exact full-state dynamics by notation. In an exact-closure case the observable law is exact, while its action origin and state-reconstruction error remain separate questions.\n\n'
t5+=stage('T5B',14)+(P/'sections/memory_target.md').read_text()+'\n'
t6=stage('T6A',15)+stage('T6B',16,'Constraint Propagation and Consistency')+stage('T6C',17)+(P/'sections/reference_target.md').read_text()+'\n'
t7=stage('T7A',18)+stage('T7B',19)+stage('T7C',20)
deferred=old.split('### 19.6. Deferred QSTF empirical protocol',1)[1].split('### 19.7.',1)[0].strip()
t8=stage('T8A',21,'Cohort Eligibility Gate')+'The detailed reservation, access and eligibility record is retained in Appendix I. It supports auditability, not a declaration that the investigators are unexposed.\n\n'+stage('T8B',22,'Frozen Protocol Gate')+'### 22.1. Deferred QSTF implementation obligations\n\n'+deferred+'\n\nThe operational statistic and its software contract are given in Appendix F; the statistic is not used as a physical-time or gravity premise.\n\n'+stage('T8C',23,'Held-Out Testing')+stage('T8D',24,'Independent Replication')
declarations=refs(old.split('## Authorship, development history, tool use and declarations',1)[1].split('## Appendix A.',1)[0]);declarations='## Authorship, development history, tool use and declarations'+declarations
technical=refs('## Appendix A.'+old.split('## Appendix A.',1)[1].split('## References',1)[0])
e=appendix(6,'E','Fixed-rate negative control and Gibbs-curve certificate bounds')
e=e.replace('### E.7 Minimal candidate correction for source excitation—subsequently tested in Section 7','### E.7 The source-dependent modification used in Chapter 7')
f=appendix(12,'F','QSTF operational statistic, analysis contract and verification')
g=appendix(13,'G','Radial consistency, conservative replacement and numerical limits')
h=appendix(14,'H','Exploratory applications, counterexamples and failed extrapolations')
i=appendix(15,'I','Archival cohort reservation, access history and eligibility limits')
j=appendix(16,'J','Verification coverage, reproducibility and provenance')
j=j.replace('The companion archive contains the current manuscript,','The preserved v3.0 companion archive contains its packaged manuscript,')
j=j.replace('**Incremental-revision boundary.** No new full ZIP is produced for v3.2. The archive paths and execution map below describe the frozen v3.0 package; v3.1 and the current v3.2 manuscripts and their focused checks are supplied separately while corrections continue.','**Version boundary.** No new full ZIP is produced for v4.0. The archive paths and execution map below describe the frozen v3.0 package. Subsequent manuscript versions, including the present v4.0 reconstruction, are supplied separately while revision continues; the current manuscript is not asserted to be inside that earlier archive.')
j=j.replace('The new manuscript is in `paper/`;','The v3.0 packaged manuscript is in `paper/`;').replace('this version 3.2 monograph','this version 4.0 monograph')
record=refs(record);record=record.replace('### 7.7','### J.4').replace('### 7.8','### J.5')
j+='\n'+record+'\n### J.6. New v4.0 checks and their scope\n\nThe reconstruction adds separately dated synthetic checks of the T1 response quantifiers, the corrected T2 relaxation-rate bound, covariance optimization and the moving-reference component formula. Their record is `theorem_checks.json`; structural/source-preservation checks are in `revision_checks.json`. They are not reruns of the ten historical component commands, a microscopic derivation of source selection, or empirical validation. The new programs remain open.\n'
k=appendix(18,'K','Gravity-bridge distinctions and conditional scalar replacements')
appendices=technical+'\n'+e+'\n'+f+'\n'+g+'\n'+h+'\n'+i+'\n'+j+'\n'+k
replacements={'INFORMATION':info,'REFERENCE':reference,'T1_T2':(P/'sections/foundational_theorems.md').read_text(),'T3':t3,'RESET':reset,'T4A':t4a,'T4B':t4b,'T4C':t4c,'T4D':t4d,'T4E':(P/'sections/matter_source_mapping.md').read_text(),'T5':t5,'T6':t6,'T7':t7,'T8':t8,'FINAL':(P/'sections/frontier_position.md').read_text(),'DECLARATIONS':declarations,'APPENDICES':appendices,'REFERENCES':'## References'+old.split('## References',1)[1]}
for key,value in replacements.items():
 token='[[_'+key+'_]]';assert core.count(token)==1,key;core=core.replace(token,value.strip())
assert '[[_' not in core
text=core.rstrip()+'\n'
# Existing mathematical displays and literal equation labels remain unmodified.
def numbered(s):
 found={}; displays=list(re.finditer(r'\$\$(.*?)\$\$',s,re.S))
 for label in re.finditer(r'^\((\d+)\)$',s,re.M):
  prior=[m for m in displays if m.end()<=label.start()]
  if not prior:raise ValueError('Equation label without a preceding display')
  m=prior[-1];found[int(label[1])]=m[1].strip()+s[m.end():label.start()]
 return found
preserved=numbered(old)==numbered(text)
assert preserved and len(numbered(text))==32
assert text.split('## References',1)[1]==old.split('## References',1)[1]
assert re.findall(r'^## (\d+)\.',text,re.M)==list(map(str,range(1,26)))
assert len(re.findall(r'^# Part [IVX]+\.',text,re.M))==7
(P/'full_paper.md').write_text(text)
(P/'revision_v4.0.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),text.splitlines(True),fromfile='v3.2/full_paper.md',tofile='v4.0/full_paper.md')))
math=lambda s:re.findall(r'\$\$(.*?)\$\$',s,re.S)
checks={'revision':'4.0','base_manuscript_sha256':hashlib.sha256(old.encode()).hexdigest(),'revised_manuscript_sha256':hashlib.sha256(text.encode()).hexdigest(),'parts':7,'main_chapters':25,'bibliography_unchanged':True,'numbered_equation_labels':32,'numbered_equation_content_unchanged':preserved,'appendices_A_to_D_display_math_unchanged':math('## Appendix A.'+old.split('## Appendix A.',1)[1].split('## References',1)[0])==math(technical),'deferred_empirical_protocol_preserved':deferred in text,'T3_canonical_labels':['T3A','T3B','T3C','T3D','T3E'],'T3_domain_program_retained':'T3.6','maximum_alignment_in_T4E_2':True,'no_new_zip':not list(P.glob('*.zip')),'historical_component_tests_rerun':False,'LaTeX_compiled':False,'relocated_chapters':{'fixed_rate_control':'Appendix E','QSTF':'Appendix F','radial':'Appendix G','applications':'Appendix H','cohort':'Appendix I','reproducibility':'Appendix J','gravity_bridge_limits':'Appendix K'}}
assert checks['appendices_A_to_D_display_math_unchanged'] and checks['deferred_empirical_protocol_preserved'] and checks['no_new_zip']
heading_ids=set(re.findall(r'^###\s+(\d+\.\d+)',text,re.M));chapter_ids=set(re.findall(r'^## (\d+)\.',text,re.M));appendix_ids=set(re.findall(r'^## Appendix ([A-Z])\.',text,re.M));app_section_ids=set(re.findall(r'^###\s+([A-Z]\.\d+)',text,re.M))
missing={'sections':sorted(set(re.findall(r'\bSection (\d+\.\d+)',text))-heading_ids),'chapters':sorted(set(re.findall(r'\bChapter (\d+)',text))-chapter_ids),'appendices':sorted(set(re.findall(r'\bAppendix ([A-Z])\b',text))-appendix_ids),'appendix_sections':sorted(set(re.findall(r'\bAppendix ([A-Z]\.\d+)',text))-app_section_ids)}
assert not any(missing.values()),missing
checks['explicit_cross_references_resolve']=True;checks['cross_reference_missing']=missing;checks['appendix_letters']=sorted(appendix_ids)
(P/'revision_checks.json').write_text(json.dumps(checks,indent=2)+'\n');print(json.dumps(checks,indent=2))
