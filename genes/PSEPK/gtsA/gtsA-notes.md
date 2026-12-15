# gtsA evidence notes

## 2026-12-14

GtsA shares 294 identical residues across 421 aligned residue pairs with the periplasmic CSV86 glucose-binding protein H7BRJ8, whose glucose-bound structure is PDB 5DVI. The full-length alignment spans 428 columns. Pandey and colleagues crystallized the CSV86 protein with glucose and measured glucose binding in that strain. The KT2440 inference combines homology, the GtsA export signal and the substrate assigned to PP_1015–PP_1018. [PDB 5DVI](https://www.rcsb.org/structure/5DVI) · [Pandey et al., 2016](https://pubmed.ncbi.nlm.nih.gov/26861882/)

I checked KT2440 glucose transport studies and searched for a purified KT2440 GtsA ligand assay. The strain-specific papers assign glucose to the transporter as a whole. Ligand affinity and a contribution from mannose remain unresolved for GtsA. [Del Castillo et al., 2007](https://pubmed.ncbi.nlm.nih.gov/17483213/)

For the sequence comparison, I used the KT2440 precursor from the local UniProt record and the full-length UniProt sequence of the named PDB chain A homolog. Biopython PairwiseAligner used a global BLOSUM62 alignment with gap-open score −10 and gap-extension score −0.5. The counts above specify exact matches and positions occupied in both proteins.

GtsABCD supplies cytoplasmic glucose to the phosphorylative route described in the [Entner–Doudoroff module](../../../modules/entner_doudoroff_and_gluconeogenesis.yaml). That module starts this route with glucokinase.

Automated deep research was unavailable in this runtime. I checked the primary literature and sequence records directly. The FEBA lookup returned no accessible data source.

QuickGO returns a direct part_of edge from GO:0030288 (outer membrane-bounded periplasmic space) to GO:0030313 (cell envelope). [QuickGO relationship path](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0030288/paths/GO:0030313?relations=is_a,part_of)

[Reproducible sequence and topology results](../oprB-I/oprB-I-bioinformatics/RESULTS.md)
