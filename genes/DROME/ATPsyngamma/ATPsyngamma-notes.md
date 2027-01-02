# Curation Notes for *Drosophila melanogaster* `ATPsyngamma` (`UniProtKB:O01666`)

## 1. Identity, Nomenclature, and Family Placement

- **Gene / Protein**: *Drosophila melanogaster* `ATPsyngamma` (synonym `ATPsyn-gamma`, `CG7610`, `FlyBase:FBgn0020235`), encoding mitochondrial F1Fo-ATP synthase central-stalk subunit gamma (`UniProtKB:O01666`, sequence version 2, 297 aa precursor with an ~25-aa basic N-terminal mitochondrial presequence, net charge +6.0).
- **PANTHER 19.0 & conserved rotor sites**: Leaf `PANTHER:PTN000190426` in `PANTHER:PTHR11693:SF22` (*ATP SYNTHASE SUBUNIT GAMMA, MITOCHONDRIAL*). Retains all conserved rotary-shaft motifs (`file:interpro/panther/PTHR11693/PTHR11693-bioinformatics/RESULTS.md`):
  - N-terminal DELSEED-contacting collar: `Lys44`, `Thr46` (`NIQKITK`, 41–47).
  - Globular Rossmann-like alpha/beta core: `Asp101`, `Arg102`, `Gly103`, `Cys105`, `Gly106` (`DRGLCG`, 101–106).
  - C-terminal catch-loop and central bearing: `Arg276`, `Arg278`, `Gln279`, `Glu285`, `Gly292` (`NRTRQAVITKELIEIISGA`, 275–293).
- **MOD description check**: `mod_description_deep_research DROME ATPsyngamma` confirmed that FlyBase currently serves no hand-written curated gene summary for `FBgn0020235`.

## 2. Experimental & Comparative Literature in *Drosophila*

- **Isolation and comparative OXPHOS genomics (`PMID:10071211`, `PMID:15693940`, `PMID:18315839`)**:
  - `PMID:10071211` isolated *D. melanogaster* nuclear cDNAs encoding six mitochondrial ATP synthase subunits by expression screening with anti-mitochondrial antibodies and polytene chromosome in situ mapping.
  - `PMID:15693940` and `PMID:18315839` annotated `CG7610` (`ATPsyngamma`) as the single-copy somatic/ubiquitous nuclear OXPHOS ortholog of F1Fo-ATP synthase subunit gamma across *Drosophila* and *Anopheles* genomes, conserving the insect Nuclear Respiratory Gene (`NRG`) cis-regulatory element.
- **Organelle proteomics and purified *Drosophila* F-ATPase biochemistry (`PMID:19317464`, `PMID:25550160`, `PMID:30628672`)**:
  - `PMID:19317464`: LOPIT quantitative mass-spectrometry spatial proteomics of *Drosophila* embryos mapped `ATPsyngamma` to the mitochondrion (`GO:0005739`).
  - `PMID:25550160`: Purified *D. melanogaster* mitochondrial inner-membrane F-ATPase dimers reconstituted into planar lipid bilayers confirm holoenzyme assembly at the inner mitochondrial membrane and show that sense of F-ATPase rotation, `Mg2+/ADP`, and `Ca2+` modulate a 53-pS mitochondrial `Ca2+`-induced `Ca2+`-release channel (`mCrC`) [source: PMID:25550160 "purified dimers of D. melanogaster F-ATPase reconstituted into lipid bilayers form 53-pS channels activated by Ca(2+) and thiol oxidants and inhibited by Mg(2+)/γ-imino ATP."].
  - `PMID:30628672`: Targeted UAS/Gal4 RNAi knockdown of major *Drosophila* ATP synthase subunits in testes causes germ-cell maturation arrest and male sterility, underscoring the physiological requirement for Complex V oxidative phosphorylation during spermatogenesis.
- **UniProt `CC:SUBUNIT` nomenclature error (`file:DROME/ATPsyngamma/ATPsyngamma-uniprot.txt`)**:
  - States `"F-type ATPases have 2 components, CF(1) - the catalytic core - and CF(0) - the membrane proton channel."`, erroneously applying chloroplastic `CF(1)`/`CF(0)` notation to a metazoan mitochondrial `F(1)`/`F(0)` enzyme; recorded as a `CONFIRMED` `WRONG_STATEMENT` `source_defects` on `file:DROME/ATPsyngamma/ATPsyngamma-uniprot.txt`.

## 3. Annotation Review Summary (21 GOA Rows)

- All 21 GOA annotations on `O01666` map to the four core F1Fo-ATP synthase terms plus root organelle `GO:0005739`, and all 21 are `ACCEPT`:
  - `GO:0046933` (`proton-transporting ATP synthase activity, rotational mechanism`; `IBA` `contributes_to`, `IEA` `enables` with `INTERPRO` `WRONG_QUALIFIER` `source_defects`, `ISS` from yeast `P38077` `contributes_to`, `NAS` `PMID:15693940` `contributes_to`).
  - `GO:0015986` (`proton motive force-driven ATP synthesis`; `IBA`, `IEA`, `ISS` from `SGD:S000000243`, `NAS` `PMID:15693940`).
  - `GO:0045259` (`proton-transporting ATP synthase complex`; `IEA`, `ISS` from `P38077`, `IDA` `PMID:25550160`, `IMP` `PMID:30628672`, `NAS` `PMID:18315839`, `TAS` `PMID:15693940`).
  - `GO:0005743` (`mitochondrial inner membrane`; `IBA`, `IEA`, `ISS` from `P38077`, `IDA` `PMID:25550160`, `TAS` `PMID:15693940`) and `GO:0005739` (`mitochondrion`; `IEA`, `HDA` `PMID:19317464`, kept per `ORGANELLES.md`).
