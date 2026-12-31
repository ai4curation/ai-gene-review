# aph-1 (Drosophila melanogaster, Q9VQG2) notes

## Identity
- Seven-TM subunit of gamma-secretase; scaffold that binds nicastrin and stabilises the presenilin holoprotein during complex assembly.

## Literature
- Discovery and conservation [source: PMID:12110170 "A C. elegans genetic screen revealed two genes, aph-1 and pen-2, encoding multipass transmembrane proteins, that interact strongly with sel-12/presenilin and aph-2/nicastrin."]; fly S2 RNAi [source: PMID:12110170 "RNAi-mediated inactivation of aph-1, pen-2, or nicastrin in cultured Drosophila cells reduces gamma-secretase cleavage of betaAPP and Notch substrates and reduces the levels of processed presenilin."]; [source: PMID:12110170 "aph-1 and pen-2, like nicastrin, are required for the activity and accumulation of gamma-secretase."]
- Stabilises Psn [source: PMID:12660785 "Here we show that Drosophila APH-1 (Aph-1) increases the stability of Drosophila presenilin (Psn) holoprotein in the complex."]; [source: PMID:12660785 "APH-1 stabilizes the presenilin holoprotein in the complex"].
- Reconstitution [source: PMID:20421416 "coexpression of these four components promotes the efficient assembly of mature, proteolytically active gamma-secretase"].

## Curation thoughts
- protein-macromolecule adaptor activity (IBA) fits the scaffolding role; core.
- Decisions on shared gamma-secretase terms made consistently with Nct and pen-2 (ectodomain proteolysis -> MODIFY; amyloid-beta formation -> non-core).

## 2026-10-12: why core_functions asserts no location
- The core location is given by `in_complex: GO:0070765 gamma-secretase complex`, which is part_of membrane. The two generic `membrane` rows are MODIFY'd to that complex.
- The only plasma membrane annotation is a NAS row (PMID:12110170), kept as non-core: gamma-secretase acts at the plasma membrane and in endosomes. A core location would have to come from a retained core row, and there is no experimental one. So, unlike Nct (which has IBA and HDA plasma membrane rows), no location is asserted rather than over-stating a non-core one.
