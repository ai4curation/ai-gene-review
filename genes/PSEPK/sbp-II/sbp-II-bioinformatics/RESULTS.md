# Sulfate-pocket comparison of Sbp-I and Sbp-II

Run `python map_contacts.py` from this directory with Biopython installed. The script retrieves the deposited 1SBP PDB file and checks its SHA-256 hash. To use a local copy, pass `--pdb 1SBP.pdb`. Chain A residue numbers refer to the resolved Salmonella protein. KT2440 residue numbers refer to the UniProt precursors.

The script selects protein residues with a nitrogen or oxygen within 3.5 Å of a sulfate oxygen in residue SO4 A311. This is a distance criterion. It does not assign an individual hydrogen bond to each residue. It maps those positions by global alignment of the resolved chain sequence to each receptor using BLOSUM62, gap opening −10 and extension −0.5. Pflugrath and Quiocho describe the hydrogen bonds, including the tryptophan indole donor. [1SBP coordinates](https://www.rcsb.org/structure/1SBP) · [Pflugrath and Quiocho](https://pubmed.ncbi.nlm.nih.gov/3288756/)

| KT2440 receptor | Asp11 | Ser45 | Ser130 | Gly131 | Gly132 | Ala173 | Trp192 |
|---|---|---|---|---|---|---|---|
| sbp-I | D11 → D32 | S45 → S66 | S130 → S152 | G131 → G153 | G132 → N154 | A173 → G194 | W192 → F213 |
| sbp-II | D11 → D40 | S45 → S75 | S130 → S161 | G131 → G162 | G132 → G163 | A173 → A203 | W192 → W222 |

Sbp-II preserves all seven reference residues, including Trp192 at Trp222. Sbp-I preserves four of seven and has Phe213 at the position of Trp192. Phenylalanine lacks the indole NH that donates a hydrogen bond to sulfate in 1SBP. These comparisons support sulfate binding more strongly for Sbp-II. They do not identify a preferred oxyanion for Sbp-I.

Only Sbp-II has the PROSITE PS00757 and InterPro IPR034408 sulfate/thiosulfate binding-site signatures. Both KT2440 records have CDD cd01005 and NCBIfam NF008106. These shared CysP-family assignments cannot distinguish the preferred ligand of either paralog.
