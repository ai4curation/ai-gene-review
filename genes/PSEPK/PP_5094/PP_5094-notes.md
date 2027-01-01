# PP_5094 (Q88CT6, PP_RS26550)

Native KT2440 total-proteome data identify Q88CT6 in three control samples. The published ribosome-footprint row maps the old and new locus tags. Both measurements establish expression. Neither measures cofactor occupancy. [Protein quantification and footprint sources](PP_5094-bioinformatics/RESULTS.md)

## Binding and biological process

The original GOA export has one molecular-function row. IPR011078 identifies the YggS family, UniRule UR000497488 calls for its MF_02087 signature, and TreeGrafter maps the protein to PTN004128245. The strongest functional evidence is the PLP-bound E. coli homolog. [source: PMID:36218140 "As noted above, the crystal structure of wild‐type (WT) YggS shows PLP covalently bound to a conserved Lys36 residue."] The [sequence comparison](PP_5094-bioinformatics/RESULTS.md) maps Lys36 to the same position in Q88CT6. The alanine-racemase-like domain in UniProt describes the fold. No specific catalytic reaction has been established for PP_5094.

E. coli yggS deletion perturbs vitamer levels. [source: PMID:26872910 "The E. coli yggS mutant accumulates the PLP precursor pyridoxine 5'-phosphate (PNP) and is sensitive to an excess of pyridoxine but not of pyridoxal."] The bacterial graft falls outside the family node that supports GO:0042816 in Unikonts. Protein-bound PLP transfer to a model acceptor in vitro leaves the native KT2440 client and reaction unresolved. The evidence supports describing homeostasis while leaving vitamin B6 metabolism, biosynthesis and delivery as separate annotation questions.

## Compartment and database checks

A QuickGO query on the E. coli comparator P67080 across all aspects returned two experimental cytosol annotations, from PMID:18304323 and PMID:15911532. The fractionation supplement identifies YggS under its earlier accession P52054. The compartment in KT2440 is inferred. The imported KT2440 binding row does not entail a compartment. No KT2440 GO-CAM index entry was found under Q88CT6 or PP_5094. The QuickGO is_a/part_of ancestors of GO:0005829 include GO:0005737. [Donor query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB%3AP67080) · [Cytosol ancestry](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0005829/ancestors?relations=is_a%2Cpart_of)

Literature searches used PP_5094, PP5094, PP_RS26550, Q88CT6, and YggS or PLPBP with KT2440. The direct native datasets identify the protein and its expression. The PLP-binding and model-client experiments cited here used E. coli YggS.
