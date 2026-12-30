# GIT1/GIT2 review notes

## 2026-12-09 manual review

Automated deep research could not run in this checkout: `deep-research-falcon` reported only the `claude_code` provider as available, and the `perplexity-lite` fallback resolved to the unavailable `perplexity` provider. I therefore built this review from the fetched UniProtKB records, GOA-seeded rows, PAINT PTHR46097 node cache, cached Reactome events and the cached primary literature.

PTHR46097 is a small GIT-family tree with human GIT1 in `PTHR46097:SF1` and human GIT2 in `PTHR46097:SF4`. Both paralogs conserve the N-terminal ARF-GAP domain and the family-root PAINT rows for ARF GTPase activator activity, small GTPase binding, regulation of ARF protein signal transduction and regulation of GPCR signaling. The root PAINT rows rest on rat Git1 as the single explicit seed, so the family review records them as sound family-wide because GIT2's primary paper separately showed ARF1 GAP activity.

GIT1 has direct literature for focal-adhesion and leading-edge scaffolding (PMID:11896197), hippocampal pre- and postsynaptic enrichment and spine/synapse regulation (PMID:12695502 and PMID:15800193), and a GIT1/betaPIX/PAK1/gamma-tubulin centrosomal microtubule-nucleation branch (PMID:27012601). GIT2 has direct evidence for ARF1 GAP activity and GRK/PIX/PAK binding (PMID:10896954), and GIT2-specific focal-adhesion-turnover and cell-spreading evidence (PMID:16628223).

The Bilateria PAINT synaptic-vesicle-recycling row is placed above its support: the Drosophila Git seed leaf is six steps below the asserted Bilateria node. Human GIT1 is a synaptic scaffold, but the cached evidence did not show direct human GIT1 or GIT2 participation in vesicle recycling itself, so the gene rows are marked over-propagated and the family review leaves the exact PAINT repair unresolved until an attested descendant target node can be cited.

## 2026-12-17 ARF GAP substrates and processes

The [rat donor annotations in QuickGO](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AQ9Z272&goId=GO%3A0032013&goUsage=exact) trace the Ensembl negative ARF regulation row to RGD's IDA from Meyer et al. In neuroendocrine cells, reducing Git1 increased exocytosis. The GAP acts on ARF6, and the assay supports negative regulation of calcium ion-dependent exocytosis (GO:0045955) by orthology in human. The InterPro GIT-family signature and the PAINT family-root BP assertion alone do not identify this secretory process. [Meyer et al., PMID:16439353](https://pubmed.ncbi.nlm.nih.gov/16439353/)

Premont et al. measured ARF1 GTP hydrolysis with purified rat Git1. In a separate assay, expression of rat Git1 in HEK293 cells reduced agonist-induced beta2-adrenergic receptor sequestration in a GAP-domain-dependent manner. The receptor assay supports the GPCR process and leaves the ARF isoform open. [Premont et al., PMID:9826657](https://pmc.ncbi.nlm.nih.gov/articles/PMC24330/)
