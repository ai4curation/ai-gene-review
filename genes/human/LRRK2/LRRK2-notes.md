
## 2026-12-27 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

All 50 negative verdicts were `MARK_AS_OVER_ANNOTATED`, and every one of them gave a **category label
in place of an argument**. There were seven labels: "is very broad", "is developmental", "is
tissue-specific", "is a high-level organismal phenotype", "is downstream", "is disease-related", "is
secondary". Three of those are the schema's own definition of `KEEP_AS_NON_CORE` — "for pleiotropic
genes, this may be the developmental processes, or other processes that are not the core function of
the gene" — and this review already applies that action to 198 rows.

### The line that is worth drawing for LRRK2

Not whether a process is downstream or tissue-specific (everything about LRRK2 is), but **what the
row's experiment did to the protein**:

- A phenotype from **removing or inhibiting the wild-type kinase** says LRRK2 participates.
- A phenotype produced only by a **pathogenic mutant, patient-derived cells, or the human protein
  expressed ectopically in another species** says what the disease allele or the transgene does.

That split gives 21 `KEEP_AS_NON_CORE`, 9 `TOO_GENERAL`, and 20 rows where the negative verdict
survives with a real reason.

### Wild-type loss of function, in several systems

The autophagy cluster is the clearest case and had been marked down four ways over. Three
independent wild-type designs support it: "LRRK2 siRNA knockdown increased autophagic activity and
prevented cell death caused by inhibition of autophagy in starvation conditions"
[PMID:19640926]; "a specific inhibitor of the kinase activity of LRRK2 was applied to human
neuroglioma cells and downstream readouts of autophagy examined" [PMID:23916833]; and "The
autophagy-lysosomal pathway is also impaired in the absence of LRRK2, as indicated by accumulation
of lipofuscin granules as well as altered levels of LC3-II and p62" in knockout mice
[PMID:20457918]. The **sign is genuinely contested** — knockdown *increases* flux while R1441C
*impairs* balance — so this review legitimately carries rows in both directions, and marking them all
down is not how that is recorded.

The kidney rows (`GO:0035564`, marked "tissue-specific") rest on the same knockout paper, in which the
kidney is the organ most affected: "LRRK2(-/-) kidneys, which suffer the greatest loss of LRRK
compared with other organs, develop striking accumulation and aggregation of alpha-synuclein and
ubiquitinated proteins at 20 months of age". The renal phenotype of *Lrrk2* nulls is among the
best-replicated facts about this gene.

Also wild-type: neurite morphology — "In contrast, LRRK2 deficiency leads to increased neurite length
and branching" [PMID:17114044], which is also the rat IMP donor behind the projected
`GO:0140058` arborization row; microglial inflammation — "LRRK2 inhibition attenuates microglial
inflammatory responses" [PMID:22302802], the rat IMP donor for both the TNF-production and
microglial-activation rows; manganese handling — "Down-regulation of LRRK2 in control and DAT
transfected HEK cells increases manganese-induced oxidative stress and cell toxicity"
[PMID:23628791]; and the fly synaptic rows, which are the one Drosophila study with a reciprocal
design — "Loss of Drosophila LRRK2 results in synaptic overgrowth, whereas overexpression of
Drosophila LRRK or human LRRK2 has opposite effects" [PMID:21159966].

### Where the negative verdict survives, with a reason

- **Mutant-only or transgene-only**: the five adult-neurogenesis rows from "bacterial artificial
  chromosome (BAC) human Lrrk2 G2019S transgenic mice" [PMID:21168496]; the mitochondrial rows
  from patient iPSC lines [PMID:22764206]; G2019S-driven p38 activation [PMID:21857923] and
  mitochondrial depolarization [PMID:22736029]; "Parkinson's disease-associated mutations in
  LRRK2 link enhanced GTP-binding and kinase activities to neuronal toxicity" [PMID:17200152]; and
  the overexpression-driven permeability-transition row [PMID:21370995].
- **Ectopic expression in flies with no loss-of-function arm**: "the ubiquitous expression of LRRK2
  increased lifespan and fertility of the flies" [PMID:19692353] — a human transgene lengthening a
  fly's life is a property of that experiment.
- **Expression-pattern donors**: spermatogenesis and striatum development are rat RGD **IEP** rows
  from mRNA atlases ("Lrrk2 transcription is first observed at postnatal day (P) 8 followed by
  increasing mRNA levels", [PMID:18272292]). Expression where a structure forms is not a role in
  forming it.
- **A field review cited as TAS**: `GO:0070585` and `GO:0090140` cite "The role of oxidative stress in
  Parkinson's disease" [PMID:24252804].
- **`GO:0006914` autophagy**: kept negative on an ontology reading rather than a label. GO's
  regulation terms are **not** descendants of the process they regulate (checked: `GO:0010508` is not
  under `GO:0006914`), so the retained regulation rows neither entail this one nor make it
  `TOO_GENERAL`; what the evidence shows is regulation, not participation.
- **`GO:0009267` cellular response to starvation**: starvation is how autophagic flux is induced, i.e.
  the assay condition. Contrast `GO:1904644` **cellular response to curcumin**, which is now kept:
  "Curcumin exposure induces expression of the Parkinson's disease-associated leucine-rich repeat
  kinase 2 (LRRK2) in rat mesencephalic cells" [PMID:19879924] — induction of the gene product by X
  is GO's standard grounds for a response-to-X term (the same convention keeps `GO:0097398` on IL1B).

### Nine rows are `TOO_GENERAL`, which is what "is very broad" actually means

Verified against the current ontology: `GO:0009653` (ancestor of the kept `GO:0048812` and
`GO:0140058`), `GO:0030154` (ancestor of the kept `GO:0030182`), `GO:0010506` (ancestor of all three
signed autophagy-regulation rows), `GO:0035640` ×2 (ancestor of the kept `GO:0035641`), `GO:0034599`
×3 and `GO:0006979` (ancestors of the kept `GO:0034614`). `GO:0048513` animal organ development is
*not* among them — it has no kept descendant here, so it stays marked, on the grounds that its only
support is an ARBA association.

### A methodological note on QuickGO paging

Two rat donor terms (`GO:1903980`, `GO:1904644`) read as "no annotation" on the first query, which
would have made both rows look baseless. The query had capped at `limit=200` and rat *Lrrk2* has 359
annotations; page 2 holds both, each an RGD experimental row. This is the failure mode CLAUDE.md
warns about — *a negative result is the fragile one* — and the tell was the same as in the GZMB case:
an unusually clean absence. Always check `pageInfo.total`.
