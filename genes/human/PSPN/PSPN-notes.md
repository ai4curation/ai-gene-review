# PSPN (Human, `UniProtKB:O60542`) — Curation Notes

## 1. Gene & Protein Identity & UniProt Feature Defect
- **HGNC symbol**: `PSPN` (`HGNC:9579`; common literature alias `PSP`, persephin)
- **UniProtKB**: `O60542` (`PSPN_HUMAN`, 156 aa, sequence version `1`, chromosome `19p13.3`)
- **PANTHER subfamily**: `PANTHER:PTHR12173:SF8` (*PERSEPHIN*, mammalian clade `PANTHER:PTN008991019`)
- **Precursor processing & UniProt `FT:CHAIN` defect**:
  - Human PSPN is synthesized as a 156-aa preproprotein with signal peptide `1..21`, propeptide `22..60` ending in the canonical proprotein-convertase cleavage motif `57-RLRR-60`, and a 96-aa mature C-terminal cystine-knot chain `61..156` (`Ala61..Gly156`) [PMID:9491986].
  - **Source defect in `O60542` (`PSPN-uniprot.txt`)**: UniProt annotates `FT SIGNAL 1..21` and `FT CHAIN 22..156` without any `FT PROPEP` feature, erroneously merging the 39-aa prodomain (`22..60`) into the mature secreted chain (`PRO_0000034014`). Recorded in `references[file:human/PSPN/PSPN-uniprot.txt].reference_review.source_defects`.
  - Disulfide architecture in `O60542`: intramolecular cystine-knot bridges `Cys66-Cys124`, `Cys93-Cys152`, and `Cys97-Cys154`, plus interchain homodimer disulfide `Cys123-Cys123`.

## 2. Receptor Signaling & Functional Divergence of SF8 (`PSPN`) Within `PTHR12173`
- **Selective `GFRA4-RET` signaling & GO-CAM alignment**:
  - Milbrandt et al. 1998 [PMID:9491986] cloned persephin and demonstrated that it promotes the survival of ventral midbrain dopaminergic neurons (in culture and after 6-hydroxydopamine lesion in vivo) and spinal motor neurons (in culture and after sciatic nerve axotomy in vivo), whereas fibroblasts expressing `RET` with `GFRA1` or `GFRA2` do not respond.
  - Lindahl et al. 2001 [PMID:11116144] identified human `GFRA4` (which lacks N-terminal cysteine-rich domain D1 in mammals) as the cognate ligand-binding co-receptor required with `RET` for human PSPN cross-linking, `RET` autophosphorylation, and neuronal survival (`GO:0008083`, `GO:0030116`, `GO:0035860`).
  - Production GO-CAM `gomodel:65c57c3400002024` (*The PSPN-GFRA4 signaling pathway (Human)*, `gocams/65c57c3400002024/65c57c3400002024-src.yaml`) models `UniProtKB:O60542` enabling `GO:0008083` in `GO:0005576` as part of `GO:0035860`, directly activating `GFRA4` (`UniProtKB:Q9GZZ7`, `GO:0016167`) upstream of `RET` (`UniProtKB:P07949`, `GO:0004714`).
  - Yang et al. 2004 [PMID:15225646] showed that mammalian `PSPN/GFRA4` induces `RET` phosphorylation, neurite outgrowth, and cerebellar granule neuron survival despite having negligible capacity to recruit `RET` into Triton X-100-insoluble lipid rafts.
  - Despite carrying the cystine-knot TGF-beta-like fold (`IPR001839`), PSPN does **not** engage canonical serine/threonine `TGFBR1`/`TGFBR2`-`SMAD` receptors.
- **Three key negative/divergent biological properties distinguishing `PSPN` from `GDNF`/`NRTN`/`ARTN`**:
  1. **No peripheral nervous system trophic activity**: Unlike `GDNF`, `NRTN`, and `ARTN`, PSPN does not support peripheral sympathetic (SCG), parasympathetic, dorsal root/nodose/trigeminal sensory, or enteric neurons [PMID:9491986, PMID:12093930].
  2. **No physiological requirement in kidney or PNS organogenesis, but potent CNS ischemia neuroprotection**: While high concentrations of recombinant PSPN promoted ureteric bud branching in rat kidney explants in vitro [PMID:9491986], `Pspn-/-` knockout mice develop completely normal kidneys, enteric nervous system, and peripheral organs, yet suffer a ~300% increase in cerebral infarct volume after focal middle cerebral artery occlusion, rescued by recombinant human PSPN via attenuation of glutamate-induced neuronal `Ca2+` influx [PMID:12093930].
  3. **Absence of heparan sulfate / syndecan-3 (`SDC3`) binding**: Bespalov et al. 2011 [PMID:21200028] demonstrated that PSPN lacks the basic heparin-binding determinants present in `GDNF`, `NRTN`, and `ARTN` (`Ala118`/`Gly120` in `O60542` at the positions of `Arg158`/`Arg160` in `NRTN`), exhibits three orders of magnitude weaker heparin affinity (`Kd` ~11–29 uM), and fails to bind syndecan-3 (`SDC3`) or trigger matrix-bound cell spreading/neurite outgrowth.

