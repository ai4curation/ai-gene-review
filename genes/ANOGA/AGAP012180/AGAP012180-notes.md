# AGAP012180 evidence notes

## Membrane localization

The [reviewed A0NGI1 record](https://www.uniprot.org/uniprotkb/A0NGI1/entry)
assigns this 140-residue protein to the TMEM234 family. UniProt predicts
four transmembrane helices (14-34, 64-84, 88-108 and 116-136). These
features support membrane insertion. The only paper cited by UniProt is the
PEST genome sequence [PMID:12364791], which supplies sequence provenance.

The matching condition set in [ARBA00028953](https://rest.uniprot.org/arba/ARBA00028953.json)
combines the EmrE-like domain IPR037185 with the taxon Ecdysozoa to predict
the endomembrane system. Neither condition identifies the resident membrane.
Membership in the more specific family IPR018908/PF10639 establishes TMEM234
homology. The shared fold alone cannot identify a transported substrate or
assign transport activity.

## Literature and orthology

On 2026-12-13, Europe PMC returned zero records for
`"AGAP012180" OR "A0NGI1" OR (TMEM234 AND Anopheles)`. Searching PubMed for
`TMEM234[tiab] AND (Anopheles[tiab] OR mosquito[tiab])` also returned zero.
The searches found no study measuring AGAP012180 activity or localizing the
endogenous protein to a particular mosquito membrane. The configured Falcon
and Perplexity providers were unavailable, so these searches were done manually.

Rodriguez et al. localized vertebrate Tmem234 to podocyte foot processes
and observed proteinuria and foot process effacement after zebrafish
knockdown [PMID:26377798]. The experiment establishes a vertebrate
filtration phenotype. It supplies neither a molecular activity for TMEM234
nor a mosquito compartment assignment.

## PAINT

PANTHER v19 [maps AGAP012180 to human TMEM234](https://www.pantherdb.org/services/oai/pantherdb/ortholog/matchortho?geneInputList=A0NGI1&organism=7165&targetOrganism=9606&orthologType=LDO)
as a least-diverged ortholog (mosquito leaf PTN002022896, human leaf
PTN002524065). The UniProt subfamily is PTHR28668:SF1. On 2026-12-13
the [QuickGO query for the mosquito, human, mouse and Dictyostelium homologs](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=A0NGI1,Q8WY98,Q8R1E7,Q54ZG7&evidenceCode=ECO:0000318)
returned zero IBA rows. The same evidence filter returned eight rows for
P04637 as a positive control. ANOGA is already represented in PAINT.
These checks identified no supported ancestral annotation missing at this
leaf that would warrant a propagation request.
