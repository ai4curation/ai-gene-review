# Human mS25 contacts and family placement

In the human mitoribosome, mS25 is chain AT in 3J9M and 7QI4. The models place its Lys162 side chain 2.63 and 2.94 Å from the same 12S G857 phosphate oxygen, respectively. The two structures contain 31 and 33 mS25–12S residue pairs within 4 Å. In 7QI4, Cys139, Cys141 and Cys149 of mS25 and Cys26 of bS16m approach the two irons of FES 201 at 2.30–2.31 Å. [Measurements and coordinate checksums](structure.txt) · [3J9M](https://www.rcsb.org/structure/3J9M) · [7QI4](https://www.rcsb.org/structure/7QI4)

The PANTHER 19.0 alignment contains 44 reference sequences. Thirty-four retain cysteine at all three positions corresponding to the human mS25 ligands. The paired animal proteins A7S159 and B3RUH1 retain all three cysteines and Lys162. A7SU42 and B3RUH0 are gapped at those four positions. The paralog assignment comes from the primary phylogeny and Supplementary Figure S9E. Sequence conservation alone leaves cluster occupancy open. [Reference alignment measurements](family.txt) · [Valach et al., PMID:32886790](https://pubmed.ncbi.nlm.nih.gov/32886790/)

Each of the eleven annotated Reactome events connects to the human 28S subunit and its MRPS25 constituent P82663. [Participant paths](participants.tsv)

## Reproduction

Run from the repository root with the project Python environment. The family calculation reads the PANTHER 19.0 release through the repository's PantherRelease interface. The other scripts retrieve the deposited records and analyze them in memory.

```bash
b=genes/human/MRPS25/MRPS25-bioinformatics
python "$b/structure.py" > "$b/structure.txt"
python "$b/family.py" > "$b/family.txt"
python "$b/sources.py" > "$b/sources.tsv"
python "$b/participants.py" > "$b/participants.tsv"
```

The coordinate analysis uses model 1, the primary atom position or conformer A, and author chain and residue numbering. It resolves the 12S polymer from its mmCIF entity description and type, then reads its author chain identifier before selecting RNA atoms. It counts distinct residue pairs within 4 Å between mS25 and canonical 12S nucleotides, then tests all protein cysteine sulfur atoms within 3 Å of either iron in the mS25-associated cluster. The PANTHER calculation embeds the human sequence in its reference alignment before mapping each position. The source script retrieves both GO mapping files, the Human Protein Atlas record, MitoCoP Table S1, PDBe chain assignments, the placozoan accession cross-references, and QuickGO propagation records. The Reactome script checks each successive parent–child link against the Content Service. [Database and supplement records](sources.tsv)