## 3. Audit of `PSPN-deep-research-affinage.md`
- **Overall quality**: `LOW_QUALITY` (`relevance: HIGH`, `correctness: LOW_QUALITY`).
- **Strengths**: Accurately covers `GFRA4-RET` co-receptor identification (`PMID:11116144`), finger-2 specificity determinants (`PMID:10652334`), lipid-raft-independent `RET` activation (`PMID:15225646`), and cerebral ischemia neuroprotection in `Pspn-/-` mice (`PMID:12093930`).
- **Defects recorded in `source_defects` (`resource: AFFINAGE`, `record: https://affinage.wi.mit.edu/api/gene/PSPN`)**:
  1. `MISSING_STATEMENT` on `slot: Current model`: Omits **Milbrandt et al. 1998 (`PMID:9491986`)**, the foundational Neuron paper that cloned persephin and established its selective CNS dopaminergic and motor neuron trophic activity and lack of PNS neuron support, and **Bespalov et al. 2011 (`PMID:21200028`)**, which established that PSPN uniquely lacks heparan sulfate and syndecan-3 (`SDC3`) affinity among GFLs.
  2. `WRONG_STATEMENT` on `slot: molecular_activity`: Assigns `GO:0060089` (`molecular transducer activity`) alongside `GO:0048018` (`receptor ligand activity`); PSPN is a secreted extracellular growth factor ligand (`GO:0008083`), not a transmembrane signal transducer.
  3. `MISSING_STATEMENT` on `slot: complexes`: Reports `- **complexes:** *(none)*` despite explicitly describing the `PSPN/GFRalpha4/RET` signaling complex in its own narrative (`PMID:11116144`).

## 4. Key GOA Annotation Decisions (37 rows)
- `GO:0005102` (`signaling receptor binding`, `IEA:GO_REF:0000117` & `TAS:PMID:9491986`): `TOO_GENERAL` on both rows! Note why `TOO_GENERAL` (rather than `MODIFY`) is required here by the 2026-11-14 maintainer ruling: `ARBA00027239` stops at generic `GO:0005102`, and `PMID:9491986` (1998) predated the discovery of `GFRA4` (`PMID:11116144`, 2001) and showed only that `GFRA1`/`GFRA2` failed to respond, so neither row's own evidence identifies `GO:0030116`, whereas `GO:0030116` (`glial cell-derived neurotrophic factor receptor binding`) is already `ACCEPT`ed on `PSPN` and entails `GO:0005102`.
- `GO:0005576` (`extracellular region`, 23 rows including `IBA`, `IDA:PMID:9491986`, `IEA`, and 20 `Reactome` `TAS` rows including `R-HSA-8853801`): `ACCEPT`.
- `GO:0008083` (`growth factor activity`, 3 rows), `GO:0030116` (`glial cell-derived neurotrophic factor receptor binding`), `GO:0030971` (`receptor tyrosine kinase binding`), `GO:0035860` (`glial cell-derived neurotrophic factor receptor signaling pathway`, 2 rows), `GO:0031175` (`neuron projection development`, `IBA`): `ACCEPT`.
- `GO:0007417` (`central nervous system development`, `TAS:PMID:9491986`): `KEEP_AS_NON_CORE` (captures PSPN's CNS-restricted trophic support of midbrain dopaminergic and spinal motor neurons without PNS activity, while adult `Pspn-/-` mice show normal gross CNS anatomy and selective ischemia vulnerability [PMID:12093930]).
- `GO:0007399` (`nervous system development`, `TAS:PMID:9491986`), `GO:0048731` (`system development`, `IEA:ARBA`), `GO:0160108` (`animal gross anatomical part developmental process`, `IEA:ARBA`): `TOO_GENERAL` (broad developmental ancestors entailed by `GO:0031175` and `GO:0007417`).
