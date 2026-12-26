# Peaceful-use license review and v4.8 inclusion

**Author/licensor:** David E. Blackwell  
**Reviewed instrument:** *Information-Bubble Peaceful-Use License (IBPUL-X.1)*, version X.1, effective April 22, 2026, 23 pages.  
**Review date:** November 20, 2026  
**Scope:** Full-document editorial and licensing-risk review, not an attorney’s opinion, legal representation, or a certification of enforceability. A qualified intellectual-property/contracts lawyer should review the release before public licensing or commercial reliance.

## What was added

At the author’s request, v4.8 records his statement that he has **no financial or nonfinancial competing interests to disclose**. Because the license itself offers potential in-kind benefits, the manuscript also discloses the author’s licensor status and Article VIII prototype provisions. No receipt of prototypes, payment, patent ownership or existing commercial arrangement is inferred.

The original license PDF is supplied as a **byte-identical copy** and its complete 23 pages are appended after the manuscript’s references in the reading PDF. Its historical signature/date block is reproduced as part of the existing document; it is **not** a newly executed signature or backdated amendment. Word, Markdown and TeX include the application notice and must travel with the separate original license PDF.

The new notice records the author’s selection of X.1 for author-controlled copyrightable contributions in this edition and its edition-local scripts. It excludes third-party rights, independent ideas/implementations and already-granted permissions from any blanket relicensing assertion. It does not silently revise the original license. Where the original’s broader wording conflicts with these boundaries, the conflict remains a legal drafting issue; attaching a scope notice does not by itself cure it.

## Overall finding

**The peaceful-use objective is clear, but X.1 should not be represented as legally vetted or ready for unrestricted public distribution without further review.** It contains more than a prohibition on weaponization: it also restricts government use, requires benefits for the licensor’s family, defines derivatives far beyond ordinary copyright language, and makes categorical enforcement claims. These terms can obstruct independent research even when a user’s work is peaceful.

The original text remains intact. The recommendations below are **not adopted license amendments** and do not remove or waive any clause.

## Material findings

### 1. Ideas, equations and independent implementations — Articles I, II, VI and VII; pp1–5, 9–12

Article VI includes “functional equivalents,” “conceptual equivalents,” and simulations with similar outputs. Article VII(h) rejects “independent discovery, or parallel development claims.” That cannot be justified merely by citing copyright. Under **17 U.S.C. §102(b)**, copyright does not extend to ideas, processes, systems, principles or discoveries [L1]. A separate contract can raise different questions about assent and scope, but the printed document does not establish that every reader or independent implementer has entered such a contract.

**Recommended revision for counsel:** define covered material as identified copyrightable expression owned or validly licensed by the licensor. Preserve independent creation, unprotected facts/methods, statutory exceptions and third-party rights explicitly. Do not claim that matching a simulation’s behavior alone proves infringement or binds an independent researcher.

### 2. Free prototypes and the competing-interest declaration — Article VIII; pp12–14

The license calls for a free working prototype for the author within 60 days of the first commercial sale/lease/distribution; immediate family and descendants can request additional units, including descendants without generational limit. Shipping and associated costs fall on the licensee. This is a potential material/in-kind benefit even though its stated purpose is compliance checking. It is not evidence that a benefit has already been received.

This term belongs in the manuscript’s licensing disclosure, despite the author’s own assessment of no competing interests. A journal may require it in its formal competing-interest field. Do not promise editors an unqualified absence of any potentially relevant interest while omitting the provision.

**Author decision required:** retain the family/descendant entitlement, replace it with a bounded compliance-testing arrangement, or remove it. No choice has been assumed. Counsel should assess enforceability and costs; the review does not certify that perpetual obligations bind successors or survive bankruptcy.

### 3. International-crime claims — Articles IV, XII and XIII; pp7, 18–20

Article IV states that any militarization “constitutes a grave breach,” while Article XII says broad harmful uses “shall be deemed” violations of international instruments. **A private license does not create an international crime or establish a court’s jurisdiction.** The ICC describes separate crime definitions, jurisdictional requirements, evidentiary processes and prosecutorial decisions [L3]. A possible license breach and a possible criminal offense must be assessed separately.

**Recommended revision for counsel:** preserve the contractual prohibition, state that unlawful conduct may be referred to competent authorities, and remove automatic classifications of all prohibited use as war crimes or crimes against humanity. Do not imply that referring conduct guarantees investigation or prosecution.

### 4. Moral rights and the stated basis for prototype deliveries — Articles II and VIII; pp4, 14

The license relies on Berne moral rights and **17 U.S.C. §106A**. Section 106A concerns specified rights of authors of qualifying **works of visual art**; it is not a general statutory entitlement to free devices for an author and descendants [L2]. Its post-enactment rights generally last for the author’s life, subject to the statute’s stated rules—not simply “in perpetuity.”

**Recommended revision for counsel:** separate attribution/integrity rights from negotiated product-delivery obligations. Do not cite VARA as establishing a general prototype entitlement for scientific equations or software.

### 5. Government and institutional exclusion — Article IX; pp14–15

The text excludes government entities and can also cover bodies majority-funded or controlled by government, subject to the narrow humanitarian exceptions. This may reach public universities, observatories, publicly funded laboratories and civilian collaborations. The clause is broader than “no military weapons.” Articles IV(c) and V also need clear boundaries for peaceful search-and-rescue, tracking, astronomy, medical evacuation and civilian documentation.

**Author decision required:** decide whether the intended policy is a ban on harmful applications or on whole classes of institutions. Do not insert a public-research exception without the author’s approval.

