# Notes for DANRE gdf5

## 2026-12-13 first review

### Source files

- `gdf5-uniprot.txt`: TrEMBL entry A0ACD6B682 (474 aa, entry version 4, 04-NOV-2026, PE 3),
  fetched from the EBI Proteins API (`https://www.ebi.ac.uk/proteins/api/proteins/A0ACD6B682`,
  flat-file format) because rest.uniprot.org is blocked here. A second, shorter TrEMBL entry
  carries the gene name gdf5 (A0AC58JWI5, 269 aa; EBI Proteins API search by gene and taxon).
  It was not reviewed.
- `gdf5-goa.tsv`: written by the repo's `fetch_goa_data` against QuickGO. A direct QuickGO
  annotation search for A0ACD6B682 on 2026-12-13 returns the same 8 rows.
- Both files were made before this review; `fetch-gene` was not re-run.
- Not run here (hosts blocked): `just phylo` and the `--terms` ontology check. GO ids I wrote
  were checked on QuickGO instead (all live, labels match): GO:0005576, GO:0007165,
  GO:0008083, GO:0035138, GO:0035141, GO:0048705 (also GO:0035239 and GO:0072359).

### Sequence and family

- Signal peptide 1-23 (SignalP), TGF-beta family profile domain 353-474 (PROSITE PS51362),
  CDD cd19399 TGF_beta_GDF5, PANTHER PTHR11848:SF44 "GROWTH_DIFFERENTIATION FACTOR 5".
- Pairwise alignment to human GDF5 (P43026, from the EBI Proteins API; Biopython global
  alignment, BLOSUM62, gap open -10, extend -0.5), done on 2026-12-13: full length
  276 identical of 458 aligned positions (60%); C-terminal 120 residues (TGF-beta domain
  region) 102 identical of 118 aligned positions (86%). Both end in the cystine-knot motif
  ESCGCR. Neither sequence file is kept in the repo.
- Orthology: contact (old zebrafish name) maps to LG9 and synteny supports it being the
  GDF5 ortholog [source: PMID:10022976 "the mapping data is consistent with contact being the zebrafish ortholog of mammalian GDF5/Gdf5."]; also [source: PMID:9256353 "Contact, a new zebrafish transforming growth factor-beta (TGF-beta) member is most closely related to mouse GDF5"].

### Literature (zebrafish gdf5)

Europe PMC searches used (2026-12-13): `TITLE:gdf5 AND zebrafish` (6 hits),
`TITLE:"growth differentiation factor 5" AND zebrafish`, `zebrafish AND contact AND gdf5 AND
bruneau`, `AUTH:"Crotwell PL" AND gdf5`, `"jaw joint" AND zebrafish AND gdf5` (34 hits),
`zebrafish AND gdf5 AND (mutant OR morpholino OR knockout)` (224 hits, mostly reviews and
other genes). Only one paper reports loss of function of zebrafish gdf5 itself.

- Waldmann et al. 2022 (Dev Dyn), CRISPR/Cas9 knockout. Abstract only in the cache: the
  publisher PDF (CC BY-NC-ND) host is blocked here.
  [source: PMID:34242444 "Homozygous gdf5 mutant zebrafish displayed changes in segmentation of the endoskeletal disc and, as a consequence, loss of posterior radials in the pectoral fins."]
  [source: PMID:34242444 "Mutant fish also displayed disorganization and reduced length of endoskeletal elements in the median fins, while joints and mineralization seemed unaffected."] The abstract does not say whether the jaw joint was examined.
- Expression, embryo: pharyngeal arches and pectoral fin bud mesenchyme ahead of cartilage
  [source: PMID:9256353 "Contact exhibits a dynamic spatial expression pattern in the pharyngeal arches and the pectoral fin buds that much prefigures cartilage formation."]
- Expression, median fins: [source: PMID:11862461 "In situ hybridization revealed expression in the mesenchyme between cartilage condensations of the endoskeletal supports of the dorsal, anal, and caudal fins."] and in segmentation zones [source: PMID:17948314 "bmp2b, bmp4, chordin, and gdf5 in interradial mesenchyme and ZS"].
- Jaw joint: gdf5 is a jaw joint marker downstream of the Edn1 target bapx1 (nkx3-2)
  [source: PMID:12588851 "Jaw joint expression of chd and gdf5 also requires bapx1 function."];
  also reduced in the basihyal of nkx3.2 morphants [source: PMID:34411150 "it displayed both size reduction and down-regulation of gdf5 expression in zebrafish nkx3.2 knockdown experiments"]. These are expression readouts, not gdf5 function.
- Ligand activity is shown only for human GDF5 protein injected into zebrafish embryos
  [source: PMID:36726183 "In contrast, injection of GDF5 or BMP/GDF5 heterodimers induced a dose-dependent expansion of the ventx1/2 expression domain spreading across the top of the gastrula and into the dorsal side"]. Not evidence on zebrafish Gdf5 protein.
- Mouse/human background [source: PMID:27902701 "Genetic studies show that Gdf5 has conserved roles in normal formation and maintenance of synovial joints in both mice and humans, as well as control of long bone growth."]

### Decisions

- ACCEPT: GO:0005576 (secreted ligand: signal peptide plus TGF-beta family), GO:0008083
  (InterPro TGF-beta C-terminal domain), GO:0007165 (as precise as its inter-ontology source),
  and the three IMP rows from PMID:34242444 (pectoral fin, medial fin, skeletal system
  morphogenesis).
- MARK_AS_OVER_ANNOTATED: GO:0035239 tube morphogenesis and GO:0072359 circulatory system
  development (ARBA). Neither term is on human GDF5 (P43026) or mouse Gdf5 (P43027) in
  QuickGO (checked 2026-12-13, 46 and 51 rows), and zebrafish gdf5 expression is confined to
  skeletogenic mesenchyme, fin segmentation zones and the jaw joint. Kept short of REMOVE
  because ARBA rules are family-level and absence of evidence is not contradiction.
- No NEW rows. BMP signaling pathway and BMP receptor binding are well supported for human
  GDF5 (IDA) but zebrafish Gdf5 has no direct assay; jaw joint development has no zebrafish
  gdf5 loss-of-function evidence.

### Curation gaps (not knowledge gaps)

- No IBA rows on A0ACD6B682, although human and mouse GDF5 carry IBA rows for cytokine
  activity (GO:0005125), extracellular region and BMP signaling pathway (GO:0030509). The
  accession entered TrEMBL in January 2026, which may explain the absence; could not check
  PANTHER/PAINT mapping here.
- Expression papers (PMID:9256353, PMID:11862461, PMID:17948314, PMID:12588851) give no GO
  rows, which is correct: expression is not annotated as function.

### Could not verify

- Full text of PMID:34242444 (allele, rescue, jaw joint and other cranial joints).
- PANTHER tree placement (no `just phylo`).

### PR review fixes (2026-12-13)

- Signal transduction (GO:0007165) IEA moved from ACCEPT to KEEP_AS_NON_CORE, since the core function names the fin and skeletal processes. Accession check: A0ACD6B682 (isoform X1) and A0AC58JWI5 (isoform X2) both carry the same 8 GOA rows; `just fetch-gene DANRE gdf5` should be run to confirm which one the pipeline picks.
