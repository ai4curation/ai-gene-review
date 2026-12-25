# Canonical histone H2A in Trypanosoma brucei

## Protein and nucleosome

UniProtKB Q57YA3 groups 13 adjacent TREU927 chromosome 7 loci under the primary name Tb07.13M20.520. Tb927.7.2820 is the copy represented in the recombinant particle. [PMID:37427792](https://pubmed.ncbi.nlm.nih.gov/37427792/) “Plasmids encoding histones from T. brucei brucei (protein sequences corresponding to H2A: Tb927.7.2820, H2B: Tb927.10.10480, H3: Tb927.1.2430 and H4: Tb927.5.4170) were received as a gift from the Janzen lab (31).” [UniProtKB Q57YA3](https://www.uniprot.org/uniprotkb/Q57YA3/entry)

The reconstructed particle contains DNA wrapped around a histone octamer. [PMID:37427792](https://pubmed.ncbi.nlm.nih.gov/37427792/) “The T. brucei NCP forms a characteristic coin-like shape, compacting and bending DNA around the core of the histone octamer (Figure 1D).” The authors describe the H2A–H2B contribution to DNA binding. [PMID:37427792](https://pubmed.ncbi.nlm.nih.gov/37427792/) “A striking compensation mechanism occurs via H2A–H2B dimers at SHL3.5, whereby DNA binding is increased by a concentrated cluster of basic residues (Figure 5).”

In 8COM, chain C Arg17 (Q57YA3 Arg18) contacts DNA chain I DA −43 (NH2–OP2, 2.38 Å). Chain G Arg29 (Q57YA3 Arg30) contacts DNA chain I DC 49 (NH2–OP1, 2.74 Å). Both chain alignments begin at UniProt residue 2. These distances are between modeled atoms using the PDB author chain and residue identifiers. The first two lines are from the chain-alignment table and the following four are from the atom table. [PDB 8COM, deposited coordinates](https://files.rcsb.org/download/8COM.cif.gz)

```text
3  3 8COM C 1 ? 133 ? Q57YA3 2   ? 134 ? 1   133
7  3 8COM G 1 ? 133 ? Q57YA3 2   ? 134 ? 1   133
ATOM 1330  N NH2   . ARG C 3 17  ? 116.087 104.512 142.805 1.00 89.95  ? 17  ARG C NH2   1
ATOM 5828  O OP2   . DA  I 5 30  ? 115.524 102.646 141.447 1.00 120.20 ? -43 DA  I OP2   1
ATOM 4145  N NH2   . ARG G 3 29  ? 142.800 130.819 157.152 1.00 62.76  ? 29  ARG G NH2   1
ATOM 7731  O OP1   . DC  I 5 122 ? 142.072 133.409 157.691 1.00 93.88  ? 49  DC  I OP1   1
```

## Nuclear proteome

The specimens were Lister 427 and the protein search used the TREU927 reference. [PMID:28727848](https://pubmed.ncbi.nlm.nih.gov/28727848/) “Nuclei of procyclic Trypanosoma brucei Lister 427 cells were purified in four independent experiments essentially as described in [10,16].” [PMID:28727848](https://pubmed.ncbi.nlm.nih.gov/28727848/) “The trypanosome protein database TREU927 version 8.0 (11,567 entries) was downloaded from www.tritrypdb.org [18].”

The canonical H2A group is present in the nuclear candidate list through the abundance criterion. Its enrichment test alone did not reach significance (p = 0.2115). [PMID:28727848](https://pubmed.ncbi.nlm.nih.gov/28727848/) “This was compensated in a second step by adding all proteins to the list with an NES above 0.7 if they were among the top 20% abundant proteins, independent of the p-value.” Sheet “S1B Table”, columns B–F, header row 1, canonical group row 746 and H2A.Z row 702 respectively. The peptides identify the canonical protein group collectively. [PMID:28727848, supporting table S1](https://doi.org/10.1371/journal.pone.0181884.s002)

```text
Protein.IDs	pvalue_nuc_vs_wce	NES	NES calculated by imputation (no WCL)	Product.Description
Tb927.7.2940;Tb927.7.2930;Tb927.7.2920;Tb927.7.2910;Tb927.7.2900;Tb927.7.2890;Tb927.7.2880;Tb927.7.2870;Tb927.7.2860;Tb927.7.2850;Tb927.7.2840;Tb927.7.2830;Tb927.7.2820	0.211493595571838	1.01712792185694		histone H2A, putative
Tb927.7.6360	0.0179141622070009	1.56873226671473		histone H2A variant (h2aZ)
```

## TrypTag localization

The atlas used endogenous terminal fusions in procyclic TREU927 SmOxP9 cells. [PMID:36804636](https://pubmed.ncbi.nlm.nih.gov/36804636/) “Trypanosoma brucei brucei TREU927 was selected for our protein localization database as it is the original genome strain72 with a high-quality reference genome supported by community annotation11,73. We used the SmOxP9 line, which expresses T7 polymerase and Tet repressor74.” [PMID:36804636](https://pubmed.ncbi.nlm.nih.gov/36804636/) “We generated cell lines and microscopy data in the procyclic life cycle stage by endogenous N- or C-terminal tagging, using the workflow outlined in the project announcement12.”

All 13 Q57YA3 records have an N-terminal nucleoplasm call. Tb927.7.2820 also has a C-terminal nucleoplasm call. Some N-terminal fusions have additional weak signals. Each entry below gives the locus, tag end and localization array. GOA retains two dated rows, neither of which identifies an image or repeat copy. The atlas records support the fluorescent distribution. A nucleoplasmic pattern at this resolution cannot distinguish soluble H2A from chromatin-bound H2A. [PMID:36804636, locus data](https://tryptag.org/database/Tb927.7.2820.json)

Tb927.7.2820 | N | [{"localisation": "nucleoplasm"}]
Tb927.7.2820 | C | [{"localisation": "nucleoplasm"}]
Source: https://tryptag.org/database/Tb927.7.2820.json

Tb927.7.2830 | N | [{"localisation": "nucleoplasm", "modifiers": ["75%"]}]
Source: https://tryptag.org/database/Tb927.7.2830.json

Tb927.7.2840 | N | [{"localisation": "nucleoplasm", "modifiers": ["75%"]}]
Source: https://tryptag.org/database/Tb927.7.2840.json

Tb927.7.2850 | N | [{"localisation": "nucleoplasm"}]
Source: https://tryptag.org/database/Tb927.7.2850.json

Tb927.7.2860 | N | [{"localisation": "nucleoplasm", "modifiers": ["75%"]}]
Source: https://tryptag.org/database/Tb927.7.2860.json

Tb927.7.2870 | N | [{"localisation": "nucleoplasm", "modifiers": ["75%"]}, {"localisation": "cytoplasm", "modifiers": ["25%", "weak"]}, {"localisation": "flagellar cytoplasm", "modifiers": ["25%", "weak"]}, {"localisation": "nuclear lumen", "modifiers": ["25%", "weak"]}]
Source: https://tryptag.org/database/Tb927.7.2870.json

Tb927.7.2880 | N | [{"localisation": "nucleoplasm", "modifiers": ["75%"]}]
Source: https://tryptag.org/database/Tb927.7.2880.json

Tb927.7.2890 | N | [{"localisation": "nucleoplasm", "modifiers": ["75%"]}, {"localisation": "cytoplasm", "modifiers": ["75%", "weak"]}, {"localisation": "flagellar cytoplasm", "modifiers": ["75%", "weak"]}, {"localisation": "nuclear lumen", "modifiers": ["75%", "weak"]}]
Source: https://tryptag.org/database/Tb927.7.2890.json

Tb927.7.2900 | N | [{"localisation": "nucleoplasm", "modifiers": ["75%"]}]
Source: https://tryptag.org/database/Tb927.7.2900.json

Tb927.7.2910 | N | [{"localisation": "nucleoplasm", "modifiers": ["75%"]}]
Source: https://tryptag.org/database/Tb927.7.2910.json

Tb927.7.2920 | N | [{"localisation": "nucleoplasm", "modifiers": ["50%"]}, {"localisation": "cytoplasm", "modifiers": ["50%", "weak"]}]
Source: https://tryptag.org/database/Tb927.7.2920.json

Tb927.7.2930 | N | [{"localisation": "nucleoplasm", "modifiers": ["75%"]}]
Source: https://tryptag.org/database/Tb927.7.2930.json

Tb927.7.2940 | N | [{"localisation": "nucleoplasm"}]
Source: https://tryptag.org/database/Tb927.7.2940.json

## Modified H2A and donor histone variants

Chromatin profiling placed hyperacetylated H2A at polymerase II start regions. [PMID:36095123](https://pubmed.ncbi.nlm.nih.gov/36095123/) “MNase-ChIP-seq revealed a striking enrichment of hyperacetylated H2A at Pol II transcription start regions, and showed that H2A histones that are hyperacetylated in different combinations localised to different genomic regions, suggesting distinct epigenetic functions.” [PMID:36095123](https://pubmed.ncbi.nlm.nih.gov/36095123/) “The resulting DNA fragments were aligned to the T. brucei 427 reference genome, and peaks of enrichment were identified. Visual inspection of nucleosomal profiles of input and ChIP DNA revealed no striking difference between BF and PF life-cycle stages.”

The damage study identified a phosphorylated form of replication-dependent H2A and localized nuclear foci. [PMID:22353557](https://pubmed.ncbi.nlm.nih.gov/22353557/) “We identified Thr(130) within the replication-dependent histone H2A as a candidate phosphorylation site and found that the abundance of this trypanosomal γH2A increased in vivo in response to DNA damage.” [PMID:22353557](https://pubmed.ncbi.nlm.nih.gov/22353557/) “Nuclear γH2A foci mark the sites of putative natural replication fork stalling, sites of meganuclease-induced DNA double strand breaks and sites of methyl methanesulphonate-induced DNA damage.”

The paper compares Lister 427 with the genome reference strain. [PMID:22353557, Results §3.1](https://pubmed.ncbi.nlm.nih.gov/22353557/) “All predicted T. brucei H2A protein sequences are identical in the genome reference strain [26] and in the current Lister 427 experimental strain.” The displayed Q57YA3 sequence (version 1) ends in K129-A130-T131-P132-S133-V134. UniProt feature PRO_0000462862 spans residues 2–134. Counting from its first residue places the paper’s Thr130 at displayed Thr131. [UniProtKB Q57YA3, chain feature](https://www.uniprot.org/uniprotkb/Q57YA3/entry#sequences)

The imaging supports a damage-site marker. Dependence of RAD51 recruitment or repair on phosphorylated H2A remains untested in this study. [PMID:22353557, Results §3.5](https://pubmed.ncbi.nlm.nih.gov/22353557/) “Thus, sites of focal accumulation of γH2A do correspond to sites of focal accumulation of RAD51GFP.”

The nucleosome study raises a separate chromatin-recognition question. [PMID:37427792, Discussion](https://pubmed.ncbi.nlm.nih.gov/37427792/) “For example, the acidic patch in T. brucei has altered topology and is refractory to known binders (Figure 6).” The proposed readers remain candidates. “Despite this, promising candidates could include T. brucei Dot1A and Dot1B, homologs of the Dot1 histone methyltransferase in higher eukaryotes (108–110).”

The two human PAINT donors O75367 and Q9P0M6 are macroH2A1 and macroH2A2. The inactive-X study identifies both the histone subtype and its cellular context. [PMID:11331621](https://pubmed.ncbi.nlm.nih.gov/11331621/) “MacroH2A1 is an unusual variant of the core histone H2A which is enriched in chromatin on the inactive X chromosome of female mammals.” [PMID:11331621](https://pubmed.ncbi.nlm.nih.gov/11331621/) “Like macroH2A1, macroH2A2 forms a Macro Chromatin Body in the nuclei of female cells which is coincident with an X chromosome and co-localizes with macroH2A1.” In HeLa cells, macroH2A1 was preferentially associated with methylated ribosomal DNA. [PMID:24071584](https://pubmed.ncbi.nlm.nih.gov/24071584/) “We found that in HeLa cells, ∼50% of rDNA genes are methylated at −9 CpG. macroH2A1 is preferentially associated with genes that are methylated at this site (∼85%) (Figure 1C), suggesting a role for macroH2A1 in the repression of rDNA copies.”

The yeast donor SGD:S000005372 (Htz1p) was examined in a Sir1p silencing screen at HMR. [PMID:11090616](https://pubmed.ncbi.nlm.nih.gov/11090616/) “We have generated mutants of Sir1p that are recruited to the silencer but are unable to silence, and we have utilized these mutants to identify four proteins, Sir3p, Sir4p, Esc2p, and Htz1p, that when overexpressed, restored silencing.” [PMID:11090616](https://pubmed.ncbi.nlm.nih.gov/11090616/) “Molecular analysis suggested that Esc2p contributed to silencing in a manner similar to Sir1p and probably helped recruit or stabilize the other Sir proteins, while Htz1p present at HMR assembled a specialized chromatin structure necessary for silencing.” These variant-specific results do not establish that the short canonical trypanosome H2A initiates formation of silent chromatin.

## Annotation mappings

All four PAINT gains lie at PTN000604564, the root of PTHR23430. The Q57YA3 leaf PTN002361998 lies five edges below the gain, with no intervening duplication. For heterochromatin formation the donors span both daughters of that root. Two donors share a more recent speciation ancestor with the target and one is a paralog. Their histone subtypes and the processes assayed distinguish this transfer from the structural annotations. [Family placement](Q57YA3-phylo.yaml) · [PANTHER 19.0 IBD.gaf, 2026-08-28](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf)

```text
PANTHER	PTN000604564	PTN000604564		GO:0031507	GO_REF:0000033	IBD	SGD:S000005372|UniProtKB:O75367|UniProtKB:Q9P0M6	P			protein	taxon:	20250903	GO_Central
PANTHER	PTN000604564	PTN000604564		GO:0030527	GO_REF:0000033	IBD	UniProtKB:P04908|UniProtKB:P06897|dictyBase:DDB_G0279667|UniProtKB:O75367	F			protein	taxon:	20250903	GO_Central
PANTHER	PTN000604564	PTN000604564		GO:0000786	GO_REF:0000033	IBD	RGD:621462|UniProtKB:Q7L7L0|UniProtKB:P0C0S5|MGI:MGI:1915481|UniProtKB:P06897|FB:FBgn0001197|UniProtKB:P0C5Z0|UniProtKB:P0C5Y9|SGD:S000002633|UniProtKB:P04908|UniProtKB:Q71UI9|UniProtKB:P0C0S8|UniProtKB:O97320	C			protein	taxon:	20251220	GO_Central
PANTHER	PTN000604564	PTN000604564		GO:0005634	GO_REF:0000033	IBD	UniProtKB:Q582M3|UniProtKB:O75367|UniProtKB:P0C0S8|UniProtKB:Q6FI13|UniProtKB:Q8IUE6|UniProtKB:P20671|UniProtKB:Q9P0M6|MGI:MGI:1349392|UniProtKB:P0C5Y9|UniProtKB:P0C5Z0|FB:FBgn0001197|PomBase:SPCC622.08c|MGI:MGI:2448285|AGI_LocusCode:AT4G27230|UniProtKB:P0C0S5|UniProtKB:Q99878|UniProtKB:Q7L7L0|UniProtKB:C6KT18|MGI:MGI:1888388|MGI:MGI:102688|UniProtKB:Q96KK5|UniProtKB:P04908|UniProtKB:Q71UI9|WB:WBGene00019947|PomBase:SPAC19G12.06c|UniProtKB:Q57YA3|UniProtKB:Q96QV6|UniProtKB:P16104|MGI:MGI:3649874|FB:FBgn0001196|UniProtKB:P08844|UniProtKB:Q93077|MGI:MGI:1915481|UniProtKB:Q16777|AGI_LocusCode:AT1G54690|AGI_LocusCode:AT1G08880	C			protein	taxon:	20260529	GO_Central
```

GO:0051276 lists “DNA packaging” as a narrow synonym. The is_a ancestors of GO:0006325 include GO:0016043 (cellular component organization), and the list still excludes GO:0051276 when part_of is included. This is why chromatin organization was not substituted for the historical chromosome organization row. [Chromosome organization record](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0051276) · [Chromatin organization ancestors](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0006325/ancestors?relations=is_a,part_of)

The UniProt location vocabulary maps nucleus and chromosome directly. The three 2014 GeneDB ISM rows cite IPR002119 as their model input. The current InterPro2GO entries for that signature map nucleosome, structural constituent of chromatin and DNA binding. The nucleus and chromosome organization ISM terms come from the historical GeneDB annotations. [UniProt location mapping](https://rest.uniprot.org/locations/stream?query=%28id%3ASL-0191%20OR%20id%3ASL-0468%29&format=tsv&fields=id,name,gene_ontologies) · [InterPro2GO](../../../rules/arba/_interpro2go.txt) · [Deposited GOA rows](Q57YA3-goa.tsv)

```text
Subcellular location ID	Name	Gene Ontologies
SL-0191	Nucleus	GO:0005634:nucleus
SL-0468	Chromosome	GO:0005694:chromosome
```

The automated literature search and fallback returned no report. These notes use the primary publications, supplementary spreadsheet, deposited structure and locus-level atlas records directly.
