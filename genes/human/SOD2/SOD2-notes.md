# SOD2 review notes

## 2026-12-01 manual review

`just deep-research-falcon human SOD2 --fallback perplexity-lite` failed because the
runtime only exposed the `claude_code` provider and neither `falcon` nor
`perplexity` was available. I therefore reviewed the seeded GOA rows directly
against the cached UniProt record, the cached PMID records, the Reactome event
caches, and the existing PTHR11404 family review.

SOD2 is the human mitochondrial Mn-dependent superoxide dismutase. The core
function is the matrix reaction `2 superoxide + 2 H(+) = H2O2 + O2`, supported
by the UniProt catalytic-activity and cofactor text, the Reactome matrix reaction
R-HSA-3299680, and human MnSOD structural/kinetic papers such as PMID:19265433,
PMID:9537987, PMID:9537988, PMID:10852710 and PMID:11580280.

The PTHR11404 family review is already complete and covers human SOD2 in
subfamily PTHR11404:SF41. Its PAINT nodes for mitochondrion, superoxide
dismutase activity and manganese ion binding are sound for SOD2, and
`just paint-losses human SOD2` reported no IRD or IKR loss on the SOD2 lineage.

Several existing rows describe true but peripheral human-cell phenotypes of
altered SOD2 abundance: ovarian-cancer proliferation and superoxide stress in
PMID:16179351, oxidant-triggered apoptosis in PC-12 cells expressing human Mn-SOD
in PMID:12551919, angiogenic progenitor cell migration in PMID:20489163, and
hypoxic HPASMC proliferation/apoptosis/differentiation in PMID:27021683. These
were kept as non-core rather than being promoted into the main core function.

The many Ensembl Compara rows copied from rat or mouse stress-response
annotations were reviewed conservatively. When a term was a stimulus-level or
organismal response without cached human SOD2 support, I marked it
`MARK_AS_OVER_ANNOTATED`; when the cached abstract did not expose the specific
claim, as for mitochondrial nucleoid and neuron apoptotic process, I left the
row `UNDECIDED`.
