# Curation Notes for Human `GDNF` (`UniProtKB:P39905`)

## Protein Identity, Isoforms, and Structural Architecture (`PANTHER:PTHR12173:SF1`)

- **UniProtKB**: `P39905` (`GDNF_HUMAN`, canonical isoform 1 `P39905-1` = 211 aa, sequence version 1; HGNC symbol `GDNF`, `HGNC:4232`).
- **Processing & Disulfides (`P39905`, `sv: 1`)**:
  - Signal peptide: residues 1-19; propeptide: residues 20-75 (binds `SORL1`/SorLA in acidic trans-Golgi/secretory compartments to mediate regulated secretion, `PMID:21994944`); mature secreted monomer: residues 78-211 (134 aa), N-glycosylated at `Asn126` (confirmed in `PDB:4UX8`, `PMID:25242331`) and predicted at `Asn162`.
  - Five named splice isoforms (`P39905-1` through `P39905-5`, including `alpha-pro-GDNF` = isoform 1 and `beta-pro-GDNF` = isoform 2 lacking prodomain residues 25-51, `PMID:21994944`; `file:human/GDNF/GDNF-uniprot.txt`).
  - Intramolecular cystine-knot disulfides (`gfl_cystine_knot`): `Cys118-Cys179`, `Cys145-Cys208`, `Cys149-Cys210` (corresponding to mature-chain numbering `Cys41-Cys102`, `Cys68-Cys131`, `Cys72-Cys133` in Haniu et al. 1996, `PMID:8988018`, and crystal/cryo-EM structures `PMID:25242331`, `PMID:31535977`).
  - Interchain homodimer disulfide (`gfl_interchain_dimer_disulfide`): `Cys178-Cys178'` (mature `Cys101`, `PMID:8988018`, `PDB:4UX8`, `PDB:6Q2N`).

## Receptor Signaling vs Canonical TGF-beta Superfamily Fold

- Despite sharing a distant cystine-knot scaffold (`IPR001839`) with TGF-beta2 (`PMID:8493557`, `PMID:8988018`), `GDNF` signals canonically by binding GPI-anchored co-receptor **`GFRA1`** (and with lower potency `GFRA2`, `PMID:10829012`) to assemble a symmetric **2:2:2 `GDNF`/`GFRA1`/`RET` ternary complex** (`PDB:4UX8`, `PMID:25242331`; `PDB:6Q2N`, `PMID:31535977`; `gomodel:65c57c3400001994`), bringing two `RET` receptor tyrosine kinase protomers into membrane-proximal apposition for trans-autophosphorylation and downstream `RAS`/`MAPK` and `PI3K`/`AKT` activation (`PMID:8657309`).
- `GDNF` also engages `RET`-independent cell-surface pathways via **`GFRA1`-`NCAM1`** (e.g., floor-plate sensitization of spinal commissural axons to `Semaphorin-3B` via suppression of calpain-mediated `Plexin-A1` cleavage, `PMID:22998873`), via **`SORL1` (SorLA)** for regulated secretion in the Golgi (`GO:0005794`, `PMID:21994944`) and endolysosomal clearance (`PMID:23333276`), and via high-affinity binding of its basic region to heparan sulfate glycosaminoglycan chains of **syndecan-3 (`SDC3`)** (`PMID:21200028`).
- In unliganded cells, `RET` acts as a caspase-cleaved dependence receptor whose pro-apoptotic activity is suppressed upon `GDNF` binding (`GO:2001240`, `PMID:10921886`).

## Core Developmental & Trophic Roles vs Over-Annotations in GOA

1. **Core Mammalian `SF1` Roles**:
   - **Neurotrophic survival & axon/neurite growth**: Purified as a midbrain dopaminergic survival/differentiation factor (`PMID:8493557`, `PMID:8637574`) and potent motor neuron survival factor (`PMID:7830769`), and drives enteric neural crest colonization and neurite outgrowth (`PMID:15242795`, `PMID:8657306`, `PMID:8657307`, `PMID:8657308`; human Hirschsprung disease susceptibility `HSCR3`).
   - **Metanephric kidney / ureteric bud morphogenesis (unique to amniote `SF1` within `PTHR12173`)**: Mesenchymal `GDNF` induces ureteric bud outgrowth from the Wolffian duct and sustains dichotomous ureteric bud tip branching (`GO:0001656`, `GO:0001658`, `GO:0060676`, `GO:0072107`, `GO:0090190`; `PMID:8657306`, `PMID:8657307`, `PMID:8657308`, `PMID:17229286`).

2. **Root Organelle Policy (`GO:0005794` Golgi apparatus)**:
   - Retained as `KEEP_AS_NON_CORE` (`IDA` from `PMID:21994944`) per `projects/ORGANELLES.md`: newly synthesized pro-GDNF transits through the Golgi apparatus / trans-Golgi network where SorLA sorts it into regulated secretory vesicles en route to its active extracellular destination (`GO:0005576`).

