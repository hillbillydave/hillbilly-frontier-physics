"""Assemble v4.1 with typed source maps and explicit seven-field section contracts."""
from pathlib import Path
import re,json,hashlib,difflib,subprocess
from formal_sections import formalize,audit
P=Path(__file__).resolve().parent.parent
BASE=P.parent/'full-program-paper-2026-11-19-v4.0/full_paper.md'
old=BASE.read_text();text=old
subprocess.run(['python3',str(P/'scripts/verify_source_maps.py')],check=True,stdout=subprocess.DEVNULL)
def once(a,b):
 global text
 if text.count(a)!=1:raise ValueError('Expected one anchor: '+a[:120])
 text=text.replace(a,b,1)
once('# The Hillbilly Frontier Physics Framework: A Unified Theorem-Development Monograph and Research Roadmap','# The Hillbilly Frontier Physics Framework: Unified Theorem Program Edition')
once('Version 4.0 · 19 November 2026','Version 4.1 · 19 November 2026')
once('Maximum alignment is characterized on centered operators, without mistaking an optimization for physical source selection.','Maximum alignment is characterized on centered operators. A typed matter–observable–operator pipeline exposes missing embedding and physical-energy assumptions, and a projection identity shows how discarding raw source variance can manufacture alignment. Reference, smearing and generator robustness remain obligations. A variance-only pulsar template is provided without inventing a proxy bridge, thresholds or registration.')
once('Appendix K explains the remaining gravity-bridge distinctions. None is used to bypass the source-selection problem.','Appendix K explains the remaining gravity-bridge distinctions. Appendix L retains the superseded pre-v4.1 prospective protocol, not a second active endpoint. None is used to bypass the source-selection problem.')
# Preserve maximum-alignment proof, replacing the rest of the source-map program.
maxbody=old.split('### 12.2. T4E.2 — Maximum Alignment Theorem',1)[1].split('### 12.3.',1)[0].strip()
newsource=(P/'sections/source_construction.md').read_text().replace('[[_MAXIMUM_ALIGNMENT_]]',maxbody).replace('[[_TOY_SOURCE_MAP_TABLE_]]',(P/'sections/toy_source_map_table.md').read_text().strip())
a=text.index('## 12. T4E');b=text.index('# Part IV.',a);text=text[:a]+newsource+'\n'+text[b:]
# A single active variance proxy; earlier prospective target retained but superseded.
legacy=old.split('### 22.1. Deferred QSTF implementation obligations',1)[1].split('## 23.',1)[0].strip()
a=text.index('### 22.1. Deferred QSTF implementation obligations');b=text.index('## 23.',a)
text=text[:a]+(P/'sections/pulsar_protocol.md').read_text()+'\n'+text[b:]
# State precisely how to read documentary and open-program contracts.
anchor='### 1.3. The theorem ladder'
once(anchor,'The seven-field scope contract at the start of every section is part of the formal reading rule. Assumptions and definitions can be inherited explicitly from the parent domain, with local restrictions stated in the body. A theorem statement in a documentary section is labeled a record claim, not a physical theorem. An open program supplies a proof obligation, not an invented proof. Failure inside all hypotheses can refute a mathematical statement; a violated hypothesis instead limits its application. Success/completion criteria are not assertions that the criteria have been met.\n\n'+anchor)
# Update live version references but retain the separate historical v4.0 check record.
once('No new full ZIP is produced for v4.0.','No new full ZIP is produced for v4.1.')
once('including the present v4.0 reconstruction','including the present v4.1 edition')
once('this version 4.0 monograph','this version 4.1 monograph')
refs_start=text.index('## References')
legacy_appendix='## Appendix L. Superseded pre-v4.1 prospective protocol record\n\nThis text records the earlier draft absolute-residual forecast proposal. It was not a registered protocol or an executed confirmatory test. The active v4.1 draft selects only the variance proxy in Chapter 22; this historical text is not an alternative endpoint available after a freeze.\n\n'+legacy+'\n\n'
text=text[:refs_start]+legacy_appendix+text[refs_start:]
once('## Appendix K. Gravity-bridge distinctions and conditional scalar replacements','### J.7. v4.1 source-map and formal-coverage checks\n\nThe v4.1 source-map examples are explicitly synthetic covariance/projection fixtures, not microscopic derivations or pulsar predictions. `source_map_results.json` and `source_map_checks.json` record the demonstration; `section_contract_checks.json` audits the seven required fields in every section. The retained v4.0 theorem checks are rerun separately. No historical component suite, held-out outcome analysis, public registration or replication is performed.\n\n## Appendix K. Gravity-bridge distinctions and conditional scalar replacements')
# Update frontier and concluding scope without modifying existing theorem proofs.
once('| T4E Matter-to-Source Mapping | Open; central frontier | The physical input, interaction map, source amplitude and operator must be identified |','| T4E Matter-to-Source Mapping | Open; central frontier | Typed coarse-graining, embedding/projection, raw-source error, robustness and proxy-validation gates remain uncompleted |')
once('| T8 Empirical Validation | Open | T8A eligibility; T8B frozen protocol; T8C held-out evaluation; T8D independent replication |','| T8 Empirical Validation | Open | Draft single variance-proxy template; eligibility, required fields, public freeze, test and replication remain uncompleted |')
once('The central frontier is no longer merely whether an informational reduction can be constructed in a specified model.','The typed source pipeline and its geometric diagnostics do not by themselves predict an observational proxy or the scale-dependent scalar response. Those additional bridges remain explicit completion gates. The central frontier is no longer merely whether an informational reduction can be constructed in a specified model.')
# Apply auditable scope records to every actual heading, including documentary material.
raw=text;text=formalize(text);coverage=audit(text);assert coverage['all_sections_have_seven_fields']
(P/'full_paper.md').write_text(text)
(P/'section_contract_checks.json').write_text(json.dumps(coverage,indent=2)+'\n')
protocol=text.split('### 22.1. Pulsar preregistration template',1)[1].split('## 23.',1)[0]
protocol='# Pulsar preregistration template — DRAFT / NOT REGISTERED\n\n## 22.1. Pulsar preregistration template'+protocol
protocol=re.sub(r'^### (22\.[2-7]\.)',r'## \1',protocol,flags=re.M)
(P/'pulsar_preregistration_template.md').write_text(protocol)
(P/'revision_v4.1.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),text.splitlines(True),fromfile='v4.0/full_paper.md',tofile='v4.1/full_paper.md')))
def numbered(s):
 found={};displays=list(re.finditer(r'\$\$(.*?)\$\$',s,re.S))
 for label in re.finditer(r'^\((\d+)\)$',s,re.M):
  m=[m for m in displays if m.end()<=label.start()][-1];found[int(label[1])]=m[1].strip()+s[m.end():label.start()]
 return found
# Reference entries, not inserted documentary scope paragraphs, must remain exact.
def entries(s):return re.findall(r'^\*\*\[(?:R|D|W)\d+\]\*\*[^\n]*',s,re.M)
assert numbered(old)==numbered(text) and len(numbered(text))==32
assert entries(old)==entries(text)
assert re.findall(r'^## (\d+)\.',text,re.M)==list(map(str,range(1,26)))
assert len(re.findall(r'^# Part [IVX]+\.',text,re.M))==7
# Existing supporting displays remain the same despite new scope contracts.
def technical(s):return s.split('## Appendix A.',1)[1].split('## Appendix E.',1)[0]
math=lambda s:re.findall(r'\$\$(.*?)\$\$',s,re.S)
assert math(technical(old))==math(technical(text))
heading_ids=set(re.findall(r'^#{3,4}\s+(\d+\.\d+(?:\.\d+)?)',text,re.M));chapter_ids=set(re.findall(r'^## (\d+)\.',text,re.M));app_ids=set(re.findall(r'^## Appendix ([A-Z])\.',text,re.M));app_sections=set(re.findall(r'^###\s+([A-Z]\.\d+)',text,re.M))
missing={'sections':sorted(set(re.findall(r'\bSection (\d+\.\d+)',text))-heading_ids),'chapters':sorted(set(re.findall(r'\bChapter (\d+)',text))-chapter_ids),'appendices':sorted(set(re.findall(r'\bAppendix ([A-Z])\b',text))-app_ids),'appendix_sections':sorted(set(re.findall(r'\bAppendix ([A-Z]\.\d+)',text))-app_sections)}
assert not any(missing.values()),missing
record={'revision':'4.1','base_manuscript_sha256':hashlib.sha256(old.encode()).hexdigest(),'revised_manuscript_sha256':hashlib.sha256(text.encode()).hexdigest(),'parts':7,'main_chapters':25,'appendices':12,'all_sections_have_seven_fields':True,'section_contract_count':coverage['sections_checked'],'numbered_equations_preserved':32,'reference_entries_unchanged':True,'technical_A_to_D_display_math_unchanged':True,'maximum_alignment_proof_preserved':maxbody in raw,'old_protocol_retained_but_superseded':legacy in raw,'active_proxy':'future-block timing-residual variance, divisor n','protocol_registered':False,'required_thresholds_filled':False,'cohort_accessed':False,'public_hash_published':False,'empirical_test_performed':False,'no_new_zip':not list(P.glob('*.zip')),'explicit_cross_references_resolve':True,'cross_reference_missing':missing,'LaTeX_compiled':False}
(P/'revision_checks.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
