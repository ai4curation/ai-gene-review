# unc-26 (synaptojanin) curation notes

UniProt G5ECL2 (SYNJ_CAEEL, Swiss-Prot), WormBase JC8.10. Module role:
synaptojanin PI(4,5)P2 5-phosphatase in the uncoating tier of
modules/synaptic_vesicle_endocytosis.yaml (GO:0004439 -> GO:0016191).

## Founding phenotype (Harris et al. 2000, full text)

- [source: PMID:10931870 "Here, we demonstrate that the unc-26 gene encodes the Caenorhabditis elegans ortholog of synaptojanin."]
- [source: PMID:10931870 "Specifically, we observed defects in the budding of synaptic vesicles from the plasma membrane, in the uncoating of vesicles after fission, in the recovery of vesicles from endosomes, and in the tethering of vesicles to the cytoskeleton."]
- [source: PMID:10931870 "unc-26(s1710) animals contained an almost tenfold increase in the number of coated vesicles over the wild-type (Fig."]
- [source: PMID:10931870 "The accumulation of coated vesicles in diverse tissues indicated that, in the absence of synaptojanin, the uncoating process is blocked or delayed for synaptic vesicle endocytosis, as well as for other trafficking events."]
- [source: PMID:10931870 "Behavioral and pharmacological analyses indicate that unc-26 mutants possess a presynaptic disruption of cholinergic and GABA neurotransmission."]
- Golgi and non-neuronal coated vesicles
  [source: PMID:10931870 "The presence of coated vesicles at both the Golgi complex and the synapse in unc-26 mutants suggest similarities between uncoating mechanisms acting on AP1 and AP2 clathrin complexes."]
  [source: PMID:10931870 "We observed defects indicating that synaptojanin functions in general trafficking events in all tissues: coated vesicles accumulated in muscles, neurons, and the hypodermis."]
- Growth: [source: PMID:10931870 "By contrast, unc-26 mutants were relatively healthy with respect to body shape, brood size, and growth rate."]

## Domain function in vivo (Dong et al. 2015, full text)

- [source: PMID:25918845 "Surprisingly, we find that truncated synaptojanin lacking the PRD domain sustains normal synaptic transmission, indicating that synaptojanin's core function in vivo resides in the remaining two domains that contain phosphoinositide-phosphatase activities: an N-terminal Sac1 phosphatase domain and a 5-phosphatase domain."]
- [source: PMID:25918845 "The stimulus-evoked EPSC amplitudes were significantly reduced in worms carrying UNC-26∆PRD (D716A) mutant proteins."]
- [source: PMID:25918845 "We further show that the Sac1 domain plays an unexpected role in targeting synaptojanin to synapses."]
- [source: PMID:25918845 "In agreement with this notion, tethering synaptojanin 5-phosphatase to endophilin bypasses the requirement of the Sac1 domain and revives synaptojanin activity, suggesting that synaptojanin 5-phosphatase functions at sites where endophilin resides."]

## Relationship to endophilin and to ultrafast endocytosis

- [source: PMID:14622579 "Finally, endophilin is required to stabilize expression of synaptojanin at the synapse."]
- [source: PMID:21029864 "Expressing mutant UNC-57 proteins lacking the SH3 domain rescued the unc-57 endocytic defects but failed to rescue the UNC-26 Synaptojanin localization defects."]
- [source: PMID:29962934 "Endophilin A and synaptojanin were not absolutely required for the ultrafast/bulk endocytosis step at the PM, because in unc-26 (encoding synaptojanin) and unc-57 mutants, LVs/endosomes were still formed after optogenetic stimulation."]
- [source: PMID:29962934 "At the same time, the breakdown of these LVs into new SVs was strongly attenuated in both unc-26 and unc-57 mutants, arguing that the two proteins act at the step of SV formation from the endosome."]
- PUFA dependence of synaptic UNC-26
  [source: PMID:18094048 "The levels of GFP::UNC-26 fluorescence detected in the dorsal nerve cord were drastically reduced in fat-3(wa22) mutants in comparison to WT animals"]
- PIP2 homeostasis / ttx-7 suppression
  [source: PMID:22446320 "The unc-26 mutation substantially suppressed the localization defects of synaptic proteins in ttx-7 mutants (Figure 4 and Table1)."]

## Review decisions (37 rows)

- ACCEPT 20; KEEP_AS_NON_CORE 8 (protein localization to synapse IGI,
  PI(3,5)P2 5-phosphatase ISS, positive regulation of neurotransmitter
  secretion, cytoskeleton organization, locomotion x3, Golgi vesicle
  uncoating); MARK_AS_OVER_ANNOTATED 7 (IP3 5-phosphatase IBA, muscle
  contraction and its positive regulation, GABA transport, acetylcholine
  transport, positive regulation of growth, synaptic vesicle transport);
  MODIFY 1 (necroptotic process -> programmed necrotic cell death); REMOVE 1
  (IEA PI3P biosynthetic process chained from an ISS minor activity).
