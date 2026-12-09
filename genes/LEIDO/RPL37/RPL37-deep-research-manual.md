# RPL37 manual deep-research fallback

`just deep-research-perplexity-lite LEIDO RPL37` could not write a provider report because the frozen runtime exposed only the `claude_code` deep-research provider. This file records the manual literature and family synthesis used for the review instead of fabricating a provider-authored `RPL37-deep-research-*.md` file.

## Direct L. donovani structure evidence

The seeded GOA snapshot for RPL37 contained five electronic rows and no GOA-cited PMIDs, so `just fetch-gene-pmids LEIDO RPL37` had nothing to cache from the annotation file. P62885 has three reviewed UniProt PDB cross-references, and the corresponding structure papers were cached manually from those PDB IDs.

Shalev-Benami et al. 2016 (PMID:27373148) solved a 2.8 A cryo-EM structure of the L. donovani large ribosomal subunit. The paper demonstrates the fragmented kinetoplastid LSU rRNA architecture and reported that the 2.8 A density supported an atomic model with 38 of the 43 67S proteins.

Zhang et al. 2016 (PMID:27752045) solved a 2.9 A L. donovani 80S ribosome and mapped 41 LSU proteins, explicitly including the eL36-eL40 group that contains eL37. UniProt maps accession P62885 residues 1-83 to chain l of that PDB 5T2A model, making this the most direct support for the P62885 structural-constituent and cytosolic-large-subunit claims.

Shalev-Benami et al. 2017 (PMID:29150609) solved an intact cytosolic L. donovani ribosome bound to paromomycin; UniProt maps P62885 residues 2-81 to chain j of the associated PDB 6AZ3 structure.

The reviewed P62885 record also maps residues 1-83 to chain j of PDB 3JCS and records 6AZ3-derived secondary-structure features for this chain, so all three cached structure papers support assignment of P62885 to the cytosolic large ribosomal subunit.

## UniProt rRNA and zinc statements

UniProt's P62885 `CC:FUNCTION` line says "Binds to the 23S rRNA. {ECO:0000250}." The rRNA-binding part is consistent with an eL37 protein in the cytosolic LSU, but 23S rRNA is the bacterial/archaeal LSU ribotype rather than a L. donovani cytosolic LSU molecule. Zhang et al. state that "In most ribosomes the LSU rRNA is known to exist as a single 28S rRNA molecule, but in ribosomes from Leishmania and related trypanosomes the LSU rRNA is split into six segments (LSU-α, LSU-β, srRNA1, srRNA2, srRNA3 and srRNA4), likely produced by cleavage of a larger precursor." [PMID:27752045]

P62885 has a C4-type zinc-finger feature over residues 19-37, four Zn(2+) BINDING features, and a by-similarity COFACTOR line stating that it binds one zinc ion per subunit. That supports a non-core `GO:0008270` zinc ion binding row beside structural constituent of ribosome.

## PANTHER and IBA gap

P62885 is present in the PTHR10768 reviewed-member table as a PTHR10768:SF0 ribosomal protein L37 member. The current PTHR10768 PAINT snapshot has IBD rows for GO:0022625, GO:0003735 and GO:0000448 at PTN000080456, but P62885 has no GO-Central IBA rows in the seeded GOA snapshot.

`just paint-losses LEIDO RPL37` reported that P62885 is not a leaf of the local PANTHER 19 tree, so losses could not be checked against a current leaf path. Treat the missing GO-Central IBA rows as a candidate taxon/tree-scope lead for L. donovani rather than as a confirmed PAINT node-placement defect. The GO:0000448 maturation of LSU-rRNA IBD is seeded only by yeast RPL37A/B in the fetched PAINT slice, and no L. donovani species paper found in this pass directly tested an RPL37 role in LSU-rRNA maturation, so this review leaves GO:0000448 as a suggested question instead of adding it as a new annotation.
