# DRC9 source records

[UniProt location SL-0086](https://rest.uniprot.org/locations/SL-0086)

SL-0086 | Cytoplasm | GO:0005737 | cytoplasm

[UniProt location SL-0090](https://rest.uniprot.org/locations/SL-0090)

SL-0090 | Cytoskeleton | GO:0005856 | cytoskeleton

[UniProt location SL-0066](https://rest.uniprot.org/locations/SL-0066)

SL-0066 | Cilium | GO:0005929 | cilium

[UniProt location SL-0117](https://rest.uniprot.org/locations/SL-0117)

SL-0117 | Flagellum | GO:0031514 | motile cilium

[PDBe entities for 8J07](https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/8j07) and [chain mapping](https://www.ebi.ac.uk/pdbe/api/mappings/best_structures/Q9H095).

8J07 | Homo sapiens | Dynein regulatory complex protein 9 | Q9H095 | author chain 9 | 1–443

[PDBe entities for 4M1L](https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/4m1l) and [chain mapping](https://www.ebi.ac.uk/pdbe/api/mappings/best_structures/Q9H095).

4M1L | Homo sapiens | Dynein regulatory complex protein 9 | Q9H095 | author chain B | 376–435 | Calmodulin-1 (chain A)

[PDBe entities for 4LZX](https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/4lzx) and [chain mapping](https://www.ebi.ac.uk/pdbe/api/mappings/best_structures/Q9H095).

4LZX | Homo sapiens | Dynein regulatory complex protein 9 | Q9H095 | author chain B | 389–423 | Calmodulin-1 (chain A)

[Human Protein Atlas, IQCG, HPA042787](https://www.proteinatlas.org/ENSG00000114473.xml). The selected image description reads:

Immunofluorescent staining of human cell line U2OS shows localization to cytosol and actin filaments.

[NHLBI Urinary Exosome Protein Database](https://esbl.nhlbi.nih.gov/UrinaryExosomes/). Protein name, gene name, peptide count, RefSeq, GO component, process and function categories, and reference number. Reference 2 is Gonzales et al. (PMID:19056867).

IQ motif containing G | IQCG | 1 | NP_115639 | not classified | not classified | not classified | 2

[HPA v25 subcellular location dataset](../../../projects/HUMAN_PROTEIN_ATLAS/data/subcellular_location.tsv). Row in the original column order (reliability, main locations and grades follow the identifiers).

ENSG00000114473 | IQCG | Approved | Actin filaments;Cytosol |  |  |  | Cytosol |  | Actin filaments |  |  |  | Actin filaments (GO:0015629);Cytosol (GO:0005829)

Walton et al. (PMID:37258679), deposited 8J07 human coordinates. Download the [mmCIF file](https://files.rcsb.org/download/8J07.cif.gz) and run `uv run python genes/human/DRC9/DRC9-bioinformatics/iq_contacts.py 8J07.cif.gz` from the repository root with the project’s Biopython and SciPy dependencies. The script reads the deposited entity descriptions and their chain mappings, then counts contacts between the canonical DRC9 IQ region and each modeled DRC8 or CALM1 chain. Each pair has one C-alpha from each chain within 8 Å.

8J07 | DRC9 GF 393–422 | DRC8 E | 49 C-alpha pairs within 8 Å

8J07 | DRC9 GF 393–422 | DRC8 F | 0 C-alpha pairs within 8 Å

8J07 | DRC9 GF 393–422 | DRC8 G | 0 C-alpha pairs within 8 Å

8J07 | DRC9 GF 393–422 | DRC8 PE | 0 C-alpha pairs within 8 Å

8J07 | DRC9 GF 393–422 | CALM1 HBA | 0 C-alpha pairs within 8 Å
