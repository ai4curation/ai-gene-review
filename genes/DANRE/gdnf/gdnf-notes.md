# Curation Notes for Zebrafish `gdnf` (`gdnfa`, `UniProtKB:Q98TU0`)

## Nomenclature and Orthology (`PANTHER:PTHR12173:SF1`)

- **UniProtKB**: `Q98TU0` (`GDNF_DANRE`, 235 aa, sequence version 1)
- **Standard symbol note**: UniProt (`GN   Name=gdnf`), QuickGO (`SYMBOL=gdnf`), and PANTHER (`PTHR12173-entries.csv`) record `gdnf`, whereas ZFIN (`ZFIN:ZDB-GENE-010226-1`) designates this teleost ohnolog `gdnfa` alongside the duplicate paralog `gdnfb` (`UniProtKB:A0A8M3ARX4`, `ZFIN:ZDB-GENE-121214-200`). We preserve the `genes/DANRE/gdnf/` directory and `gene_symbol: gdnf` matching UniProt/GOA and list `gdnfa` and `zGDNF` in `aliases`.
- **Architecture & Disulfides (`Q98TU0`, `sv: 1`)**:
  - Signal peptide: residues 1-19; propeptide: residues 20-87 (preceding the conserved dibasic cleavage site within `86-RLRR-89`); mature secreted C-terminal monomer: residues 90-235 (`file:DANRE/gdnf/gdnf-uniprot.txt`).
  - Intramolecular cystine-knot disulfides (`gfl_cystine_knot`): `Cys142-Cys203`, `Cys169-Cys232`, `Cys173-Cys234` (`PDB:7AB8`, `PDB:7AML`, `PDB:8OS6`).
  - Interchain homodimer disulfide (`gfl_interchain_dimer_disulfide`): `Cys202-Cys202'`.
- **GOA Row Count Note (`gdnf-goa.tsv` vs `existing_annotations`)**:
  - `gdnf-goa.tsv` contains 50 data rows because two `GO:0005576 / located_in / ISS / GO_REF:0000024 / UniProtKB:P39905` rows assigned by `UniProt` are identical in every curation column and differ only by annotation date (`20070525` vs `20240313`), yielding 49 distinct `existing_annotations` entries in `gdnf-ai-review.yaml`.

## Primary Zebrafish Literature Synthesis

1. **Enteric Nervous System Requirement vs Pronephric Kidney Dispensability (`PMID:11237470`)**:
   - Shepherd et al. 2001 (*Dev. Biol.* 231:420-435) cloned zebrafish `gdnf` and showed expression in the developing gut, pronephric duct, and central nervous system:
     > "We also depleted GDNF protein in zebrafish embryos using morpholino antisense oligos and found that GDNF protein is critical for the development of the zebrafish ENS but appears dispensable for the development of the kidney and PMN." [PMID:11237470]
   - Furthermore, teleost fishes are anamniotes whose definitive adult kidney is a mesonephros preceded by an embryonic pronephros; zebrafish anatomically lack an amniote metanephros and ureteric bud. Thus the four UniProt `ISS` transfers of amniote metanephric/ureteric-bud morphogenesis terms from mouse `P48540` and human `P39905` (`GO:0001656`, `GO:0001658`, `GO:0072107`, `GO:0090190`) are clade-boundary over-propagations (`REMOVE`), and the fifth `ISS` row on the general umbrella term `GO:0060688` (`regulation of morphogenesis of a branching structure`, transferred from mouse `Gdnf` `UniProtKB:P48540`) is likewise `REMOVE`d because although teleosts undergo branching morphogenesis in other organs (such as vasculature and gills), this row projects mammalian metanephric ureteric-bud branching onto zebrafish `gdnf`, which lacks a ureteric bud and has no demonstrated branching-morphogenesis role ([PMID:11237470]).

