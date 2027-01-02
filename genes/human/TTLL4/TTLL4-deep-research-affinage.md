---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/TTLL4
affinage_run_date: 2026-06-10T10:51:56
uniprot_accession: Q14679
self_evaluation_pairwise: win
n_discoveries: 17
citation_count: 18
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for TTLL4 (human)

## Current model (mechanistic narrative)

TTLL4 is a branch-initiating (initiase) protein glutamylase that catalyzes the addition of a single glutamate via an isopeptide bond to internal glutamate residues on diverse substrates, without elongating the resulting branch [PMID:32747782, PMID:41770829]. Its substrate range extends well beyond tubulin: it is the predominant cellular polyglutamylase in HeLa cells and recognizes glutamate-rich stretches in target proteins, modifying the nucleosome assembly proteins NAP1/NAP2 in vitro [PMID:18045879]. On microtubules, TTLL4 acts preferentially on α-tubulin isoforms in brain and deposits initiator sites that constrain downstream elongation by TTLL7, with distinct effects on kinesin motility [PMID:37321451]. Through monoglutamylation of non-tubulin substrates, TTLL4 controls multiple cellular programs: it monoglutamylates the DNA sensor cGAS to block its cGAMP-synthase activity and suppress antiviral signaling [PMID:26829768]; it modifies the histone chaperones Nap1 and Npm2 within acidic disordered regions to enhance their DNA electrostatic mimicry and promote nucleosome assembly [PMID:38571760]; it glutamylates IL-7Rα to trigger STAT5/Sall3 signaling and ILC3 differentiation [PMID:28794449]; and it glutamylates Klf4 at Glu381 to block Lys48-linked ubiquitination, stabilizing Klf4 and enabling reprogramming and early embryogenesis [PMID:29593216]. In red blood cells its sole target is NAP1, whose glutamylation drives membrane association and cytoskeletal organization [PMID:27974641]. TTLL4 activity is negatively regulated by NEK5 kinase, which binds TTLL4 and phosphorylates it at Y815 and S1136 to dampen polyglutamylation [PMID:34084286]. Genetic loss of TTLL4 suppresses ciliary degeneration in C. elegans deglutamylase mutants and attenuates Purkinje cell, mitral cell, and photoreceptor degeneration in pcd mice, identifying TTLL4 as a source of pathological hyperglutamylation [PMID:21982591, PMID:33064774, PMID:35404950].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein, GO:0016874 ligase activity
- **localization:** GO:0005856 cytoskeleton, GO:0005929 cilium, GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-168256 Immune System, R-HSA-392499 Metabolism of proteins, R-HSA-4839726 Chromatin organization, R-HSA-1643685 Disease
- **partners:** NEK5, CGAS, KLF4, IL7R, NAP1, PELP1, NPM1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2007 | High | TTLL4 is a polyglutamylase enzyme that can modify a broad range of non-tubulin substrates in vitro, including nucleosome assembly proteins NAP1 and NAP2, and is the main polyglutamylase present in HeLa cells. Glutamate-rich stretches in substrate proteins are important for recognition by TTLL4. | PMID:18045879 | The Journal of biological chemistry |
| 2010 | Medium | C. elegans TTLL-4 (ortholog of human TTLL4) is required for polyglutamylation of axonemal microtubules in sensory cilia; loss of ttll-4 reduces ciliary microtubule polyglutamylation. | PMID:20519502 | The Journal of biological chemistry |
| 2010 | Medium | TTLL4 polyglutamylates PELP1 at its glutamate-rich stretch region in pancreatic cancer cells. PELP1 polyglutamylation influences its interaction with histone H3 and affects histone H3 acetylation, and PELP1 also interacts with LAS1L and SENP3, components of the MLL1-WDR5 chromatin remodeling supercomplex. | PMID:20442285 | Cancer research |
| 2011 | High | Loss of TTLL-4 (C. elegans ortholog) suppresses progressive ciliary degeneration and hyperglutamylation-induced defects in ccpp-1 (deglutamylase) mutants, placing TTLL-4 upstream as the glutamylase responsible for the damaging glutamate additions on ciliary microtubules. | PMID:21982591, PMID:33064774 | Current biology : CB |
| 2016 | High | TTLL4-mediated monoglutamylation of cGAS blocks its synthase activity (cGAMP production), thereby suppressing antiviral innate immune signaling. CCP5 removes this monoglutamylation to restore cGAS activity. | PMID:26829768 | Nature immunology |
| 2016 | High | TTLL4 is required for proper cytoskeletal organization in red blood cells. The sole target of TTLL4 glutamylation in RBCs is nucleosome assembly protein 1 (NAP1). Glutamylation of NAP1 by TTLL4 promotes NAP1 binding to the RBC membrane; loss of TTLL4 leads to reduced membrane-associated glutamylated NAP1 and macromolecular aggregation of cytoskeletal components. | PMID:27974641 | Molecular biology of the cell |
| 2017 | High | TTLL4 and TTLL13 polyglutamylate IL-7Rα in common helper-like innate lymphoid progenitors; IL-7Rα polyglutamylation triggers STAT5 activation and Sall3 expression to drive ILC3 differentiation. Ttll4-/- mice show reduced IL-7Rα polyglutamylation and Sall3 expression. | PMID:28794449 | Nature communications |
| 2018 | High | TTLL4 polyglutamylates Klf4 at Glu381 during cell reprogramming; this polyglutamylation blocks Lys48-linked ubiquitination of Klf4 and stabilizes the protein, promoting iPSC induction and pluripotency. TTLL4 deletion abrogates cell reprogramming and early embryogenesis. | PMID:29593216 | Nature communications |
| 2018 | Medium | In C. elegans sensory cilia, TTLL-4 glutamylase activity is activated by p38 MAPK signaling. A specific Thr residue in TTLL-4 (a putative MAPK phosphorylation site) is required for enhanced tubulin glutamylation and accelerated intraflagellar transport in response to starvation. | PMID:29849065 | Scientific reports |
| 2020 | High | TTLL4 is exclusively a branch-initiating (initiase) glutamylase: it adds the first glutamate via an isopeptide bond to internal glutamates in tubulin C-terminal tails but does not elongate the chain. This was shown by co-crystal structures of TTLL6 and phylogenetic/mutational engineering, which also defined active-site residues distinguishing initiases from elongases. | PMID:32747782 | Nature structural & molecular biology |
| 2020 | Medium | TTLL4 overexpression in breast cancer cells increases polyglutamylation of β-tubulin, enhances trafficking of secretory vesicles and multivesicular bodies, and alters exosome biogenesis, resulting in EVs that promote adhesion of cancer cells to brain endothelium and increase blood-brain barrier permeability. | PMID:32998758 | Journal of experimental & clinical cancer research : CR |
| 2021 | Medium | NEK5 kinase interacts with TTLL4 (confirmed by yeast two-hybrid and immunoprecipitation) and negatively regulates its polyglutamylase activity through phosphorylation at Y815 and S1136. NEK5 silencing increases TTLL4-dependent polyglutamylation levels; catalytically inactive NEK5 has the same effect. | PMID:34084286 | World journal of biological chemistry |
| 2022 | High | TTLL4 deficiency attenuates Purkinje cell degeneration and mitral cell death in pcd (Nna1/CCP1-mutant) mice, and partially rescues photoreceptor degeneration and impaired rhodopsin trafficking. TTLL4 loss produces a distinct polyglutamylation profile change compared to TTLL1 loss in pcd mice. | PMID:35404950 | PLoS genetics |
| 2023 | High | TTLL4 acts as a branch-initiating glutamylase on brain tubulin, preferentially modifying α-tubulin isoforms (producing stronger glutamylation immunosignals than for β-tubulin), with distinct modification sites compared to TTLL7. TTLL7 elongates less efficiently on microtubules pre-modified by TTLL4, suggesting TTLL4-initiated sites regulate TTLL7 elongation. Kinesin behavior differs on microtubules modified by TTLL4 versus TTLL7. | PMID:37321451 | The Journal of biological chemistry |
| 2024 | High | TTLL4 catalyzes post-translational glutamylation of acidic intrinsically disordered regions of histone chaperones Npm2 and Nap1 (Xenopus laevis). This glutamylation enhances DNA electrostatic mimicry of the chaperone IDRs, promoting binding and stabilization of H2A/H2B heterodimers and facilitating nucleosome assembly. | PMID:38571760 | iScience |
| 2025 | Medium | TTLL4 mono-glutamylates NPM1c (mutant NPM1) at E126, stabilizing its cytoplasmic localization and promoting a differentiation block in AML cells. Genetic inactivation of TTLL4 reduces NPM1c glutamylation, triggers myeloid differentiation, impairs proliferation, and prolongs survival in an NPM1c/NRAS-driven mouse AML model. A small molecule EN7 selectively inhibits TTLL4 and recapitulates these phenotypes. | PMID:bio_10.1101_2025.04.07.647605 | bioRxiv |
| 2026 | Medium | TTLL4 exhibits strong chain initiation (monoglutamylation) activity in human HEK293T cells, distinct from TTLL11 which shows elongation activity. TTLL4 overexpression increases polyglutamylation but does not disrupt microtubule dynamics (unlike TTLL6). TTLL4 activity is blocked by the small molecule inhibitor LDC10. | PMID:41770829 | PloS one |

## Citations

- PMID:18045879
- PMID:20442285
- PMID:20519502
- PMID:21982591
- PMID:26829768
- PMID:27974641
- PMID:28794449
- PMID:29593216
- PMID:29849065
- PMID:32747782
- PMID:32998758
- PMID:33064774
- PMID:34084286
- PMID:35404950
- PMID:37321451
- PMID:38571760
- PMID:41770829
- PMID:bio_10.1101_2025.04.07.647605
