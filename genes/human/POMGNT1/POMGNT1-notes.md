# Human POMGNT1

## Reaction and glycan recognition

Zhang et al. identified the β1,2 GlcNAc–mannose product by proton NMR and found that an O-mannosylated peptide was a better acceptor than the tested model oligosaccharides. GO:0047223 instead specifies β1,3 addition to a terminal galactose. OLS searches by RHEA:54128, O-mannosyl acceptor and β1,2 linkage found no exact GO term for the protein-O-mannose reaction. GO:0003827 and GO:0008455 specify mannose linked to another mannose in their acceptors. [source: PMID:11742540 "GnT I.2 is specific for alpha-linked terminal Man"] [Primary enzyme study](https://pubmed.ncbi.nlm.nih.gov/11742540/) · [Rhea reaction](https://www.rhea-db.org/rhea/54128)

The modified residue at the reducing end determines which O-glycosylation process applies. GlcNAc transfer by POMGNT1 elongates O-mannose. The distal GalNAc on core M3 belongs to a glycan anchored through mannose. The stem binds β-GlcNAc-bearing O-mannosyl glycans. The proposed recruitment of fukutin is a model for that observation. Fukutin association and Golgi localization were independently measured by Xiong et al. [source: PMID:27493216 "the stem domain recognizes the β-linked GlcNAc of O-mannosyl glycan"] [source: PMID:17034757 "fukutin co-localizes with POMGnT1 in the Golgi apparatus."] [Human enzyme and disease](https://pubmed.ncbi.nlm.nih.gov/11709191/) · [Structural study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4995984/) · [Fukutin study](https://pubmed.ncbi.nlm.nih.gov/17034757/)

POMGNT1 structure 5GGI contains direct Mn(II) contacts from Asp395 and His500. Selected fields from the deposited mmCIF metal coordination records follow, using the authors’ chain A residue numbers. [PDB 5GGI](https://www.rcsb.org/structure/5GGI) · [Deposited coordinates](https://files.rcsb.org/view/5GGI.cif)

| Structure and protein | Protein atom | Metal | Distance (Å) |
| --- | --- | --- | --- |
| 5GGI human POMGNT1 | Asp395 OD2 | Mn(II) | 2.057 |
| 5GGI human POMGNT1 | His500 NE2 | Mn(II) | 2.370 |

The matching condition in ARBA00027289 is FunFam 3.90.550.10:FF:000038, the protein O-linked-mannose beta-1,2-N-acetylglucosaminyltransferase 1 family. Other branches of this rule recognize different O-glycosylation families. The matched family identifies the mannose acceptor in this human annotation. [UniProt rule](https://rest.uniprot.org/arba/ARBA00027289.json) · [Human signature](https://www.uniprot.org/uniprotkb/Q8WZA1/entry)

## Acceptor specificity in the variant studies

Xu et al. measured transfer to peptide-linked mannose. Wang et al. used a methyl mannoside in the phosphatase-coupled assay for Leu120Arg. Only the first assay tests the peptide-linked acceptor in the proposed molecular function. [source: PMID:26908613 "GlcNAc transferred to an O-mannosyl peptide"] [Xu et al., activity assay](https://pmc.ncbi.nlm.nih.gov/articles/PMC4805308/) · [Wang et al., pp. 3602–3604 and Figure 5 (PDF)](https://pdfs.semanticscholar.org/8d27/6d024d1be718568eb2aefde532738aa9e0b8.pdf)

## Family evidence

The PANTHER 19.0 tree assigns three invertebrate sequences to SF2. Accession-specific InterPro features retain a glycosyltransferase family 13 signature in all three. Family membership alone does not identify the physiological acceptor or establish the Golgi location of these proteins.

| UniProt accession | PANTHER subfamily | Organism | Selected InterPro signatures |
| --- | --- | --- | --- |
| A0A9J7L8C0 | PTHR46396:SF2 | Branchiostoma floridae | IPR004139, IPR039477, IPR052463 |
| A0A9J7L8Q2 | PTHR46396:SF2 | Branchiostoma floridae | IPR004139, IPR052463 |
| A0A7M7PTJ3 | PTHR46396:SF2 | Strongylocentrotus purpuratus | IPR004139, IPR039477, IPR052463 |
| A9V097 | PTHR46396:SF1 | Monosiga brevicollis | IPR004139, IPR039477, IPR052463 |

[First lancelet sequence](https://www.uniprot.org/uniprotkb/A0A9J7L8C0/entry) · [Second lancelet sequence](https://www.uniprot.org/uniprotkb/A0A9J7L8Q2/entry) · [Sea urchin sequence](https://www.uniprot.org/uniprotkb/A0A7M7PTJ3/entry) · [Choanoflagellate sequence](https://www.uniprot.org/uniprotkb/A9V097/entry)

The primary literature, structural coordinates, Reactome events and PANTHER tree were examined manually. The Perplexity research provider was unavailable. The two fukutin interaction records in the GOA download have separate assigning groups, IntAct and UniProt, with the same PMID and partner.

QuickGO record Q8WZA1!417634834 (IntAct) includes alternative occurs_in extensions for GO:0005783 and GO:0005794. Record Q8WZA1!417634833 (UniProt) has no extension. The local GOA TSV omits the extension column. Both targets are recorded on the IntAct entry with their alternative contexts stated in its reason. [QuickGO annotation source](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q8WZA1&reference=PMID%3A17034757)
