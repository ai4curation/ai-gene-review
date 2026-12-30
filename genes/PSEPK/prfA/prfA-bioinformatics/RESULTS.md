# RF1 sequence and evidence transfer

KT2440 RF1 (Q88PW5) and E. coli RF1 (P0A7I0) have 239 identical residues across 358 aligned residue pairs. The E. coli recognition motif PAT188–190 aligns to PET190–192, and GGQ233–235 aligns to GGQ235–237. Both proteins are 360 residues long and carry the RF1-specific HAMAP profile MF_00093. Reproduce the global BLOSUM62 alignment with Biopython and the [archived donor record](https://rest.uniprot.org/unisave/P0A7I0?versions=157&format=txt).

```sh
curl -fsSL 'https://rest.uniprot.org/unisave/P0A7I0?versions=157&format=txt' -o P0A7I0.txt
python compare_rf1.py P0A7I0.txt
```

The archived E. coli sequence contains one PxT match. Its output line is `P0A7I0 188-190 PAT | Q88PW5 190-192 PET`. In both sequences the threonine precedes the GGQ glutamine by 45 residues (190 to 235 and 192 to 237).

“Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) Sheet1, row 724 identifies RF1_ECOLI, historical accession P07011, with four observed parent ions. P07011 is a secondary accession of P0A7I0. [Additional file 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) · [Extracted fields](Ishihama-Table-S2.tsv)

“P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180](https://pubmed.ncbi.nlm.nih.gov/40413180/) The PP_0733 row records 9,484, 9,769 and 4,073 footprints in the three samples. [Deposited matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Extracted row](RS-counts.csv)

To regenerate the two extracts, download Additional file 2 and the deposited matrix linked above. Run the extractor with Python and xlrd 2.x. It selects RF1_ECOLI/P07011 on Sheet1 and PP_0733 in the footprint matrix.

```sh
python extract_tables.py 1471-2164-9-102-S2.xls RS-counts.full.csv extracted
diff Ishihama-Table-S2.tsv extracted/Ishihama-Table-S2.tsv
diff RS-counts.csv extracted/RS-counts.csv
```

## Mapping provenance

The IPR000352 entry describes bacterial RF1 and RF2. Its InterPro2GO mapping assigns release factor activity across the family. [InterPro entry](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR000352/)

> In prokaryotes there are two class I RFs that act in a codon specific manner [[cite:PUB00003804]]: RF-1(gene prfA) mediates UAA and UAG-dependent termination while RF-2 (gene prfB) mediates UAA and UGA-dependent termination.

GO:0016149 is_a GO:0003747. [QuickGO path](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0016149/paths/GO%3A0003747)

UR000001252 applies to non-fragment bacterial proteins matching HAMAP MF_00093. Its GO cross-references and the SL2GO mapping follow. [UniRule](https://rest.uniprot.org/unirule/UR000001252.json) · [SL2GO](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

```text
{"database":"GO","id":"GO:0005737","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0006415","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0016149","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
UniProtKB-SubCell:SL-0086 Cytoplasm > GO:cytoplasm ; GO:0005737
```

The bacterial condition set in ARBA00029243 matches the three FunFams 3.30.160.20:FF:000020, 3.30.70.1660:FF:000002 and 3.30.70.1660:FF:000004 on Q88PW5. The MC4100 fraction supplies independent localization evidence. [ARBA rule](https://rest.uniprot.org/arba/ARBA00029243.json)
