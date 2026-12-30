# Erythromycin biosynthesis — concept notes

> Concept-level research notes for the AI gene review project. Manually authored;
> provenance recorded inline as `[source: PMID:xxxx "supporting text"]`. Gene→UniProt mappings
> verified against UniProt (organism *Saccharopolyspora erythraea* NRRL 2338,
> NCBITaxon:405948); cluster membership and product names aligned to **MIBiG BGC0000055**.
> Genes with a full review under `genes/SACEN/` are marked **reviewed**. **All 23 cluster genes
> have now been reviewed.**

## 1. Definition and scope

Erythromycin biosynthesis is the pathway that produces the clinically important macrolide
antibiotics erythromycin A–D in the actinomycete *Saccharopolyspora erythraea* (the
**representative species**). It is encoded by the contiguous *ery* cluster (MIBiG
**BGC0000055**) and combines a **modular type I polyketide synthase** with two **deoxysugar**
pathways and post-PKS tailoring:

1. **Macrolactone assembly** — the 6-deoxyerythronolide B synthase (**DEBS**; EryAI/AII/AIII)
   condenses one propionyl-CoA starter with six (2S)-methylmalonyl-CoA extenders over 6
   modules to give **6-deoxyerythronolide B (6-dEB)**.
2. **Post-PKS oxidation** — the cytochrome P450 **EryF** hydroxylates 6-dEB at C-6 →
   **erythronolide B (EB)**; **EryK** later hydroxylates at C-12.
3. **Glycosylation** — **EryBV** attaches **TDP-L-mycarose** (→ 3-O-mycarosyl-erythronolide B,
   MEB); **EryCIII** (activated by the pseudoenzyme **EryCII**) attaches **TDP-D-desosamine**
   (→ **erythromycin D**). Dedicated EryB* (mycarose) and EryC* (desosamine) enzymes build the
   nucleotide sugars.
4. **Tailoring** — **EryK** (C-12 hydroxylation) and **EryG** (3''-O-methylation of mycarose →
   cladinose) convert erythromycin D, via B and C, into **erythromycin A**.

Self-resistance is provided by **ErmE** (23S rRNA N6-adenine methyltransferase).

> **Structured module:** a machine-readable, schema-validated decomposition of this pathway
> (genes grounded to UniProt, ordered reaction steps with substrates/products, sugar-pathway
> submodules, and connections) is in **`modules/erythromycin_biosynthesis.yaml`** (validated with
> `linkml-validate -C ModuleReview`). These prose notes are the human-readable companion.

## 2. How erythromycin biosynthesis is represented in GO (and MIBiG)

- **GO biological process:** `GO:1901115` *erythromycin biosynthetic process* (child of
  `GO:0017000` antibiotic biosynthetic process / `GO:0044550` secondary metabolite
  biosynthetic process). The pathway is currently represented in GO only at the
  whole-process level plus per-enzyme MF terms; there is no GO-CAM connecting the steps.
- **Per-step MF terms** that exist: `GO:2.3.1.94`-style EC mapping for DEBS, P450 monooxygenase
  terms for EryF/EryK, `GO:0016758` hexosyltransferase for the two GTs, methyltransferase terms
  for EryG/EryCVI/EryBIII. **EC 2.4.1.278** (EryCIII desosaminyltransferase) has **no specific GO
  MF term** (flagged in `genes/SACEN/eryCIII/`).
- **MIBiG BGC0000055** is the authoritative cluster reference (23 genes). Two of its gene
  annotations are contradicted by structural/UniProt evidence — see §6.

## 3. Core components and genes

Representative species *S. erythraea* NRRL 2338. UniProt accessions and EC numbers verified.

### A. Macrolactone assembly — DEBS modular type I PKS

| Gene | UniProt | EC | Role | Status |
|---|---|---|---|---|
| **eryAI** | A4F7N8 | 2.3.1.94 | DEBS, loading + modules 1-2 | **reviewed** (`genes/SACEN/eryAI/`) |
| **eryAII** | A4F7P0 | 2.3.1.94 | DEBS, modules 3-4 | **reviewed** (`genes/SACEN/eryAII/`) |
| **eryAIII** | A4F7P1 | 2.3.1.94 | DEBS, modules 5-6 + thioesterase (releases 6-dEB) | **reviewed** (`genes/SACEN/eryAIII/`) |
| **TEII** | A4F7P6 | 3.1.2.14 | type II thioesterase (PKS proofreading) | **reviewed** (`genes/SACEN/A4F7P6/`) |

