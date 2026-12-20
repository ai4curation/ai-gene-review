# Which amino acid importer corresponds to PP_4865–PP_4867?

The three KT2440 genes encode two membrane subunits (BraE/PP_4865 and BraD/PP_4866) and a periplasmic receptor (PP_4867). PP_4864 and PP_4863 encode the associated ATP-binding proteins. Sonawane et al. distinguish PP4866–PP4863 from the BraDEFG locus at PP1140–PP1137. Their proteomic observations and locus assignments do not measure transport of an individual amino acid. [Primary KT2440 study](https://pubmed.ncbi.nlm.nih.gov/17021207/) · [KT2440 locus](https://www.kegg.jp/entry/ppu:PP_4867)

## Orthologs and annotation donors

PP_4865 and Q9HUQ2 share 343/425 identical aligned residue pairs.
PP_4866 and Q9HUQ1 share 255/304 identical aligned residue pairs.
PP_4867 and Q9HUQ0 share 293/374 identical aligned residue pairs.

The corresponding genes in Pseudomonas aeruginosa PAO1 are PA4911, PA4912 and PA4913. The order is conserved across the two permeases and receptor. The KT2440 and PA4913 receptors share PTHR47151:SF2. The receptor of the separately reconstituted LIV-I system is BraC (PA1074, PTHR47151:SF3). The leucine-uptake experiment on BraCDEFG therefore examines a paralogous complex. [PA4913](https://www.uniprot.org/uniprotkb/Q9HUQ0/entry) · [BraC](https://www.uniprot.org/uniprotkb/P21175/entry) · [LIV-I reconstitution](https://pubmed.ncbi.nlm.nih.gov/1400443/)

The BraD TreeGrafter donor is leaf PTN002273394, PA4912 (Q9HUQ1, PTHR11795:SF371). The BraE donor is leaf PTN002412038, PA4911 (Q9HUQ2, PTHR30482:SF20). Both leaves include the branched-chain substrate class in their PANTHER v20 summaries. The phenylalanine transporter and process rows on PA4912 itself are ancestral transfers from E. coli LivH (P0AEX7). Growth on D-alanine is experimental evidence on the PA4912 donor. [PA4912 source rows](../../../PSEAE/PA4912/PA4912-goa.tsv) · [PANTHER PTHR11795](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11795) · [PANTHER PTHR30482](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30482)

The [PA4912 donor review](../../../PSEAE/PA4912/PA4912-ai-review.yaml) leaves valine, leucine, isoleucine and alanine transport unresolved and marks both phenylalanine transfers as over-annotations. The partner binding protein supplies ligand selectivity. Table 1 measures binding to PA4913, while the KT2440 fitness experiments measure growth. Neither assigns an individual substrate to the PP_4866 permease. The PP_4866 review therefore retains the branched-chain assignment at the level of the assembled importer.

Fernández et al. detected thermal stabilization of purified PA4913 with L-alanine, L-proline, L-serine, L-threonine, L-valine, D-alanine, glycine and α-aminobutyrate. The authors had insufficient PA4913 for calorimetry. Neither L-leucine nor L-isoleucine appears among the PA4913 hits in their Table 1. For PA1074 in the same study, the authors did measure binding affinities by calorimetry. Johnson et al. found reduced growth of the PA4912 mutant with D-alanine and D-valine as nitrogen sources (Table 2). Together these papers support amino acid recognition by PA4913 and implicate its transporter in D-alanine utilization. They do not provide an uptake rate for the PA4911–PA4913 system. [PA4913 thermal shifts](https://pmc.ncbi.nlm.nih.gov/articles/PMC6829864/#ijms-20-05156-t001) · [PA4912 growth phenotype](https://pubmed.ncbi.nlm.nih.gov/18833300/)

## Native fitness

The table includes all 104 single-nitrogen-source samples in the release (52 sources, two replicates per source). Samples have expGroup equal to “nitrogen source” and no second condition. The three genes have concordant fitness defects with L-leucine and L-isoleucine. For each gene, L-ornithine has the lowest two-replicate mean in the full panel. The PA4913 screen supplies no positive ornithine-binding result, and a growth phenotype does not establish direct transport of ornithine. Valine and both alanine stereoisomers can be compared in the same assay. [KT2440 fitness study](https://pubmed.ncbi.nlm.nih.gov/38323821/)

| Experiment | Nitrogen source | PP_4865 | PP_4866 | PP_4867 |
| --- | --- | ---: | ---: | ---: |
| set27IT004 | Ammonium chloride | -0.14 | 0.01 | 0.02 |
| set27IT005 | Ammonium chloride | -0.05 | 0.01 | -0.07 |
| set27IT006 | e-Amino-N-Caproic Acid | 0.05 | -0.20 | -0.07 |
| set27IT007 | e-Amino-N-Caproic Acid | -0.08 | -0.12 | 0.04 |
| set27IT008 | Urea | 0.08 | 0.09 | -0.01 |
| set27IT009 | Urea | 0.00 | -0.09 | -0.12 |
| set27IT010 | Sodium nitrite | -0.03 | 0.09 | -0.06 |
| set27IT011 | Sodium nitrite | -0.04 | -0.05 | -0.06 |
| set27IT012 | 2-Piperidinone | 0.12 | -0.02 | -0.04 |
| set27IT013 | 2-Piperidinone | -0.02 | -0.09 | -0.07 |
| set27IT014 | 4-Aminobutyric acid | 0.02 | -0.09 | 0.11 |
| set27IT015 | 4-Aminobutyric acid | -0.09 | -0.03 | -0.03 |
| set27IT016 | Sodium nitrate | 0.07 | -0.06 | -0.07 |
| set27IT017 | Sodium nitrate | 0.01 | -0.10 | -0.09 |
| set27IT018 | 5-Aminovaleric acid | -0.10 | -0.14 | -0.24 |
| set27IT019 | 5-Aminovaleric acid | -0.07 | -0.19 | 0.01 |
| set27IT020 | Caprolactam | 0.02 | -0.07 | -0.14 |
| set27IT021 | Caprolactam | -0.15 | 0.03 | -0.14 |
| set27IT024 | Hydantoin | -0.02 | -0.31 | -0.17 |
| set27IT025 | Hydantoin | -0.14 | -0.07 | -0.20 |
| set27IT028 | DL-2-Aminobutyric acid | -0.34 | -0.25 | -0.26 |
| set27IT029 | DL-2-Aminobutyric acid | -0.18 | -0.22 | -0.27 |
| set27IT030 | 3-aminobutyric acid | -0.17 | -0.25 | -0.21 |
| set27IT031 | 3-aminobutyric acid | -0.08 | -0.16 | -0.25 |
| set27IT032 | D-Lysine | 0.02 | 0.09 | -0.10 |
| set27IT033 | D-Lysine | 0.04 | -0.01 | -0.03 |
| set27IT034 | D-Alanine | -0.40 | -0.24 | -0.47 |
| set27IT035 | D-Alanine | -0.35 | -0.35 | -0.43 |
| set27IT036 | L-Arginine | -0.10 | 0.14 | -0.23 |
| set27IT037 | L-Arginine | 0.13 | 0.01 | 0.02 |
| set27IT038 | L-Aspartate | 0.10 | 0.02 | -0.06 |
| set27IT039 | L-Aspartate | 0.06 | -0.11 | -0.05 |
| set27IT040 | Beta-alanine | -0.10 | -0.18 | -0.04 |
| set27IT041 | Beta-alanine | -0.20 | -0.16 | -0.00 |
| set27IT042 | L-Ornithine | -1.58 | -1.60 | -1.50 |
| set27IT043 | L-Ornithine | -1.67 | -1.47 | -1.33 |
| set27IT044 | L-Glutamine | 0.12 | 0.02 | 0.10 |
| set27IT045 | L-Glutamine | 0.00 | 0.00 | 0.02 |
| set27IT046 | L-Alanine | 0.05 | -0.10 | -0.11 |
| set27IT047 | L-Alanine | -0.10 | -0.01 | -0.10 |
| set27IT048 | L-Cysteine | 0.03 | 0.10 | 0.12 |
| set27IT049 | L-Cysteine | -0.01 | 0.00 | 0.10 |
| set27IT050 | L-Lysine | -0.07 | -0.16 | -0.18 |
| set27IT051 | L-Lysine | -0.06 | -0.12 | -0.06 |
| set27IT052 | L-Asparagine | 0.00 | 0.01 | -0.01 |
| set27IT053 | L-Asparagine | 0.06 | -0.07 | 0.04 |
| set27IT054 | L-Proline | 0.02 | -0.02 | 0.01 |
| set27IT055 | L-Proline | 0.01 | 0.14 | 0.05 |
| set27IT056 | Glycine | -0.00 | -0.09 | -0.09 |
| set27IT057 | Glycine | -0.11 | -0.19 | -0.21 |
| set27IT058 | L-Methionine | -0.73 | -0.56 | -0.55 |
| set27IT059 | L-Methionine | -0.56 | -0.78 | -0.65 |
| set27IT060 | L-Valine | -0.15 | -0.23 | -0.25 |
| set27IT061 | L-Valine | -0.21 | -0.23 | -0.26 |
| set27IT062 | L-Histidine | 0.09 | -0.03 | 0.06 |
| set27IT063 | L-Histidine | 0.09 | 0.00 | 0.00 |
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
| set28IT003 | Ethanolamine | -0.08 | 0.15 | 0.12 |
| set28IT004 | Ethanolamine | 0.04 | 0.12 | 0.04 |
| set28IT005 | Choline chloride | -0.17 | 0.10 | 0.08 |
| set28IT006 | Choline chloride | 0.03 | -0.02 | -0.11 |
| set28IT007 | Carnitine Hydrochloride | -0.18 | 0.03 | 0.02 |
| set28IT008 | Carnitine Hydrochloride | -0.02 | -0.06 | -0.10 |
| set28IT009 | Betaine | -0.09 | -0.01 | 0.04 |
| set28IT010 | Betaine | -0.02 | 0.06 | 0.09 |
| set28IT013 | Nicotinic Acid | 0.01 | 0.00 | -0.03 |
| set28IT014 | Nicotinic Acid | 0.01 | 0.12 | 0.18 |
| set28IT017 | Butyrolactam | -0.10 | -0.07 | -0.10 |
| set28IT018 | Butyrolactam | -0.15 | -0.12 | -0.06 |
| set28IT021 | Cytosine | -0.04 | 0.06 | -0.06 |
| set28IT022 | Cytosine | -0.07 | -0.05 | -0.02 |
| set28IT023 | 4-Guanidinobutyric acid | 0.01 | 0.12 | 0.03 |
| set28IT024 | 4-Guanidinobutyric acid | 0.13 | 0.09 | 0.13 |
| set28IT027 | spermidine | 0.02 | 0.11 | -0.18 |
| set28IT028 | spermidine | -0.08 | -0.00 | 0.03 |
| set28IT029 | 1,6-Hexanediamine | 0.01 | 0.04 | -0.00 |
| set28IT030 | 1,6-Hexanediamine | 0.02 | 0.08 | 0.00 |
| set28IT031 | Cadaverine | 0.07 | 0.26 | 0.08 |
| set28IT032 | Cadaverine | 0.10 | 0.06 | 0.13 |
| set28IT035 | Uracil | -0.11 | 0.15 | -0.14 |
| set28IT036 | Uracil | -0.18 | 0.06 | -0.12 |
| set28IT037 | Adenine hydrochloride hydrate | 0.08 | 0.02 | 0.05 |
| set28IT038 | Adenine hydrochloride hydrate | -0.06 | -0.06 | 0.08 |
| set28IT039 | L-Pipecolic Acid | -0.17 | -0.16 | -0.30 |
| set28IT040 | L-Pipecolic Acid | -0.15 | -0.06 | -0.20 |
| set28IT041 | L-pyroglutamic acid | 0.05 | 0.07 | 0.14 |
| set28IT042 | L-pyroglutamic acid | 0.08 | 0.02 | 0.09 |
| set28IT045 | L-Glutamic acid monopotassium salt monohydrate | 0.03 | 0.17 | -0.06 |
| set28IT046 | L-Glutamic acid monopotassium salt monohydrate | -0.04 | -0.04 | -0.03 |
| set29IT004 | Propandiamine | 0.39 | 0.52 | 0.07 |
| set29IT005 | Propandiamine | 0.19 | 0.26 | 0.04 |
| set29IT006 | Putrescine Dihydrochloride | 0.13 | 0.16 | 0.11 |
| set29IT007 | Putrescine Dihydrochloride | 0.07 | 0.04 | -0.04 |
| set29IT014 | DL-3-Aminoisobutyric acid | -0.05 | -0.25 | 0.01 |
| set29IT015 | DL-3-Aminoisobutyric acid | -0.04 | -0.16 | -0.09 |

Run `python compare.py /path/to/data/raw_data` with Biopython. The script uses the versioned donor sequences in `comparators.fasta`, the three native UniProt records and full-length global BLOSUM62 alignments (gap open −10, extension −0.5). The denominator excludes gaps. The two PANTHER treeinfo responses can also be supplied with `--trees DIR`. The two CSV inputs are in the [pinned Borchert data release](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data).
