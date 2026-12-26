"""Small correction of v4.8. Preserve research equations, protocols and original license."""
from pathlib import Path
import hashlib,json,difflib,re,shutil
P=Path(__file__).resolve().parent.parent;B=P.parent/'full-program-paper-2026-11-20-v4.8';P.mkdir(parents=True,exist_ok=True);(P/'sections').mkdir(exist_ok=True)
old=(B/'full_paper.md').read_text();assert hashlib.sha256(old.encode()).hexdigest()=='a4efb32980105429dd4e697dff673f23b3e5467b42b83d375023d2438427f62f'
s=old.replace('v4.8','v4.8.1').replace('this version 4.7 monograph','this version 4.8.1 monograph').replace('Version 4.8 · 20 November 2026','Version 4.8.1 · 20 November 2026 (UTC)')
a='All required numerical values/declarations remain unset.'
b='All required empirical numerical values and investigator exposure/eligibility declarations remain unset. These are distinct from the author-confirmed funding and competing-interest statements in the declarations section.'
assert s.count(a)==1;s=s.replace(a,b)
a='No completed investigator declaration had been supplied at the manuscript checkpoint. The request to draft this paper is not interpreted as such a declaration. The machine-readable flags therefore remain false for untouched-cohort certification, author sign-off and permission to conduct the confirmatory comparison.'
b='**Pending investigator action.** No completed exposure/eligibility declaration or authorization to conduct the confirmatory comparison has been supplied. The author-confirmed funding and competing-interest statements do not supply these separate declarations. The machine-readable flags therefore remain false for untouched-cohort certification, investigator sign-off and confirmatory execution. Here false means not certified or not authorized, not a finding of misconduct. Exposure history, eligibility decisions and required scientific controls must be documented before prospective authorization; this correction supplies no signature and changes none of those flags.'
assert s.count(a)==1;s=s.replace(a,b)
a='No author declaration is supplied by this draft, and no new public deposit or DOI is created.'
b='No investigator exposure/eligibility declaration or confirmatory-execution authorization is supplied by this edition; the separate funding and competing-interest statements are author-confirmed. No new public deposit or DOI is created.'
assert s.count(a)==1;s=s.replace(a,b)
a='**Version boundary.** No new full research-program ZIP is produced for v4.8.1. The archive paths and execution map below describe the frozen v3.0 package. Subsequent manuscript versions, including the present v4.8.1 edition, are supplied separately while revision continues; the current manuscript is not asserted to be inside that earlier archive.'
b='**Version boundary and intended deposit.** The frozen v3.0 full research-program archive is historical material, not the current manuscript or its matching supplement. The current v4.8.1 deposit candidate separately groups the PDF, matching Markdown/Word/TeX sources, six-suite verification supplement, source-format build kit, original license, rights notices and a SHA-256 file-role inventory. Its README identifies the older archive without silently bundling or relabeling it. No new full research-program ZIP, public upload, repository registration or public DOI is created. The execution map below describes the historical v3.0 package, not the contents of the current limited verification supplement.'
assert a in s;s=s.replace(a,b)
(P/'full_paper.md').write_text(s)
for f in ['frontier_register.csv','pulsar_preregistration_template.md','LICENSE_IBPUL-X.1_original.pdf','license_review.md']:shutil.copy2(B/f,P/f)
(P/'RIGHTS_NOTICE.md').write_text((B/'RIGHTS_NOTICE.md').read_text().replace('v4.8','v4.8.1').replace('The reading PDF contains the original license after its references: 170 main-manuscript pages followed by 23 original-license pages, 193 pages total.','The reading PDF contains the complete original license’s 23 pages after the manuscript references; license_attachment_checks.json records this edition’s exact page boundary.'))
for f in ['formal_sections.py','build_documents.py','render_pdf.py','render_math.cjs','make_reference.cjs']+[x.name for x in (B/'scripts').glob('verify_*.py')]:
 text=(B/'scripts'/f).read_text().replace('v4.8','v4.8.1').replace("'4.8'","'4.8.1'").replace('frontier-v48','frontier-v481').replace('date: "20 November 2026 |','date: "20 November 2026 (UTC) |')
 (P/'scripts'/f).write_text(text)
assert old[old.index('## 22. T8B'):old.index('## 23. T8C')]==s[s.index('## 22. T8B'):s.index('## 23. T8C')]
assert re.findall(r'\$\$(.*?)\$\$',old,re.S)==re.findall(r'\$\$(.*?)\$\$',s,re.S)
assert old[old.index('The Hillbilly Frontier Physics Framework is developed as one theorem program'):old.index('**Keywords:**')]==s[s.index('The Hillbilly Frontier Physics Framework is developed as one theorem program'):s.index('**Keywords:**')]
(P/'revision_v4.8.1.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),s.splitlines(True),fromfile='v4.8/full_paper.md',tofile='v4.8.1/full_paper.md')))
print('v4.8.1 source created; frozen research content preserved.')
