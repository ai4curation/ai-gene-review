# NCAS2 review notes

## Repository and database inputs

- `just fetch-gene IXOSC B7Q290 --uniprot-id B7Q290 --alias NCAS2` succeeded on 2026-12-07 after UniProt connectivity recovered. The created `NCAS2-goa.tsv` file contains no GOA annotation rows for B7Q290.
- The Perplexity deep-research provider was unavailable in this environment
  (`Provider 'perplexity' not available. Available: claude_code`), so this note
  records the manual literature and database review rather than a provider
  artifact.
- UniProt records B7Q290 as a reviewed 95-amino-acid Ixodes scapularis protein encoded by ORFName `ISCW010018`, with InterPro `IPR042407`, PANTHER `PTHR41161`/`PTHR41161:SF1`, and Pfam `PF28617` assignments.
- The local InterPro fetch for PANTHER `PTHR41161` returned the family name `PROTEIN NCBP2AS2`, subfamily `PTHR41161:SF1`, no family-level GO terms, and two reviewed protein members: Ixodes B7Q290 and human Q69YL0.
- `just paint-losses IXOSC NCAS2` reported no IRD or IKR losses on the NCAS2 lineage.
- `just phylo IXOSC NCAS2` could not run because `.cache/panther_release/PANTHER19.0.sqlite` is absent in this checkout. The review has no IBA rows, so there is no row-level PAINT node to judge.
- A live QuickGO check of human Q69YL0/NCBP2AS2 on 2026-12-08 found no specific
  MF or BP annotations to transfer. Q69YL0 carried five generic IntAct
  `GO:0005515` protein-binding IPI rows and one FlyBase HTP
  `GO:0005739` mitochondrion row from PMID:34800366, which should be treated as
  a root-organelle, high-throughput human localization lead rather than a
  transferable tick location.

## Literature triage

No publication or database record I found reports a molecular activity, cellular location, or biological process for Ixodes scapularis B7Q290/ISCW010018 itself; all functional leads are from the human NCBP2AS2 protein.

Direct B7Q290, ISCW010018 and `NCAS2_IXOSC` searches found no PubMed record. A PubMed search for `NCBP2AS2`, `NCBP2-AS2`, `HIAR` or `KRASIM` returned human cancer and microprotein papers but no Ixodes paper.

The two most direct human primary studies are not enough to annotate the tick protein:

- Kugeratski et al. identified NCBP2-AS2/HIAR as a hypoxia-induced human mammary cancer-associated fibroblast protein whose knockdown reduces CAF VEGFA secretion and VEGF-dependent endothelial sprouting [source: PMID:30723174 "Thus, our findings indicate that hypoxia induces NCBP2-AS2 levels mostly post-transcriptionally, by enhancing its translation"] [source: PMID:30723174 "Thus, we show that NCBP2-AS2 controls the pro-angiogenic function of CAF secretome by regulating VEGFA levels and that this, in turn, controls VEGF-dependent sprouting in ECs"].
- Xu et al. independently identified the same 99-amino-acid human NCBP2-AS2 product as KRASIM, a KRAS-interacting cytoplasmic microprotein in human HuH-7 hepatoma cells [source: PMID:31240521 "Mechanistically, KRASIM interacts and colocalizes with the KRAS protein in the cytoplasm of human HuH-7 hepatoma cells"].

Those studies make B7Q290 a plausible translated NCBP2AS2-family microprotein, but they do not establish a tick KRAS interaction, a VEGFA-regulatory role, a cytoplasmic location, or any host angiogenesis role for the Ixodes product. No PAINT request is recorded because the family currently lacks a specific, experimentally anchored MF or BP annotation, and the single human mitochondrion row is a high-throughput root-organelle lead rather than a conserved metazoan function ready for PANTHER propagation.
