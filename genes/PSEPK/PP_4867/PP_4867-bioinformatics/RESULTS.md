# Which amino acid importer corresponds to PP_4865–PP_4867?

The three KT2440 genes encode two membrane subunits (BraE/PP_4865 and BraD/PP_4866) and a periplasmic receptor (PP_4867). PP_4864 and PP_4863 encode the associated ATP-binding proteins. Sonawane et al. distinguish PP4866–PP4863 from the BraDEFG locus at PP1140–PP1137. Their proteomic observations and locus assignments do not measure transport of an individual amino acid. [Primary KT2440 study](https://pubmed.ncbi.nlm.nih.gov/17021207/) · [KT2440 locus](https://www.kegg.jp/entry/ppu:PP_4867)

## Orthologs and annotation donors

PP_4865 and Q9HUQ2 share 343/425 identical aligned residue pairs.
PP_4866 and Q9HUQ1 share 255/304 identical aligned residue pairs.
PP_4867 and Q9HUQ0 share 293/374 identical aligned residue pairs.

The corresponding genes in Pseudomonas aeruginosa PAO1 are PA4911, PA4912 and PA4913. The order is conserved across the two permeases and receptor. The KT2440 and PA4913 receptors share PTHR47151:SF2. The receptor of the separately reconstituted LIV-I system is BraC (PA1074, PTHR47151:SF3). The leucine-uptake experiment on BraCDEFG therefore examines a paralogous complex. [PA4913](https://www.uniprot.org/uniprotkb/Q9HUQ0/entry) · [BraC](https://www.uniprot.org/uniprotkb/P21175/entry) · [LIV-I reconstitution](https://pubmed.ncbi.nlm.nih.gov/1400443/)

The BraD TreeGrafter donor is leaf PTN002273394, PA4912 (Q9HUQ1, PTHR11795:SF371). The BraE donor is leaf PTN002412038, PA4911 (Q9HUQ2, PTHR30482:SF20). Both leaves include the branched-chain substrate class in their PANTHER v20 summaries. The phenylalanine transporter and process rows on PA4912 itself are ancestral transfers from E. coli LivH (P0AEX7). Growth on D-alanine is experimental evidence on the PA4912 donor. [PA4912 source rows](../../../PSEAE/PA4912/PA4912-goa.tsv) · [PANTHER PTHR11795](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11795) · [PANTHER PTHR30482](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30482)

Fernández et al. detected thermal stabilization of purified PA4913 with L-alanine, L-proline, L-serine, L-threonine, L-valine, D-alanine, glycine and α-aminobutyrate. The authors had insufficient PA4913 for calorimetry. Neither L-leucine nor L-isoleucine appears among the PA4913 hits in their Table 1. For PA1074 in the same study, the authors did measure binding affinities by calorimetry. Johnson et al. found reduced growth of the PA4912 mutant with D-alanine and D-valine as nitrogen sources (Table 2). Together these papers support amino acid recognition by PA4913 and implicate its transporter in D-alanine utilization. They do not provide an uptake rate for the PA4911–PA4913 system. [PA4913 thermal shifts](https://pmc.ncbi.nlm.nih.gov/articles/PMC6829864/#ijms-20-05156-t001) · [PA4912 growth phenotype](https://pubmed.ncbi.nlm.nih.gov/18833300/)

## Native fitness

The two independent replicates for each nitrogen source give the following KT2440 RB-TnSeq scores. The three genes have concordant fitness defects with L-leucine and L-isoleucine. The largest deficits in this comparison occur on L-ornithine. The PA4913 screen supplies no positive ornithine-binding result, and a growth phenotype does not establish direct transport of ornithine. Valine and both alanine stereoisomers can be compared in the same assay. [KT2440 fitness study](https://pubmed.ncbi.nlm.nih.gov/38323821/)

| Experiment | Nitrogen source | PP_4865 | PP_4866 | PP_4867 |
| --- | --- | ---: | ---: | ---: |
| set27IT034 | D-Alanine | -0.40 | -0.24 | -0.47 |
| set27IT035 | D-Alanine | -0.35 | -0.35 | -0.43 |
| set27IT042 | L-Ornithine | -1.58 | -1.60 | -1.50 |
| set27IT043 | L-Ornithine | -1.67 | -1.47 | -1.33 |
| set27IT046 | L-Alanine | 0.05 | -0.10 | -0.11 |
| set27IT047 | L-Alanine | -0.10 | -0.01 | -0.10 |
| set27IT054 | L-Proline | 0.02 | -0.02 | 0.01 |
| set27IT055 | L-Proline | 0.01 | 0.14 | 0.05 |
| set27IT056 | Glycine | -0.00 | -0.09 | -0.09 |
| set27IT057 | Glycine | -0.11 | -0.19 | -0.21 |
| set27IT060 | L-Valine | -0.15 | -0.23 | -0.25 |
| set27IT061 | L-Valine | -0.21 | -0.23 | -0.26 |
| set27IT064 | L-Phenylalanine | -0.48 | -0.51 | -0.47 |
| set27IT065 | L-Phenylalanine | -0.46 | -0.52 | -0.35 |
| set27IT066 | L-Isoleucine | -1.12 | -1.16 | -0.95 |
| set27IT067 | L-Isoleucine | -0.89 | -0.93 | -0.84 |
| set27IT068 | L-Leucine | -1.15 | -1.22 | -1.36 |
| set27IT069 | L-Leucine | -0.79 | -0.90 | -0.64 |
| set27IT070 | L-Threonine | -0.04 | -0.08 | -0.14 |
| set27IT071 | L-Threonine | -0.17 | -0.06 | -0.13 |
| set27IT072 | L-Serine | -0.15 | -0.27 | -0.25 |
| set27IT073 | L-Serine | -0.26 | -0.18 | -0.23 |

Run `python compare.py /path/to/data/raw_data` with Biopython. The script uses the versioned donor sequences in `comparators.fasta`, the three native UniProt records and full-length global BLOSUM62 alignments (gap open −10, extension −0.5). The denominator excludes gaps. The two PANTHER treeinfo responses can also be supplied with `--trees DIR`. The two CSV inputs are in the [pinned Borchert data release](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data).
