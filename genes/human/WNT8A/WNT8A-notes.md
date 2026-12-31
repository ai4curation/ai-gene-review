# WNT8A (Q9H1J5) curation notes

## Summary
WNT8A is a secreted, lipid-modified (palmitoleoylated) canonical Wnt ligand, a human
homologue of the classic amphibian/fish axis-patterning morphogen Xenopus Wnt-8 (Xwnt8).
It binds Frizzled-family seven-transmembrane receptors together with LRP5/6 co-receptors to
activate beta-catenin/TCF-dependent (canonical) Wnt signaling, and functions in embryonic
anterior/posterior and dorsal/ventral axis patterning and neural development.

## Evidence
- **Secreted frizzled-family ligand / canonical Wnt.** UniProt CC:FUNCTION: "Ligand for
  members of the frizzled family of seven transmembrane receptors. Plays a role in embryonic
  patterning." [file:genes/human/WNT8A/WNT8A-uniprot.txt, CC:FUNCTION]. Palmitoleoylation at
  Ser186 is required for efficient frizzled binding (By similarity). Belongs to the Wnt family
  (PANTHER PTHR12027; PTHR12027:SF92 Protein WNT-8A).
- **Receptor interaction map.** Voloshanenko et al. 2017 CRISPR Wnt-FZD mapping: WNT8A is a
  canonical Wnt that signals through a restricted set of FZD receptors — "others, such as
  Wnt8a, act through a restricted set of FZD genes" and groups canonical ligands "...Wnt8a/b..."
  binding FZD/LRP5-6 to accumulate beta-catenin [PMID:28733458]. This is the IDA source
  (GO_Central/WB) for receptor ligand activity and canonical Wnt signaling.
- **Original cloning / NAS.** Saitoh & Katoh 2001: WNT8A is a human homologue of Xenopus wnt-8,
  "one of the most potent Wnts with the capacity to activate beta-catenin - TCF pathway in the
  Xenopus axis duplication assay"; "WNT8A might be implicated in development of early embryos
  ... through activation of the WNT - beta-catenin - TCF pathway" [PMID:11408932]. Source of the
  NAS frizzled binding / receptor ligand activity / canonical Wnt rows.
- **Extracellular localization.** UniProt: "Secreted, extracellular space, extracellular matrix";
  EXP extracellular region from the afamin study [PMID:26902720], which shows lipidated Wnt is
  kept soluble/active by a 1:1 complex with the serum glycoprotein afamin (AFM) — WNT8A is
  annotated with INTERACTION WITH AFM and subcellular location from that paper.
- **Axis patterning (ISS from Xenopus/zebrafish Wnt8 orthologs P28026, P51028).** a/p axis
  specification, d/v axis specification, neural crest cell fate commitment — conserved
  developmental roles of the Wnt8 subfamily; kept as non-core developmental context.
- **Secondary palate development.** IMP from a WNT-gene variation / cleft lip-palate association
  study [PMID:18413325]; context-specific developmental association, non-core.
- **Response to retinoic acid (NAS).** WNT8A mRNA is down-regulated by retinoic acid in NT2 cells
  [PMID:11956596]; the gene is a transcriptional target of RA signaling (non-core process).

## Curation decisions
- Core MF = **GO:0005109 frizzled binding** (ACCEPT), core pathway = **GO:0060070 canonical Wnt
  signaling pathway** (ACCEPT), core location = **GO:0005576 extracellular region** (ACCEPT).
- **GO:0005125 cytokine activity (IBA)** -> MODIFY to **GO:0048018 receptor ligand activity**:
  the PTHR12027 root IBD propagates a cytokine term to secreted Wnt ligands; Wnt seeds support a
  secreted receptor ligand, not membership in a cytokine family (matches merged WNT1/WNT3/WNT3A).
  Existing GO:0048018 rows (IDA PMID:28733458, NAS PMID:11408932) are ACCEPTed.
- **GO:0005102 signaling receptor binding (IEA)** and **GO:0016055 Wnt signaling pathway (IEA)**
  and **GO:0160108 animal gross anatomical part developmental process (ARBA)** -> TOO_GENERAL:
  true but less informative once frizzled binding / canonical Wnt / specific developmental terms
  are asserted.
- Developmental / context BP rows (axis specification, neural crest, neuron differentiation, cell
  fate commitment, pos. reg. transcription, extracellular matrix, secondary palate, response to
  RA) -> KEEP_AS_NON_CORE.
- No IBA rows removed; no phylo challenge needed.