### B. Post-PKS P450 oxidations

| Gene | UniProt | EC | Role | Status |
|---|---|---|---|---|
| **eryF** | Q00441 | 1.14.15.35 | P450eryF / CYP107A1; 6-dEB C-6 hydroxylase (→ EB) | **reviewed** (`genes/SACEN/eryF/`) |
| **eryK** | P48635 | 1.14.13.154 | CYP113A1; erythromycin C-12 hydroxylase | **reviewed** (`genes/SACEN/eryK/`) |

### C. Glycosyltransferases (+ activator)

| Gene | UniProt | EC | Role | Status |
|---|---|---|---|---|
| **eryBV** | A4F7N6 | 2.4.1.- | mycarosyltransferase: TDP-L-mycarose → EB (→ MEB); paralog of EryCIII | **reviewed** (`genes/SACEN/eryBV/`) |
| **eryCIII** | A4F7P3 | 2.4.1.278 | desosaminyltransferase: TDP-D-desosamine → MEB (→ erythromycin D) | **reviewed** (`genes/SACEN/eryCIII/`) |
| **eryCII** | A4F7P2 | — | allosteric **activator** of EryCIII (heme-less P450 pseudoenzyme; see §6) | **reviewed** (`genes/SACEN/eryCII/`) |

### D. TDP-D-desosamine biosynthesis (EryC*)

| Gene | UniProt | EC | Role | Status |
|---|---|---|---|---|
| **eryCIV** | A4F7N3 | — | NDP-6-deoxyhexose 3,4-dehydratase (PLP; activity UNDECIDED) | **reviewed** (`genes/SACEN/eryCIV/`) |
| **eryCV** | A4F7N2 | — | NDP-4,6-dideoxyhexose 3,4-enoyl reductase (radical-SAM, 4Fe-4S) | **reviewed** (`genes/SACEN/eryCV/`) |
| **eryCI** | P14290 | (2.6.1.-) | PLP-dependent sugar aminotransferase (DegT/DnrJ/EryC1; see §6) | **reviewed** (`genes/SACEN/eryCI/`) |
| **eryCVI** | A4F7N5 | 2.1.1.- | TDP-desosamine N,N-dimethyltransferase (SAM) | **reviewed** (`genes/SACEN/eryCVI/`) |

### E. TDP-L-mycarose biosynthesis (EryB*)

| Gene | UniProt | EC | Role | Status |
|---|---|---|---|---|
| **eryBVI** | A4F7N4 | 4.2.1.- | NDP-4-keto-6-deoxyglucose 2,3-dehydratase | **reviewed** (`genes/SACEN/eryBVI/`) |
| **eryBII** | A4F7P4 | 1.1.1.91 | TDP-4-keto-6-deoxyhexose 2,3-reductase | **reviewed** (`genes/SACEN/eryBII/`) |
| **eryBIII** | A4F7P8 | 2.1.1.- | NDP-4-keto-2,6-dideoxyhexose 3-C-methyltransferase | **reviewed** (`genes/SACEN/eryBIII/`) |
| **eryBIV** | A4F7N7 | 1.1.1.- | dTDP-4-keto-6-deoxy-L-hexose 4-reductase | **reviewed** (`genes/SACEN/eryBIV/`) |
| **eryBVII** | A4F7N1 | 5.1.3.13 | dTDP-4-deoxyglucose 3,5-epimerase (shared by both sugar pathways) | **reviewed** (`genes/SACEN/eryBVII/`) |
| **eryBI** | A4F7P9 | 3.2.1.21 | beta-D-glucosidase (role debated; possible resistance/recycling) | **reviewed** (`genes/SACEN/eryBI/`) |

### F. Tailoring O-methylation

| Gene | UniProt | EC | Role | Status |
|---|---|---|---|---|
| **eryG** | A4F7P5 | 2.1.1.254 | erythromycin 3''-O-methyltransferase (mycarose → cladinose; C/D → A/B) | **reviewed** (`genes/SACEN/eryG/`) |

### G. Self-resistance & accessory

