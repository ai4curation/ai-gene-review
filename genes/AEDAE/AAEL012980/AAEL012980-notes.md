# Aedes aegypti PES1 homolog AAEL012980

A Europe PMC title and abstract search for Aedes or Anopheles with PeBoW, pescadillo, BOP1 and the four mosquito locus identifiers yielded no primary report on these mosquito subunits. The assignment to PTHR12221:SF6 comes from UniProtKB Q0IE95. Mouse Pes1 and Bop1 direct shared pre-rRNA processing steps [PMID:15225545]. Mammalian subunits form PeBoW [PMID:16043514], and fractionation distinguishes nucleolar localization from particle association [PMID:17353269]. The yeast trimer also occurs inside preribosomes [PMID:16287855].

## Large-subunit RNA contact

In the yeast pre-60S model 6ELZ, 60 residues of Nop7 lie within 4.0 Å of 48 distinct 25S rRNA nucleotides. The measurement uses the [RCSB deposit](https://www.rcsb.org/structure/6ELZ), model 1, and the asymmetric-unit coordinates in 6ELZ.cif.gz (SHA-256 4aa0f49011b7c41e6093f83f1eb4c362b65c3f4b2ee051ce9c505bc39c98c433). Compare the modeled nonhydrogen atoms of Nop7 (entity 39, label chain MA) to those of 25S rRNA (entity 1, label chain A). Include atoms with positive occupancy. Count unique label_seq_id values on each side with at least one interchain distance at or below 4.0 Å. The counts describe a modeled interface in yeast. They do not measure binding affinity or constitute an experiment on the mosquito subunit.

## Phylogenetic evidence

PANTHER release 19 has no leaf for Q0IE95. The TreeGrafter reference PTN001386211 belongs to the Anopheles gambiae ortholog Q7QIX1, which receives PAINT annotations for GO:0000463, GO:0070180 and GO:0070545 from PTN000259535. The mosquito subfamily assignment and shared yeast ortholog make this a candidate PAINT coverage request. Reconcile the Aedes accession and tree placement before transferring these gains.

## Crosslink and annotation-source checks

Figure 3 of Granneman and colleagues places the predominant yeast Nop7 crosslink at helix 54 of 25S rRNA. The in vivo experiment independently supports the modeled RNA contact in 6ELZ. The molecular-function inference for Aedes concerns the RNA substrate. The exact mosquito contact site remains unknown. [Primary crosslinking study, PMID:21811236](https://pubmed.ncbi.nlm.nih.gov/21811236/)

The nuclear-location source, UniRule UR000107540, explicitly assigns GO:0005730 alongside GO:0005634 for eukaryotic proteins with HAMAP MF_03028. This supports refinement to the existing nucleolus row. The GOA nucleoplasm row comes from the separate UniProt subcellular-location mapping.

QuickGO lists all three ancestral gains on Q7QIX1 as IBA and zero IBA rows on Q0IE95. The release 19 tree places Q7QIX1 under PTN000259535 and has no Aedes leaf in PTHR12221. The 2026-08-28 PAINT file records yeast Nop7 (SGD:S000003335) as the seed for large-subunit rRNA binding. The unresolved step is placement of the Aedes sequence.
