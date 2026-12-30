# Manual literature synthesis for L. major PGKC

The local deep-research client could not run an external provider for PGKC, so
this file records the small manually checked evidence set used for the review.

## Primary L. major publication

McKoy et al. characterized the *Leishmania major* phosphoglycerate kinase locus
and found two tandemly linked PGK genes rather than the three PGK isoenzymes
reported for some other trypanosomatids. Their abstract states that the PGK gene
C protein is glycosomal gPGK, while the PGK gene B protein is cytosolic cPGK,
and reports detectable gPGK isoenzyme activity.

The cached PMID:9497041 record is abstract-only, so the review uses only claims
that are stated in the abstract: PGKC/gene C is the glycosomal PGK isoenzyme,
PGKB/gene B is cytosolic, and L. major promastigotes express both isoenzymes.

## Curated protein and PANTHER evidence

The reviewed UniProt record P50312 names the gene product
`Phosphoglycerate kinase, glycosomal`, maps it to EC 2.7.2.3/RHEA:14801, lists
glycolysis pathway membership, and records `SUBCELLULAR LOCATION: Glycosome`.

P50312 is a reviewed member of PTHR11406 in `PTHR11406-entries.csv`, and the
curated PTHR11406 family review marks both `GO:0004618` phosphoglycerate kinase
activity and `GO:0006096` glycolytic process as family-wide. The PANTHER 19
family-node snapshot places both terms at the root node `PTN000150497`, but the
local `paint-losses` recipe reports that P50312 is not a leaf of the tree.
Therefore the missing GO-Central IBA rows should be treated as a candidate PAINT
or export-scope question, not as a checked P50312-specific PAINT defect.
