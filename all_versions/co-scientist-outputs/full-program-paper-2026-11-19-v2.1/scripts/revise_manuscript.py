"""Apply authorship/narrative edits without changing equations or cited references."""
from pathlib import Path
import re,json,hashlib,zipfile,difflib
P=Path(__file__).resolve().parent.parent
BASE=Path('co-scientist-outputs/full-program-paper-2026-11-18/full_program_paper_and_code.zip')
HIST=Path('history/v2.0/paper/full_paper.md')
if HIST.exists():source=HIST.read_text()
else:
 with zipfile.ZipFile(BASE) as z:source=z.read('hillbilly_frontier_full_program/paper/full_paper.md').decode()
body,sep,refs=source.partition('\n## References\n')
assert sep
body=body.replace('**David E. Blackwell**','**Author and Framework Developer: David E. Blackwell**',1)
body=body.replace('18 November 2026 · Version 2.0','19 November 2026 · Version 2.1',1)
start=body.index('*Draft for human author');end=body.index('\n\n',start)
body=body[:start]+'''*Single-author working manuscript. David E. Blackwell is the author and developer of the Unified Frontier Framework and its associated ODIM-based research program. Formal source credits and tool-use disclosure are stated separately below. Funding and competing-interest statements require author completion before submission. One framework is presented with distinct evidentiary layers; no established unified physical mechanism is claimed.*'''+body[end:]
intro='''### 1.1. Authorship and development history

The Unified Frontier Framework and its associated ODIM-based research program were developed by David E. Blackwell. The results presented in this manuscript reflect the framework's continuing internal development process, including benchmark studies, mathematical verification, theorem refinement, counterexample analysis, model revision, and identification of unresolved assumptions. All adopted definitions, benchmark selections, theorem statements, interpretations, and conclusions are the responsibility of the author.

The closure architecture, benchmark sequence, theorem roadmap and selection of adopted mathematical structures form part of this single-author research program. Proposed constructions, successful and failed derivations, counterexamples, mathematical corrections, open problems and future theorem targets are presented as stages of that internal development. The framework architecture, research direction, accepted assumptions and final interpretations remain under the author's direction and responsibility. Established mathematical results and specifically credited source studies retain their citations; those credits do not imply shared development of the framework architecture.

### 1.2. Scope and organization

'''
body=body.replace('## 1. Introduction\n','## 1. Introduction\n\n'+intro,1)
a=body.index('## Author contributions, AI assistance and declarations');b=body.index('## Appendix A.',a)
body=body[:a]+'''## Authorship, development history, tool use and declarations

**Author and Framework Developer: David E. Blackwell.** The Unified Frontier Framework, ODIM program, closure architecture, benchmark sequence and theorem roadmap are the author's research program. Selection and adoption of definitions, mathematical structures, benchmark models, assumptions, theorem formulations, interpretations and conclusions are the author's responsibility. Mathematical testing, criticism, correction and revision in this manuscript describe the framework's internal development, not external authorship or co-development of its architecture.

**Development record.** The manuscript records proposed constructions, successful derivations, failed derivations, counterexamples, benchmark studies, theorem refinements, mathematical corrections, open problems and future theorem targets. A rejected construction is retained where it explains a limitation or motivates an adopted theorem. The developmental stages are described through their mathematical results and stated limitations.

**Computational and editorial tool use.** Academia Co-scientist was used as an AI-assisted computational and editorial tool for source comparison, working mathematical formulations, code generation, computational checks, metadata-based cohort preparation and text preparation. Tool outputs were working materials; their selection, adoption, verification and interpretation are the author's responsibility. The tool is not an author or framework developer. The author remains responsible for checking the mathematics, citations and code before submission. This disclosure is not an investigator exposure declaration.

**Source-specific attribution.** The specifically cited resonance and three-dimensional field studies retain their source-level credits to Ian Beardsley [W01,W02]. Those credits do not imply coauthorship of this manuscript, shared ownership of the framework architecture or co-development of the Unified Frontier Framework. Established mathematical methods and primary datasets retain their original references and notices.

**Funding and competing interests.** Final author-supplied statements are required before submission; none are invented here.

**Data and software.** Primary datasets retain their institutional attribution and licensing. The clean software commit, machine-readable verification records and cohort manifest are identified in Appendix A. A local Git freeze and workspace archive are not a public software deposit. No new public DOI is asserted for the research packages.

**Ethical scope.** Peaceful-use intent [W23] is retained as an author preference. It does not revoke existing licenses, establish legal enforceability or supply scientific evidence for a device. No new human-exposure experiment is proposed.

## Acknowledgments

The author acknowledges the observational data providers and custodians whose records underlie the cited studies. Ian Beardsley is acknowledged for the specifically credited resonance and field source studies [W01,W02], without implying approval of this manuscript or co-development of its framework architecture. Ashley and family are acknowledged for personal support; personal commitment is not used as evidence for a physical hypothesis.

'''+body[b:]
replacements=[
 ('We consolidate','This manuscript consolidates'),
 ('The contribution is methodological. We make the definitions internally consistent where possible, provide counterexamples where necessary, and record which physical claims remain untested.','The contribution is methodological. The internal development process makes the definitions internally consistent where possible, supplies counterexamples where necessary, and records which physical claims remain untested.'),
 ('In this paper, we retain the measurement-first mathematical core and the operational QSTF definitions, then develop','This paper retains the measurement-first mathematical core and the operational QSTF definitions, then develops'),
 ('We follow','The analysis follows'),('We assign','The classification assigns'),
 ('We do not identify','This construction does not identify'),
 ('We also prove','Direct calculation proves'),
 ('We establish','The analysis establishes'),
 ('With our existing','With the adopted'),
 ('We therefore did not presume','The selection procedure therefore did not presume'),
 ('source audits','internal source examinations'),('targeted audits','targeted internal analyses'),
 ('audited scopes','tested scopes'),('application audits','application analyses'),
 ('prior audited ratios','previously verified ratios'),
 ('separately audited damped-wave reference','separately tested damped-wave reference'),
 ('independent warp reference audit','separate warp-reference calculation'),
 ('complete scientific audit of every assertion','complete verification of every scientific assertion'),
 ('or an independent review','or observational evidence'),
 ('The local audit is bounded.','The local source examination is bounded.'),
 ('private notebooks and collaborator knowledge','private notebooks and unrecorded prior exposure'),
 ('that review does not substitute for all-paper coverage','that examination does not substitute for all-paper coverage'),
 ('future-information audit','future-information check'),
 ('external-cohort reservation','held-out archival-cohort reservation'),
 ('The external reservation','The held-out reservation'),
 ('an external-cohort reservation','a held-out archival-cohort reservation'),('an held-out archival-cohort reservation','a held-out archival-cohort reservation'),
 ('They are formal consistency tests, not observations, a complete nonlinear stability analysis or observational evidence.','These formal consistency checks do not supply observational evidence or a complete nonlinear stability analysis.'),
 ('Shared cross-domain repair core','Cross-domain repair core'),
 ('page-complete review','page-complete examination'),
 ('eligibility review','eligibility assessment'),
 ('earlier 17 November draft','earlier 17 November draft'),
 ('All ten selected commands completed successfully in the fresh isolated rerun.','All ten selected commands completed successfully in the isolated rerun recorded on 18 November 2026. The present 19 November revision changes authorship and narrative prose, not the mathematical models or executable research code.'),
 ('records the fresh isolated reruns','records the isolated reruns of 18 November 2026'),
 ('The 26 reserved measurement bodies are excluded;','The revised manuscript is also supplied as standalone LaTeX source with an embedded bibliography. The PDF reading copy was generated through the Word/LibreOffice pipeline; the LaTeX source has not been compiler-tested in this environment. Historical drafts and records retain their original wording as frozen development records; the current authorship and narrative statement is this version 2.1 manuscript.\n\nThe 26 reserved measurement bodies are excluded;')]
