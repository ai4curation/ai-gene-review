# Human BDP1 — 20 December 2026

BDP1 (A6H8Y1, TFIIIB150/TFNR) is the sole reviewed human member of PTHR22929. Seventeen source records cover TFIIIB, promoter binding, transcription and nuclear localization. The human production GO-CAM index contains no A6H8Y1 activity. The existing module modules/rna_polymerase_iii_transcription.yaml already includes BDP1 in both BRF1- and BRF2-containing TFIIIB complexes.

## What the promoter assays resolve

GO:0001006, QuickGO definition on 2026-12-20:

Binding to a sequence of DNA that is a part of a type 3 promoter that controls transcription by RNA polymerase III (Pol III).

The GO definition also states: “Type 3 Pol III promoters have not been observed in S. cerevisiae.” Source https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0001006. Fly photo-crosslinking places Bdp1 on the U6 promoter (PMID:27112515). In human U6 complexes BDP1 contacts the DNA phosphate backbone and stabilizes the assembled complex (PMID:28743884). These experiments localize BDP1 on promoter DNA. The GO is_a path requires sequence discrimination, which neither experiment establishes for this subunit. The human B-double-prime subunit is needed on both TATA-less and snRNA-type promoters (PMID:11040218). Budding yeast SNR6 has internal and downstream promoter elements; its TATA box is insufficient grounds for transferring the vertebrate type 3 annotation (PMID:8474459).

GO:0000995 is a descendant of GO:0140223 general transcription initiation factor activity. Exact QuickGO queries returned 0 BDP1 rows for GO:0000995 and 1 for BRF1 (Q92994), a partner in TFIIIB. BDP1 contributes to general initiation in TFIIIB rather than acting as a standalone enzyme. Human TBP (P20226) also carries GO:0000995 with IMP evidence from PMID:26638071. The type 3 promoter experiments resolve where BDP1 contacts DNA. The positive transcription BP and the CC membership do not encode this MF.

## Locations and protein interactions

Human immunocytology supports nuclear localization (PMID:11161782). HPA further identifies the nucleoplasm. The six Reactome events were each checked for both nucleoplasm and participation of A6H8Y1, including its membership within the event complexes. The partner in the bare protein-binding IPI is ZNF297B/ZBTB43 (PMID:16542149); it is not a defining subunit of TFIIIB.

## Ontology and donor check, 22 December 2026

QuickGO returned an all-is_a path from GO:0001006 through GO:0000992, GO:0000987, GO:0000976 and GO:1990837 to GO:0043565 (sequence-specific DNA binding). The term therefore requires more than physical proximity to promoter DNA. [QuickGO path](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0001006/paths/GO:0043565?relations=is_a)

QuickGO's exact-term records for Drosophila identify the FlyBase IDA on Bdp1 (Q9VJZ3) from PMID:27112515 alongside the PAINT IBA. The experimental record is the relevant donor. The type 3 promoter architecture issue in budding yeast is separate from the lack of a sequence-discrimination result for this donor. The family review leaves the gain unresolved. [Manual comparison of the primary studies](BDP1-deep-research-manual.md)
