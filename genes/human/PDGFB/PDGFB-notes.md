# PDGFB notes

## 2026-05-13 Falcon deep research integration

Falcon synthesis supports PDGFB as a secreted PDGF ligand rather than a receptor
kinase or downstream signaling enzyme
[file:human/PDGFB/PDGFB-deep-research-falcon.md "This report summarizes **GO-relevant evidence for PDGFB as a secreted PDGF ligand**: disulfide-linked dimer formation (PDGF‑BB; PDGF‑AB), **direct binding/activation of PDGF receptor dimers (PDGFRA/PDGFRB)**, secretion/localization (extracellular space; ER/Golgi processing; ECM/HS retention), platelet α‑granule localization (only where explicitly stated), and **ligand-attributable biological processes** (pericyte recruitment/coverage; angiogenesis/blood vessel morphogenesis; limited wound-healing evidence)."].

The review decisions therefore keep receptor binding, growth factor/receptor
ligand activity, extracellular/extracellular-matrix localization, dimerization,
PDGF receptor signaling, angiogenesis, chemotaxis, and supported mural-cell or
mesenchymal responses. Receptor autophosphorylation, PI3K/AKT, ERK/MAPK,
ROS/NADPH oxidase, and transcription/miRNA terms were marked as downstream
over-annotations or modified to PDGF receptor signaling where the source really
supported ligand-triggered receptor activation
[file:human/PDGFB/PDGFB-deep-research-falcon.md "Do **not** annotate PDGFB with receptor enzymatic activities (e.g., **protein tyrosine kinase activity**, **peptidyl-tyrosine phosphorylation**) or generic downstream pathways (PI3K/AKT, ERK/MAPK, ROS) based solely on PDGFR signaling descriptions; these belong to PDGF receptors or downstream effectors, not the PDGFB ligand itself"].

## Source-defect re-review (2026-11-10)

An independent re-review of this gene's wrong-gene / wrong-reference source defects changed the following; where earlier notes above say otherwise, this section supersedes them.

- GO:0042802 / PMID:23139410: defect withdrawn (evidence depth: FULL_TEXT). Full text (PMC3523867, via WebFetch) describes the PDGF-BB homodimer in the SOMAmer co-crystal ("PDGF-BB homodimer bound to SOMAmer SL5", aptamer "crossing the homodimer interface"). IntAct curates the chains of a crystal structure as a physical association, so the paper does support PDGFB self-association. Defect deleted; reason rewritten; the abstract quote moved to review.supported_by.


## 2026-12-10 LIGANDS_IN_SIGNALING batch 7

Applied decision 4 of the LIGANDS_IN_SIGNALING project. The six PDGF receptor binding rows (including the IBA on PTN000180420, which gets a propagation_review) are MODIFYed to GO:0048018 receptor ligand activity. The core molecular function changes to GO:0008083 growth factor activity, and the description now names growth factor activity toward PDGF receptors.

## 2026-12-31 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

35 substantive negatives (41 `MARK_AS_OVER_ANNOTATED` in total, 2 `REMOVE`). This is the purest instance in the
sweep of a single argument doing all the work: **every one of the 35 said some version of the same thing** —
"downstream of PDGF receptor signaling", "not a direct PDGFB molecular function", "over-annotated for the
extracellular ligand", "not a core ligand function". Taken at face value it is an argument against annotating any
secreted growth factor to any process, since a ligand never performs what it triggers.

### The comparator check settles it, and it is not close

Asking which of these terms other secreted growth-factor ligands carry **with experimental evidence** in human,
mouse and rat:

