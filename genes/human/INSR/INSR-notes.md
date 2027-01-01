# INSR (human, UniProtKB:P06213) curation notes

No provider deep research (OpenAI, Falcon, Perplexity, etc.) was run for this gene in this
session. These notes replace it: they record the literature read and the reasoning behind the
review actions, with inline provenance. Most GOA-cited papers are cached as abstracts only
(`full_text_available: false`); full text was available for PMID:38056462, PMID:37001136, PMID:31727777, PMID:35660159, PMID:30955890 and the
high-throughput interactome papers.

## Molecular identity

- Receptor tyrosine kinase of the insulin/IGF receptor family (PANTHER PTHR24416:SF535 INSULIN
  RECEPTOR). Precursor cleaved into alpha chain (28-758, extracellular) and beta chain (763-1382,
  single TM segment 957-979, kinase domain 1023-1298) [source: file:human/INSR/INSR-uniprot.txt "Tetramer of 2 alpha and 2 beta chains linked by disulfide bonds."] (UniProt P06213).
- Native receptor is the alpha2beta2 heterotetramer [source: PMID:1898103 "We conclude that the alpha 2 beta 2 tetramer is the only insulin receptor subunit structure native in intact cells and subsequently isolated from cell membranes."].
- The receptor is itself the kinase [source: PMID:6849137 "These results suggest that the insulin receptor is itself a protein kinase."].
- Activation-loop autophosphorylation (Tyr1158/1162/1163 in the older numbering = Tyr1185/1189/1190
  in UniProt numbering) is required for kinase activation and glucose uptake [source: PMID:3518947 "In vivo, these mutations not only result in a substantial decrease in insulin-stimulated IR autophosphorylation but also in a parallel decrease in the insulin-activated uptake of 2-deoxyglucose."] (PMID:9312016 structure of the tris-phosphorylated kinase with substrate).
  Autophosphorylation is in trans [source: Reactome:R-HSA-74715 "The receptor phosphorylates itself in a trans rather than cis manner"].
- Docking: phosphorylated juxtamembrane NPEY (Tyr960 old numbering, Tyr999 UniProt) binds the PTB
  domains of IRS1 and SHC [source: PMID:7537849 "We conclude that SHC interacts directly with the IR and that phosphorylation of Tyr-960 within the IR juxtamembrane domain is necessary for efficient interaction."] (PMID:7559478; PMID:7935368). C-terminal pYTHM binds p85 SH2 domains directly
  [PMID:8276809], a minor route compared with IRS-mediated PI3K recruitment.
- Regulators that bind the activated kinase: GRB14/GRB10 BPS pseudosubstrate (PMID:16246733,
  PMID:9506989), SH2B1 (PMID:9742218), PTPN11 SH2 domain (PMID:7493946), PTPN1 dephosphorylation
  (many IPI rows), SCAN-mediated S-nitrosylation of Cys1083 turning off signalling
  [source: PMID:38056462 "Thus, SCAN turns off insulin signaling by S-nitrosylation of INSRβ."].

## Isoforms and hybrid receptors

- Exon 11 splicing: IR-A (short, Ex11-, P06213-2) and IR-B (long, Ex11+, P06213-1) differ in
  ligand kinetics [source: PMID:8440175 "These findings further support the idea that the 2 isoforms of the insulin receptor are functionally distinct in important ways."].
- IR-A is a high-affinity IGF-II receptor in fetal and cancer cells [source: PMID:11500939 "Recently, we identified the insulin receptor isoform A (IR(A)) as an additional high affinity receptor for IGF-II in both fetal and cancer cells."].
- Hybrid INSR/IGF1R receptors: placental hybrids bind IGF-I preferentially [source: PMID:8452530 "Hybrids bound approx. 20 times as much 125I-IGF-I as 125I-insulin at tracer concentrations"]; IR-A hybrids
  respond to IGF-I, IGF-II and insulin [source: PMID:12138094 "We found that Hybrid-Rs containing IR-A (Hybrid-Rs(A)) bound to and were activated by IGF-I, IGF-II, and insulin."]. UniProt notes a
  conflicting report (PMID:16831875) that both hybrid types bind IGF1 and have low insulin affinity.

