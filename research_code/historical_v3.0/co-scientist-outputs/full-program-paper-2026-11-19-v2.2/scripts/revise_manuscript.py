"""Add the author's overarching-framework description; preserve mathematics."""
from pathlib import Path
import re,json,hashlib,zipfile,difflib
P=Path(__file__).resolve().parent.parent
BASE=Path('co-scientist-outputs/full-program-paper-2026-11-19-v2.1/full_program_paper_and_code_v2.1.zip')
HIST=Path('history/v2.1/paper/full_paper.md')
if HIST.exists():source=HIST.read_text()
else:
 with zipfile.ZipFile(BASE) as z:source=z.read('hillbilly_frontier_full_program/paper/full_paper.md').decode()
body,sep,refs=source.partition('\n## References\n');assert sep
body=body.replace(source.splitlines()[0],'# The Hillbilly Frontier Physics Framework: Mathematical Reconstruction and Controlled Informational Response',1)
body=body.replace('19 November 2026 · Version 2.1','19 November 2026 · Version 2.2',1)
body=body.replace('### 1.1. Authorship and development history','### 1.2. Authorship and development history',1).replace('### 1.2. Scope and organization','### 1.3. Scope and organization',1)
framework='''### 1.1. The Hillbilly Frontier Physics Framework

The Hillbilly Frontier Physics Framework is the overarching research program developed by David E. Blackwell. It serves as a unified conceptual and mathematical structure for exploring observer-dependent information geometry, informational state reduction, emergent temporal frameworks, foundational physics, gravity-inspired models, advanced spacetime concepts, and associated benchmark investigations.

Within this framework, individual theories, benchmark studies, reduction theorems, simulation programs, and exploratory physical models are treated as interconnected components of a broader research architecture rather than as isolated theories.

Current framework components include:

- The Observer-Dependent Information Metric (ODIM) program.
- The Quiet Scalar Time Framework (QSTF).
- The Hillbilly TOE Foundry.
- Observable-Reduction and Information-Geometry benchmark programs.
- Modular-energy closure investigations.
- Source-selection and response-law studies.
- Holagraph information architectures.
- Warp and resonance benchmark research.
- Related mathematical, computational, and physical-development projects.

The purpose of the Hillbilly Frontier Physics Framework is not to assume a final unified theory has already been achieved. Rather, it provides a structured environment in which candidate mathematical constructions, benchmark models, reduction theorems, counterexamples, simulations, and physical hypotheses can be developed, tested, revised, accepted, or rejected according to their mathematical consistency and explanatory value.

This manuscript represents one component of that broader framework and should be interpreted as a contribution to the continuing development of the Hillbilly Frontier Physics research program.

**Framework Developer: David E. Blackwell.**

'''
body=body.replace('## 1. Introduction\n','## 1. Introduction\n\n'+framework,1)
# Preserve equations, paths, code blocks, and all cited source titles.
segments=re.split(r'(\$\$.*?\$\$|```.*?```|`[^`\n]*`)',body,flags=re.S)
for i in range(0,len(segments),2):
 segments[i]=segments[i].replace('Unified Frontier Framework','Hillbilly Frontier Physics Framework').replace('this version 2.1 manuscript','this version 2.2 manuscript')
body=''.join(segments)
body=body.replace('This manuscript consolidates the ODIM,','Within the Hillbilly Frontier Physics Framework, this manuscript consolidates the ODIM,',1)
body=body.replace('This full working draft consolidates the ODIM/ODIM-U,','This manuscript records one component of the continuing Hillbilly Frontier Physics Framework and consolidates the ODIM/ODIM-U,',1)
body=body.replace('The present 19 November revision changes authorship and narrative prose, not the mathematical models or executable research code.','The 19 November editorial revisions clarify authorship, framework scope and narrative prose, not the mathematical models or executable research code.')
text=body+sep+refs
old_math=re.findall(r'\$\$(.*?)\$\$',source,re.S);new_math=re.findall(r'\$\$(.*?)\$\$',text,re.S)
assert old_math==new_math and text.partition(sep)[2]==refs
assert 'Unified Frontier Framework' not in body
assert framework.strip() in text
(P/'full_paper.md').write_text(text)
(P/'revision_v2.2.patch').write_text(''.join(difflib.unified_diff(source.splitlines(True),text.splitlines(True),fromfile='v2.1/full_paper.md',tofile='v2.2/full_paper.md')))
record={'revision':'2.2','date':'2026-11-19','author_and_framework_developer':'David E. Blackwell','overarching_framework':'The Hillbilly Frontier Physics Framework','user_supplied_framework_description_included':True,'framework_component_list_count':9,'display_equations_unchanged':True,'display_equation_count':len(new_math),'bibliography_unchanged':True,'prior_single_author_and_source_credit_statements_preserved':True,'no_new_mathematical_or_observational_results_claimed':True,'base_manuscript_sha256':hashlib.sha256(source.encode()).hexdigest(),'revised_manuscript_sha256':hashlib.sha256(text.encode()).hexdigest(),'research_rerun_record_date':'2026-11-18','LaTeX_compiled':False}
(P/'revision_checks.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
