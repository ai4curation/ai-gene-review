# OPN3 notes

Reviewed 2026-12-19 as part of the melanocortin GO-CAM batch (projects/GOCAM_MODULE_ALIGNMENT).

## Sources and limits

- Every GOA row was reviewed against `OPN3-uniprot.txt` and the publications cached under
  `publications/` for the PMIDs in `OPN3-goa.tsv`. Full text is cached for PMID:10234000,
  PMID:31097585, PMID:31380578, PMID:31730232, PMID:36869204, PMID:39083597 and PMID:39951488;
  PMID:28842328 and PMID:30168605 are abstract-only.
- Provider deep research was not available for this review, so there is no `OPN3-deep-research-*.md`.
- The PANTHER release could not be fetched (PANTHER data hosts are blocked here), so `just phylo` was
  not run and there is no `OPN3-phylo.yaml`. IBA rows were kept unless gene-specific evidence argued
  against them.
- The mouse papers behind the Compara and ISS transfers (eating behaviour, glucose import, cellular
  respiration) are not cached; those rows were judged from UniProt and the later OPN3 papers that
  summarise them.

## Open questions kept in review reasons

### Is human OPN3 a light sensor?

The review accepts both a light-independent role and a photoreceptor role, because the cached papers
support each in different cells:

- Regazzetti et al. (PMID:28842328, abstract only) report that OPN3 is the melanocyte sensor for
  blue-light hyperpigmentation, acting through calcium, CaMKII and MITF to raise tyrosinase.
- Ozdeslik et al. (PMID:31097585) found that purified human OPN3 binds 11-cis and all-trans retinal
  but has no visible absorption peak, saw no blue-light calcium response in melanocytes, and showed
  that OPN3 lowers MC1R-evoked cAMP and melanin through Gi without needing retinal binding. In their
  discussion they point out that the earlier blue-light skin work used a total dose more than 250-fold
  higher than their own physiological dose, over 33-66 minutes rather than 10 seconds, and suggest
  heating or radicals could explain the calcium rise.
- Knockdown studies in dermal fibroblasts (PMID:31380578) and keratinocytes (PMID:36869204) tie OPN3
  to UVA-evoked, pertussis toxin-sensitive calcium signalling, but neither shows photon absorption by
  OPN3 itself.

So the pro-pigmentation row (GO:0048023, PMID:28842328) and the blue-light response rows are kept as
non-core, while the anti-pigmentation rows (GO:0048022) are accepted and Gi signalling is the core
function. The two pigmentation
results may be a dose effect rather than a true contradiction. What would settle it: a spectrum of
human OPN3 outside the 200-700 nm window or with the protein peak deconvolved, and a blue-light
dose-response of melanocyte calcium and pigmentation with OPN3 knockout cells as the control.

### GO:0001750 photoreceptor outer segment (IBA): UNDECIDED

The inference comes from visual-opsin seeds that work in rod and cone outer segments. Every human
OPN3 localization in the cache is plasma membrane or cytoplasm in skin or transfected cells; UniProt
gives only tissue-level retinal mRNA. Nothing argues against the row either. The PANTHER tree (to see
which node carries the term and whether OPN3 sits under it or under a non-visual opsin clade) and any
immunolocalization of OPN3 in retina would settle it.

### Smaller points

- GO:0042752 regulation of circadian rhythm (NAS, PMID:10234000) was removed: the 1999 paper only
  raises circadian entrainment as a possibility for extraocular opsins in general.
- The OPN3-MC1R protein binding rows from PMID:31097585 were refined to G protein-coupled receptor
  binding (GO:0001664), and negative regulation of adenylate cyclase-activating GPCR signalling
  (GO:0106072) was added from the same paper. PMID:39951488 extends the same Gi mechanism to MC4R in
  hypothalamic cells and adds potentiation of Kir7.1 (KCNJ13).
