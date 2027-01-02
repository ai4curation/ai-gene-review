# auts2a curation notes (zebrafish, UniProtKB:E7F4D0, PANTHER:PTHR14429:SF5)

## Identity and teleost co-orthology

- **UniProtKB**: `E7F4D0` (`E7F4D0_DANRE`, 1,278 aa, sequence version 3; ZFIN `ZDB-GENE-030616-571`), gene symbol `auts2a` (`NCBITaxon:7955`, *Danio rerio*).
- **PANTHER 19.0 classification**: `PANTHER:PTHR14429:SF5` (*AUTISM SUSCEPTIBILITY GENE 2 PROTEIN*, clade `PTN002683531`). Following the teleost-specific third round (3R) whole-genome duplication, *Danio rerio* retains two `SF5` co-orthologs: full-length `auts2a` (`E7F4D0`, 1,278 aa) and a shorter C-terminal-like duplicate `auts2b` (`E9QEE0`, 570 aa) ([PMID:28626003], [PMID:35431798]).
- **Conserved functional motifs (`PTHR14429-bioinformatics/RESULTS.md` and `PTHR14429-review.yaml`)**:
  - `hx_ht_p300_motif`: Full-length `auts2a` (`E7F4D0`) preserves both `Thr547` and `Thr551` (`positive_controls` in `PTHR14429-review.yaml`, aligned to human `Q8WXX7` `Thr534` and `Thr538` within the tri-`HT` `HX` repeat `HQHQHQHTHQHTHQHT`) as well as the upstream `PPPY` motif, supporting conserved recruitment of `Ep300`/`P300`.
  - `auts2_exon14_wc_dyad`: Preserves `Trp664-Cys665` (aligned to human `Trp649-Cys650`) and the N-terminal `ncPRC1.3/1.5` interaction helix.

## Experimental zebrafish characterization and GOA gap

- Despite multiple published zebrafish studies, `auts2a-goa.tsv` currently contains **zero** GO annotations for `E7F4D0` (a pure curation lag in ZFIN/UniProt-GOA).
- **Direct experimental zebrafish evidence**:
  - Morpholino knockdown of `auts2` (`auts2a`, chromosome 10 locus) in zebrafish embryos causes microcephaly (smaller head size), reduced central nervous system neurogenesis (`HuC`/neuronal reduction, increased central nervous system apoptosis/reduced proliferation), craniofacial cartilage reduction, and impaired motor responses, rescued by wild-type human full-length or C-terminal `AUTS2` mRNA ([source: PMID:23349641 "To characterize auts2 function, we knocked it down in zebrafish, leading to a smaller head size, neuronal reduction, and decreased mobility."]; [PMID:23332918]).
  - 5' RACE and *in situ* hybridization in [source: PMID:28626003 "Here, we present evidence for significant transcriptional complexity in the auts2 gene locus in the zebrafish genome, as well as in genomic loci of auts2 paralogous genes fbrsl1 and fbrs"] demonstrate conserved long and short alternative-promoter transcripts of `auts2a` expressed across developing telencephalon, diencephalon, midbrain, hindbrain, and cerebellum.
- **Proposed `NEW` annotations**:
  - `GO:0007420` (`brain development`, `IMP`, `PMID:23349641`) from zebrafish `auts2a` morpholino loss-of-function and human mRNA rescue.
  - Conservative `ISS` transfers from human `AUTS2` (`UniProtKB:Q8WXX7`) backed by full-length preservation of the N-terminal `PRC1.3/1.5` helix, `Thr547/Thr551` `HX`-repeat `EP300` motif, and C-terminal `AUTS2` domain: `GO:0005634` (`nucleus`), `GO:0035102` (`PRC1 complex`), `GO:0035035` (`histone acetyltransferase binding`), and `GO:0045944` (`positive regulation of transcription by RNA polymerase II`). Note: mammalian cytoplasmic growth-cone `Rac1` activation (`PMID:25533347`) has not yet been assayed in teleost neurons and is not over-propagated here without direct teleost testing.
