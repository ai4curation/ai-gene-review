# NPR3 (human) review notes

UniProtKB P17342, natriuretic peptide receptor C (NPR-C). Positions are UniProt precursor numbering.

## 2026-12-25: de-novo review, co-reviewed with the dismech entry for Boudin-Mortier syndrome

### Sources and their limits

- Deep research: Falcon and Perplexity were not available in this environment (no provider
  credentials). `NPR3-deep-research-asta.md` is a retrieval-only Asta run (19 papers, mostly
  reviews and expression studies); used as a reading list only.
- Own literature search: PubMed queries on NPR3/NPR-C with knockout, skeletal, Gi/adenylyl
  cyclase/phospholipase C, internalization/clearance, osteocrin, tall stature, blood pressure,
  structure, plus recent (2019 onward) NPR-C papers. About 50 papers cached.
- Full text: only open-access papers came back with body text (PMID:21375692, 35233476, 27959934,
  37162198, 30903134, 30586761, 35333648, 29040610, 43176182, 23533145 among those used). For
  the PNAS, JCI, J Physiol, AJHG and JBC papers PMC returned abstracts only, and Europe PMC had
  no full-text XML. Every quote from those papers is from the abstract. Things I could not
  check as a result: the bone cell data in the body of the mouse knockout paper (PMID:10377427);
  the blood pressure of the receptor knockout itself in PMID:25105365; the cell type and method
  of the localization experiment in PMID:30032985; which natriuretic peptides were tested in
  PMID:17951249 besides CNP.

### The protein

- Single-pass, disulfide-linked homodimer with no cyclase: [PMID:8702617 "Natriuretic peptide receptor C (NPR-C) is a disulfide-linked homodimer with an approximately 440-amino acid extracellular domain and a 37-amino acid cytoplasmic domain"].
- Binds all three hormones: [PMID:1660465 "For C-IgG, we observed ANP greater than CNP greater than or equal to BNP"]; one hormone per dimer: [PMID:11533490 "A single CNP molecule is bound in the interface of an NPR-C dimer"]; same rigid surface for all: [PMID:16870210 "NPR-C uses a conformationally inflexible surface to bind three different, highly flexible, NP ligands"].
- Most natriuretic peptide binding sites in vivo are NPR-C: [PMID:7727388 "The natriuretic peptide receptor-C (NPR-C) constitutes greater than 95% of the natriuretic peptide binding sites in vivo"].

### Clearance (core)

- Origin of the idea: [PMID:2823385 "This new class of receptors may serve as specific peripheral storage-clearance binding sites, acting as a hormonal buffer system to modulate plasma levels of ANF"].
- Cell mechanism: [PMID:2174430 "receptor-ligand internalization, extensive receptor recycling, and lysosomal hydrolysis of ANF are the cellular mechanisms by which C-ANF receptors exert their clearance function"]; constitutive: [PMID:2174430 "these processes are constitutive since they also occur in the absence of ligand"].
- Human receptor, determinants: [PMID:8621671 "the cytoplasmic domain of C receptors, Tyr508 within this domain, and constitutive receptor dimerization are the major molecular determinants of the clearance function of C receptors"]. Tyr508, Phe538 and Cys473 in that paper are the same residues in P17342 (checked in the feature map script).
- In vivo: [PMID:10377427 "The half life of [125I]ANP in the circulation of homozygotes lacking NPRC is two-thirds longer than in the wild type"].
- A sceptic's summary of the field: [PMID:21375692 "It may also have signaling functions, but the majority of physiologic data indicate that the primary role for NPR-C is to clear natriuretic peptides from the extracellular environment via a receptor mediated internalization and degradation process"].

### Decoy, osteocrin and bone

- [PMID:17951249 "Ostn binds specifically and saturably to the NP peptide receptor-C (NPR-C) receptor with a Kd of approximately 5 nM with no binding to the GC-A or GC-B receptors"]; consequence: [PMID:17951249 "Ostn was able to augment C-type natriuretic peptide-stimulated cGMP production in both pre-chondrocytic (ATDC5) and osteoblastic (UMR106) cells"].
- Epistasis: [PMID:28990933 "confirming that CNP and NPR-C are indispensable for the bone growth-stimulating effect of OSTN"].
- Mouse mutants: [PMID:10468599 "the endochondral ossification process was slightly delayed, resulting in an extended proliferation zone"]; a retained missense allele: [PMID:27959934 "retention in the endoplasmic reticulum that resulted in its absence from the plasma membrane"].
- Expression in the growth plate is from fetal mouse mRNA only: [PMID:10731681 "high levels of mRNA for NPR-C were found in hypertrophic chondrocytes"].
- Human disease: [PMID:30032985 "These data strongly suggest a reduced clearance of natriuretic peptides by the defective NPR-C receptor and consequently increased activity of the NPR-A/B receptors"]. The human evidence is plasma peptide ratios and plasma cGMP; nothing has been measured in a human growth plate.

### Gi signalling (kept as non-core; mechanism unresolved)