## Location

- Plasma membrane (single-pass type I), caveolae in human adipocytes [PMID:15182363], endosomes
  after internalization [Reactome:R-HSA-74718], late endosome/lysosome for degradation (UniProt, by
  similarity to mouse).
- Nuclear pool: INSR associates with RNA polymerase II and HCF-1 at promoters genome-wide
  [source: PMID:30955890 "Here, we show that IR associates with RNA polymerase II in the nucleus, with striking enrichment at promoters genome-wide."]. Fetched into publications/ for this review; it
  supports keeping (non-core) the transcription-regulation and nuclear colocalization rows.

## Physiology and disease

- Complete INSR deletion causes leprechaunism [source: PMID:7693131 "we have identified a one year-old boy from a consanguineous pedigree who is homozygous for deletion of the insulin receptor gene resulting in leprechaunism."]. Supports glucose homeostasis; heart morphogenesis, glycolysis and
  embryonic-development rows citing this case report are phenotype-derived over-annotations.

## Judgements on problematic rows

- GO:0030295 protein kinase activator activity (PMID:9819385): REMOVE. The abstract states PKClambda
  activation by insulin is PI 3-kinase-dependent, so INSR is not a direct activator.
- GO:0005198 structural molecule activity (PMID:1898103): MARK_AS_OVER_ANNOTATED; the finding is the
  tetramer (captured by insulin receptor complex).
- GO:0007186 GPCR signaling pathway and GO:0060267 respiratory burst (PMID:9092559): over-annotation of
  a non-canonical INSR-Gi2-NADPH oxidase coupling.
- GO:0046718 symbiont entry (PMID:17001305): the abstract describes INSR requirement for
  transformation of latently infected cells, not entry; MARK_AS_OVER_ANNOTATED rather than REMOVE
  because the full text was not read.
- GO:0005525 GTP binding (PMID:9092559) and GO:0043123 NF-kappaB (PMID:19727662): UNDECIDED; the
  abstracts do not state the claim and the full texts are not cached.
- GO:0150104 transport across BBB (NAS, PMID:26590417, PMID:30280653): UNDECIDED; general BBB
  reviews with no INSR statement in cached text, and receptor dependence of BBB insulin transport is
  debated.
- Many ISS rows from rat Insr cite PMID:19406747 (Abeta oligomer clearance): neuronal locations kept
  non-core; Abeta clearance, oligomer disassembly, spine and projection maintenance marked
  over-annotated (the effect is attributed to insulin-degrading enzyme downstream of receptor
  activation [source: PMID:19406747 "In healthy cells, activation of insulin and IGF-1 receptor reduces the extracellular ADDLs applied to cells via seemingly the insulin-degrading enzyme activity."]).
- 56 bare protein-binding rows: REMOVE, except seven MODIFY rows whose papers define the
  interaction (SH2 domain binding for PTPN11, GRB10, SH2B1; PTB domain binding for SHC1; insulin
  receptor substrate binding for IRS1; insulin binding and IGF-I binding for the ligand rows of
  PMID:8452530).

## IBA rows

All eight IBA rows were read against INSR-phylo.yaml. Insulin receptor activity, insulin receptor
complex, insulin receptor signaling pathway, glucose homeostasis and positive regulation of
PI3K/AKT/MAPK sit at PTN000699611 (Bilateria) with INSR itself as a seed; plasma membrane sits at the
RTK family duplication node. None was overruled; axon (seeded by rat Igf1r and worm daf-2) is kept
as non-core.

## 2026-12-07: core functions consolidated

The separate kinase core function (GO:0004713) was removed because it is entailed by GO:0005009 insulin receptor activity, which is_a GO:0004714 transmembrane receptor protein tyrosine kinase activity (itself is_a GO:0004713). Its protein autophosphorylation process and its supporting quotes were moved into the receptor-activity core function.