2. **Receptor Activation, Midbrain Dopaminergic Survival, and False `MAP3K` Curation (`PMID:28467503`)**:
   - Saarenpaa et al. 2017 (*PLoS One* 12:e0176166) expressed and purified secreted recombinant zebrafish `GDNF` (`zGDNF`, `Q98TU0`), `zGFRalpha1`, and `zRET` in insect cells and showed that `zGDNF` binds `zGFRalpha1a` (`ZFIN:ZDB-GENE-010226-2`), activates human `RET` signaling via `zGFRalpha1` or mammalian `GFRalpha1` in `MG87RET` SRE-luciferase reporter cells, and promotes survival of cultured mouse embryonic midbrain dopaminergic neurons with potency comparable to human `GDNF`:
     > "Using a luciferase reporter gene assay to monitor Mitogen-Activated Protein Kinase (MAPK) activity we show here that zGDNF signals robustly through human RET in the presence of either human GFRα1 or zGFRα1, whereas hGDNF activates zRET poorly with any of the co-receptors." [PMID:28467503]
     > "Signaling of zGDNF promoted survival of cultured mouse dopaminergic neurons with comparable efficiency to mammalian GDNF, an observation of pertinence given the biomedical relevance of these neurons to Parkinson’s disease." [PMID:28467503]
   - **ZFIN Curation Defect (`GO:0004709` -> `GO:0000165`)**: ZFIN curated the SRE-luciferase MAPK pathway reporter assay in `PMID:28467503` as `GO:0004709` (`MAP kinase kinase kinase activity`, `IDA`), and GOC automatically inferred `GO:0000165` (`MAPK cascade`, `IEA:GO_REF:0000108` `WITH/FROM: GO:0004709`). `zGDNF` is a secreted extracellular cystine-knot growth factor ligand with zero protein kinase domain or MAP3K catalytic activity; both `GO:0004709` and its derived `GO_REF:0000108` row on `GO:0000165` are `REMOVE`d.

3. **In Vitro Ternary Complex Reconstitution (`PMID:29889908`)**:
   - Bonanomi/Hjorth et al. 2018 (`PMID:29889908`) reconstituted the `zGDNF`-`zGFRalpha1a`-`zRET` extracellular complex in vitro by size-exclusion chromatography and native MS while characterizing `EphrinA5`-`RET` interactions. ZFIN recorded two `IPI` rows on `GO:0065003` (`protein-containing complex assembly`); because `zGDNF` is a stoichiometric ligand component of the receptor complex rather than a dedicated assembly chaperone, `GO:0065003` is `MARK_AS_OVER_ANNOTATED`.

4. **Ventral Diencephalic Dopaminergic Cluster Differentiation (`PMID:32583440`)**:
   - Wong et al. 2020 (`PMID:32583440`) generated CRISPR/Cas9 loss-of-function alleles/crispants of `gdnfa` and `gdnfb`, showing selective ~20% reductions in ventral diencephalic dopaminergic neuron clusters 8 and 13 (`GO:0021536` `diencephalon development` and `GO:1904338` `regulation of dopaminergic neuron differentiation`, 6 `IMP` rows each -> `KEEP_AS_NON_CORE`).

5. **Propagated `PMID:12358785` Transcription/mRNA Rows** *(this heading said "Downstream Indirect ... Artifacts"; see the 2026-12-31 follow-up below, which withdraws that framing)*:
   - UniProt `ISS` transferred `GO:0045944` (`positive regulation of transcription by RNA polymerase II`) and `GO:0048255` (`mRNA stabilization`) from human `P39905`, where both donor annotations rest on `RET`-dependent upregulation of `TH` promoter transcription and `TH` mRNA stability in neuroblastoma cells (`PMID:12358785`). That measurement is accepted, and the donor rows are not artifacts; what both rows overstate is participation, since the transcription and the stabilization are work done downstream of `RET` rather than by the secreted ligand. Both are therefore `MARK_AS_OVER_ANNOTATED` with `TERM_SCOPING_PROBLEM`, superseding the earlier `REMOVE` / `BAD_EXPERIMENTAL_SOURCE_ANNOTATION` calls.

