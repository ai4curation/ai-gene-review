# DRC7 evidence records

UniProt controlled subcellular locations. The four fields are the accession, location name, GO cross-reference and GO name. [SL-0304](https://rest.uniprot.org/locations/SL-0304) · [SL-0117](https://rest.uniprot.org/locations/SL-0117)

SL-0304 | Cilium axoneme | GO:0005930 | axoneme

SL-0117 | Flagellum | GO:0031514 | motile cilium

Walton et al. (PMID:37258679) deposited this human respiratory model. [PDBe entities](https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/8j07) · [Q8IY82 mapping](https://www.ebi.ac.uk/pdbe/api/mappings/best_structures/Q8IY82)

8J07 | Homo sapiens | Dynein regulatory complex subunit 7 | Q8IY82 | entity 35 | author chain 7 | label chain FE

C-alpha neighbors of DRC7 among the four DRC1, DRC2 and DRC4 scaffold chains. Run `python genes/human/DRC7/DRC7-bioinformatics/contacts.py 8J07.cif.gz` on the [deposited coordinates](https://files.rcsb.org/download/8J07.cif.gz). Distances describe modeled proximity.

8J07 | DRC7 FE | DRC1 B | 0 DRC7 residues | 0 C-alpha pairs within 8 angstrom
8J07 | DRC7 FE | DRC2 EA | 0 DRC7 residues | 0 C-alpha pairs within 8 angstrom
8J07 | DRC7 FE | DRC4 A | 7 DRC7 residues | 12 C-alpha pairs within 8 angstrom
8J07 | DRC7 FE | DRC4 ZB | 10 DRC7 residues | 24 C-alpha pairs within 8 angstrom

Binary interaction experiments. Fields are the two accessions, detection method, publication and interaction identifier, projected from columns 1, 2, 7, 9 and 14 of [IntAct MITAB](https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/identifier:Q8IY82?format=tab25). One validated two-hybrid record per tested partner.

uniprotkb:Q9NS73-5 | uniprotkb:Q8IY82 | psi-mi:"MI:1356"(validated two hybrid) | imex:IM-23318|pubmed:25416956 | intact:EBI-10622462|imex:IM-23318-42356

uniprotkb:Q5JST6 | uniprotkb:Q8IY82 | psi-mi:"MI:1356"(validated two hybrid) | pubmed:32296183|imex:IM-25472 | intact:EBI-24353805|imex:IM-25472-117937

uniprotkb:P27797 | uniprotkb:Q8IY82 | psi-mi:"MI:1356"(validated two hybrid) | pubmed:32814053|imex:IM-28217|doi:10.1016/j.celrep.2020.108050 | intact:EBI-26145321|imex:IM-28217-20237

uniprotkb:Q8IY82 | uniprotkb:P36957 | psi-mi:"MI:1356"(validated two hybrid) | pubmed:32814053|imex:IM-28217|doi:10.1016/j.celrep.2020.108050 | intact:EBI-26152249|imex:IM-28217-91945

uniprotkb:Q8IY82 | uniprotkb:Q8TDX7 | psi-mi:"MI:1356"(validated two hybrid) | pubmed:32814053|imex:IM-28217|doi:10.1016/j.celrep.2020.108050 | intact:EBI-26238818|imex:IM-28217-21903
