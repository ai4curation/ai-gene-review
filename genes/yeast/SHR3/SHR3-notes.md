# SHR3 notes

## 2026-09-29 IBA re-review

SHR3 carries three IBA rows from `GO_REF:0000033`, all traced by GOA to
`PANTHER:PTN002000498` in the `PTHR28228` SHR3 family. The repository currently
has the PTHR28228 family and subfamily in `interpro/panther/panther.obo`, but no
cached PTHR28228 PAINT TSV or PTN record. I therefore recorded the PTN in each
`propagation_review` as `SOURCE_STALE_OR_MISSING` rather than inventing
source-node details that are not locally cached.

The `GO:0005789 endoplasmic reticulum membrane` and `GO:0006888 endoplasmic
reticulum to Golgi vesicle-mediated transport` IBAs are sound core functions for
Shr3. The original SHR3 paper established it as an integral ER-membrane protein
needed for amino acid permease export from the ER [PMID:1423607], and the COPII
paper specifically described Shr3-mediated coatomer-cargo interactions and
packaging of amino acid permeases into ER-derived vesicles [PMID:10564255].

The `GO:0051082 unfolded protein binding` IBA already had the right action,
`MODIFY` to `GO:0044183 protein folding chaperone`; I added structured
`TERM_SCOPING_PROBLEM` / `GRANULARITY_MISMATCH` metadata. Kota and Ljungdahl
showed that Shr3's membrane domain prevents aggregation of amino acid permeases
in the ER [PMID:15623581]. Myronidi et al. 2023 then used scanning mutagenesis
and split-ubiquitin substrate tests to show that Shr3 selectively engages
nascent amino acid permease segments in a cotranslational, transient way
[PMID:37477900]. Those papers support an activity term, not a generic
unfolded-protein-binding term.

I also reclassified the five `GO:0005515 protein binding` IPI rows from
`MARK_AS_OVER_ANNOTATED` to `REMOVE`, following the current review policy for
generic protein binding. The interactions are not treated as false; they are
just less informative than Shr3's direct client-specific chaperone function.

## Newer-literature search

I searched 2023-2026 SHR3/YDL212W and yeast amino-acid-permease literature. The
only newer direct experimental SHR3 paper I found was Myronidi et al. 2023
[PMID:37477900], which is now cached with full text. Later search results were
either database pages, theses, or contextual citations of the 2023 JCB work and
did not alter the GO action calls.

## 2026-10-01 current-GOA refresh

- Refreshed UniProt/GOA for SHR3. The live GOA snapshot has 18 rows: the current
  PAINT export for `PTHR28228` now retains only the `GO:0005789 endoplasmic
  reticulum membrane` IBA at `PTN002000498`, while the older `GO:0006888`
  ER-to-Golgi transport and `GO:0051082 unfolded protein binding` IBA rows are no
  longer in current GOA/PAINT and were preserved as retired.
- Preserved the stale GO:0051082 IMP rows from PMID:10564255 and PMID:15623581.
  The packaging-chaperone row from PMID:10564255 now points to `GO:0140597 protein
  carrier activity`, matching SGD's new direct IDA row, and the permease-aggregation
  row from PMID:15623581 still points to `GO:0044183 protein folding chaperone`.
- Split the current IntAct protein-binding rows by their live `WITH/FROM` accessions
  and removed each as uninformative `GO:0005515` interaction curation rather than a
  Shr3 molecular activity. The no-longer-live PMID:27107014 xeno-interaction row was
  retained as retired.

## 2026-10-05 reviewer follow-up

- Clarified that all three retired `GO:0051082 unfolded protein binding` rows
  disappeared because `GO:0051082` is obsolete, not because the PTHR28228 PAINT
  node independently lost a granular chaperone assertion. The IBA
  `propagation_review` now records this as a term-obsoletion replacement rather
  than a target-specific PAINT failure, and both stale SGD IMP rows name
  obsoletion as their retirement cause.
- Considered `GO:0140309 unfolded protein holdase activity` and did not propose
  it for Shr3: the aggregation evidence supports `GO:0044183 protein folding
  chaperone` during ER membrane biogenesis, whereas the COPII-packaging evidence
  concerns export-competent permease clients and is already represented by SGD's
  live `GO:0140597 protein carrier activity` IDA row from PMID:10564255.
