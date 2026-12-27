# Contacts and family placements of human uL24m

Run the following from this directory in the repository environment. The PANTHER script uses the release 19.0 reference tree, alignment and sequences. The structural script retrieves the deposited mmCIF files and reports compressed-file hashes. It uses author chain IDs, model 1, primary alternate locations and non-hydrogen atoms. Residue-pair counts use a 4 Å cutoff.

```sh
python chains.py > chains.tsv
python structure.py > structure.tsv
python family.py > family.tsv
python records.py > records.tsv
python participants.py > participants.tsv
curl -fL https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx -o /tmp/mrpl24-mitocop.xlsx
python mitocop.py /tmp/mrpl24-mitocop.xlsx > mitocop.tsv
```

PDBe identifies author chain A as 16S ribosomal RNA in 3J7Y (entity 1), 7QI4 (entity 35) and 6ZM5 (entity 1). In all three residue listings, author A1805 maps to adenine 135 of that RNA polymer. This position matches nucleotide 1805 of the human mitochondrial reference genome, the 135th nucleotide of its 1,559-nucleotide MT-RNR2 feature (1671–3229, one-based inclusive). The three deposited polymer sequences contain 1,559, 1,558 and 1,561 nucleotides, respectively. For other residues, use the numbering map for the deposit. The structure script reads the ligand name and author chain from the PDBe extract before measuring contacts. [PDBe chain and residue mappings](chains.tsv) · [NC_012920.1, MT-RNR2](https://www.ncbi.nlm.nih.gov/nuccore/NC_012920.1?from=1671&to=3229)

| Human structure | uL24m–16S residue pairs | Ser111 OG–A1805 OP2 | Nearest Leu91–16S distance |
| --- | ---: | ---: | ---: |
| 3J7Y | 34 | 2.68 Å | 9.36 Å |
| 7QI4 | 37 | 2.60 Å | 9.13 Å |
| 6ZM5 | 38 | 2.61 Å | 9.16 Å |

In 6ZM5, uL24m and OXA1L have 28 contacting residue pairs. The closest modeled atoms are the backbone oxygen of uL24m Phe137 and nitrogen of OXA1L Phe401 at 2.80 Å. Leu91 lies 12.18 Å from the nearest OXA1L atom. These distances separate the observed docking interface from the site of the patient substitution.

The PAINT mitochondrial gain lies above both native Chlamydomonas paralogs. The 57-leaf branch PTN008543930 contains the chloroplast chain from 9TVU and excludes the mitochondrial chain from 7PKT. The same split places Arabidopsis SVR8 and spinach chloroplast uL24 inside the branch and Q9LT09, the sequence used to model the cauliflower mitoribosomal chain in 6XYW, outside. The two rice proteins excluded by the separate IRD share 158 of 159 residues. Native localization remains unresolved for these copies.

The tables also trace the 13 Reactome events through the 39S complex to human Q96A35, identify group 8970 in MitoCoP Table S1, and match the historical partial coding sequence and two RefSeq products to the canonical sequence. The TrypTag database gives different calls for the two tagged forms of the kinetoplastid seed. The gene and family reviews retain each call with its tag orientation.

## Subfamily classifications

`python classifications.py > classifications.tsv` compares PANTHER 19.0 organism sequence classifications with the UniProt cross-references for the same accessions. An optional `--cache-dir` reuses downloaded PANTHER organism files. The family table gives each leaf's placement and the most recent common ancestor of each set of subfamily leaves. For SF9, SF10, SF12 and SF14, every descendant of that ancestor bears the same subfamily label. Those four clades can therefore be identified by PTN even when the protein databases differ in the detail of their classifications.

A0A078IVM9 is assigned to PTHR12903:SF10 in the release-19 canola sequence file. UniProt lists PTHR33443:SF30 for the same accession and reports the uL24 KOW domain. The classification discrepancy concerns the whole protein. Neither record establishes that the protein is incorporated into an organellar ribosome.
