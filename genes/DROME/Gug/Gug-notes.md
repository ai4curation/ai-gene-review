# Gug (*Drosophila melanogaster*, `UniProtKB:M9PHT1`, `FBgn0010825`) Curation Notes

## 1. Identity, Accession Selection, and Family Placement
- **Primary gene symbol**: `Gug` (*Grunge*, synonym `Atro` / *Atrophin*, ORF `CG6964`, `FB:FBgn0010825`).
- **Canonical PANTHER 19.0 / UniProt reference-proteome accession**: `UniProtKB:M9PHT1` (`SV 1`, 2007 aa, Grunge isoform J, leaf `PANTHER:PTN000355388` in `PANTHER:PTHR13859:SF11`). Note that Swiss-Prot `O97159` corresponds to *Drosophila* `Mi-2` (`FBgn0262519`, `PTHR45623`), not `Gug`.
- **Single *Drosophila* Atrophin ortholog**: Unlike vertebrates, which duplicated the ancestral bilaterian Atrophin coregulator at chordate node `PANTHER:PTN001015309` into full-length `RERE` (`PTHR13859:SF12`) and N-terminally truncated `ATN1` (`PTHR13859:SF9`), *Drosophila melanogaster* retains a single Atrophin-family locus (`Gug`) [source: PMID:11874908 "Grunge is the only Atrophin-like protein in Drosophila, whereas several exist in humans."].

## 2. Domain Architecture and Structural Determinants (`M9PHT1` `SV 1`, 2007 aa)
- **N-terminal `ELM2 + SANT` chromatin-modifying cassette (without `BAH` or `GATA`)**:
  - `ELM2` (`7-118`, `W49` at PANTHER MSA col 77) and `SANT` (`122-174`, `W127`/`W169` at cols 163/205).
  - Unlike vertebrate `RERE` (`Q9P2R6`) and *C. elegans* `egl-27` (`Q09228`), dipteran `Gug` lacks both the N-terminal `BAH` domain and the internal atypical `GATA` zinc finger (`N327` at MSA col 291) [source: PMID:16481466 "Note that the BAH domain is absent in Atro."].
  - Recruits class I histone deacetylases `Rpd3` (`HDAC1/2`) and the H3K9 histone methyltransferase `G9a` to deacetylate H3 (including H3K27ac/H3K9ac) and methylate H3K9 at repressed target loci [PMID:16481466; PMID:18451879; PMID:24385484].
- **C-terminal `PF03154` `Atro-box` (`1819-ALRQLSEY-1826`) and partner-binding region (`1711-1986`)**:
  - Conserves the `ALXXLXXY` `Atro-box` helix (`A1819`, `L1820`, `L1823`, `Y1826`), crystallized in complex with both human `TLX` (`NR2E1`) and *Tribolium* `TLX` ligand-binding domains (`PDB:4XAJ` at 3.55 A; `PDB:4XAI` at 2.60 A), where `L1820`/`L1823`/`Y1826` dock into the autorepressed H3/H12 pocket of repressive orphan nuclear receptors (`Tll`, `Svp`, vertebrate `TLX`/`COUP-TF`) [PMID:16481466; PMID:25691470].
  - The C-terminal domain (`1727-1986`) also binds the N-terminal repressor region (`76-367`) of Cubitus interruptus (`Ci` / `CiR`) to recruit `Rpd3` to the *decapentaplegic* (*dpp*) enhancer in the absence of Hedgehog signaling [PMID:24385484].

## 3. Core Molecular Mechanism vs Pleiotropic Developmental Contexts
- **Core molecular function and process**: Nuclear chromatin-modifying transcriptional corepressor (`GO:0003714`, `GO:0000122`, `GO:0045892`, `GO:0005634`, `GO:0005705`) recruited via direct binding to sequence-specific DNA-binding transcription factors (`GO:0140297`: Even-skipped `Eve`, Huckebein `Hkb`, Teflon `Tef`, Cubitus interruptus `CiR`) and orphan nuclear receptors (`GO:0016922`: Tailless `Tll`, Seven-up `Svp`) [PMID:11792320; PMID:16481466; PMID:18451879; PMID:24385484].
- **Downstream signaling and developmental roles (`KEEP_AS_NON_CORE`)**:
  - Embryonic patterning and segmentation (`GO:0009880`, `GO:0035282`, `GO:0007379`) via maternal/zygotic corepression with `Eve`, `Tll` (repressing *knirps* and patterning *fushi tarazu* stripes), and regulation of *teashirt* [PMID:11792320; PMID:11874908; PMID:15166158; PMID:16481466].
  - Negative regulation of EGFR signaling (`GO:0042059`), eye photoreceptor/cone cell differentiation (`GO:0001654`), and wing vein morphogenesis (`GO:0008586`), acting with nuclear ETS repressor `Yan`/`Aop` downstream or in parallel to MAPK `rolled` to repress *Delta* [PMID:16445904; PMID:18451879].
  - Negative regulation of Hedgehog/Smoothened pathway target *dpp* (`GO:0045879`) as a `CiR`-`Rpd3` corepressor complex [PMID:24385484].
  - Leg imaginal disc patterning (`GO:0007480`) and dosage tuning by microRNA `miR-8` to prevent brain apoptosis [PMID:11874908; PMID:17923093].
  - Larval/embryonic somatic muscle founder-cell morphogenesis (`GO:0007526`) [PMID:25088419].
  - Suppression of inter-male aggression (`GO:0002121`) via physical interaction with `Tll` in adult pars intercerebralis neurosecretory neurons [PMID:24495972].
- **UniRule `UR000415186` scoping**: `GO:0006351` (`DNA-templated transcription`) is `REMOVE` because Gug is a non-catalytic corepressor that regulates transcription rather than executing basal RNA polymerase synthesis; `GO:0006355` (`regulation of DNA-templated transcription`) is `TOO_GENERAL` because `GO:0045892` and `GO:0000122` are accepted.

## 4. Audit of FlyBase MOD Gene Description (`Gug-deep-research-flybase.md`)
- FlyBase text: `"Grunge (Gug) encodes a nuclear repressor protein that likely responds to Egfr signaling to control cell behavior for normal developmental patterning."`
- Assessment: Factually compatible (`VERIFIED`) with `PMID:11792320` and `PMID:16445904`, though terse and incomplete: Gug is specifically a non-DNA-binding chromatin corepressor (recruiting Rpd3/HDAC1 and G9a via ELM2-SANT and binding TFs/nuclear receptors via its C-terminal Atro-box) that negatively regulates EGFR signaling outputs alongside Yan rather than merely responding to EGFR, and likewise represses Tll, Eve, and Hedgehog/CiR target genes.
