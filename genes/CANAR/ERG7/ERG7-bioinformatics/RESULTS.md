# B8441 Erg7 orthology and TreeGrafter provenance

Biopython global pairwise alignment of the UniProt protein sequences, using BLOSUM62, gap opening −10 and extension −0.5, gives 498 identities across 728 paired residues between B8441 A0AAW0VBE3 and C. albicans Q04782. The comparison with S. cerevisiae P38604 gives 446 identities across 724 paired residues. Gap columns are excluded. The respective sequence lengths are 737, 728 and 731 residues.

The B8441 GOA rows use PTN001288336 as a TreeGrafter reference. PANTHER release 19.0 places that reference within the fungal Erg7 lineage, with three leaves including the experimentally studied C. albicans enzyme Q04782. The lanosterol synthase and lipid droplet IBDs lie at PTN000792579; the ergosterol process IBD lies at PTN001288334. The reference leaves and root-to-graft path below come from the PTHR11764 release tree. The B8441 query is not itself one of these leaves.

From the repository root, run the script with Biopython (results checked with 1.85) and the local PANTHER 19.0 release index. It reads the three checked-in UniProt records, reports their lengths and the first optimal global alignment to each donor, and prints the following lineage and descendant leaves. The corresponding ancestral annotations are in [the family PAINT table](../../../../interpro/panther/PTHR11764/PTHR11764-paint.tsv).

```sh
PYTHONPATH=src python genes/CANAR/ERG7/ERG7-bioinformatics/compare_erg7.py \
  --panther-db /path/to/PANTHER19.0.sqlite
```

```
AN0 PTN000205325 LUCA SPECIATION
AN1 PTN000205326 Archaea-Eukaryota SPECIATION
AN2 PTN002622388  DUPLICATION
AN3 PTN000792578 Eukaryota SPECIATION
AN4 PTN000792579 Unikonts SPECIATION
AN5 PTN001288327 Opisthokonts SPECIATION
AN59 PTN001288333 Fungi SPECIATION
AN60 PTN001288334 Dikarya SPECIATION
AN61 PTN000792592 Ascomycota SPECIATION
AN62 PTN000792593 Pezizomycotina-Saccharomycotina SPECIATION
AN63 PTN001288335 Saccharomycetales SPECIATION
AN64 PTN001288336 Saccharomycetaceae-Candida SPECIATION
leaves
PTN000792595 YEAST|SGD=S000001114|UniProtKB=P38604
PTN000792596 EREGS|EnsemblGenome=AGOS_AGR351W|UniProtKB=Q74Z55
PTN001368788 CANAL|CGD=CAL0000184383|UniProtKB=Q04782

```
