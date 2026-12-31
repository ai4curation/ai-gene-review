# Human FBXL21P source records

[GenBank AF129533.1](https://www.ncbi.nlm.nih.gov/nuccore/AF129533.1) and [RefSeq NR_152421.1](https://www.ncbi.nlm.nih.gov/nuccore/NR_152421.1). Coordinates are one-based. Local pairwise nucleotide alignment used Biopython PairwiseAligner, match 2, mismatch −3, gap open −8, extension −1. The aligned blocks are AF129533.1 3–681 and 682–1323 versus NR_152421.1 386–1064 and 1432–2073. The GenBank CDS is open at its 3′ end.

The [reproducible alignment](FBXL21P-bioinformatics/RESULTS.md) includes both versioned inputs and the mapping script.

AF129533.1 (CDS 22..>1323, AAF04467.1) has TAT at nucleotides 187–189, encoding Tyr56. In NR_152421.1 the aligned nucleotides 570–572 are TAA. The reference transcript stops within the predicted F-box (residues 39–85 of Q9UKT6), before the leucine-rich repeats.

[Complex Portal CPX-2748](https://www.ebi.ac.uk/complexportal/complex/CPX-2748)

SCF E3 ubiquitin ligase complex, FBXL21 variant | ECO:0005546 | inferred by paralogy

[IntAct interaction export](https://www.ebi.ac.uk/intact/search?query=Q9UKT6). Both entries have Q9UKT6 as bait and P0CG47 as prey.

uniprotkb:Q9UKT6 | uniprotkb:P0CG47 | psi-mi:"MI:0007"(anti tag coimmunoprecipitation) | pubmed:28514442|doi:10.1038/nature22366|imex:IM-25778 | intact:EBI-21842262|imex:IM-25778-6193 | psi-mi:"MI:0496"(bait) | psi-mi:"MI:0498"(prey) | taxid:9606(human-293t)|taxid:9606(Homo sapiens HEK293T embryonic kidney cell)

uniprotkb:Q9UKT6 | uniprotkb:P0CG47 | psi-mi:"MI:0007"(anti tag coimmunoprecipitation) | pubmed:33961781|imex:IM-29278|doi:10.1016/j.cell.2021.04.011 | intact:EBI-54745611|imex:IM-29278-10771 | psi-mi:"MI:0496"(bait) | psi-mi:"MI:0498"(prey) | taxid:9606(human-293t)|taxid:9606(Homo sapiens HEK293T embryonic kidney cell)

[UniProt subcellular-location mapping](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

UniProtKB-SubCell:SL-0091 Cytosol > GO:cytosol ; GO:0005829

UniProtKB-SubCell:SL-0191 Nucleus > GO:nucleus ; GO:0005634


[NCBI RefSNP rs780782275](https://www.ncbi.nlm.nih.gov/snp/rs780782275), primary GRCh38 placement and per-allele frequency records, 2026-12-30.

RefSNP rs780782275 places both A>G and A>T at NC_000005.10:g.135936762. The reference codon TAA becomes TAG with G and TAT with T. The GnomAD_exomes frequency record in dbSNP counts G once among 365568 alleles. The Tyr-restoring T allele has a submission but no frequency record in this snapshot.
