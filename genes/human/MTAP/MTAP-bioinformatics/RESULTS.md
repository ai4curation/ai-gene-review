# Human MTAP and the PTHR42679 alignment

## Pathway and substrate specificity

Human MTAP cleaves methylthioadenosine (MTA) and releases adenine. A complementation experiment distinguished salvage of MTA from regeneration of methionine through homocysteine. “However, when we introduced MTAP cDNA into MTAP-deficient MCF-7 cells, the resulting cell line was still defective in growth on Hcy, although it could now grow on the salvage pathway precursor methylthioadenosine.” [PMID:11034100](https://pubmed.ncbi.nlm.nih.gov/11034100/)

PANTHER release 19.0 places 84 sequences in four subfamilies below PTN000224684. The six PAINT seeds for MTA phosphorylase activity meet in the opisthokonts. Experimental evidence extends beyond that group. “Unlike hMTAP, which is highly specific for MTA, SsMTAPII also accepts adenosine as a substrate.” This measurement concerns the SF3 enzyme from *Sulfolobus solfataricus*. [PMID:16414070](https://pubmed.ncbi.nlm.nih.gov/16414070/)

| Release-tree group | Sequences | Asp at human 220 | Asp at human 222 |
| --- | ---: | ---: | ---: |
| SF2 | 75 | 63 | 62 |
| SF3 | 4 | 4 | 4 |
| SF4 | 3 | 3 | 3 |
| SF5 | 2 | 2 | 2 |

The four columns in `family.tsv` correspond to positions 178, 220, 222 and 233 in canonical human Q13126, sequence version 2. UniProtKB identifies 220 and 222 as adenine contacts and 178 and 233 as positions important for substrate specificity. The SF2 *Thermococcus kodakarensis* protein TK1482 has E, N, A and H at those columns. Its curated record describes guanosine and inosine cleavage. The four profiled SF3 proteins have S, D, D and A. Both SF5 sequences lack an aligned residue at the human 178 column. A profile gap can reflect an insertion/deletion or alignment uncertainty. These columns alone cannot assign substrate use to an unassayed protein. [Human MTAP](https://www.uniprot.org/uniprotkb/Q13126/entry) · [TK1482](https://www.uniprot.org/uniprotkb/Q5JJB8/entry)

The release tree places human MTAP at SF4 leaf PTN002533438. The release-19 human classification file agrees with the tree. The current UniProtKB cross-reference and the repository’s InterPro inventory assign Q13126 to SF2. The gene review uses the accession and the PAINT node to identify the human protein across those releases. [UniProtKB Q13126](https://www.uniprot.org/uniprotkb/Q13126/entry)

## Reproduce the tables

Run these commands from the repository root with the project environment and the pinned PANTHER 19.0 SQLite release available to `PantherRelease`.

```sh
python genes/human/MTAP/MTAP-bioinformatics/family.py
python genes/human/MTAP/MTAP-bioinformatics/records.py
python genes/human/MTAP/MTAP-bioinformatics/urinary_exosomes.py
```

`family.py` embeds the human sequence in the family profile, then counts each observed residue and gap at the four human positions in every release-tree subfamily. The leaf records identify each accession and PAINT node. UniProtKB rows are fetched independently. `records.py` extracts GO definitions, mapping records, antibody-level HPA observations and the Reactome reaction participants. UniRule and ARBA conditions document the electronic source. `urinary_exosomes.py` extracts the MTAP row and numbered study reference from the authors’ protein table. The table assigns one peptide to RefSeq NP_002442 in the Gonzales study. Live source records can change when their providers publish new releases. [Urinary Exosome Protein Database](https://esbl.nhlbi.nih.gov/UrinaryExosomes/)
