---
title: "IBA Annotation Quality — History, Methodology & Lessons"
species: [human, MYCTU, VIBCH, SCHPO, ECOLI, CANAL, worm, yeast, ANOGA, POPTR, DANRE]
genes:
  - DPYSL2
  - CRMP1
  - DPYSL3
  - AGO4
  - UBAC2
  - CAPG
  - CRYAA
  - CRY1
  - CRY2
  - BCL2
  - EIF4E2
  - AGK
  - PIWIL1
  - cds1
  - RIMBP2
  - arnF
  - ndhA
  - ndhD
  - ndhK
  - rpoB
---

# IBA Annotation Quality — History, Methodology & Lessons

[← back to the findings page](../IBA_REVIEW.md)

This is the working log for the IBA quality project. The main page holds the
**findings**; this page holds the **process**: the dated log, how each candidate
was verified, what got retracted, and — most importantly — the lessons I want my
future self to apply before ever flagging an IBA as wrong.

---

## Lessons learned (read this before flagging any IBA)

These are written to myself. The recurring failure mode is **acting on one line of
evidence**. Flagging a curated IBA as wrong is a strong claim; treat it like one.

1. **No single source is sufficient — synthesize.** A review YAML assertion, a
   UniProt keyword, and a PANTHER node label are each individually weak. Before
   REMOVE, I should have at least two independent lines pointing the same way
   (e.g. UniProt CAUTION *and* direct enzymology; a curated NOT *and* the term
   definition).

2. **Read the GO term *definition*, not the label.** My worst miss: I called
   ATP7B's `GO:0015677` "copper ion import" a direction inversion because ATP7B is
   a copper *exporter*. But the definition is "movement into a cell **or
   organelle**," and ATP7B pumps Cu into the Golgi lumen — so the term is
   defensible. The label looked opposite; the definition was not. **Always fetch
   the definition (QuickGO/OLS) for any "directionally wrong" claim.**

