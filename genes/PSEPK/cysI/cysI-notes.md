# cysI curation notes

## First-pass synthesis

- Q88KB9 has the siroheme/iron-sulfur domain architecture and deposited product
  name expected for the catalytic CysI sulfite reductase hemoprotein
  [source: file:PSEPK/cysI/cysI-uniprot.txt "Sulphite reductase hemoprotein, beta subunit"].
- Q88KB9 belongs to PTHR32439, whose reviewed members include the
  ferredoxin-dependent sulfite reductase Sir P9WJ02
  [source: file:interpro/panther/PTHR32439/PTHR32439-entries.csv "P9WJ02,Sulfite reductase [ferredoxin]"]. The classical E. coli CysI P17846
  instead belongs to PTHR11493:SF47
  [source: file:interpro/panther/PTHR11493/PTHR11493-entries.csv "P17846,Sulfite reductase [NADPH] hemoprotein beta-component"].
- Q88KB9's `PTHR32439:SF9` label is not used as evidence because that subfamily
  includes misleading CobG/BLR3264 labeling. The ferredoxin-specific proposal
  rests on the broader family, the exact Sir exemplar, and pathway context.
- Pseudomonas genetics place FprA in effective sulfate assimilation and indicate
  a sulfite-reduction architecture distinct from enterobacterial CysJI
  [source: PMID:23794620 "fprA is necessary for effective sulfate assimilation by P. putida"]. These experiments used P. putida DSM 3601 rather than KT2440 and
  therefore corroborate the pathway model rather than directly assaying Q88KB9.
- The paper leaves open whether FprA transfers electrons through reduced
  ferredoxin or directly. GO:0050311 is therefore the best current functional
  model, not a claim that the exact carrier has been reconstituted.
- The OpenScientist report recovered the same PP_2371/Q88KB9 sulfite-reductase
  hemoprotein identity but followed KEGG in mapping a NADPH-dependent CysJ
  partner to PP_0860/PP_1703. I treated that donor model as disputed rather than
  as independent support because the KO-based transfer does not distinguish
  E. coli CysJ from the Fpr-class reductases implicated by PMID:23794620.

## Open issue

Reconstitute CysI with Fpr-I and candidate KT2440 ferredoxins or flavodoxins to
resolve the immediate electron donor.


## Comparative sulfate-assimilation audit — 2026-10-26

Re-reviewed all five rows. Supersedes the first-pass donor choice: the prior NEW ferredoxin-specific GO0050311 is retired and UNDECIDED, because full [PMID:23794620] leaves direct FprA transfer or carrier-mediated transfer unresolved. Positive sulfite-reduction chemistry is retained, and the general oxidoreductase term is refined to current GO0016667 sulfur-group redox activity. Live QuickGO confirmed GO0016002 is obsolete. PTHR32439 contains multiple reductase substrates and is not used as a donor assay. The old P9WJ02 comparator is CDC1551, whereas direct H37Rv experiments concern P9WJ03. OpenScientist’s CysJ assignment remains disputed; Fpr is an FAD-containing FNR, not a CysJ diflavin subunit.

Research provenance: parent already attempted Falcon (403) and Perplexity-lite (401 quota) for this batch; no generated report was fabricated. Existing PSEPK OpenScientist reports were used only as discovery. Source caches were fetched normally and never hand-edited. All original annotation payloads were preserved, with a retirement marker only for the existing CysI donor-specific NEW proposal.

## 2026-10-26 PR #5560 evidence follow-up

Consolidated the PMC URL twin into canonical PMID:23794620 after normal full-text recovery. Added the paper’s explicit direct-versus-intermediate electron-transfer uncertainty as a structured knowledge gap. No claim of a known native ferredoxin partner was introduced.

All original annotation payloads and row order are preserved. Focused validation and automatic record-section backfill pass; generated pages and append-only history record this follow-up.

## 2026-11-03 module completion (aps_dependent_assimilatory_sulfate_reduction)

(Superseded in the PR #5934 review round: the row was restored, kept `retired: true`, with action REMOVE.) Deleted the retired, non-GOA `GO:0050311 sulfite reductase (ferredoxin) activity` ISS proposal row.
It had been withdrawn earlier (left as `retired: true` / UNDECIDED for provenance) because
[source: PMID:23794620 "it also remains possible that FprA transfers electrons directly to CysI."] leaves the
immediate donor open, and FprA prefers flavodoxin in the cited biochemistry. The donor-neutral core
function (GO:0016667, part of GO:0000103) and the open BIOLOGY knowledge gap already carry the
conclusion; the withdrawn proposal remains visible in git history and in the history record for
this session. The module's Pseudomonas Fpr-linked CysI annoton likewise asserts no donor-specific GO id.

## 2026-11-03 PR #5934 review round

Restored the retired GO:0050311 ISS proposal row instead of deleting it. It keeps `retired: true` and now
has the decided action REMOVE, which withdraws the donor-specific proposal for provenance. The
donor-neutral GO:0016667 core function is unchanged.
