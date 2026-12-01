# ART5 (UniProtKB:Q96L15) Curation Notes

## Identity, Secreted Topology, and Active-Site Architecture
- **Gene / Protein**: Human `ART5` (`HGNC:24049`, `UniProtKB:Q96L15`, sequence version `4`, 291 aa; ARTC5; ORF `UNQ575/PRO1137`).
- **Family**: `PANTHER:PTHR10339` (`PANTHER:PTHR10339:SF2`, *ECTO-ADP-RIBOSYLTRANSFERASE 5*).
- **Secreted soluble topology (non-GPI-anchored)**:
  - Unlike GPI-anchored human paralogs `ART1`, `ART3`, and `ART4`, `ART5` possesses a cleavable N-terminal ER signal peptide (`aa 1-22`, mature chain `aa 23-291`) and a hydrophilic C-terminus lacking a GPI-attachment signal (`PMID:10331646`, `PMID:11587854`, `PMID:12070318`). Recombinant human and murine `ART5` are secreted directly into the extracellular medium (`GO:0005576` `extracellular region`).
- **Intact `R-S-EXE` catalytic triad & isoforms**:
  - Canonical isoform `1` (`Q96L15-1`, 291 aa) retains all four conserved `R-S-EXE` catalytic residues aligned to `P52961` (`sv=2`): `Arg160` (`179:R -> 160:R`), `Ser183` in `181-SSS-183` (`202:S -> 183:S`), anterior `Glu219` (`238:E -> 219:E`), and invariant catalytic `Glu221` in `219-ERE-221` (`240:E -> 221:E`).
  - Purified recombinant human `ART5` (`hARTC5`) catalyzes mono-ADP-ribosylation (`EC 2.4.2.31`, `GO:0106274`) and auto-ADP-ribosylation in vitro and in cells, and double active-site substitution `E219G/E221G` (`hARTC5-ED`) completely abolishes catalytic activity (`PMID:12070318`, `PMID:16627471`, `PMID:37381178`).
  - Characterization of the 87%-identical murine ortholog `Art5` (`UniProtKB:P70352`) further demonstrates potent `NAD+` glycohydrolase (`NADase`, `EC 3.2.2.5`, `GO:0003953`) activity at low micromolar `NAD+` (`10 uM`), which switches toward arginine mono-ADP-ribosyltransferase activity at millimolar `NAD+` (`1 mM`) upon stoichiometric auto-ADP-ribosylation (`GO:0070213`) (`PMID:10542202`, `PMID:11587854`). Unlike `ART1`, human `ART5` does not appreciably modify `HNP-1` (`DEFA1`), though `HNP-1` inhibits `ART5` catalysis (`PMID:16627471`).
  - Splice isoform `2` (`Q96L15-2`, `VSP_013145` + `VSP_013146`, identified in `PMID:12975309`) deletes `aa 195-262`—removing the entire `219-ERE-221` catalytic loop and disulfide partner `Cys258`—and replaces `aa 275-291`, yielding a predicted catalytically inactive variant.

## Critical Evaluation of `PMID:36913068` (`LncFALEC` / `PARP1` Claim)
- `PMID:36913068` reported that nuclear lncRNA `FALEC` in human castration-resistant prostate cancer (`LNCaP`/`PC3`) cells pulled down `ART5` and `PARP1` to promote `PARP1` self-PARylation.
- Inspection of `PMID:36913068`'s cached full text reveals a severe proteomic flaw in Materials and Methods: human LNCaP RNA-pulldown LC-MS/MS spectra were searched against the **rat** proteome (`"MS data were searched against the UniProtKB Rattus norvegicus database."`), and the authors treated `ART5`—a classic N-terminally signal-peptide-cleaved secreted ectoenzyme—as a constitutive nuclear cofactor for `PARP1` without addressing ER translocation topology. We therefore mark `PMID:36913068` `LOW_QUALITY` and do **not** curate nuclear/chromatin or `PARP1`-regulatory GO annotations from it.

## GOA Annotation Review & Affinage Audit
- **`GO:0003950` (`IBA` `GO_REF:0000033`)**: **`MODIFY`** -> `GO:0106274` (`NAD+-protein-arginine ADP-ribosyltransferase activity`), with 4 `RETAINED` `residue_claims` (`Arg160`, `Ser183`, `Glu219`, `Glu221`) and `GO_CENTRAL` `source_defects`.
- **`GO:0005515` (`protein binding`, `IPI` `PMID:32296183` with `PGRMC2` `O15173`)**: **`REMOVE`** per bare protein-binding policy (unvalidated HuRI Y2H binary hit).
- **`GO:0005576` (`extracellular region`, `IEA` `GO_REF:0000044`) & `GO:0106274` (`IEA` `GO_REF:0000120`)**: **`ACCEPT`**.
- **Proposed `NEW` annotations**: `GO:0003953` (`NAD+ nucleosidase activity`, `ISO` `PMID:10542202` with `UniProtKB:P70352`) and `GO:0070213` (`protein auto-ADP-ribosylation`, `IDA` `PMID:37381178`, corroborated by `PMID:10542202`).
- **Audit of `ART5-deep-research-affinage.md`**: Marked `LOW_QUALITY` with two `source_defects` (`resource: AFFINAGE`): (1) `WRONG_STATEMENT` attributing `PMID:10331646`'s C-terminal acidic-region mutagenesis of `ART1` (`"existence at the carboxyl terminus of ART1..."`) to `ART5`, and (2) `WRONG_STATEMENT` (`confidence: PROBABLE`) uncritically asserting nuclear `FALEC`-`PARP1` recruitment from `PMID:36913068` despite its *Rattus norvegicus* MS search database mismatch and topological incompatibility with secreted `ART5`, while omitting direct human `ART5` enzymology (`PMID:12070318`, `PMID:16627471`, `PMID:37381178`).
