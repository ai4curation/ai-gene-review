# Histone H1.C6/H1.C9 (P40269)

## Identity of the two cDNAs

UniProt records the C6 and C9 cDNAs under one reviewed protein accession. Both sequence deposits name the Tulahuen 2 strain. I compared their deposited CDS translations with the UniProt sequence using Biopython and 1-based protein coordinates.

| cDNA | Clone | CDS in the deposit | Protein | Match to P40269 |
| --- | --- | --- | --- | --- |
| L27117 | H1.C9 | Complete | AAA66481.1 | All 87 residues |
| L27120 | H1.C6 | Partial at the 5′ end | AAA66479.1 | Residues 2–87 |

The C6 sequence ends at the same C terminus as C9. Its shorter deposited translation cannot establish that the mature C6 protein lacks its initiating methionine. The reviewed accession is species-level. These cDNAs do not identify a Dm28c-specific locus. [C9 sequence deposit](https://www.ebi.ac.uk/ena/browser/view/L27117) · [C6 sequence deposit](https://www.ebi.ac.uk/ena/browser/view/L27120) · [UniProt P40269](https://www.uniprot.org/uniprotkb/P40269/entry)

## Evidence for the reviewed annotations

The cloning study identifies a family of unusually short H1 proteins lacking the central globular domain characteristic of canonical H1. IPR005819 maps this entry to DNA binding. Pooled H1 biochemistry and the basic composition of P40269 are consistent with that assignment. Neither identifies a specific DNA substrate or footprint for C6/C9. [Sequence study](https://pubmed.ncbi.nlm.nih.gov/7969272/) · [InterPro H1/H5 family](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR005819/)

Schlimme et al. found that removing H1 left an open filament and that adding H1 compacted pre-existing nucleosome filaments. These results support a structural role in chromatin organization for the H1 pool. The study did not resolve individual variants or measure de novo nucleosome assembly. The GO component term for nucleosome includes associated proteins, which accommodates a linker histone outside the core octamer. [Filament reconstitution](https://pubmed.ncbi.nlm.nih.gov/8907392/) · [GO nucleosome definition](https://www.ebi.ac.uk/QuickGO/term/GO:0000786)

Gutiyama et al. detected H1 in nuclei with an antibody assay. Their cell-cycle and nucleolar observations concern the H1 pool. Nuclear and chromosomal localization are supported at family level. The chromosome carrying an H1 gene array is a separate observation about genomic DNA. [Localization study](https://pubmed.ncbi.nlm.nih.gov/18281601/)

## PAINT and literature search

P40269 has no PANTHER cross-reference in its UniProt record and no exact accession leaf in the PANTHER 19.0 tree index. The project diagnosis found no T. cruzi IBA export. Without an ancestral assertion tied to this product, there is no specific PAINT propagation request. [Project diagnosis](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

The source search used the two cDNA identifiers, P40269 and T. cruzi histone H1 with chromatin, compaction and localization. The primary sequence records establish product identity. The biochemical and microscopy studies establish the limits of variant-level inference.

The Falcon and Perplexity research providers were unavailable. I checked the primary records manually. The three cached publications match the copies used for the H1.C2 review byte for byte.
