# IL1B review notes

## 2026-11-22 setup

- Issue handoff: human IL1B/P01584 is the remaining unreviewed ligand in the IL-1 signaling module.
- Regenerated inputs with `just fetch-gene human IL1B`.
  - Seeded 184 GOA annotations in `IL1B-ai-review.yaml`.
  - Cached UniProt and GOA snapshots in the IL1B gene folder.
- Cached all 56 GOA-cited PMIDs with `just fetch-gene-pmids human IL1B`.
- Tried generated deep research with Falcon, Perplexity Lite fallback, and Claude Code. All configured providers failed in this environment, so this review will use cached GOA references, UniProt, module/GO-CAM context, and manually recorded notes rather than a `IL1B-deep-research-*.md` file.

## Core review constraints

- Mature IL-1 beta is an extracellular IL-1 receptor agonist/cytokine. The 31 kDa cytosolic precursor is inactive until proteolytic processing; cached PMID:2950091 states that the IL-1 beta translation product must be processed before receptor binding, and cached PMID:1919436 supports chymase-mediated conversion of the precursor to an 18 kDa active species.
- CASP1 and microbial SpeB can process pro-IL-1 beta, but IL1B is the substrate, not the protease. `modules/il1_signaling.yaml` treats IL-1 beta maturation and GSDMD-pore release as an upstream optional submodule supplying mature IL-1 beta to IL1R1/IL1RAP signaling.
- The IL1beta GO-CAM review (`gocams/59cc772c00000000/59cc772c00000000-review.yaml`) accepts the IL1B terminal cytokine node but flags the direct CASP1-to-extracellular-IL1B edge as missing a GSDMD secretion step.
- The NLRP3 GO-CAM review (`gocams/635b1e3e00001811/635b1e3e00001811-review.yaml`) records the preferred bridge: cytosolic CASP1 cleavage is separate from GSDMD pore-mediated release of mature IL-1 beta.

## Cached full text

Full text is cached for these IL1B GOA-cited references:

- PMID:12483741
- PMID:15899045
- PMID:19032770
- PMID:19524870
- PMID:19593445
- PMID:20018408
- PMID:20027291
- PMID:20041150
- PMID:21559518
- PMID:25816133
- PMID:26020802
- PMID:26687115
- PMID:28331908
- PMID:28720735
- PMID:32719155
- PMID:33246504
- PMID:33883744

Most single-assay downstream-output references are abstract-only in the local cache. Those rows need conservative actions: keep established IL-1 beta outputs when the abstract is enough to identify the direct cytokine perturbation, but use `UNDECIDED` when the cached title/abstract cannot verify that IL1B itself was assayed.

## Citation defects

- PMID:28720735 resolves to an *Aspergillus fumigatus* PptA/phosphopantetheinyl-transferase paper, not an IL1B cytokine paper. Its two PHI-base TAS rows were removed, structured `WRONG_REFERENCE` source defects were recorded, and the top-level reference was marked `WRONG_IDENTIFIER`.
- PMID:19593445 is a BAD/prostate-cancer paper with no IL1B mechanical-response evidence. The UniProt IEP row was removed, a structured `WRONG_REFERENCE` source defect was recorded, and the top-level reference was marked `WRONG_IDENTIFIER`.
- PMID:26753638 is a TNF/mast-cell neuroinflammation review. Its generic mention of IL-1 release is not enough to establish IL1B-positive regulation of neuroinflammation, so the TAS row was downgraded to `MARK_AS_OVER_ANNOTATED` with a `CHECK` source defect.

## Review follow-up

- Parent/child action inversions were resolved after the first PR review: LPS response, positive regulation of proliferation, and Gram-positive defense were kept as non-core, while generic IL-1 response, NF-kappaB regulation, and ERK regulation were converted to `MODIFY` rows pointing to the more specific child terms that IL1B already carries.
- The remaining `MARK_AS_OVER_ANNOTATED` rows were split by evidence cluster rather than sharing one target-cell boilerplate reason. The adipocyte metabolic transfers from PMID:16865359, neural/synaptic transfers, barrier and junction rows, oral-cancer invasion rows, and other isolated target-cell outputs now state why each assertion is narrower, directionally inconsistent, or less direct than mature IL-1 beta cytokine activity.

## 2026-12-27 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

IL1B had 54 substantive negative verdicts, and unlike the other genes in this pass they were not
under one template — the reasons were written per group. The problem was elsewhere: **the review
applies one argument to two different actions.**

### The same argument, two actions

Thirty-four rows are `KEEP_AS_NON_CORE` with the reason "IL-1 beta can induce this target-cell
response through IL1R1/IL1RAP signaling. The row is retained as a non-core inflammatory output
because the core IL1B function is extracellular cytokine/receptor agonist activity." About forty
others were marked over-annotated for what is the same observation phrased as an objection — "an
adipocyte metabolic readout downstream of IL-1R signaling, not a general cytokine activity of the
ligand".

