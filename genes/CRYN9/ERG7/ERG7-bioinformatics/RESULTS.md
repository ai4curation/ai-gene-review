# H99 oxidosqualene cyclase evidence

UniProtKB J9VKM6 has 738 residues. Global pairwise alignments against C. albicans Erg7 Q04782 and S. cerevisiae Erg7 P38604 used the UniProt sequences, Biopython PairwiseAligner, BLOSUM62, gap opening −10 and extension −0.5. J9VKM6 and Q04782 share 306 identities in 702 paired positions. J9VKM6 and P38604 share 305 identities in 701 paired positions. Gap columns are excluded. J9VKM6 carries DCTAE at residues 472–476, consistent with an oxidosqualene cyclase. The motif alone does not identify the cyclization product.

The PANTHER 19.0 PTHR11764 reference tree places PTN001288346 at a single leaf, CND02520/Q5KIL6 in the JEC21 reference (CRYNJ). The H99 row is a graft to that reference leaf. Direct fungal lanosterol cyclase biochemistry comes from a different species, C. albicans. The ancestral lanosterol synthase and lipid droplet IBDs are at PTN000792579, and the ergosterol pathway IBD is at PTN001288334. From the repository root, run `uv run python genes/CRYN9/ERG7/ERG7-bioinformatics/verify_erg7.py --db PATH_TO_PANTHER19_SQLITE`. The script reads all three UniProt records, follows the reference tree from its root to the graft leaf, and queries the two UniProt ARBA rules listed below.

```
AN0 PTN000205325 LUCA SPECIATION
AN1 PTN000205326 Archaea-Eukaryota SPECIATION
AN2 PTN002622388  DUPLICATION
AN3 PTN000792578 Eukaryota SPECIATION
AN4 PTN000792579 Unikonts SPECIATION
AN5 PTN001288327 Opisthokonts SPECIATION
AN59 PTN001288333 Fungi SPECIATION
AN60 PTN001288334 Dikarya SPECIATION
AN88 PTN001288345 Basidiomycota SPECIATION
AN89 PTN001288346  LEAF
leaves
PTN001288346 CRYNJ|EnsemblGenome=CND02520|UniProtKB=Q5KIL6

```

## ARBA mapping scope

[ARBA00028726](https://rest.uniprot.org/arba/ARBA00028726.json) maps FunFam 1.50.10.20:FF:000003 to GO:0006694 in a matching condition set. [ARBA00092559](https://rest.uniprot.org/arba/ARBA00092559.json) maps the same FunFam in Fungi to GO:1902653. J9VKM6 carries this FunFam and belongs to Fungi. Neither matching condition set distinguishes an ergosterol pathway from other steroid- or alcohol-producing routes. These are descriptions of the checked rule inputs and outputs, not additional experimental evidence.
