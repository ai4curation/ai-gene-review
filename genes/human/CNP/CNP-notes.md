# CNP review notes

## Family and PAINT

CNP is the only reviewed human member of PANTHER:PTHR10156. The local PAINT
file has two root IBD rows at PTN000016488: `GO:0004113` 2',3'-cyclic-nucleotide
3'-phosphodiesterase activity and `GO:0005737` cytoplasm. The enzyme activity is
sound across the singleton family. The cytoplasm IBD is broad but not a clean
pruning case: the human row itself rests on the wrong BHF-UCL cytoplasm seed,
but the other vertebrate seeds and the human cytoskeletal literature still put
CNPase in intracellular, cytoplasm-side contexts.

## Wrong CNP expansion in PMID:12379507

PMID:12379507 uses CNP to mean C-type natriuretic peptide, the secreted NPPC
gene product, not CNPase: "Three of these vasoactive factors are adrenomedullin,
C-type natriuretic peptide (CNP) and endothelin-1 (ET-1)". The extracellular
region and cytoplasm rows assigned by BHF-UCL are therefore on the wrong human
gene and should be repointed from UniProtKB:P09543/CNPase to
UniProtKB:P23582/NPPC.

## Melanosome and module checks

The current UniProt CC:SUBCELLULAR LOCATION block has no CNPase melanosome
statement, and the reviewed CNP papers did not identify a CNP-specific
melanosome assay. The UniProt GOA row still carries a melanosome IEA from
UniProtKB-SubCell:SL-0161, but current curated text only supports myelin/cell
membrane, cell cortex and mitochondrial pools.

## 2026-12-06 review follow-up

The 2026-12-06 follow-up incorporated PMID:32128616 as human genetic support
for CNP's myelin role. The cache is abstract-only, so the review only quotes
the PubMed abstract: biallelic CNP loss in an Omani family caused severe
neuroregression and white-matter loss, supporting a human counterpart of the
conserved mouse myelin-maintenance phenotype.

PMID:38167610 and UniProt's CC:CAUTION also change the mitochondrial reading.
The 2024 HIV-1 study showed that overexpressed human Flag-CNP2 can be detected
at mitochondria, so the root mitochondrion row is acceptable, but its CNP2 N20aa
experiments argue against a simple rat-to-human transfer of a mitochondrial
transit peptide and UniProt explicitly says the human isoform-specific
mitochondrial localization is not confirmed. The exact human CNP2 mitochondrial
subcompartment therefore remains unresolved.

PMID:38167610 supports an isoform-specific CNP1 HIV-1 assembly phenotype and
PMID:38117830 supports a mitochondrion-targeted CNP SARS-CoV-2 phenotype in
overexpression assays. GOA has no host-antiviral CNP row. Rather than add a
late viral assembly process row in this corrective pass, the review records an
expert question asking how to represent the isoform-specific infection contexts.

No production GO-CAM in `gocams/index.tsv` contains UniProtKB:P09543, and
PTHR10156 has only one reviewed human member. CNP has isoform-specific
locations, but there is no multi-protein biological module to review in this
family PR.
