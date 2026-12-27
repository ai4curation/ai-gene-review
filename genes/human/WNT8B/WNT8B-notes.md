# WNT8B (Q93098) curation notes

## Summary
WNT8B is a secreted, lipid-modified (palmitoleoylated) canonical Wnt ligand, the WNT8A
paralog (63% aa identity) and a human homologue of Xenopus Wnt-8/Wnt-8b. It binds
Frizzled-family receptors with LRP5/6 co-receptors to activate beta-catenin/TCF-dependent
(canonical) Wnt signaling. Expression is brain-restricted, concentrated in the developing
forebrain (including the hippocampal primordium), where it patterns neuroepithelial
boundaries.

## Evidence
- **Secreted frizzled-family ligand.** UniProt CC:FUNCTION: "Ligand for members of the frizzled
  family of seven transmembrane receptors. May play an important role in the development and
  differentiation of certain forebrain structures, notably the hippocampus"
  {ECO:0000269|PubMed:9536085} [file:genes/human/WNT8B/WNT8B-uniprot.txt, CC:FUNCTION].
  Palmitoleoylation at Ser186 required for efficient frizzled binding (By similarity). Belongs to
  the Wnt family (PANTHER PTHR12027; PTHR12027:SF94 Protein WNT-8B).
- **Receptor interaction map / canonical.** Voloshanenko et al. 2017: WNT8B (pcDNA3 Wnt8b, Table 4)
  tested in the CRISPR Wnt-FZD rescue map; canonical ligands grouped as "...Wnt8a/b..." bind
  FZD/LRP5-6 to accumulate beta-catenin [PMID:28733458]. IDA source (GO_Central/WB) for receptor
  ligand activity and canonical Wnt signaling.
- **Brain-restricted forebrain expression.** Lako et al. 1998: human/mouse Wnt8b expression
  "restricted to the developing brain, with the great majority ... in the developing forebrain",
  including the dorsomedial telencephalic wall "which includes the developing hippocampus"
  [PMID:9536085]. TAS source for signal transduction and nervous system development.
- **Extracellular localization.** UniProt CC:SUBCELLULAR LOCATION: "Secreted, extracellular space,
  extracellular matrix"; IBA extracellular region (PTHR12027 root).
- **Axis / dorsal identity (ISS from Xenopus Xwnt-8b, P31291).** Cui et al. 1995 described
  Xwnt-8b as a maternally expressed Wnt with a potential role in establishing the dorsoventral
  axis [PMID:7635061]; source of the ISS gastrulation and determination-of-dorsal-identity rows.
  Non-core developmental context.
- **Hormone/retinoid response (NAS).** WNT8B mRNA is up-regulated by beta-estradiol in MCF-7 and
  down-regulated by retinoic acid in NT2 cells [PMID:11956596]; the gene is a transcriptional
  target (response to estradiol / response to retinoic acid), non-core processes.

## Curation decisions
- Core MF = **GO:0005109 frizzled binding** (ACCEPT), core pathway = **GO:0060070 canonical Wnt
  signaling pathway** (ACCEPT), core location = **GO:0005576 extracellular region** (ACCEPT).
- **GO:0005125 cytokine activity (IBA)** -> MODIFY to **GO:0048018 receptor ligand activity**
  (PTHR12027 root term-scoping; matches merged WNT reviews). Existing GO:0048018 IDA row ACCEPTed.
- **GO:0005102 signaling receptor binding (IEA)**, **GO:0016055 Wnt signaling pathway (IEA)** and
  **GO:0007165 signal transduction (TAS)** -> TOO_GENERAL (true but entailed by the asserted
  frizzled binding / canonical Wnt pathway rows).
- Developmental / context BP rows (gastrulation, determination of dorsal identity, nervous system
  development, neuron differentiation, cell fate commitment, response to estradiol / retinoic
  acid, cellular response to retinoic acid) -> KEEP_AS_NON_CORE.
- No IBA rows removed; no phylo challenge needed.