## Re-review of REMOVE / MARK_AS_OVER_ANNOTATED calls (2026-12-26)

Part of a sweep over the DANRE reviews with the most REMOVE and MARK_AS_OVER_ANNOTATED actions, re-checking each call against the primary sources.

- **GO:0045944 positive regulation of transcription by RNA polymerase II (ISS): REMOVE -> KEEP_AS_NON_CORE.** The previous reason, that a secreted ligand cannot regulate Pol II because it does not enter the nucleus, is not how GO annotates ligands: human TGFB1, BMP2 and VEGFA all carry GO:0045944 by IDA, and of 57 comparable ligand rows checked across this corpus 43 are kept. The donor evidence is directly about transcription [source: PMID:12358785 "GDNF significantly enhances the transcription rate of the TH gene as actinomycin D prevented the induction of TH mRNA and GDNF increased the activity of the TH promoter"]. Non-core: RET-dependent, one mammalian cell type, no zebrafish test. The CONFIRMED DELETE_ROW source defect was withdrawn and the propagation_review changed from SOURCE_BAD to NO_FAILURE_NON_CORE.
- **GO:0048255 mRNA stabilization (ISS): REMOVE -> MARK_AS_OVER_ANNOTATED.** The effect is real but the authors call it weak [source: PMID:12358785 "GDNF exerts a relatively weak but significant effect on the stability of TH mRNA"], and it is a downstream consequence of receptor signalling. Treated as the rat Vegfa row is. Source defect withdrawn; propagation_review now SOURCE_WEAK_OR_INFERRED.
- Upheld after checking: the GO:0004709 MAP3K IDA removal (the full text confirms a downstream MAPK/ERK luciferase reporter in MG87RET cells, and ZFIN made the same row on gfra1a and gdnfa on the same day), the derived GO:0000165 IEA, the four amniote ureteric-bud/metanephros ISS rows, GO:0060688, bare protein binding, and the two complex-assembly MARK rows.
- Not acted on: PMID:28467503 would support GO:0043410 positive regulation of MAPK cascade, which GOA does not carry; left for a future review rather than proposed as NEW here.
- Out of scope for this sweep: `genes/human/GDNF` removes the same two IDA rows with the same argument, from an abstract.

## PR review response (2026-12-29)

**The two relabels in the entry above are withdrawn; both rows go back to REMOVE.** The family-and-gene cross-check caught the conflict: the curated family review for PTHR12173 (complete, 2026-11-30) scopes `GO:0045944` and `GO:0048255` `NOT_APPLICABLE` — no member of the GFL family may retain them — citing the same publication, on the ground that secreted GFL ligands act at the cell surface and the TH effects are downstream RET signalling.

What I found that stands, and is now recorded on the rows:

- The donor evidence really is about transcription and mRNA decay, not a curator misreading a signalling result [source: PMID:12358785 "GDNF significantly enhances the transcription rate of the TH gene as actinomycin D prevented the induction of TH mRNA and GDNF increased the activity of the TH promoter"].
- The argument that a secreted ligand cannot carry such a term proves too much. QuickGO, queried per term id: human TGFB1 (P01137) has 3 `GO:0045944` rows, BMP2 (P12643) 7 and VEGFA (P15692) 4 — 14 rows between them, almost all `involved_in` with IDA, IMP or IGI from independent papers. GO's convention for secreted ligands is `involved_in`, not a qualifier distinction.

What removes the rows anyway is this project's participation test: positive regulation of Pol II transcription is work done by the transcription machinery and the factors acting on it, and stabilising an mRNA is work done by the proteins that bind the transcript. GDNF does neither; its activity is receptor binding, and the rest is downstream. CLAUDE.md is explicit that a positive comparator result "never establish[es] that your gene does the work" and that the participation test governs. A 13-gene sweep is also the wrong place to overturn a family-level scoping decision covering every member.

