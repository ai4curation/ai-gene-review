# AFG2A (SPATA5) curation notes

AFG2A, formerly SPATA5, is a tandem-domain AAA ATPase that forms the motor of the cytosolic 55LCC complex with AFG2B/SPATA5L1 and the cofactors AIRIM/C1ORF109 and CINP. The complex promotes late maturation of pre-60S ribosomal particles, including release and recycling of the assembly factor RSL24D1/RLP24. Biallelic pathogenic variants in AFG2A cause a neurodevelopmental disorder associated with intellectual disability, seizures and hearing loss.

## Primary evidence

Loss of SPATA5 prevents normal release or recycling of RSL24D1 from cytoplasmic pre-60S particles. [PMID:35354024 Labeling of heterochronic ribosomes reveals C1ORF109 and SPATA5 control a late step in human ribosome assembly.](https://pubmed.ncbi.nlm.nih.gov/35354024/): "Moreover, high levels of RSL24D1 precipitated with SNAP-tagged ribosomes, indicating that this protein remains inappropriately associated with cytoplasmic pre-60S subunits in the absence of C1orf109 and SPATA5 (Figure 4C)."

The tested SPATA5 localization is cytosolic, including in human neuronal SH-SY5Y and HeLa cells. [PMID:29343804 Compound heterozygous SPATA5 variants in four families and functional studies of SPATA5 deficiency.](https://pubmed.ncbi.nlm.nih.gov/29343804/): "Similar relatively homogenous cytosolic localization was observed in neuronal SH-SY5Y cells and HeLa cells."

SPATA5 has measurable ATPase activity, enhanced in the complete 55LCC complex. [PMID:38554706 The SPATA5-SPATA5L1 ATPase complex directs replisome proteostasis to ensure genome integrity.](https://pubmed.ncbi.nlm.nih.gov/38554706/): "Consistent with this idea, the full 55LCC complex has higher ATPase activity than the SPATA5 homohexamer ( Figures 2E – H , top )."

Acute SPATA5 depletion increases retention of late assembly factors on pre-60S ribosomes. [PMID:43099148 The SPATA5-SPATA5L1-CINP-C1ORF109 complex is essential for cytoplasmic pre-60S ribosome maturation.](https://pubmed.ncbi.nlm.nih.gov/43099148/): "Notably, in both GFPRPL10A and RPL28GFP interactomes, GTPBP4, RSL24D1, EIF6, and MRTO4 are enriched significantly more strongly after depletion of either SPATA5dTAG or CINPdTAG (Fig. 3A), suggesting an accumulation of the pre-60S bound to these proteins."

## Adjudication

One core function integrates ATP hydrolysis, cytosolic pre-60S maturation and RSL24D1 recycling. Preribosome binding is part of that mechanism; a second binding core would duplicate it. The nuclear and replication assertions remain UNDECIDED: the 2024 positive study and the 2026 endogenous-protein study disagree about a direct replication function. The latter explicitly allows weak or transient chromatin interactions. The specific 2024 finding is marked DISPUTED, without invalidating the paper's ATPase or structural findings.

The experimental mitochondrial NOT is retained with its overexpression and cell-type limits. The general mouse-derived mitochondrial ISS transfer is rejected, without claiming that all tissues lack mitochondrial localization or that mouse-testis evidence is false. The primary spindle observation is retained as non-core; the EML3-focused paper also assayed SPATA5, separately from SPATA5-like. Brain development remains unresolved because disease association and neuronal necessity/rescue do not establish the particular developmental step performed by AFG2A. Generic protein binding is removed as uninformative while the physical interactions remain accepted evidence.

## Workflow and evidence limits

Native intake used `just fetch-gene human AFG2A` and the publication-fetch recipe. Falcon authentication and Perplexity quota failures prevented a provider-generated research report; the biological assessment above comes from manual primary-literature review. No provider report was fabricated. The 2026 primary paper was fetched with the native publication command after verifying its DOI/PMID identity. Existing publication and family-source versions were preserved.

All 27 native contexts, three alternative products and the mitochondrial NOT flag are preserved. No NEW annotations are proposed. Four contexts remain UNDECIDED: nucleus, the two DNA-replication assertions and brain development. COMPLETE is a workflow status computed by the repository validator; it does not resolve these scientific uncertainties.

The native PANTHER 19 tree places all three IBA contexts, using 1,689 nodes and 906 leaves. The unchanged 22-row family PAINT slice has no applicable loss affecting these inferences. The retained tree-only database contains no alignment or sequences, so no sequence-identity, coverage or residue claim is made. The archival HORIZ_TRANSFER event spelling was normalized through the native NHX representation; the unavailable root event remains UNKNOWN. The family review itself is outside this gene PR.

Spindle evidence was independently corroborated in the primary manuscript's discussion (page 1723, Table S2 cited): https://citeseerx.ist.psu.edu/document?doi=ea4ca1cd5ef175ff2eb8bc1bed765be16c3ecb1e&repid=rep1&type=pdf#page=6 . The canonical PMID:18445686 cache remains abstract-only; the machine-checked spindle snippets cite the retained UniProt location entry. PMID:38554706's local cache contains Abstract, Introduction and Discussion, despite its full-text flag; Results were checked in the primary manuscript online at https://eprints.whiterose.ac.uk/id/eprint/211111/8/CELL-D-23-00428_R3_ForLeeds.pdf . PMID:26299366 remains abstract-only after unsuccessful primary full-text access attempts. These limits are preserved in the annotation decisions.

## Specificity check

The four broad cytoplasm annotations are TOO_GENERAL because the retained experimental cytosol annotation already supplies the more specific location. Their underlying evidence remains valid, including the positive PAINT node placement. This changes specificity judgments only; all native annotation fields remain intact.