3. **Nuclear / Post-Transcriptional Annotations from `PMID:12358785` (`MARK_AS_OVER_ANNOTATED`)** *(this heading said "Erroneous"; see the 2026-12-31 follow-up below, which withdraws that framing)*:
   - Xiao et al. 2002 (`PMID:12358785`) treated human `TGW` neuroblastoma cells with extracellular `GDNF` and observed `RET`-dependent elevation of tyrosine hydroxylase (`TH`) promoter transcription and `TH` mRNA half-life (`"GDNF-induced TH expression was only observed in the cells possessing Ret protein"`). `BHF-UCL` annotated secreted `GDNF` itself with `GO:0045944` (`positive regulation of transcription by RNA polymerase II`, `IDA`) and `GO:0048255` (`mRNA stabilization`, `IDA`), as well as `TAS` rows on `GO:0008344` (`adult locomotory behavior`) and `GO:0033603` (`positive regulation of dopamine secretion`). `GO:0045944` and `GO:0048255` are `MARK_AS_OVER_ANNOTATED` (with upstream `source_defects` asking the resource to review the rows): the measurement is accepted, and what the rows overstate is participation, since the transcription and the mRNA stabilization are work done downstream of `RET` rather than by the secreted ligand. The two `TAS` rows are `UNDECIDED` pending the full text — a `TAS` needs only an author statement, so "never assayed in the paper" is not an objection to one, and the cached record is abstract-only, so the statement the curator read cannot be located. See the 2026-12-31 follow-up below.

## Audit of `GDNF-deep-research-affinage.md`

- **Strengths**: Accurately summarizes `GDNF`-`GFRA1`-`RET` receptor complex formation (`PMID:8657309`), `Gdnf-/-` renal and enteric agenesis (`PMID:8657308`), ureteric bud `PI3K`/`PTEN` and `Etv4`/`Etv5` branching circuits, `NCAM1`/`Fyn`/`FAK` signaling, `SorLA` endolysosomal turnover (`PMID:23333276`), and spermatogonial stem cell maintenance.
- **Defects recorded in `reference_review` / `source_defects`**:
  1. **Uncritical elevation of single-study `ALK5`/`Smad2/3` claim (`OVERSTATED_EVIDENCE` / `MISSING_CONTEXT`)**: Presents a single hepatic stellate cell report of direct `GDNF`-`ALK5`/`TGFBR1` binding without `GFRalpha1` or `TGFBR2` as settled canon in `Current model` and `partners` (`ALK5`), without noting that GFLs structurally diverge from canonical TGF-beta receptor-binding surfaces and lack `TGFBR2` recruitment (`PMID:25242331`).
  2. **Major literature omissions (`MISSING_STATEMENT`)**: Omits the foundational discovery and cloning of `GDNF` (Lin et al. 1993, `PMID:8493557`), cryo-EM/EM structural determination of the human `GDNF`/`GFRA1`/`RET` ternary complex (`PMID:25242331`, `PMID:31535977`), and syndecan-3 (`SDC3`) heparan sulfate receptor binding (`PMID:21200028`).
  3. **Faulty `goslim_generic` GO grounding (`WRONG_STATEMENT`)**: Assigns `GO:0098631` (`cell adhesion mediator activity` — membrane-anchored `GFRalpha1` is the trans-homophilic cell adhesion molecule induced by soluble `GDNF`), `GO:0098772` (`molecular function regulator activity`), and `GO:0005886` (`plasma membrane`) instead of `GO:0008083` (`growth factor activity`) in `GO:0005576` (`extracellular region`). None of Affinage's GO terms are imported.

## Re-review of the `PMID:12358785` rows (2026-12-31)

