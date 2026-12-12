# CAS1 manual notes

## Scope and scaffold

- Target: *Cryptococcus deneoformans* JEC21 `CAS1` / `CNN01530`, UniProtKB:P0CM56.
- `just fetch-gene CRYD1 CAS1` created three electronic GOA rows: UniProtKB-ARBA `GO:0000139` Golgi membrane and `GO:0005975` carbohydrate metabolic process, plus a UniProtKB-SubCell `GO:0016020` membrane row.
- CRYD1 CAS1 has no experimental GOA row and no PAINT IBA row, so this review rests on direct serotype-D mutant/complementation evidence, the reviewed UniProt topology record, and non-PAINT electronic projections.

## Literature read

PMID:11703667 is the primary CAS1 cloning paper. The cached abstract reports isolation of a capsule-structure mutant with a monoclonal antibody, cloning by complementation of the `CAS1` gene, its prediction as a membrane protein, and a CAS1-deletion capsule analysis showing that CAS1 is required for GXM O-acetylation.

PMID:15004170 uses GXM structural mutants for antibody epitope mapping. The cached abstract reports that C. neoformans strains expressing O-acetylation-defective GXM were complemented by CAS1, confirming that CAS1 is necessary for O-acetylation of GXM.

PMID:12704160 characterizes antigenic and biological phenotypes of O-acetyl-negative `cas1` deletion strains and xylose-negative `uxs1` deletion strains. It is useful biological context for the CAS1 phenotype but is not needed to support the GO rows kept or added here.

PMID:12139628 describes the broader Cas-mutant screen and cloning of `USX1` from a Cas2 mutant. The cached abstract does not add CAS1-specific evidence beyond the general screen context.

UniProt's P0CM56 record places Cas1p in the PC-esterase/CASD1 subfamily and annotates active-site residues S115, D350 and H353 by similarity to human CASD1/Q96PB1. `ai-gene-review sequence-read residues CRYD1 CAS1 S115 D350 H353` verified that all three residues are retained in the displayed P0CM56 sequence.

The human CASD1/Q96PB1 UniProt record and QuickGO annotations were checked on 2026-12-12 to interpret the ARBA Golgi projection. Human CASD1 has direct `GO:0000139` Golgi membrane support from PMID:26169044, an IBA to the same term from `PANTHER:PTN000338697`, and a UniProt IEA row from the same `ARBA:ARBA00029253` model that underlies the Cryptococcus CAS1 Golgi row. GO:0045227 was also checked in QuickGO on 2026-12-12; its definition names capsule polysaccharides in bacteria and fungi and the term is unrestricted.

## Curation decisions

- ACCEPT the SubCell `GO:0016020` membrane row because UniProt predicts a multi-pass membrane topology for Cas1p and Janbon et al. originally described CAS1 as encoding a putative membrane protein.
- MARK_AS_OVER_ANNOTATED the ARBA `GO:0000139` Golgi membrane row because the CASD1-family Golgi projection is plausible and anchored in human CASD1, but the CAS1 papers used here establish membrane topology and capsule GXM O-acetylation, not the specific Golgi compartment in Cryptococcus.
- TOO_GENERAL the ARBA `GO:0005975` carbohydrate metabolic process row because CAS1 has a sharper role in capsule polysaccharide biosynthesis and the ARBA model itself stops at carbohydrate metabolism.
- Add a NEW `GO:0045227` capsule polysaccharide biosynthetic process row because CAS1 deletion and complementation show that CAS1 is required for O-acetylation of the capsular GXM polysaccharide.
- Add a conservative NEW `GO:0016413` O-acetyltransferase activity row. The exact GXM O-acetyltransferase reaction remains to be reconstituted, but the broad MF is supported by CASD1-family membership, the retained SGNH active-site triad and the GXM O-acetylation mutant/complementation phenotypes.
