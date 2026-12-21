# PP_2955 and the CorA/ZntB family

PP_2955 has a CorA-like cytoplasmic domain and two predicted C-terminal membrane helices at 246–265 and 277–299. IPR045861 spans residues 14–237 of PP_2955 and ends before either predicted helix. The first helix ends at the position corresponding to the CorA pore filter. This arrangement is consistent with an inner-membrane transporter having a large domain on the cytoplasmic side. The reviewed Pseudomonas aeruginosa CmaX location record assigns that homolog to the cell inner membrane. [InterPro match coordinates](https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR045861/protein/UniProt/Q88IP4) · [PP_2955, Q88IP4](https://www.uniprot.org/uniprotkb/Q88IP4/entry) · [CmaX location, entry version 156](https://rest.uniprot.org/unisave/Q9ZIH2?versions=156&format=txt)

The alignment below maps the three filter positions independently in each protein using T. maritima CorA residues 312–314 as the reference. Sequence identity is measured separately against PP_2955 over aligned residue pairs. The N-terminal domain and membrane region both enter the global alignment.

| Protein | Accession | Residues | Identical/aligned vs PP_2955 | Aligned filter |
| --- | --- | ---: | ---: | --- |
| KT2440 PP_2955 | Q88IP4 | 303 | 303/303 | 264–266 GMS |
| KT2440 PP_1843 | Q88LT4 | 323 | 56/274 | 284–286 GMN |
| KT2440 CmaX | Q88L50 | 332 | 68/254 | 293–295 GIN |
| T. maritima CorA | Q9WZ31 | 351 | 70/266 | 312–314 GMN |
| S. Typhimurium CorA | P0A2R8 | 316 | 79/279 | 277–279 GMN |
| P. aeruginosa CmaX | Q9ZIH2 | 332 | 74/256 | 293–295 GIN |

PP_2955 aligns GMS at residues 264–266 to the extracellular GMN filter of Thermotoga maritima CorA. The upstream GMN at 238–240 lies before the first predicted membrane helix. It would give a misleading match in a simple motif search. The PTHR47891:SF2 name suggests magnesium and cobalt. The KT2440 proteins PP_1843 and CmaX are separate paralogs with GMN and GIN at the aligned site. None of the three assayed comparator proteins carries the GMS filter of PP_2955.

Dalmas et al. measured ion selectivity in T. maritima CorA and identified a role for the GMN site. The Salmonella CorA system supports magnesium flux in either direction. In P. aeruginosa, the GIN-containing CmaX transported several divalent metals, including magnesium and zinc. Thus changing the middle residue can preserve magnesium permeability. These comparisons support divalent-metal transport but do not determine the metal preference of the GMS-containing KT2440 protein. [Dalmas et al.](https://pubmed.ncbi.nlm.nih.gov/24516146/) · [Snavely et al.](https://pubmed.ncbi.nlm.nih.gov/2670893/) · [CmaX transport study](https://pubmed.ncbi.nlm.nih.gov/34175341/)

The Borchert et al. matrix contains 332 PP_2955 growth-fitness scores. They range from −0.651 in set15IT077 (Tween 20) to +0.356 in set9IT022 (a dextrose fermentation time point). Neither extreme measures ion flux or establishes a transported metal. [Primary study](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Fitness matrix and metadata, revision f68ee00](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

Run `python compare_transporters.py proteins/ raw_data/` with Biopython. Supply UniSave flat files named by accession in the first directory and the two versioned Borchert CSV files in the second. The KT2440 PP_2955 record is read from its gene directory. The global alignments use BLOSUM62 and gap opening and extension scores of −10 and −0.5. [Q88LT4 v108](https://rest.uniprot.org/unisave/Q88LT4?versions=108&format=txt) · [Q88L50 v108](https://rest.uniprot.org/unisave/Q88L50?versions=108&format=txt) · [Q9WZ31 v152](https://rest.uniprot.org/unisave/Q9WZ31?versions=152&format=txt) · [P0A2R8 v116](https://rest.uniprot.org/unisave/P0A2R8?versions=116&format=txt) · [Q9ZIH2 v156](https://rest.uniprot.org/unisave/Q9ZIH2?versions=156&format=txt)
