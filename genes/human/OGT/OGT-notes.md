# OGT (O15294) review notes

2026-12-22. De novo review of all 158 GOA rows. No provider deep-research file was available; the literature below
comes from cached publications, PubMed abstracts and PMC full text.

## Core picture

- Sole O-GlcNAc transferase of nucleocytoplasmic proteins
  [source: file:human/OGT/OGT-uniprot.txt "Catalyzes the transfer of a single N-acetylglucosamine from UDP-GlcNAc to a serine or threonine residue in cytoplasmic and nuclear proteins"].
- Structures of the human enzyme with donor and acceptor
  [source: PMID:21240259 "show how OGT recognizes target peptide sequences"], the full kinetic pathway
  [source: PMID:23103939 "structural snapshots of all species along the kinetic pathway"], and the basis of sequence
  selectivity [source: PMID:26237509 "a combination of size and conformational restriction defines sequence specificity in the -3 to +2 subsites"].
- Substrate recognition and dimerisation through the TPR superhelix
  [source: PMID:15361863 "OGT contains an N-terminal domain of tetratricopeptide (TPR) repeats that mediates the recognition of a broad range of target proteins."],
  which is where the XLID mutations fall [source: PMID:28584052 "Both mutations reside in the tetratricopeptide repeats of OGT that are essential for substrate recognition."].
- Own nuclear localisation signal, importin alpha5 import
  [source: PMID:27713473 "three amino acids (DFP; residues 451-453) as the nuclear localisation signal of OGT"];
  PIP3-dependent recruitment to the plasma membrane after insulin [PMID:18288188].
- Second catalytic activity: OGT cleaves HCF-1 "O-GlcNAc transferase catalyzes site-specific proteolysis of HCF-1." (PMID:21295698),
  which is why GO:0045862 positive regulation of proteolysis was modified to GO:0016485 protein processing.

## Decisions worth recording

- **Protein binding (39 rows)** removed as uninformative. Most partners are substrates (PFKL, EZH2, MLL5, TRAK1,
  FNIP1, SNAP29, CAPRIN1, NOD2), where the transferase activity carries the function, or complex partners
  (SIN3A, HCFC1, THAP1/THAP3, URI1), where the complex rows carry it. None is asserted to be false.
- **Chromatin DNA binding (GO:0031490, IEA from mouse)** marked over-annotated: OGT has no DNA-binding domain and
  needs TET proteins to reach chromatin [source: PMID:23352454 "Tet1 is required for binding of Ogt to chromatin"].
- **ComplexPortal NAS rows.** GO:0030336 and GO:0030512 cite the FAM60A paper, which attributes the migration and
  TGF-beta phenotypes to FAM60A and SDS3 and does not test OGT; both are marked over-annotated. The two opposite
  stem-cell maintenance rows (GO:1902455 and GO:1902459) come from one reference and are also complex-level
  inferences, so both are over-annotated. GO:0000122 is kept as non-core because human OGT repression with mSin3A is
  independently shown [PMID:12150998].
- **Mitophagy (GO:0000423)** modified to GO:1901526 positive regulation of mitophagy: Ogt acts by maintaining Pink1
  expression and PINK1 overexpression rescues the defect [PMID:33406421], so OGT is outside the process.
- **GO:0006915 apoptotic process** marked over-annotated: the death follows induced overexpression of the
  mitochondrial isoform and a large rise in global O-GlcNAc [PMID:20824293].
- **Two UNDECIDED rows**, both where the cached record is abstract-only and the abstract does not contain the
  annotated claim: GO:0035020 regulation of Rac signalling (PMID:18288188) and GO:0045727 positive regulation of
  translation (PMID:34074792). Following the project rule, these experimental rows are not rejected on an abstract.
- **Isoform-specific rows.** The mitochondrion, mitochondrial membrane and apoptosis rows all rest on isoform 2
  (mOGT, O15294-2); the GOA rows carry no isoform field, so this is stated in each reason rather than invented in
  the `isoform` slot.
- **Cytoplasm rows (5)** marked TOO_GENERAL under the project cytoplasm policy; cytosol and nucleoplasm are both
  asserted from direct evidence.

## Not verified

- PAINT losses not checked (PANTHER API serves release 20, repository pinned to 19.0). The two IBA rows
  (GO:0006493, GO:0097363) sit at the family root with OGT itself among the seeds, so neither is disputed.
- Full text was not available for PMID:18288188, PMID:34074792, PMID:23352454, PMID:26369908, PMID:31527085,
  PMID:33406421, PMID:28637651, PMID:21295698, PMID:15361863, PMID:24563466 and PMID:20018852.

## HCF-1 cleavage: which molecular function (2026-12-22)

The cleaving activity has no GO term, so the core function uses `proposed_molecular_function`. OGT does not
hydrolyse the peptide bond itself [source: PMID:27618188 "Here we show that HCF-1 cleavage occurs via glycosylation of a glutamate side chain followed by on-enzyme formation of an internal pyroglutamate, which undergoes spontaneous backbone hydrolysis"], so a peptidase term does not fit. GO:0097363 is defined on serine and threonine, so it
does not cover the glutamate step.

The proposed term is named `protein-glutamate N-acetylglucosaminyltransferase activity`, after the step OGT catalyses, not after the hydrolysis, which is
spontaneous. The first step was seen directly [source: PMID:27618188 "unambiguous assignment of the GlcNAc modification to glutamate 10"].

2026-12-31: the name now says N-acetylglucosaminyl, as GO:0106362 and GO:0033830 do. The N belongs to the sugar's name; the
linkage to glutamate is through oxygen, as in GO:0033830.
