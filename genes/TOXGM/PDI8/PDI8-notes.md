# PDI8 notes

## Manual Literature Notes After Fetch Failures

- `just fetch-gene TOXGM A0A125YQJ0 --alias PDI8` was used because the
  Eukaryotic Pathogens candidate table lists the reviewed Swiss-Prot entry
  `PDI8_TOXGM`/`PDI` for `TGME49_211680`.
- NCBI initially rate-limited `PMID:39162526`, but a later `just fetch-pmid
  39162526 41919918` run cached the Wang et al. 2024 full text for the PDI8
  functional study. It still hit HTTP 429 for `PMID:41919918`.
- The 2024 Wang et al. paper is enough for the current review: it directly
  reports TgPDI8 ER localization, two CXXC active-site mutants, inducible
  TgPDI8 knockdown, and reduced abundance of secretory proteins after
  depletion.
- The 2026 Moen and Moreno mBio paper has PubMed identifier `PMID:41919918`
  and DOI `10.1128/mbio.03124-25`. It uses the related name TgPDIA3 for
  `TGGT1_211680`, the GT1 allele of the same locus as `TGME49_211680`, and is
  a useful follow-up for redox-dependent client trapping, recombinant GFP
  refolding, selected microneme/rhoptry maturation defects, and TgSERCA
  regulation. Because the publication cache is not present locally, none of
  those 2026 results were used as primary support in `PDI8-ai-review.yaml`.

## Annotation Decisions

- The GO:0003756 protein disulfide-isomerase activity row was accepted. Wang et
  al. genetically established that the two CXXC motifs matter for TgPDI8
  function, while the exact EC 5.3.4.1 chemistry remains curated in UniProt by
  similarity to the Neospora caninum homolog.
- The ARBA GO:0005737 cytoplasm row was marked too general under the eukaryotic
  cytoplasm policy because direct and curated evidence place PDI8 in the
  endoplasmic reticulum.
- The GO:0005783 endoplasmic reticulum row and GO:0006457 protein folding row
  were accepted as the core compartment and process.
- GO:0034976 response to endoplasmic reticulum stress was marked over-annotated.
  TgPDI8 is a constitutive ER oxidative-folding protein, but the 2024 paper does
  not show that it executes a stress-induced unfolded-protein response.
- GO:0034975 protein folding in endoplasmic reticulum was added as a new IC row
  to connect the PDI catalytic activity and ER location to the specific folding
  process.
