# uS14 in bacterial, mitochondrial and plastid ribosomes

## Functional and compartment evidence

The same SF19 label covers the human and yeast mitochondrial proteins, a spinach plastid protein and bacterial homologs. The deposited author chains and accessions are in [chains.tsv](chains.tsv). The comparison uses these primary studies.

| Ribosome | Observation |
| --- | --- |
| Human mitochondrial | 3J9M chain AK is O60783. The authors report, “We have determined the structure of the intact mitoribosome to 3.5 angstrom resolution by means of single-particle electron cryogenic microscopy.” [PMID:25838379](https://pubmed.ncbi.nlm.nih.gov/25838379/) |
| Human patient fibroblasts | The MRPS14 variant impaired translation with preserved small-subunit assembly. “In fibroblasts, mitochondrial translation was impaired, and ectopic expression of a wild-type MRPS14 cDNA functionally complemented this defect.” “Surprisingly, the mutant uS14m was stable and did not affect assembly of the small ribosomal subunit.” [PMID:30358850](https://pubmed.ncbi.nlm.nih.gov/30358850/) |
| Budding yeast mitochondrial | 5MRC chain NN maps to Mrp2. An independent fractionation study identified its location. “Mrp2 is a protein component of the small subunit of mitochondrial ribosomes in the yeast Saccharomyces cerevisiae.” [PMID:7770043](https://pubmed.ncbi.nlm.nih.gov/7770043/) · [5MRC and its primary paper, PMID:28154081](https://www.rcsb.org/structure/5MRC) |
| Cauliflower mitochondrial | The study identifies the source of the particle. “Here, we present a cryo-electron microscopy study of the plant 78S mitoribosome from cauliflower at near-atomic resolution.” The deposited small-subunit chain Bm maps to *Arabidopsis thaliana* Q9SMX4. Its assignment supports a plant mitochondrial homolog outside the unikont PAINT gain. [PMID:32251374](https://pubmed.ncbi.nlm.nih.gov/32251374/) · [6XYW](https://www.rcsb.org/structure/6XYW) |
| Spinach chloroplast | 5X8P chain n maps to plastome-encoded P06507. “Here we present a cryo-EM structure of the 70S chloroplast ribosome from spinach resolved to 3.4 Å and focus our discussion mainly on the architecture of the 30S small subunit (SSU) which is resolved to 3.7 Å.” [PMID:28582576](https://pubmed.ncbi.nlm.nih.gov/28582576/) |
| *Escherichia coli* | The two copies of uS14 in 4V4Q map to P0AG59. “We describe two structures of the intact bacterial ribosome from Escherichia coli determined to a resolution of 3.5 angstroms by x-ray crystallography.” [PMID:16272117](https://pubmed.ncbi.nlm.nih.gov/16272117/) |
| *Bacillus subtilis* | The two paralogs supply functional assembly evidence. “rpsN is indispensable for growth and depletion of RpsN results in defective 30S subunits.” “YhzA can functionally replace RpsN to allow continued ribosome assembly under zinc-limiting conditions.” The paper calls the short form RpsN (P12878, rpsN1) and its substitute YhzA (O31587, rpsN2). [PMID:17163968](https://pubmed.ncbi.nlm.nih.gov/17163968/) |

## Tree and alignment

All six released PAINT gains map to three nodes in the 163-leaf tree. The bacterial gain covers 39 leaves. The two mitochondrial gains cover 50 unikonts. The *Dictyostelium* mitochondrial genome supplies evidence on the sister branch to the 49 opisthokonts. Its authors identify the cluster segment “rps14-rps8-rpl6-rps13-orf127-orf796.” Mitochondrial encoding supports the inference in this lineage. Direct particle evidence comes from the human, yeast and cauliflower studies above. [PMID:9560439](https://pubmed.ncbi.nlm.nih.gov/9560439/)

The 31-leaf plant branch containing Q9SMX4 and the 37-leaf branch containing P06507 are distinct in release 19.0. The two Brassica SF28 leaves are nested within the former branch. UniProt now assigns both to SF30. The structural evidence establishes a mitochondrial and a plastid protein on the respective branches. The fate of each duplicate still requires individual evidence. [Tree and release comparison](family.tsv)

The short, functional *B. subtilis* P12878 protein occupies alignment columns 64–104 (one-based). Three plant records retain only zero or one of those 41 columns. They warrant checking as individual gene models before a positive annotation is transferred. This is a comparison of the released sequences. It cannot establish gene loss in a species. [Alignment results](family.tsv)

Human Arg108 is at alignment column 84. In 7QI4 its NE atom is 2.87 Å from A1228 OP2 of the 12S rRNA, using deposited author numbering. Independent measurements in 3J9M and 6ZM5 place the same atoms within 3.31 Å. The human interface is traced to deposited coordinates. The 7QI4 investigators report, “We present a 2.2 Å resolution structure of human mitoribosome together with validated mitoribosomal RNA (rRNA) modifications, including aminoacylated CP-tRNAVal.” The alignment has arginine at this position in 48 of 50 unikont and all 39 bacterial sequences, but glycine in 29 of the 37 members of the spinach-containing plant branch. These counts do not establish RNA affinity or an obligate arginine in other species. [PMID:38769321](https://pubmed.ncbi.nlm.nih.gov/38769321/) · [Human coordinate measurements](../../../genes/human/MRPS14/MRPS14-bioinformatics/contacts.tsv) · [Alignment results](family.tsv)

## Reproduction

From the repository root, with the PANTHER 19.0 release database available and network access to UniProt, PDBe and RCSB, run the following commands.

```sh
dir=interpro/panther/PTHR19836
python "$dir/family.py" > "$dir/family.tsv"
python "$dir/chains.py" > "$dir/chains.tsv"
```

The family table reports clade counts and selected accession records. It includes every leaf with at most one residue in the 41 columns occupied by P12878. The Arg108 column comes from mapping the human full-length sequence onto the release alignment. The chain table joins PDBe molecular names to SIFTS records by entity ID, uses author chain names and obtains each primary PMID from RCSB.
