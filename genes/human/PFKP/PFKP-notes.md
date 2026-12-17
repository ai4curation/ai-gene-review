# PFKP review notes

## 2026-11-29 family review

- Scope: human `PTHR13697` ATP-dependent 6-phosphofructokinase family review for `PFKL`,
  `PFKM`, and `PFKP`.
- Deep research: automated Perplexity deep research was unavailable in this checkout
  (`agentapi` provider stack missing), so the review used the cached GOA rows, UniProt,
  the existing `PTHR13697` family review, Reactome caches, and the locally cached
  publications directly.
- PAINT: `just paint-losses human PFKP` reported no IRD or IKR loss on the PFKP lineage.
  The PTN000344216 core PFK node applies to PFKP; the PTN000344223 membrane IBD was
  marked over-annotated for the same reason as PFKL/PFKM.
- Core function: PFKP is the platelet-type PFK-1 subunit. The core activity is the
  cytosolic ATP-dependent phosphorylation of beta-D-fructose 6-phosphate to
  beta-D-fructose 1,6-bisphosphate in a PFK tetramer, contributing directly to
  glycolysis, fructose 6-phosphate metabolism, and fructose 1,6-bisphosphate
  metabolism.
- PFKP direct sequence evidence: PMID:1834056 is abstract-only but supports isolation of
  a human platelet PFK cDNA and conservation of nearly all catalytic and effector-site
  residues relative to the M and L isozymes. This supports PFKP as a true active PFK-1
  isozyme alongside the stronger PAINT, InterPro, and Reactome rows.
- The Reactome EXP rows from PMID:2960695, PMID:6444721, PMID:6451249, and PMID:7825568
  are general PFK-1 event evidence. PMID:6444721 establishes the M/L isozyme system; the
  other cached abstracts or title establish the human PFK subunit system less directly,
  so independent UniProt/Reactome evidence was used where the original PMID cache was too
  sparse.
- High-throughput interaction/localization rows:
  - all bare `GO:0005515` IntAct rows were removed under the protein-binding policy;
  - the `GO:0045296` cadherin-binding row from the E-cadherin BioID paper was marked
    over-annotated because proximity to E-cadherin is not direct cadherin binding;
  - the `GO:0044877` protein-containing complex binding row from PMID:23209302 was left
    unresolved because the cached full text is a KIF14/Radil paper and does not expose
    the PFKP evidence, which may have been in a supplementary interaction table;
  - the nucleus and membrane HDA rows were marked over-annotated because they come from
    proteomic localization screens and do not define where PFKP carries out the PFK
    reaction.