- For: [PMID:8702617 "the 37-amino acid cytoplasmic domain of NPR-C is sufficient for signaling inhibition of adenylyl cyclase through a pertussis toxin-sensitive G protein"]; [PMID:12676657 "Substitution of arginine residues (R(469)R(470)) flanking the NH(2) terminus abolished G(i1) and G(i2) and PLC-beta activities and inhibition of adenylyl cyclase"]; [PMID:10859228 "NPR-C is coupled to activation of PLC-beta3 via betagamma-subunits of G(i-1) and G(i-2) and to inhibition of adenylyl cyclase via alpha-subunits"]; vascular: [PMID:12552127 "mimicked by the selective NPR-C agonist, cANF(4-23)"]; knockout: [PMID:25105365 "a reduction in blood pressure in wild-type animals that is diminished in mice lacking NPR-C"]; a human construct in Xenopus: [PMID:37162198 "as a signaling receptor to control cAMP levels through inhibition of adenylyl cyclase"].
- Against treating it as core: all direct biochemistry is on the rat receptor or on synthetic peptides; cANP(4-23) also blocks clearance, so agonist effects in tissue are hard to separate from raised endogenous peptide; no reconstitution with purified proteins and no structure; the knockout authors found the cardiovascular and renal phenotype explained by clearance alone: [PMID:10377427 "These results are consistent with the sole cardiovascular/renal function of NPRC being to clear natriuretic peptides"].
- The rat 17-mer (mature R469-R485) aligns to human 514-530, 14 of 17 identical (feature map). In the PANTHER tree the segment is present in 20 of 23 sequences below the Euteleostomi node and in none outside it (family review notes).
- Other reported tail partners, not annotated: GEF-H1 [PMID:33740666 "the interaction between NPR-C and GEF-H1 was dependent on a 37-amino acid cytoplasmic region of NPR-C"]; AHNAK1 [PMID:19710363 "the C1 domain of AHNAK1 associates with NPR-C"]. Single studies; left as leads.

### Blood pressure and kidney: mouse and human differ

- Mouse knockout: [PMID:10377427 "Blood pressure in the homozygotes is 8 mmHg (1 mmHg = 133 Pa) below normal"] and [PMID:10377427 "Heterozygotes and homozygotes have a progressively reduced ability to concentrate urine, exhibit mild diuresis, and tend to be blood volume depleted"].
- People with biallelic loss of function: [PMID:35233476 "show normal values of hematocrit, plasma creatinine, and GFR (Supplementary Table 2 [20]) with no evidence of volume contraction, hypotension, or history of excessive diuresis or natriuresis"].
- So GO:0035810 positive regulation of urine volume has the wrong sign at its mouse source (the knockout has diuresis) and is not reproduced in people. Marked over-annotated, with a CHECK request on the mouse row.
- An earlier draft of the brief to the disease session said PMID:25105365 reports higher blood pressure in female receptor knockouts. That was from memory and is not supported by the accessible text; it was withdrawn and is not in the review.

### Decisions worth recording

- GO:0016941 natriuretic peptide receptor activity kept as non-core: the definition requires transmitting the signal, which for NPR-C is the contested arm; the IDA is a binding assay.
- GO:0008528 and GO:0007186 kept as non-core, not removed: the rat evidence is direct for what it shows, and the definitions do not require a seven-helix receptor.
- Osteoclast proliferation and regulation of osteoblast proliferation marked over-annotated: transferred knockout phenotypes, with only "increased bone turnover" in the source abstract.
- NEW rows: GO:0038024 cargo receptor activity and GO:0006898 receptor-mediated endocytosis (IDA, PMID:8621671, human receptor); GO:0010754 negative regulation of receptor guanylyl cyclase signaling pathway (IMP, PMID:30032985). Comparator checks by QuickGO term-id queries that returned positives: LDLR and IGF2R under cargo receptor activity; LDLR and ASGR1 for receptor-mediated endocytosis; the decoy receptor IL1R2 carries negative regulation of interleukin-1-mediated signaling pathway.
- No GO term exists for negative regulation of endochondral bone growth; raised as a suggested question, not as a proposed term.
- Isoforms: isoform 2 (NPR-C6) replaces Ser476-Gly477 with Cys, giving a second juxtamembrane cysteine; the disulfide mapping paper [PMID:7727388 "The juxtamembrane residues C428 and C431 are involved in homodimer formation"] used mature numbering (precursor minus 45), so its C431 is this isoform-2 cysteine. No isoform-specific function is established.

### Co-review with the disease entry (dismech, Boudin-Mortier syndrome)

Agreed with the paired session: the disease is explained by loss of clearance and decoy
function, with all tested missense alleles (Pro128Ser, Ser148Pro, Ala315Thr, Asp363Val,
Ile432Phe) retained inside the cell and none at a hormone-contact residue or in the Gi segment;
Gi signalling is held as an alternative, unrequired mechanism; the aortic mechanism is unknown;
the growth-plate step is inferred from mice. Changes made here after its comments: GO:0016941
moved from accepted to non-core; GO:0010754 worded as a systemic readout in people; the
urine-volume row changed from a sign correction to over-annotated once the human data were
pointed out; the feature map gained the PDB numbering offset, mouse Tyr209 to human Tyr214, and
the endocytosis determinants.

### Beyond the gene

- Family PTHR44755: `interpro/panther/PTHR44755/PTHR44755-review.yaml`. Natriuretic peptide
  receptor activity at Euteleostomi is sound; the three root assertions (peptide hormone binding,
  signaling receptor activity, signal transduction) are judged too deep.
- GO-CAM 67c10cc400007867: `gocams/67c10cc400007867/67c10cc400007867-review.yaml`.
- Module: `modules/natriuretic_peptide_receptor_signaling.yaml` (draft).
- OpenScientist was not run. The one open functional question, whether the human tail
  activates Gi, needs a reconstitution experiment and cannot be settled from existing data or
  sequence analysis.
