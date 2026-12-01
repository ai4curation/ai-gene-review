# ABHD4 curation notes

## Scope

ABHD4 is the only unreviewed human member of PTHR42886. Human ABHD5 and ABHD8 already have completed reviews, so this pass uses them only to cross-check the family-level PAINT calls:

- **ABHD4 / SF21**: N-acylphospholipid hydrolase, supported by mouse Abhd4 NAPE, lyso-NAPE, plasmalogen NAPE and NAPS hydrolysis.
- **ABHD5 / SF34**: catalytically diverged lipid-droplet coactivator of ATGL/PNPLA2, already reviewed in `genes/human/ABHD5/ABHD5-ai-review.yaml`.
- **ABHD8 / SF83**: separate adaptor-biased branch with no target-specific lipid substrate established, already reviewed in `genes/human/ABHD8/ABHD8-ai-review.yaml`.

The provider deep-research command failed locally before writing an ABHD4 deep-research file, so the review was assembled manually from the cached UniProt record, GOA, PANTHER/PAINT receipts, Reactome records and four focused ABHD4 papers.

## Literature receipts

- PMID:16818490 is abstract-only in the local cache. Its abstract identifies mouse Abh4 as a lysophospholipase/phospholipase B that selectively hydrolyzes NAPE and lyso-NAPE, supporting transfer of the activity from mouse Q8VD66 to human Q8TB40.
- PMID:25853435 has full text in the local cache. Abhd4-null mouse brain lipidomics showed decreased GP-NAEs, lyso-pNAPEs and lyso-NAPSs, and recombinant ABHD4 hydrolyzed NAPS. The paper found ABHD4 is a principal N-acylphospholipid hydrolase in brain, but also that bulk NAPE, NAE and NAS levels are buffered by other pathways.
- PMID:18227059 is abstract-only and identifies GDE1 as the phosphodiesterase that can cleave GP-NAE intermediates downstream of Abh4.
- PMID:22488300 is abstract-only and reports an anoikis phenotype after ABHD4 knockdown in cancer cell lines. The abstract states the phenotype was independent of the anandamide pathway, so this was not elevated into a GO biological-process annotation.

## Family and PAINT

PTHR42886 is heterogeneous. The SF21 ABHD4 branch has direct one-to-one mouse support for N-acylphospholipid hydrolysis at PTN002872540. The GO:0004622 PAINT term is too specific and names phosphatidylcholine, while the tested substrates are NAPE, lyso-NAPE, plasmalogen NAPE and NAPS; GO currently has no exact N-acylphospholipid hydrolase term, so the row is generalized to GO:0004620 and a new term is proposed.

The GO:0005811 lipid droplet IBD at PTN000106002 predates the ABHD4/ABHD5 duplication and is driven by ABHD5/Pummelig evidence. ABHD4 has a HuRI interaction with PLIN3, but that is not localization evidence, and there is no direct lipid-droplet localization in the ABHD4 UniProt record or cached hydrolase papers.

The GO:0006654 and GO:0042171 IBDs at PTN008676419 are broad acyltransferase/PA-biosynthesis assertions supported by human ABHD5, yeast ICT1 and plant CGI-58 branches. They over-propagate into the ABHD4 hydrolase branch. The GO:0055088 lipid-homeostasis row at the same ancestral node rests only on the distant Arabidopsis CGI-58 seed.

No ABHD4 GO-CAM or multi-gene module was found. `gocams/index.tsv` and the existing `triacylglycerol_lipolysis` module mention ABHD5 but not ABHD4, and ABHD4's N-acylphospholipid hydrolase role has no second human protein that forms a stable reviewable module here.
