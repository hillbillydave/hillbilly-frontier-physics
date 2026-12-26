"""Clarify the response certificate, source-selection target and checkpoint organization."""
from pathlib import Path
import re,json,hashlib,zipfile,difflib
P=Path(__file__).resolve().parent.parent
BASE=Path('co-scientist-outputs/full-program-paper-2026-11-19-v2.2/full_program_paper_and_code_v2.2.zip')
HIST=Path('history/v2.2/paper/full_paper.md')
if HIST.exists():source=HIST.read_text()
else:
 with zipfile.ZipFile(BASE) as z:source=z.read('hillbilly_frontier_full_program/paper/full_paper.md').decode()
body,sep,refs=source.partition('\n## References\n');assert sep
body=body.replace('19 November 2026 · Version 2.2','19 November 2026 · Version 2.3',1).replace('this version 2.2 manuscript','this version 2.3 manuscript')
def change(a,b):
 global body
 assert body.count(a)==1,(a[:100],body.count(a))
 body=body.replace(a,b,1)
change('#### Explicit three-level fixtures','#### Three-level response examples')
change('Write F(u) = ρ_*(u), using u for the normalized modular-energy coordinate. Assume:',
'''**Certificate—instantaneous-rate reset model.** This statement takes the time-local reset generator of Section 12.1 as the defining dynamics. Its allowance for arbitrary measurable model-input histories does not establish that a microscopic Markovian bath can follow arbitrarily rapid physical source variations; the validity of that microscopic approximation must be established separately.

Write F(u) = ρ_*(u), using u for the normalized modular-energy coordinate. Assume:''')
change("2. On the segment, ||F''(u)||_HS ≤ B and every state's minimum eigenvalue is at least μ > 0.",r"2. On the segment, $\|F''(u)\|_{\mathrm{HS}}\le B$ and every state's minimum eigenvalue is at least μ > 0.")
change('The theorem applies to the instantaneous-rate model. It does not establish that a microscopic Markovian bath can follow arbitrarily rapid physical source variations; that validity domain still needs independent justification.',
'The instantaneous-rate restriction is part of the certificate statement above, not a derived property of an unspecified microscopic bath.')
change('The relative criterion cannot hold there, despite exact observable closure and a small absolute state error.',
'The relative criterion cannot hold at that crossing, although observable closure remains exact and the absolute state error is small.')
change('This is not a claim that sign-changing sources always invalidate useful scalar prediction. It shows that a uniform relative state-reconstruction certificate needs its own domain or a suitable absolute-error convention near scalar zeros. Arbitrary initial coherent states are likewise not covered by the diagonal Gibbs-segment certificate.',
r'''This is not a claim that sign-changing sources always invalidate useful scalar prediction. A nonsingular alternative is the prespecified mixed convention $\Delta(t)\le\delta_{\mathrm{rel}}D_{\mathrm{red}}(\phi(t))+\varepsilon_{\mathrm{abs}}$, with ε_abs > 0 fixed in relative-entropy units before evaluation. At φ = 0 it reduces to Δ ≤ ε_abs; satisfying it on a neighborhood or full history must be demonstrated separately, since the one-sided theorem does not certify this sign-changing example. Arbitrary initial coherent states are likewise not covered by the diagonal Gibbs-segment certificate.''')
change('| Physical matter coupling or microscopic bath law derived? | No |',
'| Source operator selected by a physical mechanism? | No; M is an input |\n| Physical matter coupling or microscopic bath law derived? | No |')
needle='The new physical question is sharper: **what selects the source operator and bath law, and why should their response lie sufficiently close to the chosen modular-energy direction?** Choosing M = H supplies that alignment as an assumption, not a derivation.'
change(needle,needle+'''

**What would count as a derivation of alignment?** A microscopic matter–bath model would have to fix M through the source interaction and fix K through an independently specified reference construction. The resulting rate law and Cov_σ(K,M) would then be computed, rather than choosing M = H to obtain alignment. Within the commuting benchmark class used here, the calculation would need to establish the directional threshold of Section 12.4 and, if claiming the finite-history certificate, the Gibbs-segment and microscopic-validity assumptions stated in Section 12.5. A derived model outside that class requires its own response and state-reduction analysis.''')
change('For constant γ, E ≠ 0 and compatible boundary variations,',r'For constant γ, $E\ne0$ and compatible boundary variations,')
change('| Maximum relative discrepancy from previously verified ratios | 1.8705076748 × 10⁻¹⁴ |',r'| Maximum relative discrepancy from previously verified ratios | $1.8705076748\times10^{-14}$ |')
change('| Software comparison tolerance | 10⁻¹¹ relative |',r'| Software comparison tolerance | $10^{-11}$ relative |')
change('## 1. Introduction','# Part I. Framework foundations and controlled response\n\n## 1. Introduction')
change('## 13. Radial models: exact variation and conservative replacement',
'''# Part II. Supplementary checkpoint material: reproducibility and provenance

Sections 13–15 retain the checkpoint's radial-model corrections, software reproduction and archival access-history records. They are not additional premises or continuations of the controlled-response argument in Sections 10–12. Section 13 states formal variations and explicitly adopted replacements; Section 14 records software verification; Section 15 records a cohort reservation and its unresolved access-history conditions. None supplies the physical source-selection mechanism or derives an action for the reduced observable. Section numbering is retained to keep earlier cross-references usable.

## 13. Radial models: exact variation and conservative replacement''')
change('## 16. Application results retained within their demonstrated scope','# Part III. Applications, research agenda and synthesis\n\n## 16. Application results retained within their demonstrated scope')
body=body.replace('The 19 November editorial revisions clarify authorship, framework scope and narrative prose, not the mathematical models or executable research code.','The 19 November revisions clarify authorship, framework scope, the certificate assumptions and error-reporting convention without changing the benchmark dynamics or executable research code.')
body=body.replace('The PDF reading copy was generated through the Word/LibreOffice pipeline;','The PDF reading copy was generated from semantic HTML with self-contained mathematical SVG;')
text=body+sep+refs
old_math=re.findall(r'\$\$(.*?)\$\$',source,re.S);new_math=re.findall(r'\$\$(.*?)\$\$',text,re.S)
assert old_math==new_math and text.partition(sep)[2]==refs
assert not re.search(r'\b(?:we|our)\b',body,re.I)
assert 'there, despite' not in body and "||F''(u)||_HS" not in body
(P/'full_paper.md').write_text(text)
(P/'revision_v2.3.patch').write_text(''.join(difflib.unified_diff(source.splitlines(True),text.splitlines(True),fromfile='v2.2/full_paper.md',tofile='v2.3/full_paper.md')))
checks={'revision':'2.3','date':'2026-11-19','author_and_framework_developer':'David E. Blackwell','display_equations_unchanged':True,'display_equation_count':len(new_math),'bibliography_unchanged':True,'instantaneous_rate_scope_inside_certificate_statement':True,'absolute_error_convention':'Delta <= delta_rel D_red + epsilon_abs; budget prespecified; not a proved certificate outside the original domain.','physical_alignment_derivation_target_added':True,'source_operator_input_status_row_added':True,'sections_13_to_15_separated_in_checkpoint_provenance_part':True,'section_numbering_preserved':True,'negative_exponents_retypeset_as_native_math':True,'existing_v22_source_already_had_correct_negative_exponents':True,'existing_v22_source_had_no_duplicate_there_fragment':True,'no_new_microscopic_or_observational_result_claimed':True,'base_manuscript_sha256':hashlib.sha256(source.encode()).hexdigest(),'revised_manuscript_sha256':hashlib.sha256(text.encode()).hexdigest(),'research_rerun_record_date':'2026-11-18','LaTeX_compiled':False}
(P/'revision_checks.json').write_text(json.dumps(checks,indent=2)+'\n');print(json.dumps(checks,indent=2))
