# WNT6 (Q9Y6F9) curation notes

## Summary
WNT6 is a secreted, lipid-modified (O-palmitoleoylated) Wnt-family glycoprotein ligand encoded in the
2q35 WNT6/WNT10A cluster. It binds Frizzled-family seven-transmembrane receptors and can activate the
canonical beta-catenin Wnt pathway. Member of PANTHER PTHR12027 (subfamily SF72) and InterPro Wnt family
(IPR005817, IPR009143 Wnt6).

## Molecular function and pathway
- UniProt FUNCTION (Q9Y6F9): "Ligand for members of the frizzled family of seven transmembrane receptors.
  Probable developmental protein. May be a signaling molecule which affects the development of discrete
  regions of tissues. Is likely to signal over only few cell diameters. Together with CAV1 may promote
  chemoresistance of gastric cancer cells to DNA-damaging anthracycline drugs through the activation of
  the canonical Wnt receptor signaling pathway." [file:genes/human/WNT6/WNT6-uniprot.txt]
- WNT6 overexpression promotes differentiation and mineralization of human dental papilla cells, a
  Wnt-signaling-driven tooth-development role [source: PMID:20113781 "Wnt6 plays an important role in tooth development by promoting hDPC differentiation"] [source: PMID:20113781 "Wnt6 overexpression also promoted the mineralization of hDPCs"].
- Palmitoleoylation at Ser228 (by PORCN) is required for efficient Frizzled binding; depalmitoleoylation
  inhibits signaling [file:genes/human/WNT6/WNT6-uniprot.txt PTM]. Interacts with PORCN.

Core MF is GO:0005109 frizzled binding (the specific Wnt receptor-binding term; accepted as core, not
modified to GO:0048018). GO:0005102 signaling receptor binding is broader (TOO_GENERAL). GO:0005125
cytokine activity (IBA from the Wnt-family PAINT root) misclassifies the ligand type → MODIFY to
GO:0048018 receptor ligand activity (same propagation issue as WNT1/WNT3A). Core pathway is GO:0060070
canonical Wnt signaling; GO:0016055 Wnt signaling pathway is the broader parent (TOO_GENERAL).

Note: PMID:10557084 (Gazit et al.) reported that in one paracrine Hfz1/TCF cooperation assay WNT6 did
not cooperate ("neither Wnt-4, -5a, -5b, -6, -7a nor -7b did so"); this is receptor/context specificity
for one Frizzled, not evidence against frizzled binding in general. UniProt and the PAINT family root
support frizzled binding and canonical signaling for WNT6.

## Localization
Secreted; UniProt SUBCELLULAR LOCATION: "Secreted, extracellular space, extracellular matrix."
Extracellular region (GO:0005576) is core and accepted. Cell surface (GO:0009986), extracellular matrix
(GO:0031012, IEA from mouse ortholog) and extracellular exosome (GO:0070062) are compatible carrier/context
locations (non-core). Plasma membrane (GO:0005886) is a non-core surface-release/receptor-proximal
location. ER lumen (GO:0005788), Golgi lumen (GO:0005796) and endocytic vesicle membrane (GO:0030666)
Reactome TAS rows are secretory/exosome-biogenesis transit intermediates, not stable signaling
compartments → MARK_AS_OVER_ANNOTATED (per WNT-family / root-organelle transit handling).

## Context / developmental roles (non-core, downstream of ligand activity)
- Tooth development: odontogenesis of dentin-containing tooth, positive regulation of gene expression,
  positive regulation of tooth mineralization [PMID:20113781].
- Cornea development (ISS from chicken Wnt6 ocular-surface expression [PMID:16258938]).
- Neuron differentiation, cell fate commitment, cellular response to retinoic acid (IBA/ISS family and
  orthology transfers).

## Row-level decisions
- No bare GO:0005515 protein binding rows present.
- No IBA row is removed or marked over-annotated, so no phylo tree evidence is required.

## References checked
UniProt Q9Y6F9; PMID:20113781, PMID:16258938 (publications/ cache). The key FUNCTION paper PMID:22370641
(Yuan et al., WNT6/CAV1 chemoresistance) is cited only in the UniProt record and is NOT in the local
publications cache; its claims are taken from the UniProt FUNCTION summary rather than quoted directly.
