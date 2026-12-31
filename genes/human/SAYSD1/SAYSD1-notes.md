# Human SAYSD1 and the fate of the stalled nascent chain

## What the human-cell assays resolve

In Wang et al., the polylysine reporter accumulates and its half-life increases after SAYSD1 depletion. Wild-type human SAYSD1 restores turnover more effectively than mutants lacking its ribosome-binding N terminus or UFM1-binding middle helix. A fraction of endogenous type I collagen also accumulates in SAYSD1-depleted U2OS cells. The Fig. S1D release experiment compares UFM1 knockout and wild type. It follows the nascent polypeptide, so it leaves ribosome liberation by SAYSD1 unresolved. [PMID:36848233, Figs. 2–5 and S1D](https://pmc.ncbi.nlm.nih.gov/articles/PMC10010011/)

The repository GO snapshot cannot validate GO:7770112. The structured gene and family records therefore use the supported parent for this process pending an ontology update. GO:7770112 covers recognition at a stalled ribosome and targeting the unfinished chain for degradation. It is a child of GO:0006515. GO:0072344 requires that the ribosome be freed from the stalled complex. Checked 2026-12-31. [QuickGO quality-control ancestors](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:7770112/ancestors?relations=is_a,part_of) · [QuickGO rescue definition](https://www.ebi.ac.uk/QuickGO/term/GO:0072344)

N17 binds purified rabbit reticulocyte ribosomes. The loss of binding of the 3A mutant and impaired turnover in complemented human cells give this contact a function beyond recovery in a pull-down. The separate middle-helix contact reads UFM1. Q9NPB0-2 lacks canonical residues 1–67. Its ability to recognize these complexes remains open. The 2025 follow-up distinguishes poly(A)-stall and nonstop substrates. Their degradation routes limit how broadly the lysosomal result can be applied. [Wang et al., Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10010011/) · [Ennis et al.](https://pubmed.ncbi.nlm.nih.gov/40257401/) · [UniProt isoforms](https://www.uniprot.org/uniprotkb/Q9NPB0/entry)

## Compartments and orthologs

Endogenous C-terminal GFP marking and Sec61β co-immunoprecipitation support recognition at the ER membrane. GM130 colocalization identifies a smaller Golgi pool. A human U2OS antibody screen reported vesicular staining in two wells for C6orf64. These are observations with one antibody. The screen neither identifies the vesicle subtype nor resolves membrane from lumen. Mouse spermatid staining provides independent mammalian ER evidence. Male knockout mice remain fertile. Fly Viking-GFP accumulation after N17 mutation supports quality control, without identifying a ribosome-splitting step. [Wang et al., Figs. 2–3 and 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC10010011/) · [Stadler et al.](https://pubmed.ncbi.nlm.nih.gov/22361696/) · [Mouse study](https://pubmed.ncbi.nlm.nih.gov/37419030/)

The PANTHER 19.0 tree samples 87 leaves across 71 species, all in SF0. The InterPro metadata count of 1,951 proteins spans 1,322 proteomes and describes the larger set of matches. The four PAINT assertions draw on three distinct experimental seeds (human, mouse and fly). No seed lies in the SAR/HA branch. See the generated family tree-node summary for each common ancestor and seed distribution.

Literature searches used SAYSD1 and C6orf64 with UFM1, stalled ribosome, collagen, ER localization and spermatids. The Falcon and Perplexity-lite research runs were unavailable. The curation uses the papers and deposited imaging records. The production GO-CAM index has no activity for Q9NPB0.

## Comparator and ontology checks on 2026-12-31

An exact-term QuickGO query for GO:0043022 returns IDA for yeast Mbf1 (O14467), Dom34 (P33309) and Zuo1 (P32527). These are ribosome-engaging factors. SAYSD1 has its own purified-ribosome binding experiment and a resulting functional effect. [Exact ribosome-binding records](https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO:0043022&goUsage=exact&geneProductId=UniProtKB:O14467,UniProtKB:P33309,UniProtKB:P32527)

Human early-secretory-pathway proteins KDELR1 (P24390), TMED10 (P49755) and LMAN1 (P49257) have exact Golgi apparatus annotations. The SAYSD1 experiment shows a GM130-positive fraction of an endogenous fusion. QuickGO is_a/part_of closure makes neither the UFM1 reader term nor the ER and vesicle terms entail either proposed addition. [Exact Golgi records](https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO:0005794&goUsage=exact&geneProductId=UniProtKB:P24390,UniProtKB:P49755,UniProtKB:P49257)
