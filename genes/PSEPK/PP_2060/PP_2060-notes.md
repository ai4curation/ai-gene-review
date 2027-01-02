# SoxR / PP_2060 evidence audit

Reviewed 2026-12-23 UTC. Q88L75, PSEPK, reference taxon 160488.

## Identity and sequence

`just fetch-gene PSEPK soxR --uniprot-id Q88L75 --alias PP_2060` routed the
record to PP_2060 while retaining the gene symbol soxR. The downloaded record
is 151 aa, with a MerR HTH domain at 8–76, predicted DNA-binding residues
11–30, SoxR-specific TIGR01950/IPR010211 classifications and PANTHER
PTHR30204:SF0. Reading the sequence confirms C116, C119, C121 and C127,
the predicted [2Fe-2S] ligands. This is sequence evidence, not spectroscopy.
The cellular site of action is inferred from the soluble bacterial TF role;
no location assay or new cellular-component row is asserted.

## Primary evidence and its boundaries

- [PMID:16412384](https://pubmed.ncbi.nlm.nih.gov/16412384/), Park et al. 2006:
  the pre-existing cache is abstract-only and remains unchanged. The abstract
  explicitly supports heterologous reporter activation and the native deletion
  result used in the review. Full publisher access failed; no additional assay
  details are asserted. The tested native defense genes are not SoxR-dependent.
- [PMID:27895125](https://pmc.ncbi.nlm.nih.gov/articles/PMC5217672/), Kim et al.
  2017: full text cached and read. Figure 1C and the complementation methods
  test PpSoxR in E. coli EH46 with a soxS reporter. That result is distinct
  from the Acinetobacter native perturbation and SinE-binding experiments.
  The introductory strain string is KT240; the Discussion explicitly identifies
  KT2440 for PP_3522. This review does not resolve that typography into a new
  exact-accession experimental GO row.

The 2017 Discussion proposes PP_3522 as a SoxR target from a possible motif
and paraquat-associated transcript increase. It does not establish a causal
KT2440 SoxR→PP_3522 edge. No native target sidecar is created. The foreign
soxS reporter is likewise not a KT2440 regulon member. Ligand-triggered
activation is not itself a direct ligand-binding measurement.

## Annotation decisions

All six original annotation payloads are preserved. DNA binding is refined
to sequence-specific DNA binding, and transcription regulation to positive
regulation; both source rows contain the specific SoxR signature. TF activity
and [2Fe-2S] binding are accepted. Generic transcription is over-annotated
because the evidence establishes regulation, without a separate RNA-synthesis
role. No NEW rows are needed.

QuickGO definitions for GO:0006979, GO:0045893 and GO:0043565 were checked
on the review date. Oxidative-stress response is broader than resistance.
Normal mutant survival alone therefore cannot falsify it. Nevertheless, the
current InterPro process mapping overextends the native physiological evidence:
the regulatory activity is established but the endogenous oxidative-stress
output is not. The verdict is MARK_AS_OVER_ANNOTATED, not a blanket claim
that every stress response is absent. Redox-active-compound response must not
be silently equated with ROS sensing or detoxification.

## Other sources and search scope

Searches included `Pseudomonas putida SoxR KT2440`, `PP_2060 SoxR`,
`Pseudomonas putida soxR PP_3522`, and a 2025/2026 update search.

[RegPrecise 50574](https://regprecise.lbl.gov/regulon.jsp?regulon_id=50574),
version 3.2, lists seven genes in five predicted operons: PP2060,
PP2506–PP2507, PP2064–PP2065, PP3522 and PP2235. Preserve these as
comparative-genomic hypotheses. Its superoxide-pathway label is not an
independent experiment. The retained PRECISE321 source mapping cites both
RegPrecise and P. aeruginosa ChIP-exo; neither becomes native KT2440 binding.
Database reuse is not independent corroboration.

The 2026 [calcium/biofilm study](https://doi.org/10.3389/fmicb.2026.1849493)
uses KT2442 and reports soxR expression changes (Methods 2.1; Results 3.4).
Correlated expression does not identify SoxR targets or demonstrate a
SoxR-dependent oxidative response. It is a search lead, not support for
additional process or biofilm annotations.

## Retrieval and preservation

No provider research existed. The first alias-based research invocation lacked
UniProt context; rerunning with the actual PP_2060 directory supplied it.
Falcon then failed authentication (403), and the Perplexity fallback failed
quota authorization (401). Neither produced a report. Manual work is kept in
this authored notes file. The IEA-only seed yielded no PMIDs; PMID27895125
was fetched separately. FEBA was unreachable and produced no artifact; the
MOD-description wrapper skipped PSEPK. No unavailable source is represented
as successfully consulted.

The existing PMID16412384 and PTHR30204 caches were materialized before
fetching and were not modified. Retained hashes cover those files and the
new UniProt/GOA sources. The shared runtime is reused without synchronization.

## Review

Read-only annotation-reviewer consultation agreed with all six actions and
the absence of a native-target sidecar, emphasizing the broad definition of
oxidative-stress response and the organism boundaries above.
