# MRPS27 structural contacts, family alignment and evidence records

From the repository root, use the project Python environment, the local PANTHER 19.0 release database and network access for the public source records.

```bash
repo=$(pwd)
cd genes/human/MRPS27/MRPS27-bioinformatics
python family.py "$repo/.cache/panther_release/PANTHER19.0.sqlite" > family.txt
python structure.py > structure.txt
for dataset in depositions tables mappings participants intact location; do
    python records.py "$dataset" > "$dataset.tsv"
done
```

**Structural contacts.** PDBe maps canonical human Q92552 to author chain AV in model 1 of 3J9M. The calculation uses polymer heavy atoms and the blank or A alternate conformer. The nearest contacts with 12S rRNA at Tyr103 and Arg392 measure 3.04 and 2.73 Å. The closest modeled mS27 atom is 2.87 Å from mS40, 2.75 Å from mS34, 24.68 Å from uS15m and 9.83 Å from MRPL19 (author chain Q, bL19m). These are model distances, with no implied measurement precision for chemical bond lengths. The uncompressed coordinate file had SHA-256 `40247a658d68a4c6100420bf020e87da04ec402c8904dff66a19c1a5e883b93f`. [Human 3J9M](https://www.rcsb.org/structure/3J9M) · [PMID:25838379](https://pubmed.ncbi.nlm.nih.gov/25838379/)

**Family alignment.** All 30 reference sequences in PTHR21393 belong to SF0. The two branches at the root contain 21 and nine leaves. Mapping full-length human positions onto the release alignment gives Y103 in column 106 (19 Tyr) and R392 in column 365 (22 Arg). Neither column contains gaps. The counts describe the sequences sampled in the PANTHER 19.0 reference alignment.

**Experimental tables.** The MitoCoP supplement lists Q92552 as the leading accession of group 8784 and also includes Q92552-2. The Drosophila muscle matrix supplement lists CG4882 in row 109 of ALL Hits. Worksheet rows are one-based and include headers. Protein identification in a matrix fraction alone cannot resolve ribosomal subunit membership. [MitoCoP, PMID:34800366](https://pubmed.ncbi.nlm.nih.gov/34800366/) · [Fly matrix study, PMID:26362788](https://pubmed.ncbi.nlm.nih.gov/26362788/)

**Database records.** The deposition table identifies the human and bovine chains. The mapping and location tables contain the matching ARBA rule conditions, HPA observations, bovine and fly QuickGO evidence and the UniProt external2go mappings. The Reactome paths follow event participants through the 28S subunit to the MRPS27 entity. IntAct output identifies records by the PMID and partner in each GOA row. Eleven of twelve protein-binding rows have matches in this extraction. For the remaining row the primary MIEF1-MP paper reports immunoprecipitation using an MRPS27 antibody in Figure 4C. [PMID:30215512](https://pubmed.ncbi.nlm.nih.gov/30215512/)

The QuickGO lookup by PMID:28714366 returned two rows for Q92552. The accession-filtered lookup returned zero for MRPS23 (Q9Y3D9). The FlyBase cross-reference associates O77477 with FBgn0025336 and CG4882. [QuickGO by paper](https://www.ebi.ac.uk/QuickGO/annotations?reference=PMID%3A28714366) · [FlyBase CG4882](https://flybase.org/reports/FBgn0025336.html)