**Open question for the PTHR12173 family review, not settled here:** those 14 consortium rows are hard to reconcile with "never", and if GO's practice is right then the family scope should be `FAMILY_WIDE` with a non-core note rather than `NOT_APPLICABLE`. Raised on the PR for a human to decide.

### Follow-up (same day)

- The `GO:0045944` source defect now says in its explanation that the `CONFIRMED` confidence tracks the family-level adjudication for PTHR12173 rather than an independent reading of the term, so that this file and the open question recorded above do not read as pulling in opposite directions. The `GO:0048255` defect needs no such clause: no consortium convention annotates extracellular ligands to mRNA stabilization, and GDNF binds no transcript.

### Follow-up: the `acts_upstream_of*` ruling (2026-12-28)

- The `GO:0045944` and `GO:0048255` reasons offered `acts_upstream_of_positive_effect` as the representation for GDNF's downstream transcriptional effect. `CLAUDE.md` on `main` now carries the maintainer ruling *Ignore the `acts_upstream_of*` qualifiers: judge the term* (2026-12-28, lines 338-353): the qualifier never decides an action, so the same term carried with that qualifier would be removed identically and naming it points at a row this review would also remove. Both reasons now name only the GO-CAM causal chain, which is a genuinely different representation. Worth recording how this was missed: the branch's own `CLAUDE.md` predates the ruling, so grepping the working tree returned nothing. Check `origin/main` for a project rule, not the checkout.

### Follow-up: the participation test (2026-12-31)

**Both rows move `REMOVE` -> `MARK_AS_OVER_ANNOTATED`.** `CLAUDE.md` on `main` now writes the
participation test down inside the 2026-12-28 qualifier ruling (test added 2026-12-30, merged in
#11112, i.e. after PR #10439), and it lists what the test may conclude: keep the row if the gene
product performs a step or forms a structure a step needs, keep it as non-core if it supplies a
cofactor or carrier the process recycles, `MARK_AS_OVER_ANNOTATED` if it supplies a precursor the
process consumes, and `MODIFY` to the matching "regulation of" term if it only regulates the
process -- `MARK_AS_OVER_ANNOTATED` where GO has no such term. `REMOVE` is not among them, and the
enum reserves it for a claim unlikely to be correct, which these are not.

- The participation reading itself is unchanged and is what both rows now rest on: Pol II
  transcription is work done by the transcription machinery, stabilising a transcript is work done
  by the protein that binds it, and Gdnf's activity is receptor binding.
- Neither row has a regulation-of term to move to. `GO:0045944` is already one, and the only such
  term above `GO:0048255` is its own parent `GO:0043488` (regulation of mRNA stability), so a
  `MODIFY` there would relocate the same misattribution one level up rather than name what Gdnf
  does. That is exactly the case the rule sends to `MARK_AS_OVER_ANNOTATED`.
- `MARK_AS_OVER_ANNOTATED` is non-retaining, so the `PTHR12173` `NOT_APPLICABLE` scoping is still
  honoured -- the family/gene cross-check reports 0 conflicts. The relabels withdrawn on 2026-12-29
  are not being reinstated: `KEEP_AS_NON_CORE` would retain the term and would conflict.
- The source defects soften from `CONFIRMED` / `DELETE_ROW` to `PROBABLE` / `CHECK`, and
  `propagation_review.root_cause` from `SOURCE_BAD` to `TERM_SCOPING_PROBLEM`. The donor
  measurements are sound and GO's practice supports the rows, so the upstream message asks the
  resource to review whether the term belongs on a ligand -- naming the participation reading and
  the family scoping -- instead of asserting an error. The open question for the family review,
  above, is unaffected and still stands.
- The sibling `IDA` rows on human `GDNF` move the same way in the same change, so the two species
  do not carry opposite verdicts on one claim.