- Rechecked `GO:0090114 COPII-coated vesicle budding` against the local GO
  graph. OAK reports it as `part_of GO:0006888 endoplasmic reticulum to Golgi
  vesicle-mediated transport`, so the carrier core function now keeps only the
  more specific, live `GO:0090114` process. The retired `GO:0006888` IBA remains
  acceptable historical curation supported by COPII packaging evidence; UniProt
  entry version 184 still lists the old IBA even though current GOA/PAINT do not.

## 2026-11-25 shepherd follow-up

- Reviewer point 4 (the one item from the 2026-10-01 review still open): the
  `GO:0005783` HDA row cited PMID:26928762 with a quote about the SWAT-GFP
  library's methods. Checked the cached publication: `full_text_available: true`
  and zero occurrences of either "Shr3" or "YDL212W", so the quote passed the
  verbatim-substring validator while supporting nothing about this gene. The
  screen's localization call for Shr3 lives in the library dataset, not in the
  manuscript text.
- Repointed that `supported_by` to PMID:37477900, which states Shr3 is "an ER
  membrane-localized chaperone in Saccharomyces cerevisiae", and recorded in
  `reason` why the HDA row's own paper cannot be quoted for the claim. The
  action stays ACCEPT: the ER localization is well supported, and the HDA row
  itself is sound curation of a screen hit.

## 2026-12-09 shepherd follow-up

- Reviewer point 1: the retired `GO:0006888` IBA was classified
  `root_cause: NO_FAILURE_CORE`, which asserts the term is core for Shr3 — but the
  2026-10-05 pass had just removed `GO:0006888` from `core_functions` in favour of
  the more specific live `GO:0090114`. Changed it to `SOURCE_STALE_OR_MISSING`,
  which is what the row's own single `source_entities` status already said and what
  `genes/yeast/CHS7/CHS7-ai-review.yaml` uses for the same situation. The value was
  changed in step in `projects/IBA_REVIEW/rereview-2026-09-20/shr3-aap-carrier-chaperone.yaml`.
  The `ACCEPT` action is unchanged: the process is still biologically right for
  Shr3, it is simply neither core nor recoverable from the current PAINT export.
- Reviewer point 2: the `GO:0043332 mating projection tip` HDA row had the same
  defect that point 4 of the previous round fixed for `GO:0005783` — it quoted a
  gene-agnostic methods sentence from PMID:19053807. Unlike the PMID:26928762 case,
  here the cached full text does name the gene, so no `reason`-level excuse is
  needed: repointed the quote to the shmoo-tip passage that lists Shr3 among the
  COPII sorting proteins observed there. The cached text renders the citation
  superscripts as `Shr342,43`, so the verbatim quote carries them.
- Reviewer point 3: PMID:10564255 states "Aaps fully integrate into the ER membrane
  and fold properly independently of Shr3p", which PMID:15623581 and PMID:37477900
  (same group) overturned — correct topology is not correct folding, and AAPs
  aggregate without Shr3. That supersession is the whole basis of the
  `GO:0044183 protein folding chaperone` core function, so it is now recorded as a
  `findings[].finding_review` on PMID:10564255 with `finding_status: OVERTURNED` and
  PMID:15623581's abstract snippet as `supported_by`, per `docs/reference_curation.md`.
  The paper's COPII-interaction finding is untouched and still supports `GO:0090114`
  and `GO:0140597`.
- Reviewer point 5: `GO:0015031 protein transport` was the one retirement the
  2026-10-01 entry did not explain. Cause, from this PR's own UniProt diff: the line
  `DR   GO; GO:0015031; P:protein transport; IEA:UniProtKB-KW.` was dropped at entry
  version 184, so the keyword-derived IEA row is no longer in the source record. The
  row stays `KEEP_AS_NON_CORE`; protein transport is true of Shr3 but generic next to
  the retained `GO:0090114`.
- Reviewer point 6 settled by the term validator rather than by judgement: `just
  validate yeast SHR3` emitted `Label mismatch for 'GO:0140597': expected 'protein
  carrier chaperone', got 'protein carrier activity'`. So `protein carrier chaperone`
  is the current primary name and the cohort's usage is right. Corrected the two
  authored slots (the `proposed_replacement_terms` entry and `core_functions[1]`);
  left the GOA-sourced `existing_annotations` label alone, since that column is what
  the snapshot says.
