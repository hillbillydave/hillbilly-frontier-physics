"""Apply the focused T4C/T4D/T4E revision to v3.0; do not build an archive."""
from pathlib import Path
import re,json,hashlib,difflib
P=Path(__file__).resolve().parent.parent
BASE=P.parent/'full-program-paper-2026-11-19-v3.0/full_paper.md'
old=BASE.read_text();text=old
def once(a,b):
 global text
 if text.count(a)!=1:raise ValueError('Expected one revision anchor: '+a[:120])
 text=text.replace(a,b,1)
once('Version 3.0 · 19 November 2026','Version 3.1 · 19 November 2026')
once('Source selection and alignment are not derived.','The exact covariance-orthogonal decomposition gives $r_{KM}^2=1/(1+\\eta)$, with $\\eta$ equal to the leading weak-static entropy ratio. Physical source selection and a mechanism producing alignment are not derived.')
start=text.index('### 1.2. The theorem ladder');end=text.index('### 1.3.',start)
ladder=r'''### 1.2. The theorem ladder and its dependency structure

The checked stages retain their stated domains: T1 and T2 are conditional benchmark/reduction results, and T3 is an observable theorem rather than universal state reduction. T4C is proved covariance geometry at fixed reference; T4D is proved threshold theory for the weak-static-source limit. Neither closes physical source selection or provides a universal finite-history certificate.

| Program | Stage | Target | Status |
|---|---|---|---|
| Foundations | T1 | Matter–State Excitation | Checked, conditional thermal benchmark |
| Foundations | T2 | Controlled Reduction | Checked, under declared contraction/invariance assumptions |
| Foundations | T3 | Observable Reduction | Checked, fixed-reference closure and error theorems |
| Alignment | T4A | Source Construction | In progress; microscopic construction open |
| Alignment | T4B | Alignment Emergence | In progress; physical mechanism open |
| Alignment | T4C | Alignment Stability | Proven, exact fixed-reference covariance identity |
| Alignment | T4D | Reduction Threshold Theory | Proven, weak-static asymptotic criterion |
| Alignment | T4E | Matter-to-Source Mapping | In progress; dominant missing physical link |
| Emergence | T5 | Variational Emergence | Future target |
| Emergence | T6 | State–Metric Coupling | Future target |
| Emergence | T7 | Information-to-Gravity Matching | Future target |
| Validation | T8 | Empirical Validation | Future target; no confirmatory result reported |

T4C converts orthogonal contamination into an exact alignment score. T4D turns that score into a necessary-and-sufficient asymptotic tolerance test in the declared commuting benchmark. T4E must still derive the physical map from matter to the source operator, with an independently justified reference and bath protocol. T5–T7 are not algebraic consequences of these results. T8 additionally requires an eligible cohort and a discriminating, preregistered protocol.

'''
text=text[:start]+ladder+text[end:]
once('T4A–T4E and T5–T8 |','Unresolved T4A/T4B/T4E and T5–T8 |')
once('## 8. T4A — Microscopic source selection','## 8. T4A source construction and T4E matter-to-source mapping\n\n### 8.1. T4A — Microscopic source construction')
start=text.index('## 9. T4B')
text=text[:start]+(P/'sections/matter_to_source.md').read_text()+'\n'+text[start:]
start=text.index('## 10. T4C');end=text.index('# Part IV.',start)
optimization=text.split('## 10. T4C — An information-geometric selection principle',1)[1].split('## 11.',1)[0].strip()
legacy=text.split('### 11.1. T4D: descriptive alignment tiers',1)[1].split('# Part IV.',1)[0]
tiers,classes=legacy.split('### 11.2. T4E: source classification',1)
program=(P/'sections/alignment_program.md').read_text().replace('[[_OPTIMIZATION_]]',optimization).replace('[[_TIERS_]]',tiers.strip()).replace('[[_CLASSES_]]',classes.strip())
text=text[:start]+program+'\n'+text[end:]
once('The 20 new checks in `monograph_checks.json` are identified separately as synthetic consistency tests of mathematical examples and threshold arithmetic.','The v3.0 record `monograph_checks.json` contains 20 synthetic consistency checks. The incremental v3.1 alignment checks are recorded separately in `alignment_checks.json`; neither record is observational evidence.')
once('### 16.3. Archive and execution map','### 16.3. Archive and execution map\n\n**Incremental-revision boundary.** No new full ZIP is produced for v3.1. The archive paths and execution map below describe the frozen v3.0 package; the current v3.1 manuscript and its focused checks are supplied separately while corrections continue.')
once('this version 3.0 monograph','this version 3.1 monograph')
once('For a strict finite-$J$ certificate, a margin and bounds on the higher-order terms are needed.','An explicit finite-$J$ operating-domain certificate needs a separate finite-source estimate; Chapter 11 distinguishes a limiting threshold from a quantified operating domain.')
once('### 19.1. The next T4 construction','### 19.1. Priority: T4E matter-to-source mapping')
once('The next candidate should specify its microscopic interaction and admissible controls before computing reduction performance.','The next candidate should prioritize T4E: derive the physical matter-to-source map and specify its microscopic interaction and admissible controls before computing reduction performance.')
once('The alignment theorem makes that distinction quantitative. Its primary frontier is now **T4 Source Selection**:','T4C makes alignment an exact function of orthogonal/aligned source variance, and T4D proves the weak-static threshold criterion. The dominant remaining physical target is **T4E Matter-to-Source Mapping**, within the broader **T4 Source Selection** frontier:')
assert '[[_' not in text
refs=old.split('## References',1)[1];assert text.split('## References',1)[1]==refs
# Keep TeX compatible with the native Word math parser.
text=re.sub(r'\{\\rm\s+([A-Za-z]+)\}',lambda m:r'{\mathrm{'+m[1]+'}}',text)
(P/'full_paper.md').write_text(text)
(P/'revision_v3.1.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),text.splitlines(True),fromfile='v3.0/full_paper.md',tofile='v3.1/full_paper.md')))
record={'revision':'3.1','base_manuscript_sha256':hashlib.sha256(old.encode()).hexdigest(),'revised_manuscript_sha256':hashlib.sha256(text.encode()).hexdigest(),'full_zip_created':False,'bibliography_unchanged':text.split('## References',1)[1]==refs,'six_part_structure_retained':len(re.findall(r'^# Part [IVX]+\.',text,re.M))==6,'main_chapters':len(re.findall(r'^## \d+\.',text,re.M)),'numbered_equation_labels_unchanged':re.findall(r'^\(\d+\)$',old,re.M)==re.findall(r'^\(\d+\)$',text,re.M),'display_equations':text.count('$$')//2,'T4C_scope':'Exact geometric identity; covariance quotient/centered space, positive source variance, nonzero a for eta.','T4D_scope':'Exact weak-static limit threshold; not a general finite-source equality.','dominant_open_target':'T4E matter-to-source mapping','LaTeX_compiled':False}
assert record['main_chapters']==20 and record['six_part_structure_retained'] and record['numbered_equation_labels_unchanged']
(P/'revision_checks.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