3. **"By similarity" is weak; direct experiment in the target species beats it.**
   My second miss (in the *other* direction): I retracted the AGK ceramide/sphingosine
   flags because UniProt "curates" them — but the ceramide claim was only a
   propagated "By similarity" tag, UniProt *also* says "Does not phosphorylate
   sphingosine," and two papers (PMID:15939762, PMID:16269826) report no
   ceramide/sphingosine activity. Deferring to the keyword was exactly backwards.
   **Check the evidence code behind the UniProt statement (ECO:0000250 "by
   similarity" vs ECO:0000269 experimental) and read the cited paper.**

4. **Don't misread fragmented tool output.** I mis-paraphrased UniProt's "Does not
   phosphorylate sphingosine" as "phosphorylates sphingosine" from a line-wrapped
   `grep`. **Read the full FUNCTION block (`sed -n '/FUNCTION/,/-!-/p'`), not a
   keyword grep, before quoting it.**

5. **Use phylogeny / the PANTHER family composition.** Over-propagation almost
   always traces to a family node that lumps members of different
   function/specificity. Inspecting the family pays off: PTHR12358 mixes
   acylglycerol *and* sphingosine kinases (explains AGK); PTN000135648 mixes pro-
   and anti-apoptotic BCL2 members (explains the BCL2 sign error); PTN000222418
   lumps HMGCS paralogs (explains HMGCS2). **Always look at the IBA WITH/FROM and
   what the node contains.**

6. **Distinguish "absent" from "over-annotated/non-core".** HMGCS2 really does
   catalyze the HMG-CoA-synthase step (the mevalonate-pathway entry reaction); what's
   wrong is assigning it the *downstream FPP/isoprenoid* flux that belongs to the
   cytosolic paralog. That's a paralog over-annotation, not a fabricated activity —
   so the framing must be precise (over-annotation), not "it can't do this."

7. **Respect the curator (CLAUDE.md).** REMOVE is for IBA/IEA inferences I can argue
   against on biological grounds — not for second-guessing experimental annotations
   whose full text I haven't read. When I genuinely can't adjudicate, UNDECIDED.

8. **A label that "looks" like a name collision needs the WITH/FROM to confirm the
   cause.** PEX2 is biologically not in the Cdc73/Paf1 complex (solid), but the
   "old synonym PAF1" *mechanism* is unverified — the WITH/FROM is a PANTHER node,
   not a PAF1 gene. Separate "this is wrong" (provable) from "this is *why* it's
   wrong" (often a hypothesis).

9. **Read the WITH/FROM column before anything else.** It names the exact source
   proteins the IBA was transferred from. If they are the wrong family (NTN1's TF
   terms came from POU2F1/POU1F1/POU4F1; NOTCH1's axon guidance from SLIT1/2/3) or
   a single wrong paralog (ABRAXAS1's spindle terms from ABRAXAS2/Q15018; HINT2's
   cytoplasm from HINT1), that is near-mechanical evidence of error. If they are a
   broad, coherent set of true orthologs, the transfer is probably fine. I should
   pull WITH/FROM on *every* candidate, not just the puzzling ones.

10. **Uncertain ≠ wrong — leave the borderline ones (UQCRC1).** I nearly added
    UQCRC1 as a "pseudo-peptidase," but UniProt says the bc1 core subunits *"seem to
    have preserved their MPP processing properties (By similarity)"* and *"may be
    involved in"* processing UQCRFS1. That is genuinely unresolved, so the right call
    is UNDECIDED, not a confident REMOVE. Excluding it was the disciplined choice.

11. **For localization, place both compartments in the GO hierarchy first.**
    `GO:0005737` cytoplasm is defined as "the contents of a cell excluding the plasma
    membrane and nucleus, but including other subcellular structures" — and
    mitochondrion, ER, Golgi, and lysosome are all `part_of` cytoplasm. So "cytoplasm"
    is *not wrong* for a mitochondrial/ER/lysosomal protein (just imprecise); flagging
    it REMOVE is an over-reach. Valid localization REMOVEs need **mutually-exclusive**
    compartments: nucleus vs cytoplasm, plasma membrane vs internal, one organelle vs
    another. This is the same "read the definition" trap as ATP7B's copper import.

12. **Check taxon/lineage appropriateness for process terms.** The single biggest BP
    error class is processes transferred across kingdoms to organisms where they don't
    exist: inflammatory response on a mosquito Toll (from human TLR4), JAK-STAT on a
    worm (no JAK), aerobic respiration on chloroplast NDH subunits, smell perception
    on mosquito salivary OBP-fold proteins. The WITH/FROM naming a vertebrate/Drosophila
    source is the tell; GO taxon constraints catch some. Always ask "does this process
    occur in this lineage / this organelle system?"

13. **"Lacks the catalytic residues" needs the alignment, not the adjective.** A
    systematic residue pass over 17 pseudo-enzyme claims found **4 with a fully intact
    catalytic site** (CASP12, LPA, AZIN1, HSPA13). In each the protein really is
    inactive, so the conclusion survived — which is exactly why the error is easy to
    miss. The mechanism was truncation, a blocked activation junction, loss of substrate
    contacts, and a different domain respectively. Either run
    [`catalytic_residue_check.py`](msa/catalytic_residue_check.py) or describe the defect
    you can actually support. Corollary: verify the *identity* of a catalytic positive
    control before trusting the contrast — a mislabelled control (PGRP-LE for PGRP-LB)
    makes real enzymes look degenerate.

---

## 2026-11-11 — High-distance & shallow-parent IBA curation batches (Batches A–E: PRs #6213, #6236, #6271, #6289, and #6482)
## 2026-11-21 — Every IBA removal re-judged against the PAINT tree

In November 2026 every IBA row a gene review marked `REMOVE` (788 rows in 561 reviews)
was re-judged against its PANTHER family tree and the PAINT node annotations. The
protocol, scripts and per-row records are in
[IBA_REVIEW/rereview-2026-11-21](rereview-2026-11-21/README.md).

| | Rows |
|---|---:|
| Live rows re-judged against the tree | 735 |
| REMOVE upheld | 658 |
| Action changed | 77 |
| PAINT no longer propagates the term | 53 |

A removal was upheld only on a ground that can be stated against the tree: loss or
divergence in the target's clade (359 rows), an IBD placed above the clade that holds
the experimental seeds (188), a seed annotation that is itself wrong (73), or a term
that does not exist in the target's lineage (38). Each upheld row names the PAINT
change it asks for and the node.

The 77 changed rows had been removed for reasons that are not grounds: no experimental
data on the gene, a short donor list, redundancy with another row, an obsolete term, or
a claim about where the seeds sit that the tree contradicts. Fifty-one became
`MARK_AS_OVER_ANNOTATED`, twelve `MODIFY`, nine `KEEP_AS_NON_CORE` and five `UNDECIDED`.
A reason that argued absence of evidence and cited no PAINT node changed action 31 percent
of the time (18 of 58 rows); a reason that cited a node, 7 percent (30 of 416).

### Scoring removals against later PAINT snapshots

A reviewed removal is a prediction about PAINT, and it can be scored. A script replays
each row's propagation through every dated PAINT snapshot of the pinned PANTHER release
(11 snapshots, September 2024 to August 2026) and dates the review's first `REMOVE`
from git history.

| Outcome | Rows |
|---|---:|
| Predicted: the review said REMOVE while PAINT still carried the term | 4 |
| Order undetermined: the review fell between two snapshots | 8 |
| Agreed after: PAINT had already dropped the term, and the review worked from a GOA file that still listed the row | 31 |
| Not a leaf: the gene is not on a readable tree | 8 |
| Still propagated | 737 |

The four predictions:

| Gene | Term | What PAINT did |
|---|---|---|
| human/CASP14 | positive regulation of neuron apoptotic process | added a loss |
| yeast/ACL4 | mitochondrion targeting sequence binding | withdrew the IBD |
| yeast/SIR3 | mitotic DNA replication checkpoint signaling | withdrew the IBD |
| yeast/LPL1 | monoacylglycerol lipase activity | moved the IBD off the lineage |

The 31 rows in the third line are independent agreement and not prediction: the
reviewer could not see PAINT's change, but PAINT made it first. Snapshots are months
apart, so only a loss record, which carries its own date, fixes the order to the day.

The 658 upheld removals are open predictions. Re-running
`upstream_outcomes.py` after each new snapshot scores them. It checks whether PAINT
dropped the term, and does not yet check whether PAINT's change is the one the row
asked for.

What this pass changed in how removals are reviewed, and the patterns it added to the
findings page (18 to 22), are on the [main page](../IBA_REVIEW.md#what-needs-action-now).

## 2026-11-11 — High-distance & shallow-parent IBA curation batches (Batches A–D: PRs #6213, #6236, #6271, and #6289)

Continued systematic triage of candidates surfaced by
`uv run python projects/IBA_REVIEW/single_organism_distance.py --candidates --all-regimes`
across five 5-gene batches (**25 genes total**), refreshing the corpus-wide distance tables
in [`single-organism-distance.md`](single-organism-distance.md) across all **31,829 positive
GOA `IBA` rows** (**8,238 GOA genes**, **8,224 reviewed**; **4,585 non-self single-organism
IBAs**, **4,469 rated**; **10,028 rated non-self resolved IBA rows** with known donor lineages,
**10,183 incl. 155 in Tier 0**):

- **Batch A — Single-donor (`R1`) metabolic/vesicle role conflations & paralog sibling harmonization ([PR #6213](https://github.com/ai4curation/ai-gene-review/pull/6213)):**
  - `human/GNMT` (`GO:0006111 regulation of gluconeogenesis`, `R1` Tier 1 from mouse `Gnmt` `MGI:MGI:1202304` via `PTN001046627`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `rat/Gnmt`).
  - `human/PKM` (`GO:0032869 cellular response to insulin stimulus`, `R1` Tier 1 from rat liver `Pklr` `RGD:3336` via `PTN000212861`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `human/PKLR`, plus retirement of no-op self-replacement `MODIFY` rows and disputed PKM2 protein-kinase claims citing `PMID:26300261`).
  - `DANRE/fen1` (`GO:0030145 manganese ion binding`, `R1` Tier 3 from mouse `Fen1` `MGI:MGI:102779` via `PTN000871763`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `human/FEN1`).
  - `human/COPG1` & `human/COPG2` (`GO:0009306 protein secretion` from *Drosophila* `gammaCop` `FB:FBgn0028968` and `GO:0006888 ER to Golgi vesicle-mediated transport` from *S. cerevisiae* `SEC21` `SGD:S000005231` via `PTN000029440`; `KEEP_AS_NON_CORE`/`MODIFY` $\to$ `MARK_AS_OVER_ANNOTATED` as retrograde COPI role conflations).
- **Batch B — Shallow parent `IBA`/`IEA` terms refined from `KEEP_AS_NON_CORE` to `MODIFY` ([PR #6236](https://github.com/ai4curation/ai-gene-review/pull/6236)):**
  - `PSEAE/secF` (`GO:0015031 protein transport`, `R2` from *E. coli* `secD|secF` via `PTN000763987`, plus `IEA` parent terms $\to$ `MODIFY` to `GO:0043952 protein transport by the Sec complex`).
  - `yeast/PTM1` (`GO:0016020 membrane`, `R1` via `PTN000043866` and `IEA` $\to$ `MODIFY` to `GO:0000139 Golgi membrane` and `GO:0031901 early endosome membrane`).
  - `BACSU/spoVD` (`GO:0071555 cell wall organization`, `R1` from *E. coli* `ftsI` via `PTN000016686` and `IEA` $\to$ `MODIFY` to `GO:0042244 spore wall assembly` and `GO:0009252 peptidoglycan biosynthetic process`).
  - `DICDI/dmtA` (`GO:0032259 methylation`, `R1` Tier 6 from *Arabidopsis* `OMT1` via `PTN000419655` $\to$ `MODIFY` to `GO:0031148 DIF-1 biosynthetic process`).
  - `human/JAK1` (`GO:0035556 intracellular signal transduction`, `R1` Tier 4 from *Drosophila* `hop` via `PTN000786796`, plus `IEA`/`TAS` $\to$ `MODIFY` to `GO:0007259` and `GO:0019221`).
- **Batch C — Cross-kingdom organelle context, acentrosomal spindle divergence, and `KEEP_AS_NON_CORE` rationale cleanups ([PR #6271](https://github.com/ai4curation/ai-gene-review/pull/6271)):**
  - `DROME/nudE` (`GO:0007020 microtubule nucleation`, `R4` Tier 4 via `PTN000100519`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `worm/nud-2` and `EMENI/nudE`).
  - `SCHPO/pik3` (`GO:0005777 peroxisome`, `R1` Tier 3 from *S. cerevisiae* `VPS34` `SGD:S000004240` pexophagy context via `PTN000005955`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `worm/vps-34`).
  - `yeast/AHP1` (`GO:0005777 peroxisome`, `R3` Tier 5 via `PTN000046537`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `SCHPO/pmp20`).
  - `XENLA/gbx2` (`GO:0051960 regulation of nervous system development` rationale cleanup matching `human/GBX2`) & `yeast/YMR1` (`GO:0016020 membrane` rationale cleanup matching `human/MTMR12`).
- **Batch D — Deep-node eukaryotic/metazoan over-propagations, broad PPP5C/BSU1/PPEF ancestor lumping, and shallow parent `MODIFY` refinements ([PR #6289](https://github.com/ai4curation/ai-gene-review/pull/6289)):**
  - `human/TOMM20` (`GO:0016031 tRNA import into mitochondrion`, `R1` Tier 5 from *S. cerevisiae* `TOM20` `SGD:S000003314` via `PTN000277108`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED` with `LINEAGE_OR_TAXON_MISMATCH` because yeast co-imports cytosolic $\text{tRNA}^{\text{Lys}}_{\text{CUU}}$ via pre-Msk1p/Tom20 whereas human mitochondria encode a complete 22-tRNA set including `MT-TK`; plus `GO:0030943` `MODIFY` $\to$ `GO:0140436` `propagation_review` and `IEA` `MODIFY` refinements).
  - `human/SGPP2` (`GO:0046839 phospholipid dephosphorylation`, `R1` Tier 5 from *S. cerevisiae* `LCB3` `SGD:S000001761` via `PTN000384324`; `KEEP_AS_NON_CORE` $\to$ `MODIFY` to `NTR` (`sphingoid base-1-phosphate dephosphorylation`, paired with a `proposed_new_terms` entry under `GO:0046839`) because `SGPP2` specifically dephosphorylates sphingoid-base 1-phosphates rather than glycerophospholipids (`PMID:12411432`), and `GO:0005783 endoplasmic reticulum` `IDA` $\to$ `ACCEPT` per the root-organelle policy).
  - `human/PFAS` (`GO:0005737 cytoplasm` and `GO:0006164 purine nucleotide biosynthetic process`, `R4` via `PTN008493809`; `ACCEPT` $\to$ `MODIFY` to `GO:0005829 cytosol` and `GO:0006189 'de novo' IMP biosynthetic process` as `TERM_SCOPING_PROBLEM` / `GRANULARITY_MISMATCH`).
  - `worm/pef-1` (`GO:0005634 nucleus`, retained as `REMOVE` with `propagation_review`, and `GO:0005829 cytosol`, `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED` with `propagation_review`, both `R4` Tier 4 propagated at the broad `PP5/BSU1/PPEF` ancestor node `PTN001362369` from non-acylated soluble `PPP5C`/`BSU1`/`BSL1` phosphatases whereas *C. elegans* PEF-1 is constitutively myristoylated at Gly-2 and palmitoylated at Cys-3 to anchor at the plasma membrane and sensory ciliary axoneme, `PMID:11312268`, `PMID:39550471`; plus `IEA` `MODIFY` refinements).
  - `worm/sir-2.1` (`GO:0005637 nuclear inner membrane` and `GO:0033553 rDNA heterochromatin`, `R1` Tier 4 from human `SIRT1` `UniProtKB:Q96EB6` via `PTN000872223` at `Bilateria`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED` because mammalian lamin-A inner-membrane and eNoSC nucleolar rDNA silencing complex localizations are not demonstrated for *C. elegans* SIR-2.1, which acts at subtelomeric and dosage-compensated X-chromosome chromatin, `PMID:19380489`, `PMID:22393255`; plus `GO:0016740` and `GO:0010468` `MODIFY` refinements).
- **Batch E — Legacy cross-supergroup ER-membrane over-propagation, vertebrate `TOP2A`/`TOP2B` subfunctionalization, obsolete GO replacement harmonization, and shallow `cytoplasm` / `pyrimidine` refinements ([PR #6482](https://github.com/ai4curation/ai-gene-review/pull/6482)):**
  - `human/DNAJC25` (`GO:0005789 endoplasmic reticulum membrane`, `R1` Tier 6 from *Oryza sativa* `ERDJ7` `UniProtKB:Q2QUP1` via legacy 2018 PAINT node `PTN002544518` shared between `PTHR44176` and `PTHR44653` at `Eukaryota`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED` with `COMPARTMENT_OR_COMPLEX_MISMATCH` because rice donor `Q2QUP1` is a soluble ER-lumenal protein without transmembrane domains whereas human `DNAJC25` has three predicted transmembrane helices and stays at `GO:0016020 membrane` (`ACCEPT`) alongside `GO:0031072 heat shock protein binding` (`NEW` `IC`); plus `NO_FAILURE_NON_CORE` `propagation_review` on `GO:0006457 protein folding` from *S. cerevisiae* `ERJ5` `SGD:S000001937` on `PTN002544518`).
  - `worm/atg-18` (obsolete `GO:0034045 phagophore assembly site membrane` via `PTN000132136`; `MARK_AS_OVER_ANNOTATED` $\to$ `MODIFY` to `GO:7770114 phagophore membrane` with `TERM_SCOPING_PROBLEM`, harmonizing with sibling `human/WIPI2`, plus structured `propagation_review` on retained Tier 3–5 selective-autophagy and adaptor IBAs `GO:0030674`, `GO:0000425`, `GO:0044804`, and `GO:0061723`).
  - `SCHPO/ura7` (`GO:0005737 cytoplasm`, `R1` Tier 5 from *Drosophila* `CTPsyn` `FB:FBgn0266452` via `PTN000167476`, plus `HDA` `PMID:16823372`, changed from `ACCEPT` $\to$ `TOO_GENERAL` because those rows' own evidence stops at `cytoplasm` while `GO:0005829 cytosol` and `GO:0097268 cytoophidium` are accepted on the review; and `GO:0019856 pyrimidine nucleobase biosynthetic process`, `R1` Tier 3 from *S. cerevisiae* `URA7` `SGD:S000000135` via `PTN000167473`, updated `MODIFY` replacement from `GO:0006221` `TOO_GENERAL` to `GO:0006241 CTP biosynthetic process` with `propagation_review`).
  - `human/GYG1` (`status: INITIALIZED` $\to$ `COMPLETE`; `GO:0005737 cytoplasm`, `R3` Tier 4 from `PomBase:SPAC5H10.12c|PomBase:SPBC4C3.08|PomBase:SPBC4C3.09|WB:WBGene00006863` via `PTN000127027`, plus `IEA` and 2 `ISS` rows, changed from `ACCEPT` $\to$ `TOO_GENERAL` with `propagation_review` alongside adding `GO:0042587 glycogen granule` as a `NEW` `IC` row and `ISS` `GO:0005634 nucleus` `propagation_review`).
  - `human/TOP2B` (`GO:0000819 sister chromatid segregation`, `R4` from single-`TOP2` invertebrate/fungal donors `FB:FBgn0284220|PomBase:SPBC1A4.03c|WB:WBGene00010785`, and `GO:0000712 resolution of meiotic recombination intermediates`, `R1` Tier 5 from *S. pombe* `top2` `PomBase:SPBC1A4.03c`, both on eukaryotic root node `PTN000018888`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED` with `WRONG_ORTHOLOG_OR_PARALOG` and `FUNCTIONAL_DIVERGENCE` because pre-duplication mitotic/meiotic chromosome-segregation roles partition to vertebrate `TOP2A` `PTHR10169:SF14` whereas `TOP2B` `PTHR10169:SF36` diffuses into the cytosol during mitosis, `PMID:9049244`, and acts in interphase transcription and post-meiotic spermatid chromatin remodeling, `PMID:21228215`).

**Synthesized impression across Batches A–E:** The remaining `--candidates` hits fall cleanly into two buckets:
1. **True biological over-propagations (`MARK_AS_OVER_ANNOTATED` / `REMOVE`)** driven by (a) lineage-specific organelle or metabolic specializations seeded deep at `Eukaryota`/`Opisthokonta`/`Bilateria` (`DNAJC25` ER membrane from soluble ER-lumenal rice `ERDJ7` across legacy merged node `PTN002544518`, `TOMM20` tRNA import from yeast, `pik3`/`AHP1` peroxisome, `sir-2.1` mammalian lamin-A/eNoSC sub-compartments), (b) broad PANTHER ancestor nodes that lump distinct subfamilies or pre-duplication single-copy orthologs with diverged vertebrate paralogs (`TOP2B` inheriting mitotic/meiotic chromosome segregation from single-`TOP2` fungal/invertebrate donors on `PTN000018888`, `pef-1` lipid-anchored ciliary RdgC/PPEF lumped with soluble nuclear/cytosolic PP5/BSU1 at `PTN001362369`), or (c) experimental assay/indirect-effect conflations on a single donor (`GNMT` gluconeogenesis, `PKM` liver `Pklr` insulin response, `COPG1`/`COPG2` retrograde COPI vs anterograde ER-to-Golgi/secretion).
2. **Valid homology transfers of overly general or obsolete GO terms (`MODIFY` or `TOO_GENERAL` with `TERM_SCOPING_PROBLEM` / `GRANULARITY_MISMATCH`)** where earlier reviews used `KEEP_AS_NON_CORE`, `ACCEPT`, or `MARK_AS_OVER_ANNOTATED` while a more specific `is_a`/`part_of` descendant or replacement term is supported (`PFAS`, `ura7`, `GYG1`, `atg-18`, `secF`, `PTM1`, `spoVD`, `dmtA`, `JAK1`) or where a specific child term (`NTR: sphingoid base-1-phosphate dephosphorylation` under `GO:0046839` for `SGPP2`) is needed in `proposed_new_terms`.

---

## 2026-11-06 — Donor-support topology regimes ($d_{\text{MRCA}}$ vs $d_{\text{LCA}}$) and single-clade jump audit

Extended [`single_organism_distance.py`](single_organism_distance.py) (`--regimes`, `--all-regimes`) and
[`single-organism-distance.md`](single-organism-distance.md) across all 28,945 positive GOA
`IBA` rows (7,337 GOA genes; 3,988 non-self single-organism IBAs, 3,890 rated; 5,422 non-self
multi-organism resolved IBAs, 5,356 rated) to compare the **donor-set MRCA clade depth
($d_{\text{MRCA}}$)** against the **closest donor–target LCA depth ($d_{\text{LCA}}$)** across
all 9,090 rated non-self resolved IBA rows with known donor lineages (9,246 incl. 156 in Tier 0),
deduplicating dual-namespace seed tokens (`canonical_seed_gene`) and cross-tabulating with
PANTHER subfamily status (`SAME_SF` vs `CROSS_SF`):

1. **R1 — Single donor gene (`1 taxon, 1 distinct seed`, $n = 3{,}139$)**: **12.7% Fail**, **4.7% `REMOVE`** (7.6% Refine).
2. **R2 — Multi-paralog single taxon (`1 taxon, >= 2 distinct seeds`, $n = 744$)**: **12.5% Fail**, **4.7% `REMOVE`** (7.0% Refine) — confirming that multiple co-annotated paralogs in a single donor organism do not reduce over-propagation risk overall, and reverse above `R1` in Tiers 3–4 (**19.2% Fail, 6.9% `REMOVE`**, $n = 261$, vs **13.2% Fail** in `R1`) and small-$n$ Tier 6 plant-to-fungi/animal jumps (**48.0% Fail, 24.0% `REMOVE`**, $n = 25$).
3. **R3 — Multi-species single-clade jump (`>= 2 taxa`, $d_{\text{MRCA}} > d_{\text{LCA}}$, $n = 1{,}262$)**: **11.2% Fail**, **4.0% `REMOVE`** (7.0% Refine) — demonstrating that multi-species IBAs whose donors all coalesce inside a single donor clade before jumping to the target (e.g., `mouse` + `rat` $\to$ `worm`/`yeast`, `worm` + `fly` $\to$ `human`, or two bacteria $\to$ `human`) fail at nearly twice the rate of phylogenetically bracketed transfers (**12.0% vs 5.4% Fail** in Tiers 3–4; **15.2% vs 7.9% Fail** in Tiers 5–7).
4. **R4 — Phylogenetically bracketed multi-species (`>= 2 taxa`, $d_{\text{MRCA}} \le d_{\text{LCA}}$, $n = 3{,}945$)**: **5.8% Fail**, **2.1% `REMOVE`** (7.6% Refine) overall, splitting into **3.0% Fail (`1.4% REMOVE`, $n = 1{,}353$; strict all-donor match: 3.1% Fail, `1.4% REMOVE`, $n = 795$)** for `R4 + SAME_SF` vs **9.9% Fail (`3.7% REMOVE`, $n = 1{,}182$)** for `R4 + CROSS_SF` when the target and resolved donors sit in different PANTHER subfamilies.

Following the merge of the single-organism sibling harmonization and high-distance re-review
batches ([PR #5857](https://github.com/ai4curation/ai-gene-review/pull/5857) and
[PR #5861](https://github.com/ai4curation/ai-gene-review/pull/5861)), audited retained high-distance
Regime 2, Regime 3, and `R4 + CROSS_SF` rows and identified **5 additional candidate genes** for curation re-review ([PR #6157](https://github.com/ai4curation/ai-gene-review/pull/6157)):
- `ANOGA/DNAAF1` (`GO:0007368 determination of left/right symmetry`, Regime 3 Tier 4 jump from `Euteleostomi` donors `Danio rerio|Homo sapiens` via `PTN002915666`; `KEEP_AS_NON_CORE` $\to$ `REMOVE`).
- `human/ASAH2` (`GO:0042759 long-chain fatty acid biosynthetic process`, Regime 3 Tier 7 jump from `Bacteria` donors `M. tuberculosis|P. aeruginosa` via `PTN004377481`; `ACCEPT` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `DANRE/asah2`).
- `human/PARD3B` (`GO:0007155 cell adhesion`, a Regime 3 Tier 4 jump from `Ecdysozoa` donors `C. elegans par-3|D. melanogaster baz`, and `GO:0000226 microtubule cytoskeleton organization`, a Regime 4 Tier 1 `CROSS_SF` transfer from `FB:FBgn0000163|MGI:MGI:2135608|WB:WBGene00003918` across the vertebrate `Pard3` `SF10` vs `Pard3b` `SF4` duplication via `PTN001046835`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `HORSE/PARD3B`).
- `worm/pdr-1` (`GO:0005783 endoplasmic reticulum` and `GO:0005794 Golgi apparatus`, Regime 3 Tier 4 jump from `Euarchontoglires` donors `Homo sapiens|Rattus norvegicus` via `PTN000188399`; `UNDECIDED` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `DROME/park`).
- `human/ABHD2` (`PTHR10794:SF45`; `GO:0051792 medium-chain fatty acid biosynthetic process` from 3 *S. cerevisiae* fermentation esterase paralogs `EHT1|EEB1|YMR210W` `SGD:S000000381|SGD:S000004823|SGD:S000006016` and `GO:0051793 medium-chain fatty acid catabolic process` from `SGD:S000000381|SGD:S000006016` via `PTN000082647`, Regime 2 Tier 5; `KEEP_AS_NON_CORE` $\to$ `REMOVE` on `GO:0051792` and `MARK_AS_OVER_ANNOTATED` on `GO:0051793`).

---

## 2026-10-28 — Quantitative phylogenetic distance analysis for single-organism IBAs

Built [`single_organism_distance.py`](single_organism_distance.py) and
[`single-organism-distance.md`](single-organism-distance.md) to quantify how far up and
down the tree single-organism IBAs travel across all 25,298 positive GOA `IBA` rows
(6,382 GOA genes, 6,379 reviewed; 3,517 non-self single-organism IBAs across 2,165 genes;
3,433 rated: 3,426 with resolved donor lineage and 7 in `Tier 0`). Defined four
complementary metrics and separated **Propagation Failure (`Fail` = `REMOVE` +
`MARK_AS_OVER_ANNOTATED`)** from **Term Granularity Refinement (`Refn` = `MODIFY` +
`TOO_GENERAL`)**:

1. **Taxonomic LCA Clade Depth ($d_{\text{LCA}}$) & Branch Steps ($s_{\text{up}} + s_{\text{down}}$):**
   Propagation failure (`% Fail`) rates climb from **8.0%** (`REMOVE` **2.6%**, 14.0% total
   downgraded, $n = 1{,}346$) in close clades (Tier 1) and **12.2%–13.6%** (`REMOVE`
   **4.6%–5.9%**) in phylum/Bilateria splits (Tiers 3–4; small-$n$ Tier 2 has $n = 73$ with
   1.4% Fail, 0.0% `REMOVE`, and 16.4% `MODIFY`/`TOO_GENERAL` refinement) to **13.7%**
   (`REMOVE` **5.4%**, $n = 735$) across Opisthokonta/Amorphea (Tier 5), **19.3%**
   (`REMOVE` **10.8%**, $n = 83$) at Eukaryota root (Tier 6), and **22.6%** (`REMOVE`
   **15.0%**, 31.6% total downgraded, $n = 133$) at `LUCA` (Tier 7).
2. **Excess PAINT Node Depth ($\Delta_{\text{depth}} = d_{\text{LCA}} - d_{\text{PTN}}$):**
   Calibrated on close donor–target pairs ($d_{\text{LCA}} \ge 6$, $n = 1{,}538$ total: 785 in
   cached PAINT families with an explicit node taxid, 226 in cached families with an unrecorded
   blank `taxon:` in `*-paint.tsv`, and 527 uncached), single-organism IBAs whose `IBD` was placed at
   `LUCA`/`Eukaryota`/`Opisthokonta` ($d_{\text{PTN}} \le 1$, $n = 121$) or intermediate
   pre-vertebrate clades ($2 \le d_{\text{PTN}} \le 5$, $n = 252$) have a **7- to 8-fold
   higher `REMOVE` rate** (**4.1%** and **3.6%**, with **8.3%** and **7.1%** Fail, **14.9%** and
   **13.9%** downgraded) than those scoped within the clade/Vertebrata ($d_{\text{PTN}} \ge 6$,
   $n = 412$: **0.5%** `REMOVE`, **6.6%** Fail, **13.6%** downgraded). Rows with an unrecorded blank
   `taxon:` string ($n = 226$) show **8.4%** Fail and **4.9%** `REMOVE` (**12.4%** downgraded).
3. **PANTHER Subfamily Dilution (`CROSS_SF` vs `SAME_SF`):** Crossing a PANTHER subfamily
   boundary increases the propagation failure rate and nearly doubles the `REMOVE` rate
   (7.4% $\to$ 10.6% Fail, 2.3% $\to$ 4.2% `REMOVE` in close/moderate taxa, $n = 430$ vs
   $n = 189$; 12.3% $\to$ 19.1% Fail, 5.8% $\to$ 8.7% `REMOVE` in distant taxa, $n = 260$
   vs $n = 277$).
4. **Exact TreeGrafter Tree Steps & Duplications (`steps_from_ibd`, `duplication_on_path`):**
   Across all 383 rated single-taxon `IBD` paths in `projects/TREEGRAFTER/graft_paths_all.tsv`
   (which audits reviewed TreeGrafter `IEA` graft paths on non-PANTHER species, with $n = 2$
   direct row overlap with GOA `IBA` annotations), crossing a duplication node on `< 10` step
   paths raises the failure rate from **12.9%** (`REMOVE` **4.8%**, $n = 209$) to **17.3%**
   (`REMOVE` **8.0%**, $n = 162$), and to **20.0%** (`REMOVE` **10.0%**, $n = 10$) on paths of
   $\ge 10$ tree steps with duplication.

*Note on circularity*: Because existing review actions were generated under `IBA_REVIEW.md`
guidelines that already instruct reviewers to scrutinize cross-kingdom and deep-node
propagations, these rates partly reflect reviewer policy rather than an independent ground
truth. However, auditing the retained rows with `--candidates` (which flags Tier 4–7
`ACCEPT`/`KEEP_AS_NON_CORE` rows whose existing `reason` text matches 13 skeptical keywords,
supplemented by PANTHER family/ortholog consistency sweeps) reveals inconsistencies where
earlier reviews left high-distance over-propagations at `ACCEPT` or `KEEP_AS_NON_CORE`.

Used `--candidates` together with PANTHER family/ortholog consistency sweeps to **identify 15
candidate genes for re-review** (submitted in partitioned follow-up PRs
[#5703](https://github.com/ai4curation/ai-gene-review/pull/5703) and
[#5704](https://github.com/ai4curation/ai-gene-review/pull/5704)) where high-distance
single-organism IBAs had been left at `ACCEPT` or `KEEP_AS_NON_CORE` despite biological or
ortholog-review evidence of over-propagation:
- **Tier 7 / Tier 6 batch (8 genes, [PR #5703](https://github.com/ai4curation/ai-gene-review/pull/5703)):**
  `human/MDH1` (`GO:0006099` TCA cycle from *M. tuberculosis* `mdh` via `PTN000600336`),
  `BACSU/sigF` (`GO:0000976` transcription cis-regulatory region binding from an *Arabidopsis* plastid sigma factor `TAIR:locus:2084420` via `PTN000779307`),
  `human/IDI1` & `human/IDI2` (`GO:0009240` IPP biosynthesis from *Arabidopsis* `IPP1` `AT5G16440` via `PTN000853999`),
  `SCHPO/SPAC11D3.09` & `SCHPO/SPAPB24D3.03` (`GO:0009446` putrescine biosynthesis from *Arabidopsis* agmatinases via `PTN000144486`),
  and `SCHPO/SPAC17G8.02` & `SCHPO/SPBC1683.06c` (`GO:0006152` purine nucleoside catabolic process, single-organism *Arabidopsis* `NRH1`/`NRH2` IBA via `PTN000266727`, plus multi-organism `GO:0008477` purine nucleosidase activity on the same node).
- **Tier 5 / Tier 4 batch (7 genes, [PR #5704](https://github.com/ai4curation/ai-gene-review/pull/5704)):**
  `human/ATG4D`, `human/ATG2B`, & `DICDI/atg1` (`GO:0034727`
  piecemeal microautophagy of the nucleus from *S. cerevisiae* `ATG4`/`ATG2`/`ATG1` via `PTN002503342`/`PTN000324023`/`PTN000681273`),
  `SCHPO/cit1` (`GO:0005975` carbohydrate metabolic process from human `CS` via `PTN000201223`),
  `SCHPO/lsb6` (`GO:0005802`, `GO:0007030`, `GO:0007032` from *Drosophila* `Pi4KIIalpha` via `PTN000305230`),
  `SCHPO/oar2` (`GO:0048038` quinone binding from human `CBR4` via `PTN002449501`), and
  `human/HSPB2` (`GO:0042026` protein refolding from *Drosophila* sHSPs via `PTN000897708`).

---

## 2026-08-26 — Systematic MSA pass over the pseudo-enzyme backlog

The (e) pass built the first MSAs but only for Argonautes and CRMP; every other
`PSEUDO_OR_SUBACTIVITY_LOSS` claim in the corpus (~53 rows, ~35 genes) still rested on
UniProt text or an LLM assertion. `catalytic_residue_check.py` generalizes the method and
this pass ran it on all 17 targets where a catalytic reference with annotated active-site
features exists. Full table: [msa/RESULTS.md](msa/RESULTS.md).

**13 confirmed.** Notably three that were *named open items*: **PGRPLC**, excluded in pass
(e) for want of exactly this check (H→A310, C→S429 — reproducing an OpenScientist claim
position-for-position); **UBAC2**, whose Pattern 7 caveat said the residue loss was only
inferred (S→L131, H→A183); and **Epe1**, the project's founding example, never before
aligned against its own IBA donors (KDM2A/KDM2B) — Fe ligand His284→**Tyr370**, matching
UniProt's text exactly. Also cts2 (GH18 Glu→Asn166, again matching an OpenScientist claim),
SEPHS1 (catalytic Sec/Cys→Thr with the whole ATP/Mg site intact), CPS1 (GATase nucleophile
Cys→Ser, which is *why* it uses ammonia), KDX1 (β3 lysine→Arg, canonical pseudokinase),
SSZ1, wago-4, ADGB, ADPRHL1, AKTIP, and Arabidopsis CRY1.

**4 not supported as stated — the new lesson.** CASP12, LPA, AZIN1 and HSPA13 all have
**fully intact** catalytic sites. None of their conclusions is clearly wrong (truncation;
a blocked zymogen activation junction; loss of substrate rather than catalytic contacts;
a substrate-binding-domain defect) — but the *reason recorded* was wrong in every case.

**Lesson 13, added below**: "lacks the catalytic residues" is the cheapest sentence in
this project to write and one of the easiest to get wrong. On this sample it was wrong
24% of the time, always in the direction of asserting a mechanism that sounded right for
a protein that genuinely is inactive. Verify the residue, or describe the defect you can
actually support.

**Two method traps worth recording.** My first PGRP run used Q9VXN9 as the "PGRP-LB"
positive control; it is PGRP-**LE**, itself non-catalytic, which made the controls look
degenerate too — always verify the identity of a positive control, not just its label.
And fetching UniProt features with `?fields=ft_act_site` silently returns **zero**
features, which makes every reference look unannotated; use the plain `.json` endpoint.

---

## 2026-06-20 (e) — Final sweep + first actual MSAs

**MSAs (finally — addressing the standing gap).** Through passes (a)–(d) I never built
an alignment; "missing catalytic residue" rested on UniProt CAUTION text. Built a
reproducible FAMSA pipeline ([msa/](msa/RESULTS.md), `pyfamsa` under `uv`) that
pulls catalytic-residue *positions* live from UniProt feature tables and inspects them:
- **Argonautes**: AGO2 tetrad intact (D/D/H); AGO4 has **two** substitutions (D669G,
  H807R) → confirms no slicer activity. Bonus nuance: **AGO3 retains the tetrad**, so the
  blanket "only AGO2 has the residues" framing would have been wrong — the MSA corrected it.
- **CRMP/DPYSL**: all five paralogs have lost the carbamylated catalytic **Lys159** (→L/M/Q)
  plus Zn-coordinating His/Asp vs active DPYS — first-hand confirmation of the CAUTION.
This is the lesson-5 / lesson-9 method applied properly; cited from Pattern 7.

**Final sweep of remaining ~38 REMOVE stragglers.** Added the clearly-verified ones:
- Pseudo-enzyme (Pattern 7): **CASP12** (UniProt RecName "Inactive caspase-12") and
  **Serpinh1/HSP47** (non-inhibitory serpin; collagen ER chaperone).
- Regulator/effector (Pattern 15): **sigF/sigG/sigK** sigma factors given RNA-polymerase
  catalytic activity — a specificity subunit assigned the holoenzyme's catalytic activity
  (belongs to RpoB/RpoC).

**Excluded for insufficient verification (discipline):** PGRPLC/PGRPS1 (the PGRP/amidase-2
family has both catalytic and non-catalytic members; flagging amidase activity needs the
same residue check I did for CRMP — not done). Left in backlog with UQCRC1.

**Remaining backlog** is now heterogeneous singletons (e.g. lgg-1 GABA-receptor binding,
ubl-5 protein-tag activity, bbs-1 patched/smoothened binding, CFTR basolateral PM,
generic metal/calcium-binding over-annotations) — no further coherent clusters; returns
have diminished.

---

## 2026-06-20 (d) — Fifth pass: biological-process cluster

Triaged the 53 BP REMOVE candidates (44 genes). Verified each flagship against UniProt
+ WITH/FROM + (where cited) cached papers. Two new patterns, two reinforced.

**New Pattern 14 — lineage-inappropriate / cross-kingdom process transfer** (largest BP
class): TOLL9 inflammatory response ← human TLR4 (O00206); ndhA/D/K aerobic respiration
(UniProt: chloroplastic NDH, plastid); che-3 cilium motility (dynein-2 IFT; worm cilia
non-motile); D7r2/r4/r5/L1 smell perception (UniProt: blood-feeding salivary proteins);
sta-2 JAK-STAT (no JAK in worms; from fly/mouse STATs); fshr-1 hormone signaling (no
gonadotropins); HEN1 piRNA processing (plant; metazoan over-transfer); DpuGr29 male
courtship (Drosophila-specific term).

**New Pattern 15 — regulator/effector & direct/downstream conflation**: lys-7 (AMP
effector, not a signal transducer); SIR3 (represses origins ≠ replication initiation);
UBP3 (regulation of protein stability is downstream of its DUB activity).

**Reinforced Pattern 8 (sub-activity)**: worm pseudo-sHSPs — hsp-12.3/hsp-12.6 have *no*
chaperone activity (PMID:9744800 title verbatim), stronger than CRYAA. **Reinforced
Pattern 12 (mis-grouping)**: opa1/eat-3 peroxisome fission on mitochondrial-fusion OPA1
(DRP1-branch transfer); YAR1 transcription term on an RPS3-binding 40S-biogenesis factor;
ACL4 mito-import by TOM70-family over-transfer; plus BP versions of the PIWI/germ-granule
cluster (pgl-1 mRNA splicing/export, glh-4 SSU-rRNA maturation).

**Noted but not separately featured (paralog conflation, already a known pattern):**
mid1←mid2 (septin ring), Ang2←angiogenin/AMP paralogs, csr-1 (cell-differentiation IBA
traceable to a nuclear-receptor node, not the Argonaute — a wrong-grouping case I left
out pending tighter confirmation of the source).

---

## 2026-06-20 (c) — Fourth pass: the generic-localization cluster (two-sided)

Triaged the 32 generic-localization REMOVE candidates (cytoplasm 10, nucleus 7,
plasma membrane 6, mitochondrion 2, membrane 2, cytosol 2, peroxisome/Golgi/nucleoplasm
1 each). First fetched the **GO:0005737 definition** — it subsumes membrane-bounded
organelles — which split the cluster cleanly:

**Valid REMOVEs (mutually-exclusive compartment) → added as Pattern 13 Tier A:**
nucleus on cytoplasmic PIWI/Argonaute (PIWIL1, prg-1, wago-1, glh-1; WITH/FROM
includes nuclear-acting Piwi orthologs), nucleus on ER-kinase EIF2AK3 and on BIRC6,
plasma membrane on ribosome-associated chaperones SSB2/SSZ1, nucleoplasm on BAIAP2L2,
peroxisome on PIK3C3, cytoplasm on strictly-nuclear rqh1/HDA1, cytoplasm on secreted
SCGB1A1.

**Reviewer over-reaches (cytoplasm subsumes the organelle) → Pattern 13 Tier B, NOT
flagged:** "cytoplasm" REMOVE on Aga/GLA (lysosome), DHCR24 (ER), ISCA1/ATP5IF1/gtpbp3
(mito); "membrane" REMOVE on flvcr2a (a multi-pass membrane transporter). These
should be UNDECIDED/KEEP.

**Self-correction:** HINT2 (added in pass (b) as a wrong-paralog "cytoplasm" case) is
itself a Tier-B over-reach — mitochondrion ⊂ cytoplasm, so "cytoplasm" isn't strictly
wrong. Removed HINT2 from the findings table.

Net lesson: localization is where reviewers (me included) most often over-flag, because
"cytoplasm"/"membrane" are broad subsuming terms. Roughly a third of this cluster were
reviewer over-reaches rather than bad IBAs.

---

## 2026-06-20 (b) — Third pass: WITH/FROM-driven triage of the backlog

Worked through more of the ~167 un-triaged REMOVE candidates, this time leading
with the WITH/FROM column and confirming each against UniProt + family. Added 11
verified examples and **two new patterns** (mis-grouping revealed by WITH/FROM;
extended pseudo-enzyme + substrate/neofunctionalization sets).

**Added (verified):**
- **Pseudo-enzyme** — **AKTIP** (UniProt CAUTION: *"Lacks the conserved Cys residue
  necessary for ubiquitin-[conjugation]"*; UEV pseudo-E2) and **DPYSL4** (fourth
  CRMP-family member on the same non-catalytic basis as DPYSL2/3/CRMP1).
- **Substrate / neofunctionalization** — **SAMD8/SMSr** (UniProt: makes ceramide
  phosphoethanolamine from PE, not sphingomyelin from PC — *"The larger PC prevents
  an efficient fit in the enzyme's catalytic pocket"*) and **CPT1C** (UniProt RecName
  *"Palmitoyl thioesterase CPT1C"*; lost the ancestral carnitine-transferase activity).
- **Mis-grouping (WITH/FROM-confirmed)** — Tier A wrong-family: **NTN1/NTN3** (secreted
  Netrins carrying POU-domain TF terms; WITH/FROM = POU2F1 P14859, POU1F1 P28069,
  POU4F1 Q12837, POU4F3 Q15319), **NOTCH1** (axon guidance from SLIT1/2/3
  O75093/O94813/O75094), **IL23R** (prolactin-receptor activity from PRLR P16471).
  Tier B wrong-paralog: **ABRAXAS1** (spindle/MT from ABRAXAS2 Q15018), **HINT2**
  (cytoplasm reflects HINT1).

**Examined and deliberately NOT added (insufficiently certain):**
- **UQCRC1 / `GO:0017087` (MPP complex)** — UniProt: core subunits *"seem to have
  preserved their MPP processing properties (By similarity)"* and *"may be involved
  in"* UQCRFS1 processing. Residual activity is unresolved → UNDECIDED, not REMOVE.

**Still in the backlog (not yet adjudicated):** many generic localization
over-propagations (`GO:0005737` cytoplasm / `GO:0005634` nucleus on DHCR24, PIWIL1,
BIRC6, EIF2AK3, GLA, GK5, SCGB1A1, …) — these look like a high-frequency "default
compartment" category worth a dedicated future pass; CRY1/CRY2 photo-entrainment
(contested); ankzf1 ERAD-vs-RQC; CALCOCO2 PML-body; BAIAP2L2 nucleoplasm.

---

## 2026-06-20 — Second corpus pass (+ verification)

**Method.** Mined all 2,732 `genes/*/*/*-ai-review.yaml` for IBA-evidence
annotations and their review action. Distribution:
`ACCEPT 4651 · KEEP_AS_NON_CORE 943 · MODIFY 321 · MARK_AS_OVER_ANNOTATED 189 ·
REMOVE 190 · UNDECIDED 39 · NEW 33 · PENDING 11`. Shortlisted ~12 REMOVE candidates
and verified each against: UniProt `*-uniprot.txt` (FUNCTION block + evidence codes),
the GO term definition (QuickGO), GOA `*-goa.tsv` WITH/FROM provenance and PANTHER
family composition, cached `publications/`, and the gene `-notes.md`.

**Verification first pass — over-retracted three, then corrected on review:**

| Gene | First call | Why first call was wrong | Final |
|------|-----------|--------------------------|-------|
| ATP7B `GO:0015677` | flag → then retract | n/a — retraction was correct | **Stays out.** Term covers organelle import; ATP7B loads Cu into Golgi. Not a direction error. |
| AGK ceramide/sphingosine | flag → retract | I deferred to a UniProt "By similarity" keyword and **misread** "Does not phosphorylate sphingosine" | **Reinstated.** Two papers (PMID:15939762, PMID:16269826) + UniProt's own "does not phosphorylate sphingosine" refute the activity; ceramide is only "By similarity". |
| HMGCS2 `GO:0010142` | flag → retract | I deferred to UniProt's UniPathway "mevalonate biosynthesis" tag (shared reaction chemistry) | **Reinstated as paralog over-annotation.** FPP/isoprenoid flux belongs to cytosolic HMGCS1; mito HMGCS2 → ketogenesis. |

**Final verified additions (on the findings page):** pseudo-enzyme cluster
(DPYSL2/CRMP1/DPYSL3, AGO4, UBAC2), partial sub-activity loss (CAPG, CRYAA),
regulatory-sign inversion (BCL2, with caveat), complex/compartment/pathway
over-transfer (EIF4E2, ALDH1L1, HMGCS2, PEX2), substrate over-propagation (AGK).

**Evidence anchors per gene:**
- **DPYSL2/CRMP1/DPYSL3** — UniProt CAUTION: *"Lacks most of the conserved residues … essential for binding the metal cofactor"*.
- **AGO4** — UniProt FUNCTION: *"Lacks endonuclease activity and does not appear to cleave target mRNAs"*.
- **UBAC2** — rhomboid-*like* fold (inactive-rhomboid clan) + no curated protease activity (no explicit CAUTION → kept MEDIUM/cautious).
- **CAPG** — cached PMID:1322908 verbatim *"blocks the barbed ends … but does not sever preformed actin"*.
- **CRYAA** — GOA already contains a curated `NOT|involved_in` (ISS) to `GO:0042026` (refolding) that the IBA contradicts.
- **BCL2** — WITH/FROM node PTN000135648 mixes pro-apoptotic BAX (Q07812)/BAK1 (Q16611) with anti-apoptotic members; caveat: a separate NAS annotation to the same term exists + context-dependent pro-apoptotic roles → "IBA sign unreliable," not "impossible".
- **EIF4E2** — UniProt: *"is unable to bind eIF4G"*, *"Does not interact with eIF4G"*.
- **ALDH1L1** — UniProt *Cytosolic 10-formyltetrahydrofolate dehydrogenase*, `Cytoplasm, cytosol`, cytosol IDA; mito work is ALDH1L2.
- **HMGCS2** — IBA from PANTHER node PTN000222418 lumping HMGCS paralogs; notes reason out ketogenesis vs cytosolic mevalonate.
- **PEX2** — UniProt: peroxisomal RING E3 for PEX5 retrotranslocation; WITH/FROM is a PANTHER node (name-collision cause unverified).
- **AGK** — PTHR12358 mixes acylglycerol + sphingosine kinases; direct human enzymology (PMID:15939762, PMID:16269826) shows MAG/DAG only.

**Backlog (~175 un-triaged REMOVE-flagged IBAs)** — verify each the same way before
adding: e.g. PIWIL1 piRNA cross-aspect, human/CRY1 & human/CRY2 photo-entrainment,
ankzf1 ERAD vs RQC.

---

## 2026-03-04 — Added ECOLI/arnF (mechanism divergence within SMR superfamily)

PTHR30561 groups the whole SMR/DMT superfamily — EmrE (drug efflux), MdtI/J
(spermidine export), Gdx (guanidinium export), Mmr (multidrug resistance), and
ArnE/ArnF (lipid flipping). Same 4-TM fold, but ArnE/ArnF do intramembrane lipid
translocation rather than transmembrane solute export. The IBA WITH/FROM for
`GO:0022857` (transmembrane transporter activity) lists EmrE (P23895), MdtI
(P69210), MdtJ (P69212), Gdx (P69937), Mmr (P9WGF1), ArnE (Q47377) + ArnF — all
genuine exporters, correct for them but misleading for the flippase. Correct term:
`GO:0140303` (intramembrane lipid transporter activity). Severity MEDIUM: the IBA
isn't wrong in kind (it *is* a transporter), just wrong in mechanism. EcoCyc also
contributed two "response to iron(III) ion" over-annotations (IGI PMID:12139617,
IEP PMID:15322361) that conflate BasS-BasR transcriptional regulation of the arn
operon with direct function.

## 2026-01-26 — Added cds1 (neo-functionalization, opposite reaction) + RIMBP2

**cds1 (PTHR10314 SF135)** — the most severe error type: `GO:0019344` (cysteine
*biosynthesis*) propagated from the family root (PTN000034104) to a subfamily that
catalyzes cysteine *catabolism* (EC 4.4.1.1: L-Cys → H2S + pyruvate). Evidence of
neo-functionalization in SF135: longest branch length (0.528), different EC class,
~24% identity with synthases (synthases share 43%), distinct active-site motif
(ASSGST vs PTSGNTG). Experimental: PMID:34439535 (M. tuberculosis), PMID:34283874
(V. cholerae). Detail: `interpro/panther/PTHR10314/PTHR10314-notes.md`.

**RIMBP2** — organism/tissue context transfer: `GO:0007274` (neuromuscular synaptic
transmission) transferred from the Drosophila ortholog (FB:FBgn0262483, NMJ is the
fly model), but human RIMBP2 acts at central synapses (hippocampal mossy fiber,
CA3-CA1, auditory ribbon). Family PTHR14234 also contains non-synaptic RIMBP3 (SF21,
testis/spermiogenesis); the family research warns against propagating
"regulation of neurotransmitter release" to RIMBP3 paralogs.

## 2026-01-22 — Project creation (Epe1)

Documented IBA quality issues found through AI review. First key finding:
**pseudo-enzyme propagation** — Epe1 has a JmjC fold but an HVD (not HXD) motif and
lacks Fe(II) coordination; mass-spec assays show no demethylation; the H297A
catalytic mutant retains anti-silencing function. So the demethylase IBA
(`GO:0032452`) should be REMOVE. Recommendation that seeded the project: build a
pipeline to flag IBA enzymatic annotations on proteins with degenerate active-site
motifs.

*Correction (2026-09): the "HVD (not HXD)" call came from a regex motif scan and does not hold up, because HVD fits HXD. The real defect is Tyr370 in place of the third iron-ligand His (H297 and E299 are intact; UniProt O94603). The H297A phenotype depends on the assay, so the 2026-01-22 claim was partly right: at endogenous levels H297A behaves like epe1Δ in erasing tethering-induced H3K9me (PMID:25838386), and it fails to remove established ectopic heterochromatin while still suppressing variegation, i.e. prevention is retained and removal is lost (PMID:31206516); only when overexpressed does H297A still disrupt pericentric silencing, in a SAGA-dependent way (PMID:30573453). What is retracted is the inference chain, not only the motif string: the demethylase IBA should be removed on the biochemical and active-site evidence, not on the H297A phenotype. See PR #3229 (open).*
