# uvrA (UvrABC system protein A) - Escherichia coli K-12 (P0A698)

Provider deep research was unavailable for this review (no provider API keys in the
session), so no `-deep-research-<provider>.md` file exists. These notes are built from the
cached publications in `publications/` and the UniProt record `uvrA-uniprot.txt`.

## Function
- UvrA is the initial damage-sensing ATPase of bacterial nucleotide excision repair (NER).
  [source: PMID:19208636 "The UvrA protein is the initial damage-recognizing factor in bacterial nucleotide excision repair."]
- Damage-specific DNA binding by UvrA alone (no UvrB) was shown by AFM on a defined lesion.
  [source: PMID:19208636 "AFM analysis of UvrA bound to a DNA substrate containing a defined lesion revealed that ATP is not required for damage detection."]
  [source: PMID:19208636 "UvrA (in absence of UvrB) binds DNA with a preference for single-stranded or damaged DNA (13,14)."]
- ATPase: each monomer has two ABC-type ATPase sites; hydrolysis (not mere binding) drives dimerization.
  [source: PMID:19208636 "This strongly suggests that it is not the binding of ATP that stimulates formation of UvrA dimers, but the hydrolysis of ATP to ADP."]
- UvrA acts catalytically to load UvrB onto lesions; it is not part of the incision complex.
  [source: PMID:2546148 "Under conditions of saturating UvrB protein approximately one UvrB molecule binds to DNA per damaged site in a reaction that requires catalytic amounts of UvrA subunit."]
  [source: PMID:19183285 "As in global repair, UvrA loads UvrB onto the damaged DNA to initiate repair."]
  [source: PMID:19183285 "After the damage is found, UvrA hydrolyzes ATP, dissociates from the complex, and the UvrB-DNA preincision complex is formed."]
- The scanning complex is UvrA2B2.
  [source: PMID:12145219 "we show here that the damage recognition complex consists of two UvrA and two UvrB subunits"]
- UvrA is the docking point for the transcription-repair coupling factor Mfd and for the
  alkyltransferase-like protein Atl (YbaZ).
  [source: PMID:22331906 "recruits the Uvr(A)BC nucleotide excision repair machinery via UvrA binding"]
  [source: PMID:19269902 "The YbaZ protein is shown to interact with UvrA."]
- Substrate range includes oxidative lesions as well as bulky adducts.
  [source: PMID:2690930 "In this study we show that the E. coli nucleotide excision repair enzyme (A)BC excinuclease removes from DNA the two major products of oxidative damage, thymine glycol and the baseless sugar (AP site)."]

## Regulation
- uvrA is an SOS (LexA-repressed) gene; UvrA levels rise after UV.
  [source: PMID:19183285 "The SOS regulon includes the uvrA and uvrB genes involved in the nucleotide excision repair (NER) pathway"]

## Zinc
- About 2 Zn per molecule; Cys253 (first C4 zinc finger) mutation reduces activity
  (UniProt MISCELLANEOUS and MUTAGEN, PubMed:2550431).

## Curation notes
- GOA row GO:0005515 IPI from PMID:19458048 (a PBP1b crystal-structure paper, IntAct) with
  UvrB as partner: the abstract does not mention UvrA or UvrB; full text not cached.
  Suspected wrong reference; recorded as a SUSPECTED source defect with CHECK.
- GOA row GO:0005515 IPI from PMID:19516334 with UvrB as partner: the cached full text
  reports Atl-UvrA and Atl-UvrC far-western interactions but no UvrA-UvrB assay in the text
  (figure/supplement not cached). Removed under the protein-binding policy regardless.
- Generic terms (DNA binding, DNA repair, DNA damage response, catalytic activity,
  cytoplasm, DNA repair complex, identical protein binding) are MODIFIED to the specific
  terms; same choices applied to P. putida KT2440 UvrA (Q88QK7) for shared terms.

## 2026-11-15 re-review: PMID:19458048 source defect withdrawn

The suspected `WRONG_REFERENCE` defect on the UvrA-UvrB protein binding IPI row citing PMID:19458048 (Sung et al. 2009, PBP1b crystal structure) was withdrawn; the earlier note that the paper is unrelated to the interaction is superseded. The IntAct web service lists five interactions for this publication, all in vitro pull-downs imported from DIP: UvrB-UvrA (EBI-15781646), and PBP1b (mrcB) with UvrA, FtsN, MltA and FtsI. QuickGO shows the reciprocal UvrB row and the PBP1b rows from the same paper. So the paper did assay UvrA-UvrB (presumably in connection with the UvrB-domain-2-like fold in PBP1b; the full text was not read), and the abstract's silence was not evidence against it. The row is still REMOVE under the protein-binding policy only.


## 2026-12-18 NER module audit

Rewrote the GO:0009381 rationale around recognition/loading, lesion positioning, and UvrC incision chemistry; the imported `enables` qualifier is not evidence. The core contribution to the assembled excinuclease remains explicit. Machine-derived annotation fields and family placements are unchanged.


## 2026-12-19 PR #8913 review follow-up

Removed the contradictory qualifier disclaimer from the GO:0009381 rationale; the biochemical division of labor and retained core contribution remain unchanged.

## 2026-12-31 audit of rejected rows

GO:0009381 (IEA): The term is right and only the GOA relation is wrong, so the action is now MODIFY to the same
term with a `WRONG_QUALIFIER` defect (enables -> contributes_to), as for the complex I and RecBCD
subunits. The earlier action, over-annotated, disagreed with the contribution this review
records in `core_functions`. This is a judgement call: UvrA leaves
before the incisions, but it is the subunit that loads UvrB at the damage.
