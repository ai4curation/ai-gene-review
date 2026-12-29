# MDK curation notes

## Evidence

- `just deep-research-falcon human MDK --fallback perplexity-lite` was attempted on 2026-11-26, but both configured providers were unavailable before writing a file. The review therefore uses cached UniProt, GOA, PAINT, Reactome, and publication records directly.
- Midkine is a secreted heparin-binding pleiotrophin-family ligand. UniProt summarizes its core activity as: "Secreted protein that functions as a cytokine and growth factor and mediates its signal through cell-surface proteoglycan and non-proteoglycan receptors".
- PMID:9384573 directly supports heparin binding by MDK: "Basic residues on the beta-sheet of the C-terminal domain form another heparin-binding site."
- PMID:10212223 supports PTPRZ1 binding through glycosaminoglycans and downstream neuron migration: "These results suggested that PTPzeta is a common receptor for midkine and pleiotrophin."
- PMID:12084985 supports MDK binding to glypican-2 heparan sulfate chains, clustering GPC2 and SDC3, and inducing neuronal adhesion and neurite outgrowth.
- PMID:15466886 supports MDK binding to alpha4beta1 and alpha6beta1 integrins as functional receptor complexes for osteoblast migration and embryonic neurite outgrowth.
- PMID:27445335 supports the shared PTN/MDK PTPRZ mechanism: "Upon ligand application, PTPRZ-A/B in cultured oligodendrocyte precursor cells exhibited punctate localization on the cell surface instead of diffuse distribution, causing the inactivation of PTPRZ and oligodendrocyte differentiation."

## Review decisions

- Bare `GO:0005515` protein-binding rows are removed as uninformative unless a specific MF replacement is directly supported; removal does not reject the reported physical interaction.
- The rows on growth-factor, heparin-, heparan-sulfate-, and chondroitin-sulfate-binding activity capture the conserved extracellular ligand role and are accepted.
- Human experimental rows for MDK-mediated leukocyte recruitment, Notch2/STAT3 signaling in keratinocytes, integrin-mediated migration, and neurite outgrowth were kept as non-core downstream contexts of a secreted growth factor.
- Orthology-only transfers for high-level mouse behavioral, reproductive, adrenal, auditory, brain-region-development, and generic transcription/signaling phenotypes were treated as over-annotations onto the human ligand.
- The PMIDs cached for the myocardial-infarction rows were abstract-only, and the cached abstract did not support the exact blood-vessel branching or cardiac-muscle apoptosis GO calls strongly enough to keep them.

## PTHR13850 module and GO-CAM scope

PTHR13850 itself has only the two secreted ligands MDK and PTN. The recurring mechanism in Reactome is MDK/PTN binding to chondroitin-sulfated PTPRZ, PTPRZ clustering/inactivation, and downstream ALK signaling, but a useful module would need to include PTPRZ, ALK, and integrin or catenin branches from other families. No production GO-CAM in the local `gocams/index.tsv` mentions MDK or PTN, so this PR records the Reactome-supported signaling context in the gene reviews without adding a GO-CAM review.

## 2026-12-29 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

36 `MARK_AS_OVER_ANNOTATED` rows; the 26 `REMOVE`s are all bare `GO:0005515`. **Twenty of the 36 marks carried one
sentence**, and it makes two errors at once:

> *"MDK is a secreted glycosaminoglycan-binding growth factor, but this annotation is an **orthology-only** or
> generic downstream phenotype that does not identify a **direct human MDK activity** in the named process."*

1. "Orthology-only" is not a defect — `GO_REF:0000107` **is** Ensembl Compara projection and `GO_REF:0000024` **is**
   UniProt ISS. Faulting a row for being an ortholog transfer rejects the evidence type rather than the claim.
2. "Does not identify a direct MDK activity in the named process" is **a test no secreted ligand can pass.** A
   growth factor never performs a developmental process itself — it binds a receptor and the responding cell does
   the work. The reasoning would strip the WNTs, BMPs, FGFs and SHH of nearly all their biology.

