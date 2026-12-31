# daf-14 notes

DAF-14 is the clearest IBA overrule in the family: MH2-only Smad, so DNA-binding transfers from the family root are removed and SMAD binding is proposed as the core activity. No subcellular location rows were fetched and none is proposed without direct evidence.

## Judgement calls

- GO:0000978 RNA polymerase II cis-regulatory region sequence-specific DNA binding (IBA): REMOVE — DAF-14 completely lacks the N-terminal MH1 DNA-binding domain of other Smads, so sequence-specific DNA binding is not credible. The IBA sits at the PTHR13703 family root (phylo: 9 steps, 2 duplications, mixed ortholog/paralog seeds) and does not separate DAF-14 from MH1-bearing Smads.
- GO:0000981 DNA-binding transcription factor activity, RNA polymerase II-specific (IBA): REMOVE — Same defect: without an MH1 domain DAF-14 is not a DNA-binding transcription factor. It modulates transcription by associating with DAF-8/DAF-3, captured by the SMAD binding row proposed here.
- GO:0030509 BMP signaling pathway (IBA): MODIFY — DAF-14 transduces DAF-7 TGF-beta-like signaling in the dauer branch, not DBL-1 BMP signaling; sma-pathway mutants do not produce constitutive dauers and daf-14 mutants are not small. Replaced with transforming growth factor beta receptor signaling pathway.
- GO:0061065 regulation of dauer larval development (IGI): MODIFY — Correct but unsigned: daf-14 reduction enhances dauer-constitutive phenotypes, so its role is specifically negative regulation, already carried by this gene.
- GO:0061065 regulation of dauer larval development (IMP): MODIFY — Correct but unsigned: daf-14 reduction enhances dauer-constitutive phenotypes, so its role is specifically negative regulation, already carried by this gene.
- GO:0061065 regulation of dauer larval development (IMP): MODIFY — Correct but unsigned: daf-14 reduction enhances dauer-constitutive phenotypes, so its role is specifically negative regulation, already carried by this gene.
- GO:0070411 I-SMAD binding (IBA): MARK_AS_OVER_ANNOTATED — C. elegans has no inhibitory Smad; its PTHR13703 complement is sma-2, sma-3, sma-4, daf-3, daf-8 and daf-14 (as in the sma reviews). DAF-14 binds DAF-8/DAF-3, not an I-Smad.
- GO:0046332 SMAD binding (IPI): NEW — DAF-14 associates with DAF-8 and DAF-3 in vivo and in vitro; with no MH1 domain, Smad association is its core molecular activity.
