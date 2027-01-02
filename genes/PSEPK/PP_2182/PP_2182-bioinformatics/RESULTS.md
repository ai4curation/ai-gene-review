# Comparing PP_2182 with experimentally tested ProQ proteins

KT2440 PP_2182 and PAO1 PA2582 share 107 identical residues across 165 paired positions. Both have a FinO-domain match and lack a detectable ProQ_C domain. The FinO profile matches all four proteins. The ProQ_C profile matches E. coli ProQ at residues 182–232 and has no passing match in PP_2182, PA2582 or NMB1681.

| Protein | Length | FinO PF04352.20 | ProQ_C PF17516.10 | Identical / paired with PP_2182 |
| --- | ---: | --- | --- | ---: |
| KT2440 PP_2182 (Q88KV7) | 171 | 42–149 | no match | — |
| P. aeruginosa PA2582 (Q9I0Q4) | 177 | 40–146 | no match | 107 / 165 |
| E. coli ProQ (P45577) | 232 | 8–115 | 182–232 | 51 / 131 |
| N. meningitidis NMB1681 (Q9JY98) | 141 | 38–120 | no match | 41 / 133 |

From this analysis directory, run the commands below with the repository’s locked Python environment (Biopython 1.85 and PyHMMER 0.12.1). The three UniSave entries are pinned to the versions used here. The manifest verifies the decompressed Pfam models and the flat files before analysis. The script reads the KT2440 sequence from its gene folder.

```bash
set -euo pipefail
inputs=$(mktemp -d)
for id in PF04352 PF17516; do
    for endpoint in wwwapi api; do
        if curl -fsSL --retry 2 "https://www.ebi.ac.uk/interpro/$endpoint/entry/pfam/$id/?annotation=hmm" -o "$inputs/$id.gz"; then
            break
        fi
    done
    gzip -dc "$inputs/$id.gz" > "$inputs/$id.hmm"
done
while read -r id version; do
    curl -fsSL "https://rest.uniprot.org/unisave/$id?versions=$version&format=txt" -o "$inputs/$id.txt"
done <<'VERSIONS'
Q9I0Q4 124
P45577 170
Q9JY98 114
VERSIONS
manifest="$PWD/inputs.sha256"
(cd "$inputs" && sha256sum --check "$manifest")
python compare_proq.py "$inputs"
```

Profile coordinates are one-based matches at the gathering thresholds. The alignment uses the first optimal global BLOSUM62 alignment, with gap opening −10 and extension −0.5. Paired positions exclude gaps.

## Mapping provenance

The InterPro protein-entry query for IPR023529 returned HTTP 204 for Q88KV7 and HTTP 200 for the E. coli positive control P45577. Q88KV7 entry version 115 lists IPR064512, IPR016103 and IPR036442. QuickGO supplies IPR023529 in the WITH field for RNA binding and alongside the PANTHER leaf for the three combined-method rows. InterPro classifies IPR023529 as the RNA chaperone ProQ family. The current match therefore supports applying these four family mappings to P45577. The archived GOA row does not identify the InterPro release needed to establish whether Q88KV7 matched that family when the row was generated. [Q88KV7 query](https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR023529/protein/uniprot/Q88KV7/) · [P45577 control](https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR023529/protein/uniprot/P45577/) · [Target GOA](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q88KV7)

The release 19 PANTHER tree identifies PTN002445573 as PA2582. The TreeGrafter record and the four IBD records trace the inherited terms to E. coli P45577 at PTN002211427. The PAO1 tagged-protein experiment supplies independent evidence for RNA association. [Tree](https://archive.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR38106) · [PAINT exports](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/) · [PAO1 study](https://pubmed.ncbi.nlm.nih.gov/39011145/)

    InterPro:IPR023529 RNA chaperone ProQ > GO:RNA binding ; GO:0003723
    InterPro:IPR023529 RNA chaperone ProQ > GO:RNA strand annealing activity ; GO:0033592
    InterPro:IPR023529 RNA chaperone ProQ > GO:RNA strand-exchange activity ; GO:0034057
    InterPro:IPR023529 RNA chaperone ProQ > GO:post-transcriptional regulation of gene expression ; GO:0010608
    PTHR38106:AN4	PTHR38106:SF1  GO:0005829;GO:0010608;GO:0033592;GO:0034057;  	PTN002445573
    PANTHER	PTN002211427	PTN002211427		GO:0033592	GO_REF:0000033	IBD	UniProtKB:P45577	F			protein	taxon:1236	20170901	GO_Central
    PANTHER	PTN002211427	PTN002211427		GO:0010608	GO_REF:0000033	IBD	UniProtKB:P45577	P			protein	taxon:1236	20170901	GO_Central
    PANTHER	PTN002211427	PTN002211427		GO:0034057	GO_REF:0000033	IBD	UniProtKB:P45577	F			protein	taxon:1236	20170901	GO_Central
    PANTHER	PTN002211427	PTN002211427		GO:0005829	GO_REF:0000033	IBD	UniProtKB:P45577	C			protein	taxon:1236	20170901	GO_Central

## Experimental data rows

“Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) The E. coli accession P45577 occurs in Sheet1, row 188 of Additional file 2, with 21 observed parent ions. [Original spreadsheet](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) · [Extracted fields](Ishihama-Table-S2.tsv)

“P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180](https://pubmed.ncbi.nlm.nih.gov/40413180/) The PP_2182 ribosome-footprint counts are 3,520, 3,382 and 1,228. They support native expression during growth in this medium. [Source matrix](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Extracted row](RS-counts.csv)
