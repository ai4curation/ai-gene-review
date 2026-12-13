# Curation Notes: *Drosophila melanogaster* `wde` (*windei*, `UniProtKB:Q7KMH9`, `PANTHER:PTHR23210:SF26`)

## 1. Gene & Protein Summary
- **Accession / Sequence**: `UniProtKB:Q7KMH9` (`SV=1`, 1,420 aa), *Drosophila melanogaster* `wde` (*windei*, `CG12340`, `FBgn0027499`), pre-duplication bilaterian member of `PANTHER:PTHR23210:SF26` and functional ortholog of vertebrate `ATF7IP`/`MCAF1` and `ATF7IP2`/`MCAF2`.
- **Domain & Motif Architecture** (`interpro/panther/PTHR23210/PTHR23210-bioinformatics/RESULTS.md` and `wde-phylo.yaml`):
  - **Zero intrinsic catalytic domains**: Lacks any `SET` methyltransferase domain (`0/55` in `PTHR23210`) or P-loop NTPase domain (`0/55`).
  - **Absence of vertebrate N-terminal `ARKT` H3K9-mimic motif**: Consistent with insects lacking a vertebrate-type `TASOR`/`MPHOSPH8` HUSH complex (`Lys16`/`Thr17` absent at N-terminus).
  - **Conserved `Eggless`/`dSETDB1`-binding coiled-coil (`Domain 1`, mapped to aa 802–926 by Koch et al. `PMID:19750210`)**: Retains the core aromatic/hydrophobic heptad positions (`Phe828`, `Ile879`, and conservative `Val882` at human `ATF7IP` `Phe615`/`Ile646`/`Leu649`, with `Leu845` at tetrapod-specific `Cys631`) even though `PF16788` HMM bit-scores favor vertebrate `Domain 1` sequences.
  - **Conserved `SIM` motif** (`1200-VIDLT-1204`; `Val1200`, `Ile1201`, `Asp1202`, `Leu1203` retained identically to human `ATF7IP` `966-VIDLT-970`) and **C-terminal `FN3` domain** (`aa 1311–1420`, `PF00041`/`IPR003961`; all six pocket/core residues `Trp1339`, `Tyr1354`, `Trp1371`, `Leu1382`, `Phe1399`, `Arg1409` identically retained!).
  - **Contrast with divergent *Drosophila* paralog `CG13627` (`UniProtKB:Q8IMV7`)**: `CG13627` (575 aa, testis-enriched) has lost both the `Eggless`-binding coiled-coil and the C-terminal `FN3` domain and is documented as a `member_exception` in `PTHR23210-review.yaml`.

## 2. Primary *Drosophila* Literature Synthesis
- **Essential nuclear cofactor of `Eggless`/`dSETDB1` in female germ cells (`PMID:19750210`, Koch et al. 2009)**:
  - `wde` null mutants are late larval/pupal lethal; egg chambers with `wde` null germline clones fail to develop beyond stage 8 (arresting oogenesis before stage 10, `GO:0048477`) due to germ-cell apoptosis phenocopying `eggless` (`egg`) mutants.
  - `Wde` is strictly nuclear in interphase, localizes to euchromatic bands and is strongly enriched with `Egg` and `POF` (`Painting of fourth`) on chromosome 4 of salivary gland polytene chromosomes (`GO:0005700`, without prominent chromocenter enrichment), directly binds `Egg` via its coiled-coil region (aa 842–907 sufficient; `Egg` aa 366–521 minimal), and is required for `Egg` nuclear abundance and H3K9me3 deposition in female germ cells.
- **Nuclear piRNA-guided retrotransposon heterochromatin silencing (`PMID:23665231`, Handler et al. 2013)**:
  - Ovarian somatic and germline knockdown screens demonstrate that `wde` and `egg` are core chromatin effectors of Piwi/piRNA-mediated transcriptional transposable element silencing (`GO:0141006`).
- **Chromatin recruitment & regulation of monoubiquitinated `Eggless` (`PMID:31576653`, Osumi et al. 2019)**:
  - `Wde` controls `Egg` nuclear protein abundance and recruits nuclear monoubiquitinated `Egg` to chromatin targets without directly performing catalysis (`Wde` addition alone does not stimulate recombinant `Egg` in vitro without nuclear monoubiquitination; `Wde` acts as a nuclear chromatin-targeting and stabilizing corepressor scaffold, `GO:0003714`).

## 3. Audit of FlyBase MOD Description (`wde-deep-research-flybase.md`)
- Source: `FB:FBgn0027499` (cached verbatim in `genes/DROME/wde/wde-deep-research-flybase.md`).
- Verdict: `relevance: HIGH`, `correctness: VERIFIED` with `MISSING_STATEMENT` recorded in `references[].reference_review.source_defects`: the 4-sentence uncited 2009-era FlyBase summary accurately reflects `PMID:19750210` (`egg` cofactor, `Pof` binding, female germ-line survival) while omitting `wde`'s essential effector role in Piwi/piRNA-mediated transposon heterochromatin silencing (`PMID:23665231`) and chromatin recruitment/nuclear abundance regulation of monoubiquitinated `Egg` (`PMID:31576653`).

## 4. Key GOA Annotation Decisions
- Remarkably, `wde-goa.tsv` has ONLY 4 PAINT `IBA` rows (`GO:0005634`, `GO:0003712`, `GO:0006355`, `GO:0005667`) and zero experimental FlyBase GOA rows in QuickGO!
- **`GO:0005634` (`nucleus`, `IBA`), `GO:0005667` (`transcription regulator complex`, `IBA`), `GO:0003712` (`transcription coregulator activity`, `IBA`), `GO:0006355` (`regulation of DNA-templated transcription`, `IBA`)**: `ACCEPT` across all four PAINT `IBA` rows (`GO:0141006` is not an ontological descendant of `GO:0006355` in GO).
- **Proposed `NEW` annotations**: `GO:0141006` (`transposable element silencing by piRNA-mediated heterochromatin formation`, `PMID:23665231`, `PMID:31576653`), `GO:0003714` (`transcription corepressor activity`, `PMID:19750210`, `PMID:23665231`), `GO:0048477` (`oogenesis`, `PMID:19750210`), and `GO:0005700` (`polytene chromosome`, `PMID:19750210`).
