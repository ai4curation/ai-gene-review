# Evidence for transferring SmpB function to KT2440

KT2440 SmpB (Q88DT6) shares 93 identical residues at 158 aligned residue pairs with E. coli K-12 SmpB (P0A832) and 125 at 159 pairs with PAO1 SmpB (Q9HV40). All three proteins match HAMAP MF_00023 and PANTHER PTHR30308:SF2. The alignments span nearly the complete 160-residue KT2440 protein. P32052, the identifier used by the localization study, is a secondary accession of P0A832 (UniProt entry version 135, `AC   P0A832; P32052; P77011;`).

Run from the gene's bioinformatics directory with Biopython 1.85. The first optimal global BLOSUM62 alignment uses gap scores −10 (opening) and −0.5 (extension). Paired positions exclude gaps.

```sh
records=$(mktemp -d)
curl -fsSL 'https://rest.uniprot.org/unisave/P0A832?versions=135&format=txt' -o "$records/P0A832.txt"
curl -fsSL 'https://rest.uniprot.org/unisave/Q9HV40?versions=122&format=txt' -o "$records/Q9HV40.txt"
python compare_smpb.py "$records"
```

## Mapping records

InterPro:IPR000037 SsrA-binding protein > GO:RNA binding ; GO:0003723

UniProtKB-SubCell:SL-0086 Cytoplasm > GO:cytoplasm ; GO:0005737

The SmpB UniRule applies to non-fragment bacterial sequences matching MF_00023. Q88DT6 has this signature. The following `mainRule.annotations[].dbReference` entries are reproduced from the [tracked UniRule](../../../../rules/unirule/UR000037458/UR000037458.json). [Subcellular-location mapping](https://www.geneontology.org/external2go/uniprotkb_sl2go)

```jsonl
{"database":"GO","id":"GO:0003723","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0005737","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0070929","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```

The target GOA file dated 2026-07-27 attributes both cytosol and trans-translation-dependent tagging to TreeGrafter with PTN002410845. In the [PANTHER 19 tree](https://archive.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30308) the path is PTN001250881 → PTN000768012 → PTN000768019 → PTN000768022 → PTN002410845. The last node corresponds to PAO1 SmpB. The January, June, August and December 2026 TreeGrafter files all list GO:0003723 and GO:0005829 at PTN002410845. None lists GO:0070930 at this node. The source of the tagging transfer remains unresolved.

To reproduce the node lookup from all four [PAINT releases](https://data.pantherdb.org/ftp/downloads/paint/), run

```sh
paint=https://data.pantherdb.org/ftp/downloads/paint
for release in 19.0/2026-01-05 19.0/2026-06-02 19.0/2026-08-28 20.0/2026-12-15; do
  echo "$release"
  curl -fsSL "$paint/$release/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz" | gzip -dc | awk -F '\t' '$NF=="PTN002410845"'
done
curl -fsSL "$paint/19.0/2026-08-28/IBD.gaf" | awk -F '\t' '$2=="PTN001250881"'
```

TreeGrafter line (identical across the four releases)

```text
PTHR30308:AN48	PTHR30308:SF2  GO:0003723;GO:0005829;  PC00223;	PTN002410845
```

Ancestral IBD records (August 2026)

```text
PANTHER	PTN001250881	PTN001250881		GO:0005829	GO_REF:0000033	IBD	UniProtKB:P0A832	C			protein	taxon:	20260529	GO_Central
PANTHER	PTN001250881	PTN001250881		GO:0003723	GO_REF:0000033	IBD	UniProtKB:P0A832	F			protein	taxon:	20200414	GO_Central
```

## Experimental data tables

“Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) The first four fields of Sheet1, row 690, identify SmpB as SSRP_ECOLI (P32052), with four observed parent ions. [Additional file 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) · [Extracted row](Ishihama-Table-S2.tsv)

“P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180](https://pubmed.ncbi.nlm.nih.gov/40413180/) The ribosome-footprint matrix reports 6758, 5324 and 3274 counts for PP_4733. These establish expression of the KT2440 locus under the sampled growth condition. [Published matrix](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Extracted row](RS-counts.csv)
