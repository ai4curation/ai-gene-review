# daf-1 notes

DAF-1 is the dauer-branch type I receptor; SMA-6 is the body-size-branch type I receptor, both sharing DAF-4. Activin IBA terms are corrected to TGF-beta terms, mirroring the sma-6 activin-to-BMP corrections. DAF-1 can signal without DAF-4 kinase, unusual for type I receptors.

## Judgement calls

- GO:0005515 protein binding (IPI): REMOVE — Generic protein binding is uninformative under the protein-binding policy; the partner is HSP-90 (Q18688), a chaperone interaction that specifies no molecular function.
- GO:0007399 nervous system development (IBA): MARK_AS_OVER_ANNOTATED — PAINT transfer from bilaterian activin/BMP type I receptors (phylo: node PTN000583887, ortholog seeds only). DAF-1 acts in neurons, but no nervous-system-development role has been shown in the worm; its demonstrated roles are dauer, feeding and avoidance physiology.
- GO:0016045 detection of bacterium (IMP): MARK_AS_OVER_ANNOTATED — Detection of Pseudomonas metabolites is by a G-protein pathway in ASJ that induces daf-7; DAF-1 acts downstream in interneurons to promote avoidance, as in the daf-7 review. The receptor does not detect the bacterium.
- GO:0016361 activin receptor activity, type I (IBA): MODIFY — DAF-1 is a type I receptor kinase, so the receptor part of the IBA is sound, but its ligand is the TGF-beta-like DAF-7 and C. elegans has no activin. Transforming growth factor beta receptor activity, type I (GO:0005025) is the exact ligand-swapped counterpart preserving type-I precision; the branch-level GO:0005024 ISS row is likewise refined to GO:0005025 (compare the sma-6 activin-to-BMP correction).
- GO:0032924 activin receptor signaling pathway (IBA): MODIFY — The pathway DAF-1 transduces is DAF-7 TGF-beta-like signaling, not activin receptor signaling; C. elegans has no activin. Replaced with transforming growth factor beta receptor signaling pathway, already carried by this gene.
- GO:0045944 positive regulation of transcription by RNA polymerase II (IMP): MARK_AS_OVER_ANNOTATED — DAF-1 is a membrane receptor kinase. Transcription is regulated by the downstream Smads and DAF-3/DAF-5 de-repression, so this is an indirect effect (as in the daf-4 review).
- GO:0048179 activin receptor complex (IBA): MODIFY — DAF-1 forms a receptor complex with DAF-4 for DAF-7, not an activin receptor complex. Signaling receptor complex is the branch-neutral term.
- GO:0048185 activin binding (IBA): MODIFY — C. elegans has no activin; the ligand DAF-1 binds is the TGF-beta-like DAF-7. Replaced with transforming growth factor beta binding.
- GO:0061065 regulation of dauer larval development (IGI): MODIFY — Correct but unsigned: daf-1 loss is dauer-constitutive, so its role is specifically negative regulation of dauer larval development, already carried by this gene.
- GO:0061065 regulation of dauer larval development (IMP): MODIFY — Correct but unsigned: daf-1 loss is dauer-constitutive, so its role is specifically negative regulation of dauer larval development, already carried by this gene.
