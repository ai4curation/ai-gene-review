# Anopheles gambiae Obp70 (AGAP006368, Q7Q5L4)

## Identifying the sequence

Manoharan et al. list the mosquito locus, name and precursor length together in supplementary Table S1a, row 70: `AGAP006368    AgamOBP70      200`. The row assigns the historical PlusC class. Table S1b gives AgamOBP80 as the earlier name. The supplementary FASTA record headed `>AGAP006368 AgamOBP80` matches all 200 residues of the Q7Q5L4 precursor. The locus and sequence resolve the change in numbering. [PMID:23292137, Tables S1a and S1b](https://pmc-oa-opendata.s3.amazonaws.com/PMC3595023.1/supp_evs131_manoharan_suppl_tables_bis.pdf) · [PMID:23292137, supplementary FASTA](https://pmc-oa-opendata.s3.amazonaws.com/PMC3595023.1/supp_evs131_manoharan_fasta_files.txt) · [Q7Q5L4 sequence](Obp70-uniprot.txt)

He et al. subsequently reassigned the An. gambiae protein by phylogeny. “OBP70 and OBP71 earlier classified under Plus-C in An. gambiae are recognized as belonging to the group Obp59a of the Classic subfamily, and OBP69 earlier classified under Plus-C has been moved to the Atypical subfamily in this study.” The study identifies a sequence group. It does not report a ligand-binding experiment on Obp70. [PMID:26970073](https://pubmed.ncbi.nlm.nih.gov/26970073/)

Counting cysteines in the mature chain (residues 30–200) gives eight at precursor positions 36, 53, 105, 109, 152, 174, 183, 192. UniProt models disulfides 105–174 and 152–183 by similarity. The other four cysteines have no annotated pairing. This count does not independently diagnose the classic six-cysteine pattern. The reassignment rests on the comparative phylogeny. [Q7Q5L4 features and sequence](Obp70-uniprot.txt) · [PMID:26970073](https://pubmed.ncbi.nlm.nih.gov/26970073/)

NCBI Gene uses Obp73a for Gene ID 1276977 and lists Obp70 and AGAP006368 as aliases. Obp70 is also an alias of a different mosquito locus, AGAP007283. UniProt assigns Q7Q5L4 specifically to AGAP006368. [Gene 1276977](https://www.ncbi.nlm.nih.gov/gene/1276977) · [Gene 4397686](https://www.ncbi.nlm.nih.gov/gene/4397686) · [UniProt record](Obp70-uniprot.txt)

## Functional evidence from the fly clade

Sun et al. tested Drosophila Obp59a. “Here we find that humidity-detecting sensilla in the Drosophila antenna express and rely on a small protein, Obp59a. Mutants lacking this protein are defective in three hygrosensory behaviors, one operating over seconds, one over minutes, and one over hours.” Their odorant tests distinguish this phenotype from a general defect in odorant responses. “An Obp59a mutant was normal in response to both attractant and repellent odorants in behavioral tests.” These are behavioral results in the fly. Neither the comparative tree nor these assays identify a mosquito ligand or establish odorant transport or humidity sensing by Obp70. [PMID:30230472](https://pubmed.ncbi.nlm.nih.gov/30230472/)

## Evidence for the two GOA rows

The two signatures supporting GO:0005549 belong to the same electronic annotation. UniProt predicts secretion and a signal peptide at residues 1–29. These observations support the two annotated terms at their current specificity. The molecular activity and the exact extracellular compartment have yet to be measured for this protein.

- `InterPro:IPR006170 Pheromone/general odorant binding protein > GO:odorant binding ; GO:0005549`
- `InterPro:IPR036728 Pheromone/general odorant binding protein superfamily > GO:odorant binding ; GO:0005549`
- `UniProtKB-SubCell:SL-0243 Secreted > GO:extracellular region ; GO:0005576`

[InterPro2GO mappings](../../../rules/arba/_interpro2go.txt) · [UniProt location mapping, 6 July 2026](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

## Literature search and PAINT coverage

On 25 December 2026, a Europe PMC title/abstract search for AGAP006368, Q7Q5L4, AGAMI1_001793, EAA11535 or AgamOBP80 returned zero hits. Searching Obp70 or AgamOBP70 together with Anopheles returned the comparative study above. I checked the publications manually after the automated research providers were unavailable. The literature search found no direct ligand-binding measurement for Anopheles gambiae Q7Q5L4.

PANTHER 19.0 places Q7Q5L4 at PTN007684862 in PTHR21066:SF18, alongside Drosophila melanogaster Obp73a (Q7KUQ3, PTN008368324). The classic Obp59a group in He et al. and the release’s Obp73a-named subfamily describe different levels of classification. The 28 August 2026 PAINT ancestral annotation file has no rows on any node of PTHR21066. The fly Obp73a binding rows in QuickGO are electronic or inferred by similarity. Neither the tree nor the fly annotations supply an experimentally grounded binding gain for propagation to this mosquito leaf. [PANTHER release](https://data.pantherdb.org/ftp/downloads/TreeGrafter/) · [PAINT snapshot](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf) · [Fly Obp73a annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q7KUQ3)
