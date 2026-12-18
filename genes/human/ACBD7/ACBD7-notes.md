# ACBD7 review notes

## 2026-12-07 - PTHR23310 family review

ACBD7 (HGNC:17715; UniProt Q8N6N7) was reviewed as a short vertebrate ACBP in
the PTHR23310 family. Native initialization supplied five GOA rows: two acyl-CoA
binding rows, one fatty-acid-metabolism IBA and two HuRI protein-binding IPI
rows with different WITH/FROM partners. The two HuRI rows remain separate, per
the one-entry-per-GOA-row rule.

Deep research through the configured providers was unavailable, so the review
uses a manual pass over the frozen UniProt and GOA files, the PTHR23310 PAINT
slice, the generated phylogenetic extract and cached HuRI full text. The GOA
file was checked after fetch and contains five non-header rows.

ACBD7's reviewed record curates medium- and long-chain acyl-CoA ester binding
and has an unpublished SGC PDB structure with palmitoyl-CoA. That is enough for
the native IBA and IEA GO:0000062 rows and the broad GO:0006631 PAINT row. No
ACBD7-specific downstream pathway is inferred, because the family evidence only
establishes a soluble acyl-CoA-binding carrier role.

After the first AI review, PMID:26880548 was fetched and checked to resolve a
mouse ACBD7 lead. In mouse hypothalamus, Acbd7 is expressed and translated in
some arcuate-nucleus neurons, and the ACBD7 isoform can be processed into the
bioactive peptide nonadecaneuropeptide. The paper reports that icv NDN suppresses
food intake through an endozepine GPCR and the melanocortin system, but the data
are mouse-specific and peptide-specific, so they motivate a human suggested
question rather than a new human biological-process row.

PMID:32296183 is HuRI, a systematic human binary interactome map. The native
GOA has one row for the MESD Y2H hit and one row for the TEPSIN hit; both are
removed because GO:0005515 is an uninformative bare protein-binding term and
neither high-throughput interaction identifies an ACBD7 cellular function.

PTHR23310 root GO:0000062 and GO:0006631 PAINT rows are accepted for ACBD7.
Unlike ACBD4 and ACBD5, ACBD7 is not below the PTN008597126 cytoplasm node and
gets no peroxisomal localization. No IRD/IKR losses were reported on the ACBD7
lineage by `gene_paint_losses`.
