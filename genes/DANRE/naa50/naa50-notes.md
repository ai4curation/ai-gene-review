# naa50 review notes

- Curated in DANRE batch 04. Naa50 is curated around N-terminal protein acetylation. I did not force-accept the somitogenesis annotation because the cached abstract supports embryonic growth/vascular lethality and cell proliferation but not a specific somite mechanism [source: PMID:16484612 "N-terminal protein acetylation, catalyzed by N-terminal acetyltransferases"].
- Follow-up: changed chromatin remodeling BP from cross-aspect MODIFY to REMOVE.

## Re-review 2026-09-29

Rewrote all 19 rows; the previous version pasted the same two UniProt fragments plus a generic PMID:16484612 phrase under every term including the localization terms. Cached and cited three ortholog papers: PMID:19744929 (Evjenth, dual N-alpha/N-epsilon activity), PMID:17502424 (Hou, San and centromeric cohesion), PMID:31155310 (Deng, NatA/Naa50 structure).

- Resolved the two PENDING IBA rows. GO:0004596 protein-N-terminal amino-acid acetyltransferase activity -> ACCEPT (core; the family's defining activity, [source: PMID:19744929 "As the preferred substrate this activity acetylates oligopeptides with N termini Met-Leu-Xxx-Pro."]). GO:0061733 protein-lysine-acetyltransferase activity -> MARK_AS_OVER_ANNOTATED with propagation_review (SOURCE_WEAK_OR_INFERRED / SOURCE_EVIDENCE_WEAK): the node's lysine claim traces to in vitro autoacetylation and histone H4 [source: PMID:19744929 "hNaa50p autoacetylates lysines 34, 37, and 140 in vitro, modulating hNaa50p substrate specificity"], while UniProt records [source: file:DANRE/naa50/naa50-uniprot.txt "The relevance of N-epsilon-acetyltransferase activity is however unclear"].
- GO:0061733 ISS: KEEP_AS_NON_CORE -> MARK_AS_OVER_ANNOTATED, to match the IBA row and the histone H4 row.
- GO:0034087 establishment of mitotic sister chromatid cohesion (ISS): KEEP_AS_NON_CORE -> MODIFY to GO:0071962 (already annotated by ISS). The ortholog evidence is about mitotic centromeric maintenance, not S-phase establishment [source: PMID:17502424 "San may be specifically required for the maintenance of the centromeric cohesion in mitosis."]. propagation_review added (TERM_SCOPING_PROBLEM / GRANULARITY_MISMATCH on UniProtKB:Q9GZZ1).
- GO:0005634 nucleus (IEA and ISS): ACCEPT -> KEEP_AS_NON_CORE. The ortholog is cytoplasmic in interphase [source: PMID:17502424 "San localizes to the cytoplasm in interphase cells"] and the nuclear pool is a UniProt by-similarity statement; the core activity is cytoplasmic and co-translational.
- GO:0001756 somitogenesis (IMP): UNDECIDED -> KEEP_AS_NON_CORE. The cache is abstract-only, so the ZFIN curator's reading is not second-guessed; on the visible evidence the phenotype is global early developmental failure [source: PMID:16484612 "We demonstrate EGAP- and Mak3-deficient zebrafish fail to develop because of, in part, decreased cell proliferation, increased apoptosis, and poor blood vessel formation contributing to embryonic lethality."], so segmentation is a downstream consequence rather than work the enzyme does in somite formation. UniProt cites this same paper for the naa50-naa35 interaction, so the paper does concern this gene product despite the abstract naming EGAP/naa35.
- GO:0006338 chromatin remodeling (IEA, GO_REF:0000108) REMOVE retained but re-argued: the inference chains off the in vitro histone H4 activity, and acetylating H4 in vitro is not participation in chromatin remodeling.
- GO:0031415 NatA complex kept non-core, now argued from structure [source: PMID:31155310 "Naa50 makes evolutionarily conserved contacts to both the Naa10 and Naa15 subunits of NatA"] and from the independence of the cohesion role [source: PMID:17502424 "although a small fraction of San interacts with the NatA complex, San appears to mediate cohesion independently"].
- Description rewritten as standalone biology; core_functions restated around the NatE catalytic activity; suggested_questions and suggested_experiments populated (both were empty).

## Re-review of REMOVE / MARK_AS_OVER_ANNOTATED calls (2026-12-26)

Part of a sweep over the DANRE reviews with the most REMOVE and MARK_AS_OVER_ANNOTATED actions, re-checking each call against the primary sources.

- **GO:0061733 protein-lysine-acetyltransferase activity (ISS and IBA): MARK upheld, reasoning corrected.** The claim that "no in vivo lysine substrate has been established for any ortholog" is not right: Drosophila San acetylates beta-tubulin K252 [source: PMID:21177827 "This acetylation, which is also detected in vivo, is added to soluble tubulin heterodimers but not tubulins in MTs"], though the authors go no further than "San is likely to catalyze this acetylation in vivo" and show no loss on depletion; and the IBA's second seed, AT1G72030, is a plastid GNAT with demonstrated dual specificity (PMID:32633465). Against that, the human structure accommodates no side-chain lysine [source: PMID:21900231 "Naa50p can accommodate only an alpha-amino substrate and not a side chain lysine substrate"]. Both rows keep MARK_AS_OVER_ANNOTATED with the tension stated.
- The IBA node was misreported as PTN000558165, which the phylo extract gives as the **seeds' common ancestor**; the PAINT node is **PTN001133613**. Corrected, and the tree citation added (the tree supports the transfer; what is weak is the claim at the node).
- **Cytoplasm policy clean-up** (not part of the flagged set): the two ACCEPTed GO:0005737 rows became TOO_GENERAL and cytoplasm was dropped from `core_functions.locations`, since the review asserts located_in cytosol. Clears three validator warnings.
- Upheld: GO:0006338 chromatin remodeling REMOVE, GO:0010485 histone H4 acetyltransferase activity MARK.

## PR review response (2026-12-29)

- Two `supporting_text` quotes transliterated Greek letters (`beta-tubulin`, `alpha-amino`) where `publications/PMID_21177827.md` and `publications/PMID_21900231.md` have β and α. The quote checker's normalisation accepted them, but they were not verbatim; now fixed with the real characters.

### Follow-up (same day): a wrong GO id caught in review

- The rewritten `notch1a` reason named `GO:1905770` for "positive regulation of mesodermal cell differentiation"; that id is the plain **regulation** term, and the positive one is `GO:1905772`. Corrected there. Noted here because the same mistake is easy to make from a BFS that prints labels without ids: look the id up, never infer it from a sibling's number.
- `publications/PMID_24556617.md` (CD133/ATase1-ATase2 lysine acetylation) was read while testing whether Naa50-family enzymes have documented in vivo lysine substrates. It is cached but not cited: the paper is about ATase1/ATase2, not a Naa50 ortholog, so it does not bear on these rows.