| term | experimentally annotated ligands |
|---|---|
| `GO:0043410` pos. reg. MAPK cascade | EGF, FGF2, IGF1, TGFB1, VEGFA |
| `GO:1902533` pos. reg. intracellular signal transduction | all six queried |
| `GO:0045893` pos. reg. DNA-templated transcription | EGF, FGF2, IGF1, TGFB1, VEGFA |
| `GO:0010628` / `GO:0010629` gene expression | CSF2, EGF, IGF1, TGFB1, VEGFA |
| `GO:0051897` pos. reg. PI3K/AKT | EGF, FGF2, IGF1, TGFB1 |
| `GO:0070374` pos. reg. ERK1/ERK2 cascade | FGF2, IGF1, TGFB1 — out of **nine** annotations in all three species |
| `GO:0071363` cellular response to growth factor stimulus | FGF2, TGFB1, VEGFA |

Every query returned fewer rows than its limit and matched its hit count (no truncation, the trap that bit the MDK
audit), and every one returned its expected positives, so none is a silent false negative. **This is a deliberate
convention applied to the whole ligand class on experimental evidence.** 30 rows → `KEEP_AS_NON_CORE`: the pathway
and transcriptional consequences are genuine but peripheral to the secreted ligand and its receptor binding, which
is what "not a core ligand function" actually describes.

### What the formula missed on individual rows

- **`cellular response to mycophenolic acid` was removed as "a drug-response annotation" — and is exactly right.**
  The reason never followed the WITH/FROM column, which carries `UniProtKB:Q05028`, rat Pdgfb. The whole of
  `GO:0071506` is thirteen annotations resting on one experiment: *"Mycophenolic acid inhibits the **autocrine
  PDGF-B synthesis** and PDGF-BB-induced mRNA expression of Egr-1 in rat mesangial cells"*, which measures it
  directly — *"MPA decreased the PDGF-B protein expression and mRNA self-induction of PDGF-B"*. A properly sourced
  curator ISS from an experimental rodent annotation. **Read the WITH/FROM before calling a row baseless.**
- **Two ARBA rows are `TOO_GENERAL`, not over-annotated.** Checked directly: `GO:0010628`/`0010629`/`0045893` are
  all under `GO:0010468`, and `GO:0043410`/`0070374`/`0051897` all under `GO:1902533`. Both ARBA rows are entailed
  by terms this review now keeps.
- **`intracellular signal transduction` keeps its mark** — the one term the secreted-ligand argument actually fits.
  `GO:0035556` asserts the product conducts the cascade *inside* a cell. The ontology confirms the distinction is
  structural, not rhetorical: `GO:0035556` is a separate branch from `GO:1902533`, which is why a ligand can hold
  the regulation term and not this one.
- **`interleukin-18-mediated signaling pathway` → `UNDECIDED`.** This is the one row the comparator cannot rescue,
  because it asserts membership in a pathway run by a *different* receptor. But the cited paper is abstract-only
  and contains **no occurrence of "PDGF"** — and an abstract that does not mention the gene is a query at most,
  never grounds for overruling an IDA. Left undecided with a full-text request rather than guessed either way.
- **`superoxide-generating NADPH oxidase activator activity` (REMOVE) is upheld, and the comparator settles this
  one too.** The original reason used the right test here, because the term *is* a molecular function. Of its 126
  annotations, the experimental members are NCF1, NCF2, NCF4, NOXA1, NOXO1 and rodent orthologs — the cytosolic
  subunits that assemble on the oxidase — **plus PDGFB, alone among them.** PDGF-BB raising ROS through NOX is
  real and is kept as the two ROS process rows; that does not license giving the ligand the subunits' activity.
- **Eight bare `GO:0005515` rows were `MARK_AS_OVER_ANNOTATED`**, which validation was flagging. All are IPIs with
  no partner in WITH/FROM → `REMOVE` under the protein-binding policy. Note the ground differs from the summary
  they carried: the term goes because it names no partner and no function, not because of the ligand argument.

### Outcome

30 → `KEEP_AS_NON_CORE`, 2 → `TOO_GENERAL`, 1 → `UNDECIDED`, 1 `MARK` and 1 `REMOVE` upheld, plus 8 protein-binding
rows corrected to `REMOVE`. 1 new reference, 1 source defect, 2 full-text requests, 135 quotes verifying,
`just validate` **12 warnings → 2**.