### 6. Not an OSI-style open-source license; compatibility unresolved — Articles III–IV, IX–XI; pp5–8, 14–17

Use restrictions by institution and field conflict with the Open Source Definition’s nondiscrimination requirements [L4]. The manuscript therefore calls X.1 a **custom use-restricted license**, not OSI-approved open source. “Open firmware” language inside X.1 does not change that distinction.

GPLv3 §10 prohibits further restrictions and §12 addresses contradictory obligations [L5]. Do not add X.1 military/government/prototype restrictions to third-party GPL code and assume compatibility. Merely invoking GPLv3’s installation-information policy does not establish compatibility or make every X.1 hardware/warranty requirement a legal obligation under the GPL. No complete dependency/license inventory has been performed in this review.

**Recommended release practice:** keep dependencies under their own licenses, retain notices, and conduct a file-level compatibility review before distributing combined derivatives. Source visibility and permissibility of reuse are separate questions.

### 7. Existing permissions cannot simply be replaced — Article XVI closing integration text and new application notice; p22

Earlier source records may already offer material under other licenses. For example, the checked Zenodo record for W09’s v3.0 deposited version identifies CC BY 4.0. This review does not determine the complete rights history of every version. **CC BY 4.0 §6(c)** states that stopping distribution or offering separate terms does not terminate existing grants; §2(a)(5)(B) bars downstream restrictions [L6]. Therefore, do not claim that appending X.1 revokes earlier valid CC permissions or subjects all previously released material to new restrictions.

The v4.8 application notice expressly preserves prior permissions. Counsel should decide what new expressive contributions, if any, can receive X.1 separately and how to label the different rights layers. Coauthored historical papers and primary datasets are not converted into the author’s sole licensed property by inclusion in this monograph.

### 8. Drafting defects and operational ambiguity — multiple articles

- **Incorrect cross-reference:** §1.6 refers to Prohibited Use in §1.8, but §1.8 defines Immediate Family; Prohibited Use is §1.7. This is an actual textual defect, left unchanged in the historical original.
- **Commercial Product is unusually broad:** §1.5 includes distribution “whether for profit, revenue generation, or otherwise.” Clarify whether free software, research documentation or educational distributions trigger product obligations.
- **Permission mechanics:** state the rights granted, territory, term, acceptance mechanism and termination/cure rules clearly, rather than relying on broad recitals or treating every act of access as proven contractual acceptance.
- **Humanitarian access:** the exceptions require independence from military command and logistics; consider how that affects emergency rescue or medical aid, without assuming an exception the author has not approved.
- **Repair/security conflicts:** the broad prohibitions on component pairing, signing, network dependence and remote disablement need defined safety/security exceptions and realistic device applicability. Preserve repairability without assuming every technical restriction is legally or operationally equivalent.
- **Termination:** Article XIV’s destruction demands need review for lawful archival retention, litigation holds, downstream recipients, safety and permitted statutory uses. A reasonable cure process and severability clause should be considered; neither has been silently added.
- **Governing law:** “laws of the United States” does not identify a state’s contract law or a single chosen forum. The document cites broad EU repair/ecodesign rules without demonstrating which instruments and products apply. This review has not verified every treaty/statute recital or every jurisdiction’s law.

## Coverage of all sixteen articles

Articles I–II were reviewed for scope/rights; III–V for allowed/prohibited uses and exceptions; VI–VII for derivatives and independent implementation; VIII for benefits and inheritance; IX for government/institution restrictions; X–XI for repair, firmware and compatibility; XII–XIV for criminal/enforcement/termination claims; XV for its warranty/liability disclaimer; and XVI plus the execution block for purpose, integration and amendment requirements. The disclaimer and declaration of purpose are preserved; their presence does not cure the issues above or establish universal enforceability.

## Practical next decision

Keep the original attached as requested, but settle the **prototype/family benefits** and **public-research institution restrictions** before authorizing a corrected license version or public release. A separate, clearly versioned X.2 draft could preserve the peaceful-use objective while correcting legal claims and defining covered rights. It would need explicit author adoption and appropriate legal review; it has **not** been created or signed here.

The public-deposit, remaining scientific page/proof/priority review and venue-compliance gates remain open. Licensing is not empirical evidence or a physical-validation claim.

## Sources checked

- **[L1]** [17 U.S.C. §102(a)–(b)](https://www.law.cornell.edu/uscode/text/17/102): protected expression versus excluded ideas/processes/systems.
- **[L2]** [17 U.S.C. §106A(a), (b), (d)](https://www.law.cornell.edu/uscode/text/17/106A): specified visual-art rights and their duration.
- **[L3]** [International Criminal Court: How the Court works](https://www.icc-cpi.int/about/how-the-court-works): crimes, jurisdiction and legal process.
- **[L4]** [Open Source Definition, criteria 5–6](https://opensource.org/osd): nondiscrimination. Exact criterion wording was checked through web-search results; direct page retrieval returned HTTP403. No claim of successful direct retrieval is made.
- **[L5]** [GNU GPLv3, §§6–7, 10 and 12](https://www.gnu.org/licenses/gpl-3.0.en.html): installation information, additional terms, further restrictions and conflicting obligations.
- **[L6]** [CC BY 4.0 legal code, §§2(a)(5), 6(c), 8](https://creativecommons.org/licenses/by/4.0/legalcode.en): downstream rights, continuing grants and interpretation. The W09 version-record licensing metadata is retained in the v4.7 evidence, not a newly issued public license for v4.8.

These sources support the specific checks above, not a jurisdiction-wide enforceability opinion. The full original source license was read through all 23 pages; it remains separately available without editorial changes.
