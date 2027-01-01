# GMPR curation notes

- `just fetch-gene LEIDO GMPR` created the E9BDA8 review seed, UniProt record, GOA file, and 12 seeded GOA rows. The fetch also cached PMID:7159467 as a new abstract-only publication.
- `just deep-research-falcon LEIDO GMPR --fallback perplexity-lite` did not produce provider research: Falcon was unavailable and the fallback Perplexity provider could not run without `agentapi`. I recorded the manual synthesis in `GMPR-deep-research-manual.md`.
- `just fetch-gene-pmids LEIDO GMPR` confirmed that the only seeded PMID, 7159467, was already cached. `just mod-description-deep-research LEIDO GMPR` skipped because LEIDO has no configured MOD-description provider.
- PTHR11911 already has a family review that distinguishes the IMPDH subfamilies from the GMP reductase SF122 subfamily. The seeded `GO:0003938` IMP dehydrogenase activity and `GO:0006183` GTP biosynthetic process rows therefore over-propagate IMPDH biology onto L. donovani GMPR, which sits in SF122 and directly reduces GMP to IMP.
- PTHR11911 has PAINT IBDs for cytoplasm, IMP dehydrogenase activity and GTP biosynthetic process, but the family review correctly scopes the two IMPDH catalytic/process IBDs away from SF122. It has no GO:0003920 GMP reductase IBD for SF122, so the catalytic gains do not supply a missing GMP reductase IBA for this protein. The broad cytoplasm gain is a separate matter.
- The first AI review round found two process-row defects: the broad UniRule `GO:0006163` row needed a `MODIFY` action to GMP catabolism and IMP biosynthesis, and the `GO:0006164` row needed to stand on LdGMPR-mediated IMP formation rather than on IMPDH-side over-propagation.
- A follow-up AI review thread on #7777 asked for the glycosome row to avoid calling the CBS-containing LdGMPR an ordinary type 1 GMPR and to ground localization directly in the annotated terminal microbody-targeting signal.

## Promastigote localization

Boitz et al. identified the strain used for microscopy. [PMID:27343371, Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC5010971/) “The LdBob strain adapted from the 1S2D clone of wild type L. donovani was originally obtained from Dr. Beverley.” The Results distinguish native protein from full-length complementation. [PMID:27343371, §3.6 and Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC5010971/#F7) “The glycosomal milieu of GMPR in wild type and Δgmpr[pGMPR] cells was corroborated by co-staining with anti-IMPDH antibodies (Fig. 7, panels i–j).” This resolves the prediction-only localization in the earlier manual research for the promastigote stage. The experiment does not measure the partitioning of GMPR in amastigotes.

The directly measured location and the location vocabulary mapping agree. [PMID:27343371, abstract](https://pubmed.ncbi.nlm.nih.gov/27343371/) “Interestingly, GMPR, like its paralog IMPDH, is compartmentalized to the leishmanial glycosome, a process mediated by its COOH-terminal peroxisomal targeting signal.” The localization observation does not establish physical binding to IMPDH or determine the number of GMPR subunits in its native complex.

## Candidate GOA annotation

**UniProtKB:E9BDA8 · located_in · GO:0020015 (glycosome) · IDA · PMID:27343371.**
On 2026-12-26, all three cellular-component rows for E9BDA8 in QuickGO were IEA. The only deposited glycosome row comes from UniProtKB-SubCell:SL-0129. Figure 7 supplies the direct evidence for a separate experimental annotation in LdBob promastigotes, as documented in the Results excerpt above. [QuickGO annotations for E9BDA8](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AE9BDA8) · [Boitz et al., Figure 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC5010971/#F7)

The review remains DRAFT. The Figure 7 excerpt has an open figure-verification request, and the gene validator flags the earlier manual research file because the annotation rows use the primary publications and source records.