| Gene | UniProt | EC | Role | Status |
|---|---|---|---|---|
| **ermE** | P07287 | 2.1.1.184 | 23S rRNA N6-adenine MTase; macrolide self-resistance | **reviewed** (`genes/SACEN/ermE/`) |
| **esterase** | A4F7M9 | — | putative erythromycin esterase | **reviewed** (`genes/SACEN/A4F7M9/`) |
| **transposase** | A4F7N9 | — | transposase — not biosynthetic | **reviewed** (`genes/SACEN/A4F7N9/`; excluded from pathway) |

## 4. Pathway

```mermaid
flowchart TD
  PROP["propionyl-CoA + 6x \(2S\)-methylmalonyl-CoA"] --> A1["EryAI \(modules 1-2\)"]
  A1 --> A2["EryAII \(modules 3-4\)"]
  A2 --> A3["EryAIII \(modules 5-6 + TE\)"]
  A3 --> dEB["6-deoxyerythronolide B"]
  dEB -->|"EryF \(P450, C6-OH\)"| EB["erythronolide B"]
  EB -->|"EryBV + TDP-L-mycarose"| MEB["3-O-mycarosyl-erythronolide B"]
  MEB -->|"EryCIII +EryCII activator + TDP-D-desosamine"| EryD["erythromycin D"]
  EryD -->|"EryK \(P450, C12-OH\)"| EryC["erythromycin C"]
  EryD -->|"EryG mycarose 3-O-methyl"| EryB["erythromycin B"]
  EryC -->|"EryG"| EryA["erythromycin A"]
  EryB -->|"EryK"| EryA["erythromycin A"]

  Dmyc["TDP-L-mycarose<br/>\(EryBVI, EryBII, EryBIII, EryBIV, EryBVII\)"] -.->|donor| MEB
  Ddes["TDP-D-desosamine<br/>\(EryCIV, EryCV, EryCI, EryCVI, EryBVII\)"] -.->|donor| EryD

  ErmE["ErmE: 23S rRNA methylation \(self-resistance\)"]
```

## 5. Species coverage

The pathway is defined almost entirely in *S. erythraea* (the producer); DEBS in particular is
the textbook model modular PKS. Individual enzymes have orthologs/analogs across actinomycete
macrolide producers (e.g. oleandomycin OleP1/OleG2, pikromycin DesVII/DesVIII for the GT +
activator pair), which is why the EryCII-type GT activator is a **family** phenomenon (≥12
members). For curation, *S. erythraea* is the canonical representative.

## 6. MIBiG / annotation discrepancies (candidate upstream corrections)

1. **eryCII — MIBiG "TDP-4-keto-6-deoxy-glucose 3,4-isomerase" vs activator pseudoenzyme.**
   MIBiG places eryCII as a catalytic desosamine-pathway isomerase. The crystal structure
   (PDB 2YJN) shows it is a **heme-less cytochrome-P450 homologue with no active site** that
   **allosterically activates/stabilizes EryCIII** (which is inactive without it)
   [source: PMID:22056329 "thus, they are not active P450 enzymes"]. UniProt (A4F7P2) agrees: a P450-family
   protein that "lacks the heme-binding sites" — not a sugar isomerase. → MIBiG's catalytic
   assignment appears wrong. Captured in `genes/SACEN/eryCII/`; cross-ref `projects/PSEUDOENZYMES.md`.
2. **eryCI — UniProt legacy name "sensory transduction protein" vs transaminase. RESOLVED.**
   EryC1 is the eponymous member of the **DegT/DnrJ/EryC1 family of PLP-dependent sugar
   aminotransferases**; the GOA transaminase + PLP terms are correct. UniProt P14290's
   FUNCTION/name ("Erythromycin biosynthesis sensory transduction protein", two-component /
   DNA-binding / cell-membrane keywords) is a pre-characterization legacy misannotation,
   contradicted by the protein's own family assignment and cofactor. The review
   (`genes/SACEN/eryCI/`) ACCEPTs transaminase/PLP, MODIFYs the wrong "polysaccharide biosynthetic
   process", REMOVEs the spurious plasma-membrane location, and flags P14290 for upstream re-curation.

## 7. Curation status

> **Evidence gaps (registered):** the catalytic identities of **EryCIV** (PLP enzyme:
> 3,4-dehydratase *vs* transaminase) and **EryCV** (radical-SAM: 3,4-enoyl reductase *vs*
> ammonia-lyase) are left `UNDECIDED` — conflicting electronic annotations, no experimental
> evidence. Captured as per-gene `suggested_questions` and as a worked gap entry in
> `projects/FUNCTION_KNOWLEDGE_GAPS.md`.

