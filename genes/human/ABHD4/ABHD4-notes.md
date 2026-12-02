# ABHD4 curation notes

## Scope

ABHD4 is the only unreviewed human member of PTHR42886. Human ABHD5 and ABHD8 already have completed reviews, so this pass uses them only to cross-check the family-level PAINT calls:

- **ABHD4 / SF21**: N-acylphospholipid hydrolase, supported by mouse Abhd4 NAPE, lyso-NAPE, plasmalogen NAPE and NAPS hydrolysis.
- **ABHD5 / SF34**: catalytically diverged lipid-droplet coactivator of ATGL/PNPLA2, already reviewed in `genes/human/ABHD5/ABHD5-ai-review.yaml`.
- **ABHD8 / SF83**: separate adaptor-biased branch with no target-specific lipid substrate established, already reviewed in `genes/human/ABHD8/ABHD8-ai-review.yaml`.

The provider deep-research command failed locally before writing an ABHD4 deep-research file, and a retry found that the requested Perplexity provider was unavailable in this environment. No external subworker was spawned. The review was assembled manually from the cached UniProt record, GOA, PANTHER/PAINT receipts, Reactome records and five focused ABHD4 papers, including the full-text developmental anoikis study in PMID:32868797.

## Literature receipts

- PMID:16818490 is abstract-only in the local cache. Its abstract identifies mouse Abh4 as a lysophospholipase/phospholipase B that selectively hydrolyzes NAPE and lyso-NAPE, supporting transfer of the activity from mouse Q8VD66 to human Q8TB40.
- PMID:25853435 has full text in the local cache. Abhd4-null mouse brain lipidomics showed decreased GP-NAEs, lyso-pNAPEs and lyso-NAPSs, and recombinant ABHD4 hydrolyzed NAPS. The paper found ABHD4 is a principal N-acylphospholipid hydrolase in brain, but also that bulk NAPE, NAE and NAS levels are buffered by other pathways.
- PMID:18227059 is abstract-only and identifies GDE1 as the phosphodiesterase that can cleave GP-NAE intermediates downstream of Abh4.
- PMID:22488300 is abstract-only and reports an anoikis phenotype after ABHD4 knockdown in human suspension-culture cells. The abstract states the phenotype was independent of the anandamide/GP-NAE pathway, which leaves the mediator unresolved but still supports ABHD4 participation in anoikis.
- PMID:32868797 has full text in the local cache. The Katona group showed that Abhd4 is necessary and sufficient for anoikis after pathological radial glia progenitor detachment in mouse embryonic brain, that Abhd4 S159 catalysis is required for rescue, and that Abhd4 is required for prenatal alcohol exposure-induced apoptosis. A QuickGO check on 2026-12-02 found ten GOA rows for mouse UniProtKB:Q8VD66 and no row citing PMID:32868797 or using GO:0043276 anoikis, so this is treated as an uncurated process gap.
- ChEBI substrate receipts checked on 2026-12-02: OLS/ChEBI confirms CHEBI:138661 as N-hexadecanoyl-O-(1-octadecanoyl-2-oleoyl-sn-glycero-3-phospho)-L-serine(2-), the NAPS reactant in RHEA:55236, and CHEBI:138663 as N-hexadecanoyl-1-[(1Z)-octadecenoyl]-2-oleoyl-sn-glycero-3-phosphoethanolamine(1-), the plasmalogen-NAPE reactant in RHEA:55240. CHEBI:138662 and CHEBI:137009 are the corresponding lyso products and are not listed as core substrates; the UniProt/Rhea reaction text for RHEA:55240 inconsistently names the ether-linked sn-1 group as octadecenoyl on the reactant and octadecenyl on the product, so a CHECK source_defects entry asks UniProt to review the reaction text.

## Family and PAINT

PTHR42886 is heterogeneous. The SF21 ABHD4 branch has direct one-to-one mouse support for N-acylphospholipid hydrolysis at PTN002872540. The GO:0004622 PAINT term is too specific and names phosphatidylcholine, while the tested substrates are NAPE, lyso-NAPE, plasmalogen NAPE and NAPS; GO:0102545 covers the phospholipase-B chemistry but not the N-acylated headgroup scope, so the row is generalized to GO:0102545 and a new term is proposed below it.

The GO:0005811 lipid droplet IBD at PTN000106002 predates the ABHD4/ABHD5 duplication and is driven by ABHD5/Pummelig evidence. ABHD4 has a HuRI interaction with PLIN3, but that is not localization evidence, and there is no direct lipid-droplet localization in the ABHD4 UniProt record or cached hydrolase papers.

PTN008676419 contains recent GO:0004620 and GO:0052689 hydrolase IBDs seeded partly by mouse Abhd4, so it is not an ABHD5/ICT1/plant-only node; those rows likely postdate the reviewed ABHD4 GOA snapshot because `just paint-losses human ABHD4` reports no loss on the ABHD4 lineage. The GO:0006654 and GO:0042171 rows at the same node are older acyltransferase/PA-biosynthesis assertions supported by human ABHD5, yeast ICT1 and plant CGI-58 branches and over-propagate into the ABHD4 hydrolase branch. The GO:0055088 lipid-homeostasis row at the same ancestral node rests only on the distant Arabidopsis CGI-58 seed.

No ABHD4 GO-CAM or multi-gene module was found. `gocams/index.tsv` and the existing `triacylglycerol_lipolysis` module mention ABHD5 but not ABHD4, and ABHD4's N-acylphospholipid hydrolase role has no second human protein that forms a stable reviewable module here.
