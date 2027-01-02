# GIT2/GIT1 review notes

## 2026-12-09 manual review

Automated deep research could not run in this checkout: `deep-research-falcon` reported only the `claude_code` provider as available, and the `perplexity-lite` fallback resolved to the unavailable `perplexity` provider. I therefore built this review from the fetched UniProtKB records, GOA-seeded rows, PAINT PTHR46097 node cache, cached Reactome events and the cached primary literature.

PTHR46097 is a small GIT-family tree with human GIT1 in `PTHR46097:SF1` and human GIT2 in `PTHR46097:SF4`. Both paralogs conserve the N-terminal ARF-GAP domain and the family-root PAINT rows for ARF GTPase activator activity, small GTPase binding, regulation of ARF protein signal transduction and regulation of GPCR signaling. The root PAINT rows rest on rat Git1 as the single explicit seed, so the family review records them as sound family-wide because GIT2's primary paper separately showed ARF1 GAP activity.

GIT1 has direct literature for focal-adhesion and leading-edge scaffolding (PMID:11896197), hippocampal pre- and postsynaptic enrichment and spine/synapse regulation (PMID:12695502 and PMID:15800193), and a GIT1/betaPIX/PAK1/gamma-tubulin centrosomal microtubule-nucleation branch (PMID:27012601). GIT2 has direct evidence for ARF1 GAP activity and GRK/PIX/PAK binding (PMID:10896954), and GIT2-specific focal-adhesion-turnover and cell-spreading evidence (PMID:16628223).

The Bilateria PAINT synaptic-vesicle-recycling row is placed above its support: the Drosophila Git seed leaf is six steps below the asserted Bilateria node. Human GIT1 is a synaptic scaffold, but the cached evidence did not show direct human GIT1 or GIT2 participation in vesicle recycling itself, so the gene rows are marked over-propagated and the family review leaves the exact PAINT repair unresolved until an attested descendant target node can be cited.

## 2026-12-17 ARF GAP substrates and processes

The GO:0032012 PAINT seed is rat Git1, a paralog. The two human GIT2 splice variants tested by Premont et al. both accelerated ARF1 hydrolysis, providing direct support for the conserved catalytic activity. Only the long variant inhibited beta2-adrenergic receptor sequestration in the overexpression assay. That experiment leaves the ARF isoform responsible for the receptor phenotype open. [Premont et al.](https://pubmed.ncbi.nlm.nih.gov/10896954/)

Figure 6 of Mazaki et al. links short GIT2 (Q14161-2) to Golgi organization. Overexpression in HeLa cells redistributed beta-COP, the GAP-inactive mutant lacked this effect, and constitutively active ARF1 suppressed the redistribution. This supports an ARF1 GAP activity acting in regulation of Golgi organization (GO:1903358). The experiment does not establish the sign of endogenous GIT2 regulation or a direction of cargo transport. The PAINT family-root assertion and the IPR047161 signature alone cannot supply this isoform-specific process. [Mazaki et al., Figure 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC30970/#F6)

The GIT2-short Golgi annotation uses the beta-COP experiment in Figure 6. Mazaki et al. also described actin and paxillin phenotypes. Active ARF1 did not fully suppress the focal adhesion and stress fiber changes in Figure 9B, so the short-isoform Golgi result does not assign those phenotypes to ARF1 alone. Premont et al. detected association of both tested variants with GRK2 and PIX–PAK, but did not detect paxillin binding in their assay. Mazaki et al. detected weak binding of the short isoform to paxillin and primarily perinuclear colocalization. [Mazaki et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC30970/) · [Premont et al.](https://pubmed.ncbi.nlm.nih.gov/10896954/)

Endogenous GIT2 depletion in HeLa cells increased lamellipodial extension. This supports negative regulation of lamellipodium assembly. Frank et al. also report accelerated focal adhesion turnover, which does not specify the effect on adhesion assembly rate. These knockdown results do not identify the ARF1 GAP activity as the cause of the protrusion phenotype. [Frank et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC1456948/)
