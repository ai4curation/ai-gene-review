# IspF in the 3D7 MEP pathway

IspF (PF3D7_0209300, formerly PFB0420w) cyclizes CDP-ME 2-phosphate to MEcPP with release of CMP. This is reaction five when counting from DXS, or reaction four when counting from DXP. The module already assigns the 3D7 enzyme to its `ispf_activity` step. The two slower cyclic side products reported in vitro have no demonstrated physiological role in the sources reviewed here. [MEP module](../../../modules/mep_isoprenoid_precursor_biosynthesis.yaml) · [Biochemical characterization](https://pubmed.ncbi.nlm.nih.gov/11389720/)

## Which isolate supplies the evidence?

Swiss-Prot and QuickGO assign Rohdich et al.’s biochemical experiment to HB3 (P62369). The 3D7 ISS row names that accession in WITH/FROM. The version-pinned sequence comparison confirms identity over all 240 residues. The HB3 activity result therefore supports transfer to 3D7. O’Rourke et al. explicitly identify the 3D7 sequence for crystallography. In the 3D7 structure, CDP and zinc occupy sites in the homotrimer. The comparison paper also describes a second CMP and bound citrate in *Burkholderia*, observations specific to the bacterial structures. [HB3 protein](https://www.uniprot.org/uniprotkb/P62369/entry) · [3D7 protein](https://www.uniprot.org/uniprotkb/P62368/entry) · [Reproducible comparison](IspF-bioinformatics/RESULTS.md) · [PfIspF structure 4C81](https://www.rcsb.org/structure/4C81)

## Apicoplast evidence

Zuegge et al.’s cached abstract reports chromosome-wide targeting predictions. The gene-specific basis for GeneDB’s IDA row remains unverified in that paper. Independent protein-level evidence comes from Boucher et al., who compared apicoplast-directed proximity labeling with an ER control in *P. falciparum* Dd2. In S1 Table, ProteinAbundances row 99, PF3D7_0209300.1 was detected in all four apicoplast replicates and zero ER replicates. Row 99 of the BioIDApicoplastProteome sheet also lists the same identifier. The gene identifier maps the measured protein to the 3D7 reference annotation. The assay resolves the organelle. [Zuegge et al.](https://pubmed.ncbi.nlm.nih.gov/11738814/) · [Boucher et al., S1 Table](https://doi.org/10.1371/journal.pbio.2005895.s009)

## PAINT follow-up

The catalytic IBA already reaches 3D7 leaf PTN005150036 in PTHR43181:SF1. The PTN000781796 assertion is supported by bacterial enzyme studies. HB3 provides an independent eukaryotic activity measurement for curator assessment alongside the current seeds. At the same root, PAINT separately records the broad terpenoid process. The family review leaves that placement unresolved. A candidate PAINT request is to assess the specific MEP precursor-biosynthesis process at the appropriate node. The 3D7 QuickGO terpenoid row itself comes from InterPro. [Family review](../../../interpro/panther/PTHR43181/PTHR43181-review.yaml) · [3D7 phylogenetic context](IspF-phylo.yaml)

The manual literature review documents zinc availability in the crystal, the evidence for its assignment and the separate glutamate-associated site. [Literature review](IspF-deep-research-manual.md)
