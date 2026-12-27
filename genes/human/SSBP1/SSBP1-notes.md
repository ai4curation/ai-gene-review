# SSBP1 notes

SSBP1 is the only reviewed human member of PTHR10302. PANTHER places it in
PTHR10302:SF0, the mitochondrial SSB branch, while the family as a whole mixes
bacterial SSB, mitochondrial SSB, and plant OSB proteins. The existing family
review already captures the main non-human issue: the Eukaryota node supporting
mitochondrial nucleoid and positive regulation of mitochondrial DNA replication
also reaches two chloroplastic OSB branches that should be pruned.

The human review keeps the PAINT ssDNA-binding, nucleoid, DNA-replication and
positive-mtDNA-replication rows for SSBP1. The experimental literature directly
supports this branch: purified TWNK is stimulated by mitochondrial SSBP1
([PMID:12975372]), a minimal POLG/TWNK/mtSSB replisome requires mtSSB to make
full-length mtDNA-sized products ([PMID:15167897]), and human or Drosophila mtSSB
organizes the ssDNA template for POLG ([PMID:26446790]). Metazoan-specific SSBP1
surface variants separate the POLG and helicase-stimulation outputs while
largely preserving ssDNA binding ([PMID:21953457]), which makes the generic
GO:0008047 enzyme activator IBA acceptable for human even though its root PAINT
placement remains unresolved for the full bacterial/plant/mitochondrial family.

The Reactome mitochondrial matrix TAS rows were spot-checked against live
Reactome participants on 2026-11-23 without refreshing the existing cached
Reactome files. All ten events that GOA maps to SSBP1 still list UniProtKB:Q04837
as a participant. The CLPXP/LONP1 rows should be read only as matrix-location
support, not as evidence that SSBP1 executes mitochondrial protein degradation.

No production GO-CAM in gocams/index.tsv uses UniProtKB:Q04837. There is a
Drosophila module, modules/dmel_mitochondrial_dna_replisome.yaml, that captures
the analogous PolG1/PolG2/mtDNA-helicase/mtSSB replisome, but adding a human
POLG/POLG2/TWNK/SSBP1 module would expand beyond this one-family content PR.

## 2026-12-15 PANTHER 19.0 IBA Phylogenetic Context Audit
- Generated `SSBP1-phylo.yaml` (`PANTHER:PTHR10302`, 347 leaves across 122 species; `SSBP1` / `UniProtKB:Q04837` at leaf `PTN002469826` in `PTHR10302:SF0`, 17 steps below LUCA root `PTN000033807` and 16 steps below Eukaryota speciation node `PTN000033809` across pre-metazoan duplication `PTN008942624`, path lengths 2.443 / 2.088).
- Added structured `propagation_review` and verbatim `SSBP1-phylo.yaml` quotes (cross-referencing `interpro/panther/PTHR10302/PTHR10302-review.yaml`) on all 5 GOA `IBA` rows while moving shared YAML review anchors (`&ssdna_review`, `&dna_replication_review`, `&nucleoid_review`) onto their sibling `IDA`/`IEA` rows so non-propagated rows do not inherit `propagation_review`:
  - `GO:0003697` (`single-stranded DNA binding`, `PTN000033807`, 12 seeds spanning bacterial `SF27`, mitochondrial `SF0` including self `Q04837` and *Drosophila* `FB:FBgn0010438` at 44% identity, and *Arabidopsis* organellar SSB/OSB homologs): `ACCEPT` (`NO_FAILURE_CORE`).
  - `GO:0006260` (`DNA replication`, `PTN000033807`, 2 seeds: self `UniProtKB:Q04837` and 1:1 ortholog `FB:FBgn0010438` at 44% identity): `ACCEPT` (`NO_FAILURE_CORE`).
  - `GO:0008047` (`enzyme activator activity`, `PTN000033807`, single bacterial seed `UniProtKB:P0AGE0` *E. coli* SSB at `PTN000033896`, 8 steps below LUCA root, 34% identity over 106 aligned columns): `ACCEPT` (`NO_FAILURE_CORE`; human `SSBP1` directly stimulates both `POLG` and `TWNK`).
  - `GO:0042645` (`mitochondrial nucleoid`, Eukaryota node `PTN000033809`, 3 opisthokont `SF0` seeds: self `UniProtKB:Q04837`, `FB:FBgn0010438`, and yeast `SGD:S000007222` `RIM1`): `ACCEPT` (`NO_FAILURE_CORE`; chloroplastic `OSB2`/`OSB4` pruning requests in `PTHR10302-review.yaml` do not affect `SF0`).
  - `GO:0090297` (`positive regulation of mitochondrial DNA replication`, Eukaryota node `PTN000033809`, same 3 opisthokont `SF0` seeds): `ACCEPT` (`NO_FAILURE_CORE`).
