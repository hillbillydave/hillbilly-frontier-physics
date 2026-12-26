"""Build the v3.2 manuscript-only program revision from frozen v3.1 Markdown."""
from pathlib import Path
import re,json,hashlib,difflib
P=Path(__file__).resolve().parent.parent
BASE=P.parent/'full-program-paper-2026-11-19-v3.1/full_paper.md'
old=BASE.read_text();text=old
def once(a,b):
 global text
 if text.count(a)!=1:raise ValueError('Expected one revision anchor: '+a[:120])
 text=text.replace(a,b,1)
once('Version 3.1 · 19 November 2026','Version 3.2 · 19 November 2026')
once('| Emergence | T5 | Variational Emergence | Future target |','| Emergence | T5 | Variational Emergence | Open theorem programs T5A–T5B |')
once('| Emergence | T6 | State–Metric Coupling | Future target |','| Emergence | T6 | State–Metric Coupling | Open theorem programs T6A–T6C |')
once('| Emergence | T7 | Information-to-Gravity Matching | Future target |','| Emergence | T7 | Information-to-Gravity Matching | Open theorem programs T7A–T7C |')
once('| Validation | T8 | Empirical Validation | Future target; no confirmatory result reported |','| Validation | T8 | Empirical Validation | Open empirical gates T8A–T8D; no confirmatory result |')
once('T8 additionally requires an eligible cohort and a discriminating, preregistered protocol.','T8 additionally requires an eligible cohort and a discriminating, preregistered protocol. Section 19 defines the T5A–T8D programs and gates; their specification is not their completion.')
once('| Future objective | A planned theorem or test with a success criterion | Unresolved T4A/T4B/T4E and T5–T8 |','| Theorem program / empirical gate | A declared proof or testing obligation with success and failure criteria | T3.6, unresolved T4A/T4B/T4E and T5A–T8D |')
once('## 6. Fixed-rate control: closure without source response',(P/'sections/reduction_domain.md').read_text()+'## 6. Fixed-rate control: closure without source response')
once('The incremental v3.1 alignment checks are recorded separately in `alignment_checks.json`; neither record is observational evidence.','The v3.1 alignment checks are preserved in that checkpoint; v3.2 reruns the 16 focused alignment checks and adds program-structure/component checks, recorded separately in `alignment_checks.json` and `program_checks.json`. None is observational evidence or completion of an open theorem program.')
once('**Incremental-revision boundary.** No new full ZIP is produced for v3.1. The archive paths and execution map below describe the frozen v3.0 package; the current v3.1 manuscript and its focused checks are supplied separately while corrections continue.','**Incremental-revision boundary.** No new full ZIP is produced for v3.2. The archive paths and execution map below describe the frozen v3.0 package; v3.1 and the current v3.2 manuscripts and their focused checks are supplied separately while corrections continue.')
once('this version 3.1 monograph','this version 3.2 monograph')
start=text.index('The manuscript does not establish joint state–metric–reference variation,',text.index('## 17.'))
end=text.index('Several failed claims',start)
text=text[:start]+'''The remaining frontier consists of three unclosed bridges: physically derived source selection and alignment (T4A/T4B/T4E); microscopic-to-variational and coupled-geometric emergence (T5A–T7C); and eligible, prespecified empirical testing (T8A–T8D). T3.6 separately characterizes the domains of state-reconstruction certificates. Chapter 19 specifies the questions, success criteria, obstructions and current status of these programs; its final Frontier Table separates proved mathematics from missing physical derivations and unperformed tests. Defining a program does not supply its solution or establish propulsion or observational confirmation.

'''+text[end:]
start=text.index('Appendix C supplies a source-normalized branch under explicit independent-scalar assumptions;')
end=text.index('At a full-rank equality reference,',start)
text=text[:start]+'''Appendix C retains the original independent-scalar nonminimal parent action, its bulk variations and a source-normalized conditional Yukawa branch. The Einstein–Hilbert normalization and matter metric are inputs. This is a formal branch result, not a derivation of Newton's constant or an equivalence to the composite informational theory. The joint-variation and matching obligations are defined as T6A and T7A–T7C below.

'''+text[end:]
once('These are the distinctions T5–T7 must resolve.','These distinctions define the T5A action question and T6A joint-variation obligations in Sections 19.2–19.3.')
once('# Part VI. Future Theorem Programs','# Part VI. Theorem Programs and Validation Gates')
start=text.index('### 19.2. T5–T8 objectives');end=text.index('## 20.',start)
deferred=text.split('### 19.3. Deferred QSTF empirical protocol',1)[1].split('## 20.',1)[0].strip()
text=text[:start]+(P/'sections/theorem_programs.md').read_text()+'### 19.6. Deferred QSTF empirical protocol\n\n'+deferred+'\n\n'+(P/'sections/frontier_table.md').read_text()+text[end:]
assert '[[_' not in text
refs=old.split('## References',1)[1];assert text.split('## References',1)[1]==refs
(P/'full_paper.md').write_text(text)
(P/'revision_v3.2.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),text.splitlines(True),fromfile='v3.1/full_paper.md',tofile='v3.2/full_paper.md')))
def block(s,a,b):return s.split(a,1)[1].split(b,1)[0]
record={'revision':'3.2','base_manuscript_sha256':hashlib.sha256(old.encode()).hexdigest(),'revised_manuscript_sha256':hashlib.sha256(text.encode()).hexdigest(),'full_zip_created':False,'bibliography_unchanged':text.split('## References',1)[1]==refs,'six_part_structure_retained':len(re.findall(r'^# Part [IVX]+\.',text,re.M))==6,'main_chapters':len(re.findall(r'^## \d+\.',text,re.M)),'numbered_equation_labels_unchanged':re.findall(r'^\(\d+\)$',old,re.M)==re.findall(r'^\(\d+\)$',text,re.M),'T3_proofs_unchanged':block(old,'## 5. T3','### 5.7.')==block(text,'## 5. T3','### 5.7.'),'benchmarks_unchanged':block(old,'## 6. Fixed-rate','# Part III.')==block(text,'## 6. Fixed-rate','# Part III.'),'T4_mathematics_unchanged':block(old,'## 8. T4A','# Part IV.')==block(text,'## 8. T4A','# Part IV.'),'technical_appendices_unchanged':block(old,'## Appendix A.','## References')==block(text,'## Appendix A.','## References'),'deferred_empirical_protocol_unchanged':deferred==block(text,'### 19.6. Deferred QSTF empirical protocol','### 19.7.').strip(),'no_new_zip':not list(P.glob('*.zip')),'programs_remain_open':True,'LaTeX_compiled':False}
assert record['main_chapters']==20 and all(record[k] for k in ['six_part_structure_retained','numbered_equation_labels_unchanged','T3_proofs_unchanged','benchmarks_unchanged','T4_mathematics_unchanged','technical_appendices_unchanged','deferred_empirical_protocol_unchanged','no_new_zip'])
(P/'revision_checks.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
