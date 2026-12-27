---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP1A4
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q13733
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 17
citation_count: 17
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP1A4 (human)

## Current model (mechanistic narrative)

ATP1A4 encodes the alpha4 catalytic subunit of the Na+/K+-ATPase, a testis-specific isoform expressed exclusively in post-meiotic male germ cells that is essential for sperm function and male fertility [PMID:7809153, PMID:23229519]. First identified as a fourth alpha subunit sharing 76-78% identity with the somatic isoforms [PMID:7809153], it functions as a genuine ion-transporting Na,K-ATPase: it confers ouabain resistance when substituting for the endogenous subunit in cultured cells, with divergence in its first extracellular loop accounting for its distinct ouabain sensitivity [PMID:10555956], and it is the predominant isoform driving Na/K-ATPase activity in capacitated sperm [PMID:28833817]. The subunit is targeted to the sperm flagellum via a ciliary-like VxP motif [PMID:26373354], and genetic gain-of-function studies in mice show that elevated alpha4 activity hyperpolarizes the sperm plasma membrane and enhances total, progressive, and hyperactivated motility [PMID:20826726, PMID:25640246], while knockout abolishes activity and causes male infertility with sperm morphological and functional defects [PMID:23229519]. Beyond ion transport, ATP1A4 maintains flagellar structural integrity and osmotic volume regulation, its loss producing flagellar bending, axonemal defects, and osmotic fragility [PMID:33977467]. ATP1A4 expression is controlled transcriptionally by the testis-specific CREMtau/cAMP pathway acting through a promoter CRE element [PMID:16894555] and epigenetically by DNA methylation of the promoter and an intragenic CpG island [PMID:26343794], and its protein content increases during capacitation through de novo synthesis on mitochondrial-type ribosomes [PMID:27807702, PMID:40076443]. During capacitation the subunit relocalizes from flagellum/sperm head to the post-acrosomal/dorsal acrosomal region [PMID:19834983, PMID:40076443] and signals through interactions with CAV1 and EGFR in raft fractions and with SRC, EGFR, and ERK1/2 in non-raft fractions, as well as with PLCzeta, to drive tyrosine phosphorylation, ROS production, F-actin polymerization, and calcium regulation underlying capacitation [PMID:28833817, PMID:33885964].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity, GO:0016787 hydrolase activity
- **localization:** GO:0005886 plasma membrane, GO:0005929 cilium, GO:0005856 cytoskeleton
- **pathway (Reactome):** R-HSA-1474165 Reproduction, R-HSA-382551 Transport of small molecules, R-HSA-162582 Signal Transduction
- **partners:** CAV1, EGFR, SRC, MAPK3, PLCZ1, ATP1B3, EMC10
- **complexes:** Na,K-ATPase alpha4/beta3

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1994 | High | ATP1AL2 (ATP1A4) encodes a fourth Na+/K+-ATPase alpha subunit isoform, expressed abundantly in testis, with a predicted 1028 amino acid polypeptide sharing 76-78% identity with rat alpha1, alpha2, and alpha3 isoforms. | PMID:7809153 | Proceedings of the National Academy of Sciences of the United States of America |
| 1999 | High | The rodent alpha4 subunit (Atp1a4) confers low-level ouabain resistance when transfected into ouabain-sensitive HEK 293 cells, demonstrating it is a functional Na,K-ATPase alpha subunit capable of substituting for the endogenous subunit; divergence in the first extracellular loop from other alpha isoforms underlies its distinct ouabain sensitivity. | PMID:10555956 | Biochemistry |
| 2006 | High | The transcription factor CREMtau (a testis-specific splice variant) and cAMP regulate ATP1A4 promoter activity via a CRE motif located 263 bp upstream of the transcription initiation site; EMSA confirmed CREMtau binds this CRE sequence directly. | PMID:16894555 | Molecular reproduction and development |
| 2010 | Medium | Inhibition of ATP1A4 (by ouabain or anti-ATP1A4 immunoserum) induces tyrosine phosphorylation and capacitation in bovine sperm; capacitation is associated with relocalization of ATP1A4 from the entire sperm head to the post-acrosomal region; signaling involves receptor tyrosine kinase, non-receptor protein kinase, and PKA/PKC pathways. | PMID:19834983 | Molecular reproduction and development |
| 2010 | High | Transgenic mice overexpressing rat Atp1a4 (GFP-tagged) in male germ cells show higher alpha4-specific Na,K-ATPase activity, sperm plasma membrane hyperpolarization, and increased total, progressive, and hyperactive sperm motility, without changes in ATP1A1 expression/activity or fertility. | PMID:20826726 | Biology of reproduction |
| 2012 | High | Knockout of Atp1a4 (replaced by GFP) abolishes alpha4 expression and activity, produces sperm morphological and functional abnormalities, and causes male infertility; GFP driven by the Atp1a4 promoter is expressed exclusively in post-meiotic male germ cells (spermatocytes, spermatids, spermatozoa) in adult testis, not in spermatogonia, Leydig, or Sertoli cells. | PMID:23229519 | Journal of assisted reproduction and genetics |
| 2015 | High | Human ATP1A4 expressed in mouse sperm (BAC transgene) localizes to the sperm flagellum, is enzymatically active, increases Na,K-ATPase alpha4 activity and ouabain binding, and enhances sperm total motility, progressive motility, and hyperactivation without changing membrane potential, protein tyrosine phosphorylation, or acrosome reaction. | PMID:25640246 | Molecular reproduction and development |
| 2015 | Medium | An intragenic CpG island (Mα4-CGI) in Atp1a4 shows reduced methylation in sperm (which express alpha4) vs. kidney (which lacks expression); the Atp1a4 promoter drives methylation-dependent reporter expression in the germ cell line GC-1spg; treatment with 5-aza-2'-deoxycytidine upregulates alpha4 transcript and decreases methylation of both the promoter and Mα4-CGI; both maintenance and de novo DNA methyltransferases contribute to silencing. | PMID:26343794 | Gene |
| 2015 | Medium | ATP1A4 (alpha4 NKA) contains a VxP targeting motif in its sequence responsible for localization to the flagellum/outer segments; chimeric and mutant constructs in Xenopus photoreceptors showed that alpha4 (unlike alpha1 or alpha3) is targeted to outer segments via this ciliary-like VxP motif. | PMID:26373354 | Traffic (Copenhagen, Denmark) |
| 2016 | High | ATP1A4 protein content and Na/K-ATPase enzyme activity increase in both raft and non-raft sperm plasma membrane fractions during bovine sperm capacitation; this increase is partially blocked by chloramphenicol (mitochondrial translation inhibitor) but not by actinomycin D (transcription inhibitor), and de novo ATP1A4 synthesis was confirmed by bodipy-lysine incorporation, demonstrating mitochondrial translation of ATP1A4 mRNA in ejaculated sperm during capacitation. | PMID:27807702 | Cell and tissue research |
| 2017 | High | ATP1A4 is the predominant isoform responsible for total Na/K-ATPase activity in both raft and non-raft fractions of capacitated bovine sperm; by immunoprecipitation, ATP1A4 interacts with caveolin-1 (CAV1) and EGFR in raft fractions, and with SRC, EGFR, and ERK1/2 in non-raft fractions of ouabain-capacitated sperm; ATP1A1 interacts only with CAV1 in both fractions. | PMID:28833817 | Molecular reproduction and development |
| 2017 | Medium | ATP1A4 content and activity are higher in frozen-thawed sperm from high-fertility vs. low-fertility dairy bulls; ouabain-stimulated ATP1A4 activity augments tyrosine phosphorylation, ROS production, and F-actin content while keeping intracellular calcium low in high-fertility bull sperm; ATP1A4 content/activity, ROS, F-actin, and calcium each correlate significantly with field fertility. | PMID:28597551 | Andrology |
| 2019 | Medium | Proteomic characterization of the ATP1A4 interactome in raft and non-raft fractions of capacitated bovine sperm identified: hexokinase 1, plakophilin 1, desmoglein 1, 14-3-3 protein ζ/δ, cathepsin D, and heat shock protein beta1 exclusively in non-rafts; glutathione S-transferase and annexin A2 exclusively in rafts; and ADAM32, histone H4, actin, acrosin, serum albumin, and plakoglobin in both fractions. | PMID:31261667 | International journal of molecular sciences |
| 2021 | High | ATP1A4 (Atp1a4) is required for maintaining proper sperm flagellar shape; Atp1a4 KO mice show flagellar bending at the mid/principal piece junction with cytoplasmic dilation, axonemal defects, reduced osmotic challenge viability, and decreased expression of key sperm structural proteins, establishing roles for ATP1A4 in both osmotic volume regulation and structurally-related mechanisms in sperm. | PMID:33977467 | Journal of assisted reproduction and genetics |
| 2021 | Medium | ATP1A4 interacts with phospholipase C zeta (PLCζ) in bovine sperm (by immunolocalization and immunoprecipitation); PLCζ undergoes tyrosine phosphorylation during capacitation through a mechanism involving ATP1A4; PLC activity contributes to capacitation-associated hyperactivated motility, tyrosine phosphorylation, acrosome reaction, and F-actin formation. | PMID:33885964 | Cell and tissue research |
| 2022 | Medium | mEMC10 (membrane-bound isoform of EMC10) positively regulates ATP1B3 expression in germ cells; Emc10 KO results in near-absent ATP1A4 and ATP1B3 in spermatozoa; intra-testis mEMC10 overexpression rescues sperm motility, implicating the mEMC10–Na,K-ATPase α4β3 axis in cytoplasmic sodium homeostasis and sperm motility. | PMID:36077468 | International journal of molecular sciences |
| 2025 | Medium | Under capacitating conditions, alpha4 Na,K-ATPase relocalizes in rat sperm from the flagellum to the dorsal acrosomal surface of the sperm head; alpha4 protein content increases after 4 h in motility buffer, and this increase is blocked by chloramphenicol (mitochondrial ribosome inhibitor), confirming mitochondrial translation of alpha4 during capacitation. | PMID:40076443 | International journal of molecular sciences |

## Citations

- PMID:10555956
- PMID:16894555
- PMID:19834983
- PMID:20826726
- PMID:23229519
- PMID:25640246
- PMID:26343794
- PMID:26373354
- PMID:27807702
- PMID:28597551
- PMID:28833817
- PMID:31261667
- PMID:33885964
- PMID:33977467
- PMID:36077468
- PMID:40076443
- PMID:7809153
