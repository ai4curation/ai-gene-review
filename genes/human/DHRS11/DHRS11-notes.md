# DHRS11

## Steroid chemistry

Endo et al. measured NADPH-dependent reduction by recombinant human DHRS11. The position reduced depended on the substrate. Estrone and several C19 steroids yielded 17β-hydroxy products, whereas 5β-steroids, some pregnenes and bile acids yielded 3β-hydroxy products. The measured estrone Km was 0.7 μM. Reduction of small dicarbonyls and alicyclic ketones in the same screen establishes additional in vitro activities. The study did not establish their physiological flux. [Endo et al., PMID:26920053](https://pubmed.ncbi.nlm.nih.gov/26920053/)

Purified DHRS11 and AKR1C3 both reduced the C17 ketone of 11-oxygenated androgen precursors. Product identification distinguished this reaction from the predominantly 3α reduction by AKR1C2 and AKR1C4. Human Val200Leu changed which position was attacked on 5α-androstanes. The 3β activity of native DHRS11 on *other substrates* is compatible with this result. [Endo et al., PMID:31926269](https://pubmed.ncbi.nlm.nih.gov/31926269/)

In C4-2 prostate cancer cells, two independent siRNAs each reduced DHRS11 mRNA by about 80%. Silencing blunted the PSA, nuclear androgen receptor and Ki67 responses to Adione and 11KAdione. Section 2.2 and Figure 3 use these signaling readouts to assign DHRS11 a role in DHT and 11KDHT synthesis in this cell model. The experiment did not directly measure steroid flux. In the separate KC-A inhibitor arm, the compound also lowered androgen receptor levels, which complicates interpretation of the drug response. [Kudo et al., section 2.2 and Figure 3, PMID:36430833](https://doi.org/10.3390/ijms232214356)

ARBA00028442 assigns GO:0016616. OLS places this class among the ancestors of GO:0072582. The Rhea reactions for 3β and 17β hydroxysteroids can be written in the oxidative direction. NADPH-dependent ketone reduction was observed in the substrate assays. [ARBA rule](https://rest.uniprot.org/arba/ARBA00028442.json) · [GO:0072582 ancestry](https://www.ebi.ac.uk/QuickGO/term/GO:0072582)

## Localization

The Human Protein Atlas reports gastrointestinal immunoreactivity consistent with a secreted pool. Its HPA041226 immunofluorescence data place DHRS11 in the cytosol of A-431, U-251MG and U2OS cells and additionally in the Golgi of A-431 cells. These observations establish cellular localization without identifying the compartment of steroid turnover or the isoform responsible for tissue staining. [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000278535-DHRS11/subcellular)

UniProt predicts a signal peptide at residues 1–30 and a mature chain beginning at 31. In the deposited NADP-bound structure, chain A retains residues 18–23. Ser20 Oγ is 2.79 Å from NADP O3B, and the Ile23 backbone N is 2.84 Å from NADP O2N (PDB ligand NAP). Cleavage after 30 would remove both contacts. The record therefore needs independent evidence of native cleavage and secretion before the extracellular term can be assigned to the active enzyme. [PDB 1XG5](https://www.rcsb.org/structure/1XG5) · [UniProt Q6UWP2](https://www.uniprot.org/uniprotkb/Q6UWP2/entry)

## Family evidence

PANTHER release 19.0 contains 87 leaves from 41 species in PTHR43115:SF4. PTN002454816 is the root. Its Archaea-Eukaryota and Eubacteria daughters contain 75 and 12 reference sequences, respectively. Human Q6UWP2 is leaf PTN002534589. The InterPro member inventory also includes the assayed Aedes farnesol dehydrogenase D2WKD9, which has no leaf in the sampled release tree. The release IBD file contains no gain or loss records at this family's node IDs. [PANTHER family](https://www.ebi.ac.uk/interpro/entry/panther/PTHR43115/) · [PANTHER release](https://data.pantherdb.org/ftp/panther_library/19.0/)

I mapped positions in the canonical 260-residue human sequence onto the release alignment. Human Tyr166 and Lys170 occupy columns 158 and 162 (one-based). The Tyr/Lys pair is present in 85 of 87 aligned rows. A0A9J7MZT3 and F6RSS5 have gaps at both positions, so their ligand-site chemistry remains unresolved. Human Thr163 and Val200 occupy columns 155 and 192. Only five leaves retain the human Thr/Val combination. Mouse Q3U0B3 has Ile/Leu, and Listeria P25145 has Gly/Ala. These comparisons identify variation at positions implicated by human mutagenesis. They do not assign a particular substrate to a sequence. [Human mutagenesis, PMID:31926269](https://pubmed.ncbi.nlm.nih.gov/31926269/)

Rabbit heart DHRS11 and human DHRS11 both reduce hydroxysteroid precursors, with a broader carbonyl-substrate range for the rabbit protein. The Aedes enzyme oxidizes farnesol to farnesal. These measurements justify annotating individual proteins more specifically than the single SF4 designation allows. [Rabbit enzyme, PMID:30926317](https://pubmed.ncbi.nlm.nih.gov/30926317/) · [Aedes enzyme, PMID:19940247](https://pubmed.ncbi.nlm.nih.gov/19940247/)

Falcon and its Perplexity fallback were unavailable. These notes use the primary studies, the structure and localization records, and the release alignment.