Rows of the same kind, from the same papers, were split between the two. Positive regulation of VEGF
production from [PMID:12958148] was kept; positive regulation of cell migration and of
epithelial-to-mesenchymal transition from [PMID:25204733] were marked, while positive regulation of
cell population proliferation from that same paper was kept. There is no stated criterion separating
them. **40 rows are relabelled to the action the argument supports**, 9 keep the negative verdict
because their own evidence does not reach the term, 2 become `TOO_GENERAL`, 1 `REMOVE` stands, and
2 become `ACCEPT`.

### Two rows removed a core function on a wrong-reference claim that was itself wrong

`GO:0005125` **cytokine activity** — the review's own declared core molecular function, accepted on
eight other rows — carried a `REMOVE` on row #10, and `GO:0006954` inflammatory response, accepted
on five, carried one on #59. The ground given was a `CONFIRMED` source defect asserting that
PMID:28720735 "resolves to an Aspergillus fumigatus PptA phosphopantetheinyl-transferase paper, not
an IL1B cytokine paper" and "cannot support an IL1B cytokine or inflammatory-response annotation".

The paper's full text is cached here and it **does** assay this gene product: "An increase in
relative expression of the proinflammatory cytokines interleukin-1β (IL-1β) and IL-6 in the DCs was
observed when they were challenged with either the ΔpptA or ΔpksP strains". The row was assigned by
**PHI-base**, which curates host-pathogen interactions, so a host cytokine annotated from a fungal
paper is its normal practice, not a mis-keyed citation. The claim is withdrawn. What the paper
supports is a QRT-PCR expression measurement rather than a traceable author statement about the
activity, so the remaining issue is the evidence code, recorded as a `CHECK`.

Two lessons are worth keeping: a `CONFIRMED` wrong-reference claim goes upstream as a correction
request, so it has to survive reading the paper; and `REMOVE` is never the way to deal with one row
of a term the review itself accepts eight times over.

### One wrong reference is real, and it is a 30-gene batch

`GO:0071260` cellular response to mechanical stimulus (IEP) cites [PMID:19593445], confirmed against
PubMed as "Expression of the Bcl-2 protein BAD promotes prostate cancer growth". Its full text is
cached and contains no occurrence of IL-1, IL1B or "mechanical". **The same row from the same PMID
is on 30 genes in this corpus** — CASP1, CASP5, CASP8, FADD, FAS, MYD88, BAK1, CHEK1 and a dozen
more, all assigned by UniProt, all apoptosis or inflammation genes. An IEP batch of that shape is a
gene-expression study of cells under mechanical stress whose identifier was mis-keyed. (The same row
was audited independently on FADD earlier in this pass; the batch count is what turns a single-row
suspicion into a systematic one.)

### Where the negative verdict survives

Nine rows keep it, each for a reason read off its own paper: inducing VEGF is not regulating
signalling through the VEGF receptor (`GO:0030949`, an IC one step too far); synergy between PDGF-BB
and IL-1β is not regulation of PDGF receptor signalling (`GO:0010641`); a three-cytokine mix with
expression as the read-out does not establish ectodomain proteolysis (`GO:0051044`); the paper cited
for monocyte aggregation states that "addition of IL-1beta influenced neither HA cable formation nor
CD44-mediated monocyte binding" (`GO:0070487`); the NAS for positive regulation of protein export
from the nucleus sits on a study of NF-κB nuclear *import* (`GO:0046827`); complement appears nowhere
in the paper cited for complement activation (`GO:0045917`); a vitamin D hydroxylase induction study
is not embryo implantation (`GO:0007566`); an AIM2 cytoplasmic-DNA-sensor screen is not a xenobiotic
response (`GO:0071466`); and a TNF/mast-cell review that lists IL-1 among released cytokines does not
assert neuroinflammatory regulation (`GO:0150078`).

### Two apparent contradictions that are not contradictions

Negative regulation of MAPK cascade sat beside the review's retained positive MAPK outputs, and
positive regulation of lipid catabolic process beside a negative regulation row. Both resolve on the
evidence: [PMID:16865359] shows "IL1B inhibited insulin-induced phosphorylation of the insulin
receptor beta subunit, insulin receptor substrate 1, Akt/protein kinase B and extracellular regulated
kinase 1/2 in murine and human adipocytes" — suppression of *insulin-induced* ERK, not of IL-1β's own
cascade; and the lipid rows are adipocyte lipolysis up [PMID:16865359] against foam-cell cholesterol
and triglyceride retention down [PMID:19032770], in different cell types, both measured.

### A REMOVE on an experimental mouse location

`GO:0030141` secretory granule was `REMOVE`d as an Ensembl projection. Its donor is an MGI **IDA** on
mouse Il1b from a study of IL-1β processing in the submandibular gland, and this review already keeps
lysosome rows on the grounds that secretory-lysosome release is a real part of IL-1β export. Now
`KEEP_AS_NON_CORE`.
