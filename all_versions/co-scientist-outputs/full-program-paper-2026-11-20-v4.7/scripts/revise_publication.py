"""Create v4.7 from frozen v4.6; presentation, reference identity and confirmed funding only."""
from pathlib import Path
import re,json,hashlib,shutil,csv,difflib
P=Path(__file__).resolve().parent.parent
B=P.parent/'full-program-paper-2026-11-20-v4.6'
old=(B/'full_paper.md').read_text(); s=old
assert hashlib.sha256(old.encode()).hexdigest()=='66b6b79269ff4dc7b69fed036f3aa9fdb9de63f8bfd7e62a9081743d0dbfaac2'
for f in ['frontier_register.csv','pulsar_preregistration_template.md']:shutil.copy2(B/f,P/f)
for f in ['formal_sections.py','make_reference.cjs','render_math.cjs','render_pdf.py','build_documents.py']:
 shutil.copy2(B/'scripts'/f,P/'scripts'/f)
for f in (B/'scripts').glob('verify*.py'):
 # Report-label update only. Numerical fixture definitions/seeds/tolerances are unchanged.
 (P/'scripts'/f.name).write_text(f.read_text().replace('v4.6','v4.7').replace("'4.6'","'4.7'"))
changes=[]
def once(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
once('Version 4.6 · 20 November 2026','Version 4.7 · 20 November 2026')
for a,b in [('No new full ZIP is produced for v4.6.','No new full research-program ZIP is produced for v4.7.'),('including the present v4.6 edition','including the present v4.7 edition'),('this version 4.6 monograph','this version 4.7 monograph')]:
 if a in s:s=s.replace(a,b)
once('**Funding and competing interests.** Final author-supplied statements are required before submission; none are invented here.','**Funding.** This work was self-funded by the author. No external funding or financial support was received.\n\n**Competing interests.** Author confirmation remains required before submission. Self-funding does not establish the absence of competing interests; no declaration is inferred here.')
once('**Keywords:** Hillbilly Frontier Physics Framework; information geometry; observable reduction; source selection; covariance geometry; state–metric coupling; empirical validation.','**Keywords:** quantum information geometry; open quantum systems; quantum dynamical semigroups; information projection; observable closure; controlled model reduction; source-operator selection.')
once('The seven-field scope contract at the start of every section is part of the formal reading rule.','The seven-field scope contract at the start of every section is part of the formal reading rule. Inherited fields explicitly cite a fully stated parent contract; local hypotheses and conclusions in the body take precedence over an inherited summary. Inheritance shortens repetition without removing any field or broadening a theorem.')
once("A local Git freeze and workspace archive are not a public software deposit. No new public DOI is asserted for the research packages.","A local Git freeze and workspace archive are not a public software deposit. The accompanying v4.7 verification supplement contains the six edition-local finite suites, expected reports, an integrity-checking runner and execution instructions; it does not reproduce every historical computation. A separate source-format build kit contains the Markdown and format builders without a sibling-edition assembly dependency. Public deposition and author-approved release licensing remain pending. No new public DOI is asserted for the research packages.")
# Add verified primary/methodological attribution without changing theorem content.
once("With natural logarithms, Pinsker's inequality is", "With natural logarithms, quantum Pinsker's inequality [R7] is")
once('**Corrected statement.** Fix a finite-dimensional Hilbert space, a specified collection of Hermitian observables O_i', '**Attribution.** Maximum-entropy inference is an established method [R8]. The finite-dimensional proof below states the feasibility, rank and policy restrictions used here; it is not a priority claim for the maximum-entropy principle.\n\n**Corrected statement.** Fix a finite-dimensional Hilbert space, a specified collection of Hermitian observables O_i')
once('Completeness and invariance permit the contraction principle.', 'Completeness and invariance permit the contraction principle [R9].')
# One display is reflowed algebraically, not changed scientifically.
a=r'''g(t)=\frac{e^{\lambda_st}-e^{\lambda_ft}}{d},\qquad
\lambda_s=-\frac{2a}{1+d},\qquad
\lambda_f=-\frac{1+d}{2\tau},\qquad
e(t)=\tau w g(t)-\tau\int_0^tg(t-s)\ddot\psi(s)ds.'''
b=r'''\begin{aligned}
g(t)&=\frac{e^{\lambda_st}-e^{\lambda_ft}}{d},\\
\lambda_s&=-\frac{2a}{1+d},\qquad
\lambda_f=-\frac{1+d}{2\tau},\\
e(t)&=\tau w g(t)-\tau\int_0^tg(t-s)\ddot\psi(s)\,ds.
\end{aligned}'''
once(a,b)
# Explicit, reviewed prose-notation conversions. Existing delimited mathematics,
# abstract, active protocol and code are excluded from automatic substitutions.
pairs={
'Let K=diag(0,1,2), σ=diag p=e^(−K)/Tr(e^(−K)), μ=Σp_i k_i and v=Σp_i(k_i−μ)². Define n_i=p_i(k_i−μ)/√v':r'Let $K=\operatorname{diag}(0,1,2)$, $\sigma=\operatorname{diag}p=e^{-K}/\operatorname{Tr}(e^{-K})$, $\mu=\sum_i p_i k_i$ and $v=\sum_i p_i(k_i-\mu)^2$. Define $n_i=p_i(k_i-\mu)/\sqrt v$',
'ρ=diag p+φ diag n+ξe':r'$\rho=\operatorname{diag}p+\phi\operatorname{diag}n+\xi e$',
'−Σe_i(k_i−μ)²/(2v)=−1/(vC)':r'$-\sum_i e_i(k_i-\mu)^2/(2v)=-1/(vC)$',
'Tr K=0':r'$\operatorname{Tr}K=0$',
'σ(K)=e^(−K)/Tr(e^(−K))':r'$\sigma(K)=e^{-K}/\operatorname{Tr}(e^{-K})$',
'v(K)=Var_σ(K)>0':r'$v(K)=\operatorname{Var}_\sigma(K)>0$',
'w(K)=Var_σ(M)>0':r'$w(K)=\operatorname{Var}_\sigma(M)>0$',
'c(K)=Cov_σ(K,M)':r'$c(K)=\operatorname{Cov}_\sigma(K,M)$',
'K_1+s(K_2−K_1)':r'$K_1+s(K_2-K_1)$',
'v≥v_0>0, w≥w_0>0':r'$v\ge v_0>0$, $w\ge w_0>0$',
'c_1,v_1,w_1':r'$c_1,v_1,w_1$',
'c²≤vw':r'$c^2\le vw$',
'R_K<ε':r'$R_K<\epsilon$',
'C(u)=g²e^(−γ_B u), γ_B>0':r'$C(u)=g^2e^{-\gamma_B u}$, $\gamma_B>0$',
'|ẋ|≤L_x':r'$|\dot x|\le L_x$',
'∫₀ᵗC(u)du':r'$\int_0^t C(u)\,du$',
'(g²/γ_B)e^(−γ_Bt)|x(t)|':r'$(g^2/\gamma_B)e^{-\gamma_B t}|x(t)|$',
'Let m,γ,k>0 be constants and J∈C1([0,T]). Set τ=m/γ, a=k/γ and b=J/γ.':r'Let $m,\gamma,k>0$ be constants and $J\in C^1([0,T])$. Set $\tau=m/\gamma$, $a=k/\gamma$ and $b=J/\gamma$.',
'0<4aτ<1':r'$0<4a\tau<1$',
'd=√(1−4aτ), w=v_in−ψ̇(0), and M_T=sup_[0,T]|ψ̈|':r'$d=\sqrt{1-4a\tau}$, $w=v_{\mathrm{in}}-\dot\psi(0)$, and $M_T=\sup_{[0,T]}|\ddot\psi|$',
'd≥d_0>0':r'$d\ge d_0>0$',
'τ/τ_obs':r'$\tau/\tau_{\mathrm{obs}}$',
'e=φ−ψ solves τë+ė+ae=−τψ̈, e(0)=0, ė(0)=w':r'$e=\phi-\psi$ solves $\tau\ddot e+\dot e+ae=-\tau\ddot\psi$, $e(0)=0$, $\dot e(0)=w$',
'g≥0, sup g≤1/d and ∫₀^∞g=1/a':r'$g\ge0$, $\sup g\le1/d$ and $\int_0^\infty g=1/a$',
'∫₀^∞|g′|=2 sup g≤2/d':r'$\int_0^\infty|g^\prime|=2\sup g\le2/d$',
'τ|λ_s|≤2aτ and τ|λ_f|≤1':r'$\tau|\lambda_s|\le2a\tau$ and $\tau|\lambda_f|\le1$',
'exp(λ_ft)≤exp(−t/(2τ))':r'$\exp(\lambda_ft)\le\exp(-t/(2\tau))$',
'g(0)=0':r'$g(0)=0$',
'aτ_obs, |w|τ_obs/amplitude and M_T τ_obs²/amplitude':r'$a\tau_{\mathrm{obs}}$, $|w|\tau_{\mathrm{obs}}/\mathrm{amplitude}$ and $M_T\tau_{\mathrm{obs}}^2/\mathrm{amplitude}$',
'ε=τ/τ_obs':r'$\epsilon=\tau/\tau_{\mathrm{obs}}$',
't≥2τ log(1/ε)':r'$t\ge2\tau\log(1/\epsilon)$',
'w=O(ε)':r'$w=O(\epsilon)$',
'a=1,b=0,φ(0)=0 and v_in=1/τ':r'$a=1$, $b=0$, $\phi(0)=0$ and $v_{\mathrm{in}}=1/\tau$',
'e^(−t)':r'$e^{-t}$',
'ψ≡0':r'$\psi\equiv0$',
'w≠0':r'$w\ne0$',
'σ=e^(−K)/Z':r'$\sigma=e^{-K}/Z$',
'C(τ)=g²e^(−γ_Bτ), γ_B>0':r'$C(\tau)=g^2e^{-\gamma_B\tau}$, $\gamma_B>0$',
'K=F(T_μν,ρ)':r'$K=F(T_{\mu\nu},\rho)$',
'∫w(x)d³x=1':r'$\int w(x)\,d^3x=1$',
'ε_Π':r'$\epsilon_\Pi$',
'R_P':r'$R_P$',
'N_min':r'$N_{\min}$',
'R_w<ε_w':r'$R_w<\epsilon_w$',
'ε_R':r'$\epsilon_R$',
'(ρ,σ,K,g_μν)':r'$(\rho,\sigma,K,g_{\mu\nu})$',
'Δ/D_red':r'$\Delta/D_{\mathrm{red}}$',
'D_red=0':r'$D_{\mathrm{red}}=0$',
'ℏ = k_B = c = 1':r'$\hbar=k_B=c=1$',
'β_T':r'$\beta_T$',
'T_ab':r'$T_{ab}$',
'U^a':r'$U^a$',
'g_J':r'$g_J$',
'θ_J':r'$\theta_J$',
'H_J':r'$H_J$',
'φ_inst':r'$\phi_{\mathrm{inst}}$',
'D_diag(φ)':r'$D_{\mathrm{diag}}(\phi)$',
'D_red(φ)':r'$D_{\mathrm{red}}(\phi)$',
'σ_*':r'$\sigma_\ast$',
'ρ_*':r'$\rho_\ast$',
'ρ_0':r'$\rho_0$',
'ω_0':r'$\omega_0$',
'ω_t':r'$\omega_t$',
'K_can':r'$K_{\mathrm{can}}$',
'O_i':r'$O_i$',
'c_i':r'$c_i$',
'F_P':r'$F_P$',
'D_K':r'$D_K$',
'D_ρ':r'$D_\rho$',
'K_*':r'$K_\ast$',
'K_0':r'$K_0$',
'K_1':r'$K_1$',
'K_2':r'$K_2$',
'L_U':r'$L_U$',
'L_F':r'$L_F$',
'G_θ':r'$G_\theta$',
'D_KG':r'$D_KG$',
'C_r':r'$C_r$',
's_min':r'$s_{\min}$',
'ε_K':r'$\epsilon_K$',
'F_0':r'$F_0$',
'α_K':r'$\alpha_K$',
'R_K':r'$R_K$',
'τ_obs':r'$\tau_{\mathrm{obs}}$',
'L_K':r'$L_K$',
'nondegenerate C1 hypotheses':r'nondegenerate $C^1$ hypotheses',
'score is C1':r'score is $C^1$',
'C1 regularity':r'$C^1$ regularity',
'only C1':r'only $C^1$',
'jointly C1':r'jointly $C^1$',
'unique C1 branch':r'unique $C^1$ branch',
}
# Longest matches first; preserve tokens so expressions nested inside newly delimited
# substitutions cannot be changed a second time.
pat=re.compile('|'.join(re.escape(k) for k in sorted(pairs,key=len,reverse=True)))
mathcode=re.compile(r'(\$\$.*?\$\$|\$[^$\n]*\$|```.*?```|`[^`\n]*`|https?://[^\s]+)',re.S)
def prosefix(x):
 tokens=mathcode.split(x)
 for i in range(0,len(tokens),2):
  if tokens[i].lstrip().startswith('#'):continue
  tokens[i]=pat.sub(lambda m:pairs[m[0]],tokens[i])
 result=''.join(tokens)
 # Adjacent pieces of an originally contiguous product must share one delimiter pair.
 adjacent=re.compile(r'(?<!\$)\$([^$\n]+)\$\$([^$\n]+)\$(?!\$)')
 while adjacent.search(result):result=adjacent.sub(lambda m:'$'+m[1]+m[2]+'$',result)
 return result
start=s.index('## Abstract');end=s.index('# Part I.')
absbefore=s[start:end]; absbody=old[old.index('The Hillbilly Frontier Physics Framework is developed as one theorem program'):old.index('**Keywords:**')]
start22=s.index('## 22. T8B');end22=s.index('## 23. T8C');protocol=s[start22:end22]
# Work paragraph by paragraph, retaining the frozen active protocol and abstract.
segments=[s[:start],s[start:end],s[end:start22],s[start22:end22],s[end22:]]
for i in [0,2,4]:segments[i]='\n\n'.join(prosefix(x) for x in segments[i].split('\n\n'))
s=''.join(segments)
# Compact only fields identical to their nearest fully stated numbered/appendix parent.
# A differing conclusion or status remains fully explicit; Chapter 22 is excluded.
fields=['Assumptions','Definitions','Theorem Statement','Proof or Proof Obligation','Success Criteria','Failure Criteria','Current Status']
hs=list(re.finditer(r'^(#{1,4}) ([^\n]+)\n',s,re.M)); repl=[];parents=[];compacted=0
for i,h in enumerate(hs):
 level=len(h[1]);title=h[2];parents=[x for x in parents if x['level']<level]
 stop=hs[i+1].start() if i+1<len(hs) else len(s)
 block=s[h.end():stop];cm=re.search(r'^\*\*Assumptions\.\*\*[^\n]+',block,re.M)
 if not cm:continue
 matches=list(re.finditer(r'\*\*([^*]+)\.\*\* ',cm[0]));values={m[1]:cm[0][m.end():(matches[j+1].start() if j+1<len(matches) else len(cm[0]))].strip() for j,m in enumerate(matches)}
 par=parents[-1] if parents else None
 matchid=re.match(r'(?:Appendix )?([A-O]|\d+)(?:\.|\s)',title)
 thisid=matchid[1] if title.startswith('Appendix ') else (re.match(r'([\dA-O]+(?:\.\d+)*)\.?\s',title)[1] if re.match(r'([\dA-O]+(?:\.\d+)*)\.?\s',title) else None)
 if par and par['id'] and not (thisid and thisid.startswith('22')) and set(values)==set(fields) and all(values[f]==par['values'].get(f) for f in fields[:2]):
  # Never hide a section-specific theorem statement by inheriting a different one.
  new=[];changed=False
  locator=('Appendix '+par['id']) if par['id'][0].isalpha() else ('§'+par['id'])
  for f in fields:
   if f!='Current Status' and values[f]==par['values'].get(f):
    value='Inherited from '+locator+'; local restrictions below apply.' if f=='Assumptions' else 'Inherited from '+locator+'.'
    changed=True
   else:value=values[f]
   new.append('**'+f+'.** '+value)
  if changed:
   repl.append((h.end()+cm.start(),h.end()+cm.end(),' '.join(new)));compacted+=1
 # Parent data uses original full values, so no chained ambiguous inheritance.
 parents.append(dict(level=level,id=thisid,values=values))
for a,b,t in reversed(repl):s=s[:a]+t+s[b:]
# Correct reference identities from deposited title pages and exact file hashes.
refs=dict(re.findall(r'^\*\*\[([^]]+)\]\*\* (.*)$',s,re.M))
metadata=list(csv.DictReader((P.parent/'v4.6-publication-readiness-audit/reference_audit.csv').open()))
years={r['label']:r['registry_year'] for r in metadata}
newrefs={}
for label,v in refs.items():
 if label.startswith('W') and years.get(label) and re.match(r'Blackwell, D\. E\.(?:, and Beardsley, I\.)? \*',v):
  v=re.sub(r'^(Blackwell, D\. E\.(?:, and Beardsley, I\.)?) ',lambda m:m[1]+' ('+years[label]+'). ',v)
 newrefs[label]=v
newrefs.update({
'R5':'Lindblad, G. (1976). On the generators of quantum dynamical semigroups. *Communications in Mathematical Physics*, 48, 119–130. https://doi.org/10.1007/BF01608499.',
'R6':'Gorini, V., Kossakowski, A., and Sudarshan, E. C. G. (1976). Completely positive dynamical semigroups of N-level systems. *Journal of Mathematical Physics*, 17, 821–825. https://doi.org/10.1063/1.522979.',
'D1':'Zic, A., Reardon, D. J., Kapur, A., et al. (2023). *Parkes Pulsar Timing Array Third Data Release (part 1 of 2)*, version 2, collection csiro:59374v2. CSIRO Data Access Portal. https://doi.org/10.25919/j4xr-wp05. Institutional metadata reports CC-BY-SA 4.0 licensing; file identities remain fixed in the cohort manifest.',
'D2':'CMS Collaboration. (2025). *Measurement of D⁰ meson photoproduction in ultraperipheral heavy ion collisions*. HEPData record 156822, version 1, Tables 2–4. https://doi.org/10.17182/hepdata.156822.v1. Dataset identity and uncertainty scope remain those of the preceding CMS audit.',
'W01':newrefs['W01']+' The deposited PDF title page lists Blackwell then Beardsley; the catalog creator order is reversed. Title-page order is retained.',
'W04':'Historical inventory alias of W19, the canonical citation for this same publication. This alias is not a separate work or independent confirmation.',
'W06':'Historical inventory alias of W16, the canonical citation for this same publication. The catalog truncates the title after “Room-Temperature”; the deposited PDF includes “Superconductivity”.',
'W09':'Blackwell, D. E. (2026, February 20). *Blackwell Information-Metric Unification (ODIM-U v3.0): Observer-Driven Informational Emergence of Spacetime from a Relative Entropy Action and Its Application to Entropic Foundations for Advanced Weather and Atmospheric Anomaly Prediction in the Ashley Dawn Core*. https://doi.org/10.5281/zenodo.17930969. The deposited PDF is byte-identical to the local v3.0 source used here. The former W09 DOI ending 18240974 instead contains a v1.2 PDF and is not the identity of this v3.0 source. The record catalog title/year differ from this PDF title page/date.',
'W10':'Blackwell, D. E. (2026, March 7). *ODIM-U v3.5: The Ontological Decoherence–Information Metric Unified Framework—Where Gravity, Time, and the Bent Shape of the World Rise from One Quiet Scalar of Quantum Estrangement*. Local reviewed manuscript, version 3.5; Academia record 164986777, https://www.academia.edu/164986777. No matching public version DOI has been verified for this local v3.5 text. The previously associated DOI ending 17930969 contains the v3.0 text cited as W09, not this v3.5 version.',
'W12':'Blackwell, D. E. (2026). *Observer-Dependent Proper-Time Dilation in Pulsar Timing Arrays: QSTF v2.0—Where Temporal Personality Rises from Estrangement and the Stillness Between Pulses*. https://doi.org/10.5281/zenodo.19013019. Title and version follow the deposited PDF; the catalog uses the shorter title *The Quiet Scalar Time Framework v2.0*.',
'W14':'Blackwell, D. E. (2026, March). *The Observer-Dependent Information Framework: A Unified Overview of ODIM, QSTF, ODIM-U, and the Hillbilly TOE Foundry*. Academia record 165236800. https://www.academia.edu/165236800. Title page verified from the local profile PDF; public record access was not verified in the audit (HTTP403).',
'W15':newrefs['W15']+' The deposited PDF confirms this title and date of March 24, 2026; the catalog instead says *The Hillbilly Foundry: How Finite Observers Forge the Universe*.',
'W16':newrefs['W16']+' Title verified from the deposited PDF, dated March 25, 2026. Canonical citation; W06 is an inventory alias.',
'W19':newrefs['W19'].replace('Duplicate publication record; see W04.','Canonical citation; W04 is an inventory alias.'),
'W20':newrefs['W20']+' Title/subtitle verified from the deposited PDF dated April 8, 2026; the catalog has a different subtitle.',
'W22':'Blackwell, D. E. (2026, April 22). *Quiet–Scalar Control on a 4–D ODIM–Foundry Manifold: A Virtual Vehicle–Bubble Simulation Framework with Hardware–in–the–Loop Abstractions*. https://doi.org/10.5281/zenodo.19701159. Title follows the deposited PDF. The earlier inventory label *Quiet Scalar Vehicle Bubble Engine* is an alias, not the deposited paper title.',
'W23':'Blackwell, D. E. (2026, April 22). *Information-Bubble Peaceful-Use License (IBPUL-X.1)*, version X.1. Academia record 165954367. https://www.academia.edu/165954367. Local title page verified; public record access was not verified (HTTP403). This historical document does not automatically license the new verification/build supplements.',
'W26':'Blackwell, D. E. (2026, August 16). *Hillbilly Frontier Physics III: Dynamic Informational Geometry and the Moving Storm—A Storm-Chaser’s Guide to Time-Dependent Observer Geometry*. https://doi.org/10.5281/zenodo.21973023. Title/date verified from the deposited file *Hillbilly_Frontier_Physics_III.pdf*. The catalog incorrectly repeats the Physics II title; this is a catalog/PDF conflict, not a wrong deposited Physics III file.',
'W28':newrefs['W28']+' The same-title v1.2 PDF dated January 14, 2026 is also deposited at https://doi.org/10.5281/zenodo.18240974; title-page agreement is verified, but the uploaded and deposited files are not byte-identical. Public access to the Academia record was not verified (HTTP403).',
})
for label,value in newrefs.items():
 pattern=r'^\*\*\['+re.escape(label)+r'\]\*\* .*?$'
 s,n=re.subn(pattern,lambda m:'**['+label+']** '+value,s,flags=re.M);assert n==1,label
anchor='### Primary dataset identifiers'
extra='''**[R7]** Audenaert, K. M. R., and Eisert, J. (2005). Continuity bounds on the quantum relative entropy. *Journal of Mathematical Physics*, 46, 102104. https://doi.org/10.1063/1.2044667. Natural logarithms and the quadratic lower bound are stated in §§II–III; sharp lower bounds are developed in §VI.

**[R8]** Jaynes, E. T. (1957). Information Theory and Statistical Mechanics. *Physical Review*, 106(4), 620–630. https://doi.org/10.1103/PhysRev.106.620. Cited for maximum-entropy inference, not for physical selection of the reference policy.

**[R9]** Banach, S. (1922). Sur les opérations dans les ensembles abstraits et leur application aux équations intégrales. *Fundamenta Mathematicae*, 3, 133–181. https://doi.org/10.4064/fm-3-1-133-181.

'''
once(anchor,extra+anchor)
# Last source-level corrections/availability boundaries.
s=s.replace('The full bibliography/priority audit remains unfinished.','The v4.7 identity reconciliation distinguishes catalog metadata, deposited title pages and local versions; the companion provenance ledger records checksums and remaining access limits. Inventory aliases W04/W06 are not duplicate publication citations. A complete claim-level historical-priority audit remains open.')
s=s.replace('The following W labels preserve the version-resolved source inventory.','The following W labels preserve the historical source inventory and its corrected version identities.')
# Protect the scientific guardrails and unchanged active endpoint verbatim.
assert absbody in s
assert protocol==s[s.index('## 22. T8B'):s.index('## 23. T8C')]
assert 'This is an obligation diagram, not a proved functional composition.' in s
assert 'The typed source pipeline and its geometric diagnostics do not by themselves predict an observational proxy or the scale-dependent scalar response.' in s
from formal_sections import audit
coverage=audit(s); assert coverage['all_sections_have_seven_fields'],coverage
(P/'full_paper.md').write_text(s)
(P/'revision_v4.7.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),s.splitlines(True),fromfile='v4.6/full_paper.md',tofile='v4.7/full_paper.md')))
(P/'section_contract_checks.json').write_text(json.dumps(coverage,indent=2)+'\n')
# Verify display changes are confined to the declared reflow.
oldmath=re.findall(r'\$\$(.*?)\$\$',old,re.S);newmath=re.findall(r'\$\$(.*?)\$\$',s,re.S)
assert len(oldmath)==len(newmath)==373
changed=[i for i,(x,y) in enumerate(zip(oldmath,newmath)) if x!=y];assert len(changed)==1
numbered=lambda x:re.findall(r'^\((\d+)\)\s*$',x,re.M)
assert numbered(s)==numbered(old)==list(map(str,range(1,33)))
rec=dict(revision='4.7',base_SHA256=hashlib.sha256(old.encode()).hexdigest(),manuscript_SHA256=hashlib.sha256(s.encode()).hexdigest(),funding_author_confirmed=True,competing_interests_author_confirmed=False,public_deposit=False,license_selected=False,abstract_prose_unchanged=True,title_and_authorship_unchanged=True,chapter22_byte_identical=True,preregistration_template_byte_identical=True,frontier_register_byte_identical=True,display_math_blocks=373,display_reflows_only=changed,numbered_equations_1_through_32_preserved=True,scope_contracts=coverage['sections_checked'],all_seven_fields=True,compacted_contracts=compacted,physical_T4F_T5_T6_T7_completed=False,protocol_registered=False,cohort_accessed=False,empirical_test_performed=False,full_visual_review_complete=False,verification_numerical_payload_unchanged=True)
(P/'revision_checks.json').write_text(json.dumps(rec,indent=2)+'\n');print(json.dumps(rec,indent=2))
