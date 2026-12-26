# PP_3624 localization and substrate evidence

## Architecture and genomic context

The Q88GU3 precursor has 262 residues. SignalP places the cleavage site after residue 24. The mature chain starts with aspartate and the SMART solute-binding domain spans residues 30–257, leaving five residues after the domain. The record lists a periplasmic binding protein-like fold and no additional catalytic domain or transmembrane segment in the mature chain. Together these observations support a soluble periplasmic protein. [KT2440 Q88GU3](https://www.uniprot.org/uniprotkb/Q88GU3/entry)

The family name PTHR35936 comes from MltF. In the P. aeruginosa MltF structure the N-terminal binding module and the C-terminal transglycosylase module are separate. PP_3624 has only the binding module architecture. PANTHER subfamily SF6 and KEGG K02030 suggest an amino acid receptor. The flanking genes encode the AdhB cytochrome subunit (PP_3623) and a LysE-family transporter (PP_3625). Neither identifies a cognate ABC importer. [MltF structure](https://pmc.ncbi.nlm.nih.gov/articles/PMC5494840/) · [PP_3623](https://www.kegg.jp/entry/ppu:PP_3623) · [PP_3624](https://www.kegg.jp/entry/ppu:PP_3624) · [PP_3625](https://www.kegg.jp/entry/ppu:PP_3625)

## The original localization row

The matching ARBA00027128 branch requires IPR001638, PTHR35936 and the Pseudomonadati taxon. It returns GO:0005576. The branch contains no condition distinguishing the periplasm from other extracellular locations. QuickGO includes GO:0005576 among the is_a/part_of ancestors of GO:0030288. This makes the source term a broad consequence of the proposed periplasmic location. [UniProt ARBA rule](https://rest.uniprot.org/arba/ARBA00027128?format=json) · [QuickGO ancestry](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0030288/ancestors?relations=is_a,part_of)

## Native fitness data

Borchert et al. compiled pooled insertion-mutant growth measurements for KT2440. PP_3624 has scores in all 332 samples. The lowest score is −0.439 on benzoic acid (set12IT055) and the highest is +0.420 on Tween 20 (set15IT063). These are the extremes of the measured scores. The data provide no discriminating ligand phenotype or evidence of a physical transport partner. [Primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10949508/) · [Fitness matrix and sample metadata at the analyzed revision](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

Run `python check_evidence.py /path/to/raw_data` with the two CSV files from the linked revision. The script checks the live ARBA condition and GO ancestry, joins the source matrix to its sample metadata by experiment name, and prints the number and extremes of the reported scores.