- Deep research (falcon) succeeded; it agrees that the 5-phosphatase reaction
  on PI(4,5)P2 is the essential activity and that Sac1 catalysis is largely
  dispensable.

## 2026-11-30: re-review of REMOVE actions

- GO:0036092 phosphatidylinositol-3-phosphate biosynthetic process (IEA) is now MARK_AS_OVER_ANNOTATED, not
  REMOVE. It is the automatic projection (GO_REF:0000108) of the GO:0043813 phosphatidylinositol-3,5-bisphosphate
  5-phosphatase activity row, which is kept as non-core, so it takes its standing from that row. No in vivo
  evidence that UNC-26 produces PI3P has been found.

## Session 2026-12-26 (claude-code): re-check of the REMOVE and over-annotated rows

Scope: every non-`protein binding` row that this review rejected, checked against the GOA row, the
way the resource annotated the whole paper (QuickGO by reference), and the paper itself.

Changed:
- GO:0048489 synaptic vesicle transport: over-annotated -> KEEP_AS_NON_CORE. The old reason said the paper only looked at vesicle tethering. It tested transport from the cell body [source: PMID:10931870 "These data suggest that in some cells, synaptic vesicle precursors are not transported as efficiently in the synaptojanin mutant. However, in most cells, transport of synaptic vesicle proteins was normal"].
- GO:0052658 inositol-1,4,5-trisphosphate 5-phosphatase activity (IBA): over-annotated -> KEEP_AS_NON_CORE. All seeds are synaptojanin orthologs and unc-26 is inside their clade. Fly Synj has the same verdict.

Upheld: the other six over-annotated rows.

## Session 2026-12-29 (claude-code): review feedback on PR 10440

Expanded the GO:0052658 reason after the PR review asked which promiscuous-activity tier
applies. It is tier 1 in `projects/ENZYME_SPECIFICITY.md`, a genuine secondary activity: human
SYNJ1 hydrolyses the soluble substrate in direct assays (PMID:33349335, PMID:40969890), and the
catalytic domain is intact in UNC-26. Tier 3, which would be REMOVE, needs a dedicated enzyme for
the reaction in the same organism; the worm candidates ipp-5 (Q17848) and inpp-5K (P34370) carry
the term only by IEA and IBA, so none is established (QuickGO by term id and taxon 6239: 3 worm
annotations, all inferred; the same query returns 50 human annotations, so it can return a
positive).

The reviewer also said the "as for fly Synj" comparison was uncited and that fly Synj has no review
here. That is not so: `genes/DROME/Synj/Synj-ai-review.yaml` keeps this term as non-core on the same
PAINT node, which is why the comparison was drawn. The reason now says so explicitly.

### Follow-up, same day: second review round

Reworked the GO:0052658 justification after the second review round. The reviewer was right
that the previous sentence overstated its citations: PMID:33349335 was not cached, and the cached
PMID:40969890 abstract describes the domain on lipids, not on the soluble substrate the term names.

PMID:33349335 is now cached, and it carries the measurement the claim needed: a steady-state kinetic
series on the human Synj1 5-phosphatase domain [source: PMID:33349335 "Based on the overall specificity constant (kcat/KM) the following order in substrate preference is observed: diC8-PI(4,5)P2 ≈ diC8-PI(3,4,5)P3 > IP3 >> diC8-PI(5)P ≈ diC8-PI(3,5)P2"], with IP3 at kcat/KM 171 × 10³ M⁻¹s⁻¹
against 2171 for diC8-PI(4,5)P2 and 0.62–1.45 for the poorest substrates [source: PMID:33349335 "diC8-PI(4,5)P2 has a nearly 13-fold higher kcat/KM value than IP3"]. So the soluble substrate is
genuinely turned over, about 13-fold below the preferred lipid and more than two orders of magnitude above
the dregs (118-fold over diC8-PI(5)P and 276-fold over diC8-PI(3,5)P2). PMID:40969890 is dropped from the claim.

The reviewer was also right that the tier label did not fit. Tier 1 wants efficiency **and** a
plausible physiological substrate or an in vivo phenotype, and the worm genetic study points the
other way; tier 2 wants no other enzyme nameable, and ipp-5 and inpp-5K are nameable though only
inferred. The reason now says that neither tier fits and rests the verdict on what is settled: the
capability is inherited and intact, nothing shows it is used in the worm, and the physiological role
is PI(4,5)P2 at synaptic membranes. The kinetics are from the human protein, so they speak for the
family capability the IBA transfers, not for UNC-26 itself.

Corrected the same day, third review round: the first version of this paragraph and of the review's
reason said "three orders of magnitude above its poorest substrates", which overstates Table 2.
171/1.45 = 118 and 171/0.62 = 276, so it is more than two orders, not three. The reviewer caught it
and was right; the figures were in the paragraph above all along, so the wrong magnitude was a
wording slip over data that was already correct. Both files now give the fold range explicitly.