**33 of 36 marked rows have an experimental rodent donor, and every one is a dedicated midkine study** — most with
"midkine" in the title. Nine trace to a single paper: *"Disruption of the midkine gene (Mdk) resulted in altered
expression of a calcium binding protein in the hippocampus of infant mice"*, a targeted deletion. Six more rest on
*"Neuroglycan C is a novel midkine receptor involved in process elongation of oligodendroglial precursor-like
cells"* — a paper that names the receptor, the cell type and the cytoskeletal output in one experiment.

### The comparator check, and a near-miss with a false negative

Asking which of these 26 marked terms MDK's only paralog PTN shares returned **a clean zero** — exactly the
signature CLAUDE.md warns about. It was an artifact: `numberOfHits` was 221 and `limit=200` truncated the result,
and because QuickGO returns rows sorted by GO id the response stopped at `GO:0008201`, **below every term I had
asked about**. Page 2 changed the answer.

Read properly, PTN shares **exactly three** terms — `response to auditory stimulus`, `estrous cycle`, `oogenesis` —
and in each case mouse Ptn carries it **by IMP**. That is not coincidence but a signpost: the donors are
double-knockout papers, *"Mice doubly deficient in the midkine and pleiotrophin genes exhibit deficits in ...
auditory response"* and *"Female infertility in mice deficient in midkine and pleiotrophin"*. The two genes are
functionally redundant here, which is why single knockouts were uninformative and why both paralogs carry the
terms. That caveat belongs on the record — the phenotype is attributable to the pair — but it is the opposite of
an unsupported projection.

### Both directions of inflammatory regulation, each with its own papers

`negative regulation of inflammatory response` rests on *"Midkine plays a protective role against cardiac
ischemia/reperfusion injury"*; `positive regulation of inflammatory response` on two independent papers, *"The
cytokine midkine supports neutrophil trafficking ... by promoting adhesion via β2 integrins"* and *"Growth Factor
Midkine Promotes T-Cell Activation ... and Th1 Cell Differentiation"*. For a cytokine that is context-dependent
biology, not a contradiction. All four raised.

### The five marks that stand

- **`negative regulation of cell adhesion` (×2) — a role reversal, and the reason's instinct was right even though
  it named the wrong paper.** It argued from "the MK-glypican-2 study"; the donor is
  [PMID:10978312], *"Neuronal cell adhesion, **mediated by** ... midkine, is specifically **inhibited by
  chondroitin sulfate E**"*. The paper is explicit: midkine *"has been proposed to mediate neuronal cell adhesion"*,
  and *"Cell adhesion was inhibited by squid cartilage over-sulfated CS-E as well as by heparin"*. **MDK promotes
  adhesion; the glycosaminoglycan inhibits it.** Same shape as the PCSK9 rows on LDLR — and the contrast sits on
  this very gene, which carries `positive regulation of substrate adhesion-dependent cell spreading` from a
  different donor, raised here.
- **`adrenal gland development` (×2) — marker, not participant.** The donor is *"Midkine is expressed early in rat
  fetal adrenal development"*, an expression-timing study. Being present while an organ forms is not taking part in
  forming it, and an expression IDA cannot distinguish the two. Unlike every raised row, there is no perturbation —
  no knockout, no blocking antibody, no receptor.
- **`intracellular signal transduction` — the one place the review's worry about secreted ligands actually lands.**
  `GO:0035556` names signal transduction *inside* a cell; [PMID:18469519] shows extracellular MDK engaging Notch2
  and setting off Notch2/JAK2/STAT3 crosstalk **in the keratinocyte that received it**. The underlying observation
  is carried by the cell-surface and growth-factor terms this review accepts; the error is placing a secreted
  protein inside the cell it signals to.

### Outcome

31 `KEEP_AS_NON_CORE`, 5 `MARK_AS_OVER_ANNOTATED`; 12 new references, 1 source defect, 217 quotes verifying,
`just validate` ✓ 2 warnings (unchanged from baseline).
