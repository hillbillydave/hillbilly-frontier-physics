"""v4.8: author-confirmed COI declaration and inclusion of original peaceful-use license."""
from pathlib import Path
import shutil,re,json,hashlib,difflib
P=Path(__file__).resolve().parent.parent;B=P.parent/'full-program-paper-2026-11-20-v4.7';P.mkdir(parents=True,exist_ok=True)
old=(B/'full_paper.md').read_text();s=old
assert hashlib.sha256(old.encode()).hexdigest()=='d1b3a7ea053386229f134d5c6550287221ad4a44f4cede89a70f026702933517'
for f in ['frontier_register.csv','pulsar_preregistration_template.md']:shutil.copy2(B/f,P/f)
for f in ['formal_sections.py','build_documents.py','render_pdf.py','render_math.cjs','make_reference.cjs']:
 (P/'scripts'/f).write_text((B/'scripts'/f).read_text().replace('v4.7','v4.8').replace("'4.7'","'4.8'").replace('frontier-v47','frontier-v48'))
for f in (B/'scripts').glob('verify_*.py'):(P/'scripts'/f.name).write_text(f.read_text().replace('v4.7','v4.8').replace("'4.7'","'4.8'"))
shutil.copy2('.academia-profile/pdfs/academia-165954367.pdf',P/'LICENSE_IBPUL-X.1_original.pdf')
for a,b in [('Version 4.7 · 20 November 2026','Version 4.8 · 20 November 2026'),('No new full research-program ZIP is produced for v4.7.','No new full research-program ZIP is produced for v4.8.'),('including the present v4.7 edition','including the present v4.8 edition'),('accompanying v4.7 verification supplement','accompanying v4.8 verification supplement')]:
 assert a in s,a;s=s.replace(a,b)
a='**Competing interests.** Author confirmation remains required before submission. Self-funding does not establish the absence of competing interests; no declaration is inferred here.'
b='**Competing interests.** The author reports no financial or nonfinancial competing interests to disclose. For transparency, the author is the licensor of IBPUL-X.1 [W23]. Article VIII provides for potential no-cost prototype deliveries to the author, immediate family and descendants. This potential in-kind benefit is disclosed separately from the author’s assessment; no receipt of prototypes or other benefits is asserted here.'
assert a in s;s=s.replace(a,b)
a='Public deposition and author-approved release licensing remain pending. No new public DOI is asserted for the research packages.'
b='Public deposition remains pending. The author has selected IBPUL-X.1 as the peaceful-use licensing instrument for this edition’s author-controlled contributions, subject to the rights and review boundaries below. No new public DOI is asserted for the research packages.'
assert a in s;s=s.replace(a,b)
a='**Ethical scope.** Peaceful-use intent [W23] is retained as an author preference. It does not revoke existing licenses, establish legal enforceability or supply scientific evidence for a device. No new human-exposure experiment is proposed.'
b='''**Peaceful-use licensing and application.** At the author’s request on 20 November 2026, this edition includes the *Information-Bubble Peaceful-Use License (IBPUL-X.1)*, version X.1, dated 22 April 2026 [W23], as the selected licensing instrument for copyrightable contributions in this manuscript and its accompanying edition-local verification and format-build scripts, only to the extent that David E. Blackwell owns or is authorized to license the relevant rights. The complete original 23-page license is supplied as `LICENSE_IBPUL-X.1_original.pdf` and appended after the references in the reading PDF. The editable Word, Markdown and TeX editions contain this notice and must be kept with that separate license file. The original license text, effective date and historical execution block have not been altered or newly signed.

**Rights boundaries.** This application notice does not claim ownership of mathematical ideas, physical laws, discoveries, independently created implementations or third-party contributions. Existing permissions already granted to recipients are not revoked. Dataset licenses, software-dependency licenses and source-specific coauthor rights remain separate and are not replaced by IBPUL-X.1. Inclusion in a package does not establish that every item has author-owned copyright or can lawfully receive the same restrictions. Package notices identify these exclusions; no patent ownership or patent grant is certified.

**License status and review.** IBPUL-X.1 is a custom use-restricted license, not an asserted OSI-approved open-source license. Its restrictions include military and government uses, and its commercial provisions include prototype deliveries and hardware/firmware obligations; it is not merely an attribution or peaceful-intent statement. Inclusion records the author’s choice, not a legal opinion that every clause is enforceable or compatible with prior releases or third-party software. The companion licensing review identifies unresolved scope, benefit, institutional-access and enforcement issues. No modified X.2 license or waiver is silently substituted for the original.

**Ethical and scientific scope.** Peaceful use remains the author’s stated intent. Neither this notice nor the attached historical license is evidence that a proposed device exists or works. A private license cannot itself determine whether conduct constitutes an international crime; applicable law and competent authorities determine that question. No legal enforcement, public deposit, physical validation or new human-exposure experiment is asserted by this inclusion.'''
assert a in s;s=s.replace(a,b)
a='This historical document does not automatically license the new verification/build supplements.'
b='The complete original license accompanies v4.8; the edition-specific application notice limits the author’s licensing assertion to rights owned or authorized and preserves third-party and prior permissions. Legal review remains pending.'
assert a in s;s=s.replace(a,b)
(P/'full_paper.md').write_text(s)
(P/'revision_v4.8.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),s.splitlines(True),fromfile='v4.7/full_paper.md',tofile='v4.8/full_paper.md')))
abstract=old[old.index('The Hillbilly Frontier Physics Framework is developed as one theorem program'):old.index('**Keywords:**')];assert abstract in s
assert s[s.index('## 22. T8B'):s.index('## 23. T8C')]==old[old.index('## 22. T8B'):old.index('## 23. T8C')]
assert re.findall(r'\$\$(.*?)\$\$',s,re.S)==re.findall(r'\$\$(.*?)\$\$',old,re.S)
assert re.findall(r'^\((\d+)\)\s*$',s,re.M)==re.findall(r'^\((\d+)\)\s*$',old,re.M)
import sys;sys.path.insert(0,str(P/'scripts'));from formal_sections import audit
coverage=audit(s);assert coverage['all_sections_have_seven_fields']
(P/'section_contract_checks.json').write_text(json.dumps(coverage,indent=2)+'\n')
record=dict(revision='4.8',base_MD_SHA256=hashlib.sha256(old.encode()).hexdigest(),manuscript_SHA256=hashlib.sha256(s.encode()).hexdigest(),competing_interests_author_report='No financial or nonfinancial competing interests to disclose',licensing_prototype_benefit_disclosed=True,license_selected='IBPUL-X.1',original_license_SHA256=hashlib.sha256((P/'LICENSE_IBPUL-X.1_original.pdf').read_bytes()).hexdigest(),original_license_byte_identical=True,license_legally_certified=False,license_modified=False,new_signature_or_backdating=False,public_deposit=False,abstract_prose_unchanged=True,chapter22_byte_identical=True,display_math_unchanged=True,legacy_numbered_equations_unchanged=True,preregistration_template_byte_identical=(P/'pulsar_preregistration_template.md').read_bytes()==(B/'pulsar_preregistration_template.md').read_bytes(),frontier_register_byte_identical=(P/'frontier_register.csv').read_bytes()==(B/'frontier_register.csv').read_bytes(),scope_contracts=coverage['sections_checked'],cohort_accessed=False,empirical_test_performed=False,protocol_registered=False,full_visual_review_complete=False)
(P/'revision_checks.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
