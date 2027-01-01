# Curation Notes for Saccharomyces cerevisiae HOS4 (UniProtKB:P40480)

## 1. Protein Architecture and Phylogenetic Placement
- **Gene / Locus / Accession**: `HOS4` (`YIL112W`, `SGD:S000001374`, `UniProtKB:P40480`, sequence version `1`, 1,083 aa).
- **PANTHER 19.0 Placement**: Leaf `PTN000846033` in `PANTHER:PTHR24123` (*ANKYRIN REPEAT-CONTAINING*), subfamily `PANTHER:PTHR24123:SF33` (*PROTEIN HOS4*). Note that UniProt `P40480` cross-references an older PANTHER HMM hit (`PTHR24171`), whereas PANTHER 19.0 places `YEAST|SGD=S000001374|UniProtKB=P40480` in `PTHR24123:SF33` (and misplaces fission yeast `hos4` `B6K1T4` inside the metazoan `SAPS`/`ANKRD28-52` branch `PTN001192815` via generic ankyrin-repeat attraction!).
- **Domain Architecture**: Five central ankyrin repeats (`329..622`, `IPR002110` / `IPR036770`) flanked by long intrinsically disordered N-terminal (`1..328`) and C-terminal (`623..1083`) regions; lacks any catalytic histone-modifying, ATPase, or nucleic-acid-binding domain.

## 2. Literature Search and Synthesis (Supporting `ND` on `GO:0003674`)
- **Literature Search Summary for `GO:0003674` (`ND`)**: Comprehensive review of all *Saccharomyces cerevisiae* `HOS4` (`YIL112W`) primary publications — including TAP-MS discovery and subunit-deletion dissection of `Set3C` (`PMID:11711434`), vegetative H3K4me2-targeted histone deacetylation and noncoding-transcription studies (`PMID:22959268`), fission/budding yeast Set3C antisense-suppression analyses (`PMID:34496258`), negative-stain EM architecture of holo-`SET3C` (`PMID:35234136`), and yeast interactome screens (`PMID:10688190`, `PMID:11283351`, `PMID:11805837`, `PMID:16429126`, `PMID:37968396`) — confirms that no publication identifies an intrinsic catalytic or specific ligand-binding molecular function for `Hos4p` (`P40480`) beyond non-catalytic subunit bridging within `Set3C`.
- **Subunit Role within `Set3C` (`PMID:11711434`, `PMID:35234136`)**:
  - Pijnappel et al. 2001 (`PMID:11711434`) purified the seven-subunit `Set3` histone deacetylase complex (`Set3C`: `Set3`, `Snt1`, `Hos4`/`YIL112w`, `Sif2`, `Cpr1`, and the two catalytic deacetylases `Hos2` and NAD-dependent `Hst1`) and showed that `YIL112w–TAP` exclusively recovers the seven `Set3C` subunits (`"YIL112w–TAP yielded all seven proteins of Set3C without any new copurified protein. Thus, YIL112w protein–protein interactions are limited to Set3C by this experimental criterion."`). In `hos2Δ`, `YIL112w–TAP` still copurifies `Hst1`, demonstrating that `Hos4p` helps tether `Hst1` to the core `Set3C` scaffold, while `Hos2` and `Hst1` provide the histone deacetylase catalysis (`contributes_to` `GO:0004407`).
  - Reyes, Fishbain & He 2022 (`PMID:35234136`) determined a negative-stain EM three-lobe model of holo-`SET3C` and explicitly noted that *"There is very limited structural knowledge of the SET3C subunits, with most subunits having unknown structures or functions."*

## 3. Source Defects Identified in GOA / ComplexPortal and SGD
1. **Complex-Level `ComplexPortal` `NAS` Rows (`GO:0006974` `DNA damage response` and `GO:0009267` `cellular response to starvation` propagated from `CPX-1342` citing `PMID:11711434`)**:
   - Full-text inspection of `PMID:11711434` (`35,174` bytes, complete *Genes & Development* article) reveals **zero occurrences** of DNA damage assays or general cellular starvation responses (sporulation medium shifts diploids into meiosis, which `PMID:11711434` analyzes strictly as meiotic sporulation gene repression `GO:0045835`), and no subsequent `HOS4` literature (`PMID:22959268`, `PMID:34496258`, `PMID:35234136`) supports a direct role in either process. Because ComplexPortal GO rows propagate complex-level GO assignments on `CPX-1342` stamped with the complex's primary reference (`PMID:11711434`), both `NAS` rows are marked `REMOVE` with `WRONG_TERM` (`slot: GO_ID`, `requested_change: DELETE_VALUE`) `source_defects` on `ComplexPortal:CPX-1342`.
2. **Outdated `meiotic-specific` Framing in `HOS4-deep-research-sgd.md`**:
   - SGD's curated description states *"Subunit of the Set3 complex; complex is a meiotic-specific repressor of sporulation specific genes that contains deacetylase activity; potential Cdc28p substrate."* Subsequent studies (`PMID:22959268`, `PMID:34496258`) established that `Set3C` is constitutively active in vegetative/mitotic cells, where it is recruited via `Set3`'s PHD finger to `H3K4me2` in 5'-transcribed regions to deacetylate histones, repress cryptic internal/antisense initiation, and modulate transcriptional induction kinetics during carbon-source shifts. Recorded as an `OUTDATED_STATEMENT` `source_defects` entry on `SGD:S000001374`.

## 2026-12-24: correction from the re-review of this review's REMOVE rows

Section 3.1 above is wrong where it says that the full text of `PMID:11711434` shows **zero
occurrences** of DNA damage assays. The paper does report a damage screen; what it reports is a
negative result, and for *SET3* rather than for *HOS4*
[source: PMID:11711434 "We also screened Δ set3 strains for sensitivity to the alkylating agents MMS or EMS, UV irradiation, bleomycin, hydroxyurea, and heat, and found no viability differences with wild-type yeast (data not shown)."], from which the authors conclude
[source: PMID:11711434 "Therefore, it is unlikely that Set3 has a direct role in silencing at telomeres and mating-type loci, DNA repair, or stress responses."].

It is also not the only literature on the question. Torres-Machorro et al. place Set3C in the DNA
damage response as an antagonist of the Esa1 acetyltransferase
[source: PMID:26303527 "loss of HOS2 or components of the Set3 complex (Set3C) in which it acts specifically suppressed damage sensitivity and restored esa1 histone H4 acetylation"]; which
subunits were tested, and how Hos4 behaved, is in a full text that is not cached here.

Changes made in the review as a result:

- `GO:0006974` (NAS, `PMID:11711434`, propagated from `CPX-1342`): `REMOVE` to `UNDECIDED`, matching the two
  rows for this term in the `HST1` review. The claim about Hos4 is unresolved, not refuted.
- `GO:0009267`: `REMOVE` to `MARK_AS_OVER_ANNOTATED`. Sporulation is what a starving diploid does,
  so a complex that represses the sporulation program does sit inside the starvation response; the
  term reaches past what was shown of Hos4 without being plainly false.
- Both `ComplexPortal` source defects: `DELETE_VALUE`/`CONFIRMED` to `CHECK`/`SUSPECTED`, and the
  explanations rewritten. A request to delete a value from a curated complex needs more than a
  paper we cannot read in full, and the 2015 work shows the assignment is not baseless.

The `meiotic-specific` framing point in section 3.2 is unaffected.