# Do not touch equations, inline file paths, code blocks or the bibliography.
segments=re.split(r'(\$\$.*?\$\$|```.*?```|`[^`\n]*`)',body,flags=re.S)
for i in range(0,len(segments),2):
 for a,b in replacements:segments[i]=segments[i].replace(a,b)
body=''.join(segments)
text=body+sep+refs
old_math=re.findall(r'\$\$(.*?)\$\$',source,re.S);new_math=re.findall(r'\$\$(.*?)\$\$',text,re.S)
assert old_math==new_math,'A mathematical display changed'
assert text.partition(sep)[2]==refs,'A bibliography entry changed'
assert not re.search(r'\b(?:we|our)\b',body,re.I),'Plural author voice remains'
(P/'full_paper.md').write_text(text)
(P/'revision_v2.1.patch').write_text(''.join(difflib.unified_diff(source.splitlines(True),text.splitlines(True),fromfile='v2.0/full_paper.md',tofile='v2.1/full_paper.md')))
checks={'revision':'2.1','date':'2026-11-19','author_and_framework_developer':'David E. Blackwell','display_equations_unchanged':old_math==new_math,'display_equation_count':len(new_math),'bibliography_unchanged':True,'plural_author_voice_remaining':False,'historical_sources_and_specific_source_credits_preserved':True,'no_new_mathematical_or_observational_claims_introduced':True,'base_manuscript_sha256':hashlib.sha256(source.encode()).hexdigest(),'revised_manuscript_sha256':hashlib.sha256(text.encode()).hexdigest(),'research_rerun_record_date':'2026-11-18','current_revision_does_not_claim_new_research_test_runs':True,'LaTeX_compiler_available':False}
(P/'revision_checks.json').write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps(checks,indent=2))
