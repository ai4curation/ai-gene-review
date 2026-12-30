# FBXL14 re-review notes (2026-12)

Second look at `FBXL14-ai-review.yaml`, which had no `history/` record.

## Data refresh

`just fetch-gene human FBXL14 --force` added two PAINT rows, `GO:0019005` and `GO:0031146`
(IBA, `GO_REF:0000033`, node `PTN002547163`). UniProt Q8N1E6 is live (entry version 177).

## Phylogeny (`FBXL14-phylo.yaml`)

Both IBA rows come from the family-root node `PTN002547163`; FBXL14 (`PTHR13318:SF273`) is
20 steps below it, inside the seed clade, no PAINT loss on the path. ACCEPT both. Note
that UniProt assigns Q8N1E6 to `PTHR13318:SF190` ("PARTNER OF PAIRED, ISOFORM B") while
PANTHER's own tree places this leaf in SF273 ("F-BOX_LRR-REPEAT PROTEIN 14"); the family
metadata lists Q8N1E6 as representative member of *both*. That is the known
PANTHER-vs-UniProt subfamily disagreement CLAUDE.md describes, and neither assignment is
"fixed" here.

## Substantive changes

- **A wrong reading of PMID:36372232 corrected.** The earlier review said the paper
  "concerns an E3 ligase targeting the RNA Pol I catalytic subunit" and called the
  ComplexPortal `GO:0006355` row indirect, marking the reference LOW relevance. The paper
  is about FBXL14 itself: [source: PMID:36372232 "The screen and consequent validation experiments identified Skp-Cullin-F-box protein (SCF)FBXL14 as an E3 ligase of RPA194."], with
  siRNA validation showing FBXL14 silencing attenuates RPA194 degradation. So the row is
  directly grounded, and the evidence resolves it past the generic parent:
  MODIFY to `GO:0006356` regulation of transcription by RNA polymerase I. The reference is
  raised to HIGH relevance and a fourth core function (RPA194 turnover) added.
- **HES1 axis cited from the paper.** The second core function rested on the Falcon
  report's paraphrase of a DOI; the primary paper is PMID:29070679 (J Biol Chem 2017),
  now fetched and cited. The cache is abstract-only, so the WRPW-motif detail stays
  attributed to the report rather than asserted as a verbatim finding.
- **Protein binding policy.** Seven bare `GO:0005515` rows were KEEP_AS_NON_CORE. The five
  high-throughput SKP1 rows (PMID:27705803, 28514442, 32296183, 33961781, 40205054) are
  REMOVE: binding the ligase scaffold is not substrate recognition, so they cannot be
  refined to the adaptor term, and `GO:0019005` already states the SCF membership more
  informatively. The two SNAI1 rows (PMID:19955572, 25203322) are MODIFY to `GO:1990756`,
  since PMID:19955572 shows the interaction requires the SNAI1 destruction-motif serines
  and drives its degradation.
- **Cytoplasm policy.** Both `GO:0005737` rows were ACCEPT, which
  `projects/CYTOPLASM.md` forbids in a eukaryote; both are now KEEP_AS_NON_CORE. Not
  refined to cytosol: the cached PMID:19955572 entry is abstract-only and does not say
  whether the localization was diffuse staining or a fractionation. `GO:0005737` was also
  removed from both core functions' `locations`, leaving them without a location rather
  than with a misleading one.

## Unchanged and why

`GO:0006511` IDA, `GO:0031146` NAS and the ten Reactome cytosol TAS rows are as before.
The SNAI1 mechanism (PMID:19955572) is the anchor of the first core function and was not
disturbed.

## Literature checked but not used

Europe PMC turned up further reported substrates: TWIST1 (PMID:23375009, PMID:26257063,
PMID:36732432, PMID:34285182), CDCP1 (PMID:29973690), Thr58-phospho-c-MYC (PMID:27923907),
DUSP6 (PMID:40051291) and the zebrafish/Xenopus Mkp3 axis (PMID:22410791). None is in the
GOA and none was added as a `NEW` term in this pass: FBXL14 already carries the generic
SCF-catabolism terms that cover substrate turnover, and adding a process term per
substrate would be over-annotation. The TWIST1 axis is the best-supported of these and is
the obvious candidate if a future pass wants a substrate-specific claim.

## Open

How one LRR surface reads three unrelated degron types (phospho-SNAI1 D-S-G motif, the
linear HES1 WRPW motif, RPA194); whether the Pol I role is constitutive or
stress-restricted.