Follow-up to the DANRE sweep (PR #10439), where the sibling `ISS` rows on zebrafish `gdnf`
were reviewed and the argument used here was found wanting. All four rows change: the two
`IDA` rows move `REMOVE` -> `MARK_AS_OVER_ANNOTATED` and have their reasoning rebuilt, and the
two `TAS` rows move `MARK_AS_OVER_ANNOTATED` -> `UNDECIDED`.

- **The retracted argument.** Both `IDA` reasons rested on "secreted extracellular GDNF does
  not enter the nucleus to regulate RNA polymerase II or bind cytoplasmic mRNA", i.e. that a
  secreted ligand cannot carry such a term. That proves too much. Queried by term id, human
  `TGFB1` carries 3 `GO:0045944` rows, `BMP2` 7 and `VEGFA` 4 — fourteen between them, almost
  all `involved_in` with `IDA`, `IMP` or `IGI` from independent papers. GO's practice does
  annotate secreted ligands to transcription-regulation terms, so these rows follow a
  consortium convention rather than being curation errors, and the words "erroneous" and
  "conflating" are withdrawn from both rows and from the heading above.
- **What the rows become instead, and why not `REMOVE`.** The participation test asks whether
  the gene product itself does part of the work of the process. GDNF does not: positive
  regulation of Pol II transcription is work done by the transcription machinery and the
  factors acting on it, mRNA stabilization is work done by the RNA-binding proteins that hold
  the transcript, and GDNF's own activity is receptor binding at the cell surface. But the
  test's prescribed outcomes for a gene product that only regulates a process are `MODIFY` to
  the matching "regulation of" term, or `MARK_AS_OVER_ANNOTATED` where GO has none -- never
  `REMOVE`, which the enum reserves for a claim unlikely to be correct. Neither row has a
  regulation-of target: `GO:0045944` is already a regulation term, and the only such term above
  `GO:0048255` is its own parent `GO:0043488` (regulation of mRNA stability), so moving there
  would relocate the same misattribution one level up rather than name what GDNF does. Both
  rows therefore land on `MARK_AS_OVER_ANNOTATED`, with the effect belonging in a GO-CAM causal
  chain. The written-down participation test post-dates PR #10439 (`CLAUDE.md`, maintainer
  ruling of 2026-12-28 with the test added 2026-12-30), which is why the DANRE rows merged as
  `REMOVE`; the ruling says to fix such reasoning when a review is revisited, so the two
  sibling `ISS` rows on zebrafish `gdnf` are moved in the same change rather than left telling
  the opposite story about the same claim.
- **The defects soften to `PROBABLE` / `CHECK`.** `MARK_AS_OVER_ANNOTATED` sits badly with a
  `CONFIRMED` / `DELETE_ROW` request: the measurements are not in question and GO's own practice
  supports the rows, so the honest upstream message asks the resource to review whether the term
  belongs on a ligand, naming the participation reading and the family scoping, rather than
  asserting an error. The curated family review for `PTHR12173` scopes both terms
  `NOT_APPLICABLE` for every GFL member and names the human rows explicitly; that is what the
  project would act on, and the file now says so without borrowing its confidence.
- **The donor evidence is genuinely transcriptional.** Worth recording so no one re-reads this
  as a curator mistaking a signalling result for a transcriptional one: actinomycin D prevented
  the induction of TH mRNA and GDNF raised TH promoter activity [source: PMID:12358785 "GDNF significantly enhances the transcription rate of the TH gene as actinomycin D prevented the induction of TH mRNA and GDNF increased the activity of the TH promoter."]. The quote on both
  rows was previously the RET-dependency sentence, which supports the mechanism but not the
  removal; each row now quotes the measurement it concerns.
- **`GO:0048255` stands on its own evidence, not only on the family scoping.** The paper
  attributes the effect to a strengthened mRNA/protein interaction, i.e. to the RNA-binding
  protein, and calls it weak [source: PMID:12358785 "In addition, GDNF exerts a relatively weak but significant effect on the stability of TH mRNA, because GDNF delayed the degradation of TH mRNA and strengthened a special TH mRNA/protein interaction known to be relevant with TH mRNA stability."]. A claim relayed during the PR review, that no consortium convention annotates
  extracellular ligands to mRNA stabilization, is *nearly* but not strictly right and was
  checked here: of 96 human annotations to the term, nearly all are RNA-binding proteins
  (`ELAVL1`, `FUS`, `YBX1`, `PABPC1`, `LARP1`, the `TENT5` family), and one other secreted
  factor, `VIP`, carries it by `ISS`.
- **The two `TAS` rows: `MARK_AS_OVER_ANNOTATED` -> `UNDECIDED`.** Their reasons faulted the
  paper for not assaying locomotion or dopamine secretion. `CLAUDE.md` names that as the wrong
  objection to a `TAS`, which needs only an author statement and may rest on the discussion;
  the cached record for `PMID:12358785` is abstract-only (`full_text_available: false`), so the
  statement the curator read cannot be checked. Each row now carries a `full_text_request`
  (`FIND_SUPPORT`) naming what to look for.
- **`GO:0033603` is also a term mismatch, filed as a query not an error.** The abstract's
  closing statement is about dopamine *biosynthesis* through TH [source: PMID:12358785 "Thus, GDNF exerts its neurotrophic role not only in promoting cells survival, but also in affecting dopamine biosynthesis."], while the term sits under dopamine secretion, whose human
  annotations are mostly receptors, channels and the vesicle protein `SYT1`. `GO:1903181`
  (positive regulation of dopamine biosynthetic process) is what that statement would support,
  but it carries only two human annotations, both intracellular proteins, so it is recorded as
  a candidate and not proposed as a replacement. The defect is `SUSPECTED` / `CHECK`.
- **Not changed.** The three bare `GO:0005515` removals (protein-binding policy), the two
  `MODIFY` refinements (`GO:0005102` -> `GO:0030116`, `GO:0043066` -> `GO:0043524`), and
  `GO:0010468` `MARK_AS_OVER_ANNOTATED` all survive review. `GO:0010468` rests on the same
  participation reading as `GO:0045944` and is consistent with it.
