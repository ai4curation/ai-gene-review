# GSDME review notes

## Biological synthesis

In human CEM-C7 cells, GSDME-dependent mitochondrial permeabilization amplifies apoptosis; the mouse Apaf1 experiment is a separate test. [PMID:30976076](https://pubmed.ncbi.nlm.nih.gov/30976076/).

Granzyme B can directly activate the human protein; lytic outcome and total cell death are distinct readouts. [PMID:32188940](https://pubmed.ncbi.nlm.nih.gov/32188940/).

The familial deafness mutation alters splicing, whereas the physiological N-terminal product is released proteolytically. [PMID:9771715](https://pubmed.ncbi.nlm.nih.gov/9771715/).

The mutation-associated MAPK and cell-death observations remain contextual. They are not assigned to the basal precursor. [PMID:26236191](https://pubmed.ncbi.nlm.nih.gov/26236191/).

## Evidence boundaries and preparation

All 35 incoming records remain represented. The helper omitted one extension; the restored BFO:0000050/GO:0070269 atom is explicit in the raw-to-stored map. No incoming qualifier, gene-product identifier, partner, reference or evidence code was changed.

The cardiolipin decisions distinguish source provenance, and the programmed-cell-death decisions distinguish physiological inference from the original mutant assay. These differences are retained for validation instead of changing biology to obtain a status.

Primary originals and official source records were inspected manually. No provider report was generated or impersonated. Normal missing-source acquisition, genuine history, native status and rendering remain pending.

## Native acquisition

Genuine native helpers completed the 22 missing source records, preserving all 17 inherited source records byte-for-byte. Actual inputs match the frozen 35-context projection and official product declarations; the one omitted extension was restored as documented. Normal-cache titles and access flags were reconciled separately from independently read originals. History, validation and rendering results follow after execution.

## Native validation and rendering

Gene, reference, genuine CREATE-history and family checks passed. The reference validator checked one excerpt and 29 titles with no issues. The actual 951-family corpus at the native base had zero conflicts; unrelated unresolved entries remain reported. Computed review status stays DRAFT with six advisory warnings: three explicit consistency exceptions are marked stale by the table checker, while the legacy same-term checker reports the corresponding three mismatches. The source-specific and relation-specific distinctions remain intentional; no action was changed to obtain a status. The final HTML was regenerated, and source files and original contexts were preserved. Publication and later exact-head gates remain separate.

## Review follow-up — 2026-11-07

This entry supersedes the earlier action/status commentary; the earlier journal entries remain intact. Source access was investigated manually, using the original URLs and section locators in the source-evidence record. No provider report was generated.

HEK293T mutant-versus-wild-type comparisons show JNK/ERK activation and partial rescue by SP600125. The signaling response belongs to this disease-construct experiment; the experiment does not establish a normal MAPK-regulator role. [PMID:26236191](https://pubmed.ncbi.nlm.nih.gov/26236191/).

Mitochondrial targeting is supported by human CEM-C7 knockout experiments and isolated-organelle assays. The active fragment can therefore act at the mitochondrial outer membrane as well as the plasma membrane. [PMID:30976076](https://pubmed.ncbi.nlm.nih.gov/30976076/).

Familial segregation and aberrant splicing establish pathogenic hearing loss. They do not by themselves identify GSDME as a physiological participant in sound perception. [PMID:9771715](https://pubmed.ncbi.nlm.nih.gov/9771715/).

### Native completion — 2026-11-07

The existing-lane follow-up passed gene validation, strict GOA matching, all 29 reference titles and five supporting snippets, history validation and the computed-status check. The stale consistency-exception metadata was removed without changing its annotation decision; the original diagnostics remain in the execution record. Status remains DRAFT with the legacy membrane-action comparison and the core-location coverage advisory. No NEW annotation was added. All 39 normal sources and the existing ontology cache remain byte-exact. Rendering and the final sorted-cache check complete this preparation.

## Binding-policy correction — 2026-11-08

Three retained HuRI records support human GSDME–TIFA association in yeast two-hybrid assays; its physiological role remains unresolved [PMID:32296183; GSDME-source-evidence.json, HuRI.current_rows].

Following the standing ClinGen project instruction, the supported generic-binding row is retained as KEEP_AS_NON_CORE. No evidence-backed specific replacement has been established.

Direct schema, ontology-term, reference, strict GOA and history checks passed. Five excerpts and 29 titles passed reference validation. Status remains DRAFT with three advisories: the binding-policy exception and the two pre-existing membrane/location advisories. HTML was regenerated.

## Weekly compliance pass — 2026-12-04

Scope was evidence completeness, not re-adjudication. No existing action was
changed. Every annotation now carries a `review.summary`; the twelve
experimental and Reactome TAS rows that had no verbatim literature behind them
now cite one, and nine references carry `findings`.

One annotation was added, as IMP: every experiment behind it is a knockout or a
reconstitution, not a direct assay. GOA records GSDME's lytic-death terms but no
cytokine term, even though the pore performs the release step itself. The GSDME
contribution in human THP-1 macrophages has to be read in a GSDMD-null
background, because GSDME single deletion on its own does not alter
nigericin-induced cell-death parameters [PMID:33852854 "Notably, GSDME single
deletion did not alter cell death parameters in response to nigericin (Figure
S2A)"]. Measured that way, the GSDMD−/−GSDME−/− double knockout shows reduced
membrane permeabilization without full lysis relative to GSDME-sufficient
GSDMD−/− cells [PMID:33852854 "Nigericin treatment revealed greatly reduced
propidium iodide influx with a small drop in cell lysis as compared with
GSDME-sufficient GSDMD−/− cells"], and on IL-1β itself — read out by immunoblot
after nigericin or the NLRC4 activator *S. typhimurium*, not by PI influx —
double deletion prevents release of both pro- and mature p17 IL-1β
[PMID:33852854 "Double-gasdermin deletion further prevented release of both
pro-IL-1β and mature p17 IL-1β into the supernatant, indicating dependency on
GSDME"; "Thus, endogenous THP-1 GSDME is able to support movement of small ions
and IL-1β across intact cell membrane with limited actual cellular lysis."]. The
effect depends on cleavage at Asp270: re-expressing wild-type but not
non-cleavable GSDME in double-knockout cells restores mature IL-1β release
[PMID:33852854 "substantial mature IL-1β release only in wild-type,
non-inhibited GSDME-competent cells"].

The comparator check runs the right way here. GSDMD, the same-role pore-forming
gasdermin, already carries GO:0032731 by ISS and IEA (QuickGO, UniProtKB:P57764)
while GSDME carries neither it nor any other cytokine term, so the absence is a
gap rather than a convention. GO:0032611, the parent, defines production as the
appearance of the cytokine due to biosynthesis *or secretion*, so a conduit does
part of the work the term names. Positive regulation rather than the bare
production term: GSDME is not the source of the cytokine, and acts on the rate
and extent of its appearance outside the cell.

Five rows still have no literature quote, and each is a genuine absence rather
than an omission: the HuRI dataset paper (PMID:32296183) does not name GSDME or
TIFA in its cached text; the HPA cytosol row cites a GO_REF with no publication;
and the PIP2-binding, plasma-membrane IDA and cardiolipin rows all rest on
PMID:28459430, whose cached record is abstract-only and states only that the
fragment "perforates membranes". Thirty-four references still lack `findings`;
these are sequence-deposit, proteomics and GO_REF entries with no
GSDME-specific statement worth recording.
