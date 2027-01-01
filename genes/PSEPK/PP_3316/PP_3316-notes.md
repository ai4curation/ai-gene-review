# PP_3316 (PP_RS17290, clpK)

The original KT2440 protein accession is AAN68923.1 (UniProt Q88HN7). The same locus is called clpK in the RefSeq-based expression table. The canonical KT2440 clpB is a different gene, PP_0625 (Q88Q71). PP_3316 matches NF033606 and has two SMART AAA domains. The shared PANTHER family name alone does not imply peptidase activity.

## Native expression and coding start

Ribosome profiling detected translation of PP_3316 in three KT2440 samples. [source: PMID:40413180 "P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed."] The [authors' count row](PP_3316-bioinformatics/RS-counts.csv) identifies both locus tags. The submitted chromosome and current RefSeq use different starts and the same stop. The entire shorter translation aligns to the longer model. The [coding-start comparison](PP_3316-bioinformatics/RESULTS.md) is reproducible from both versioned records.

## Phylogeny and comparator checks

The four electronic GOA rows cover ATP binding, ATP hydrolysis, cytoplasm and cellular response to heat. There are no IBA rows on Q88HN7 for the phylogeny recipe to materialize. The [PANTHER 19 graft check](PP_3316-bioinformatics/RESULTS.md) identifies AN527, outside every clade marked for heat-response pruning. It is a PA0459 reference leaf, not an experimentally characterized KT2440 protein. A [QuickGO query on Q9I659 without an aspect filter](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB%3AQ9I659) returns IBA for the heat response, ATP hydrolysis and cytoplasm and IEA for ATP binding and hydrolysis. Its NCBIfam hit NF033607 differs from NF033606 on the KT2440 target. Its inherited terms contribute tree context rather than direct experimental evidence.

The [E. coli cytosol dataset](PP_3316-bioinformatics/Ishihama-Table-S2.tsv) identifies bacterial ClpB and ClpA. [source: PMID:18304323 "We performed approximately 200 individual LC-MS/MS runs of the E. coli MC4100 cytosol, in combination with a variety of protein and peptide separation methods in order to maximize protein identification coverage."] The location of the KT2440 motor is inferred. Its native ribosome-footprint counts do not report a compartment.

## Limits of the molecular-function assignment

The ClpG study reports activity on disordered protein aggregates. [source: PMID:31810333 "We show that ClpG exhibits robust activity towards all disordered aggregates, whereas ClpB acts poorly on the protein aggregates formed at very high temperatures."] QuickGO defines GO:0140545 in terms of solubilizing ordered aggregates. The native expression measurements do not identify a PP_3316 substrate, and the comparator result does not establish activity on an ordered aggregate. The review retains ATP hydrolysis as the core motor function. [GO:0140545 definition](https://www.ebi.ac.uk/QuickGO/term/GO:0140545)

The literature search used PP_3316, PP3316, Q88HN7, AAN68923 and ClpG with Pseudomonas putida or KT2440. The native footprint data and comparator assays answer different questions. The FEBA lookup returned no usable measurements; the unavailable automated literature provider contributed no evidence.