- **Reviewed (23/23 — complete):** the three DEBS megasynthases (eryAI/AII/AIII); both P450s
  (eryF, eryK); both glycosyltransferases (eryBV, eryCIII) + the EryCII activator; the final
  O-methyltransferase eryG; both deoxysugar arms — desosamine (eryCI–VI) and mycarose (eryBI–VII);
  the type II thioesterase, the putative esterase, the self-resistance methylase ermE; and the
  (non-biosynthetic) transposase. Several TrEMBL sugar enzymes carry UNDECIDED catalytic specifics
  where electronic annotations conflict (`projects/BGC.md`).
- **Candidate follow-up (tractable, non-megasynthase):** the remaining EryB* mycarose enzymes
  (eryBII/III/IV/VI/VII, eryBI); ermE (resistance); the type II thioesterase/esterase.
- **Remaining:** none — the full cluster has been reviewed. Open items are GO term requests
  (e.g. EC 2.4.1.278 desosaminyltransferase, EryCIV/EryCV catalytic specifics) and two MIBiG/UniProt
  upstream corrections (§6).

## 8. References

- MIBiG BGC0000055 — gene set and product annotations.
- [source: PMID:22056329 "EryCII stabilizes EryCIII and also functions as an allosteric activator of the GT"] — Moncrieffe et al. 2012, *J Mol Biol* (PDB 2YJN).
- [source: PMID:15303858 "EryCIII converts alpha-mycarosyl erythronolide B into erythromycin D using TDP-d-desosamine as the glycosyl donor"] — Lee et al. 2004, *JACS*.
- Per-gene primary references are recorded in the individual `genes/SACEN/*/` reviews.

### Deep research companion

`erythromycin_biosynthesis-deep-research-falcon.md` (Edison/falcon; 27 citations) is a
machine-generated companion. It is **complementary** to these notes:
- *It adds* a yield-engineering / precursor-supply layer absent here — methylmalonyl-CoA
  supply, the TetR regulator SACE_5754 and its targets (SACE_0388, SACE_6149), and the
  `mmsOp1`/`ilvB1`/`bkd` precursor operons — plus recent (2023–24) literature.
- *It does not* cover the EryCII isomerase-vs-activator discrepancy or the per-gene
  deoxysugar (EryB*/EryC*) roster (its own "Uncertainty" section flags the latter gap), so
  §3 and §6 above remain the authoritative MIBiG-aligned curation.

A second, **module-grounded** deep-research report —
`modules/erythromycin_biosynthesis-deep-research-falcon.md` (Edison/falcon; 53 citations) —
was generated from the structured module (`modules/erythromycin_biosynthesis.yaml`) and follows
the per-step gene/activity outline; it adds recent mechanistic context (DEBS module-1 cryo-EM,
c-di-AMP/DasR regulation, titer engineering).

### Further literature from the deep research (PubMed-verified)

Citations surfaced by the deep-research runs were resolved (DOI→PMID) and verified against
PubMed before use (the LLM assertion alone is not sufficient).

- **Incorporated into the gene reviews:** [PMID:38501175] Bagde & Kim 2024, *Nat Prod Rep* —
  authoritative review of full-length modular type I PKS architecture (X-ray/cryo-EM/AlphaFold2,
  incl. DEBS module 1). Added to `eryAI/eryAII/eryAIII` as a structural/expert-synthesis line of
  evidence for the modular erythronolide synthase mechanism.
- **Background (concept-level, not per-gene evidence):**
  [PMID:17369815] Oliynyk et al. 2007 — complete *S. erythraea* NRRL2338 genome (cluster source);
  [PMID:11994157] Gaisser et al. 2002 — parallel oxidation pathways for 14-membered macrolactones;
  [PMID:38714645] You et al. 2024 — c-di-AMP/GlcNAc/DasR regulation of antibiotic production;
  Adamantidi et al. 2024 (doi:10.3390/pr12071533, MDPI Processes — not PubMed-indexed) — industrial
  production review. These inform context/regulation/yield but, per the wild-type curation scope,
  add little to the molecular-function/process calls, so they are recorded here rather than in the
  per-gene reviews.
