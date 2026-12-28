# Anopheles gambiae drumstick (Q7PN68, AGAP007974)

The mosquito and fly Drm (Q9VQS6) UniProt sequences are both 81 residues long and match at 72 positions in an ungapped full-length comparison. Each has zinc fingers at residues 26–48 and 55–75. The first finger is required for fly Drm activity. The PTHR14196:SF0 label includes a reference to Bowel and does not by itself distinguish the relevant paralog. Protein identity, conserved architecture and the named donor on the mosquito record support transfer specifically from fly Drm.

Fly drm mutants lose normal epithelial rearrangement and patterning of the embryonic hindgut. Genetic data place fly Drm in opposition to Lines in small-intestine specification. The papers establish a developmental process more securely than a particular molecular activity. The presence of two zinc fingers alone does not establish direct sequence-specific transcription. [Green et al., PMID:12117814](https://pubmed.ncbi.nlm.nih.gov/12117814/) and [Iwaki et al., PMID:11784087](https://pubmed.ncbi.nlm.nih.gov/11784087/).

Fly leg-disc assays show joint-like invaginations with ectopic Drm and intact segmentation in drm mutant clones. A redundant contribution to joint morphogenesis is consistent with both observations. The mosquito UniProt entry makes the same inference by similarity. [Hao et al., PMID:14597202](https://pubmed.ncbi.nlm.nih.gov/14597202/).

The primary functional experiments cited here are in Drosophila. A search for the mosquito accession or AGAP007974 found no locus-specific experimental paper. The process and sequestering annotations use ISO with UniProtKB:Q9VQS6. The single source GOA row is nuclear localization derived from the UniProt location comment.

Candidate PAINT request: evaluate GO:0048619 on the Drm ortholog branch using the fly mutant data. The mosquito record currently has no IBA. Resolve the Drm/Bowl paralogy before choosing an ancestral node; the evidence does not support assigning the process to all Odd-skipped-related proteins.

## Protein sequestering and the donor sequence

Hatini et al. found that fly Drm competes with Bowl for Lines and redistributes Lines to the cytoplasm. The physical separation of Lines from nuclear Bowl explains how Drm permits Bowl accumulation. GO:0140311 captures this experimentally demonstrated fly activity. Its transfer to mosquito Drm is an orthology inference. Nuclear localization of mosquito Drm is also inferred and does not establish where sequestration occurs. [Hatini et al., PMID:15769943](https://pubmed.ncbi.nlm.nih.gov/15769943/).

An ungapped comparison of mosquito Q7PN68 and fly Q9VQS6 gives 72 identical residues across both 81-residue proteins, including 22 of 23 positions in the first zinc finger (26–48). The second, degenerate finger (55–75) has 17 of 21 positions identical. A local alignment to each of Odd, Sob and Bowl covers only part of the mosquito sequence. The four-way comparison records accession versions, coordinates, scores and an offline reproduction command. [Sequence comparison](drm-bioinformatics/RESULTS.md). [Mosquito Drm](https://www.uniprot.org/uniprotkb/Q7PN68/entry), [fly Drm](https://www.uniprot.org/uniprotkb/Q9VQS6/entry).

The PANTHER 19.0 release tree for PTHR14196 contains neither accession, and neither locus occurs among its fly and Anopheles leaves. The shared SF0 signature on the UniProt records is therefore insufficient to place a PAINT gain. In particular, a branch containing the represented Bowl homologs must not be treated as the Drm branch. [PANTHER 19.0 release](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz).

A 25 December 2026 Europe PMC title/abstract search for `AGAP007974 OR Q7PN68` returned zero records. Including `drumstick AND Anopheles` retrieved a worm study comparing insect sequences and an unrelated botanical study. Neither reported a functional assay of mosquito Drm.

## Donor annotation checks

On 25 December 2026 an exact-term QuickGO query for the four fly accessions returned FlyBase IMP rows for GO:0016348 on Drm, Odd, Sob and Bowl, all citing Hao et al. Drm mutant clones retained leg segmentation in that study. The positive evidence for Drm comes from its endogenous expression in the developing leg and the invagination phenotype under ectopic expression. The four annotations do not imply equal requirements for the four proteins. [Exact-term query](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9VQS6%2CP23803%2CQ9VQS7%2CQ9VQU9&goId=GO%3A0016348&goUsage=exact).

For GO:0048619, UniProt assigns fly Drm IMP from the Iwaki and Green studies and PMID:14568103. FlyBase assigns related hindgut development terms to Drm. No exact GO:0140311 annotation was returned for the four fly proteins. The Drm-only query returned the two positive process terms, and the taxon-wide exact GO:0140311 query returned FlyBase experimental positives, including Cactus (Q03017). The fly Drm experiment directly demonstrates the competition and spatial separation required by the sequestering term. The proposed mosquito activity relies on that experiment and the donor comparison. [Fly Drm annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9VQS6), [fly sequestering annotations](https://www.ebi.ac.uk/QuickGO/annotations?goId=GO%3A0140311&goUsage=exact&taxonId=7227&assignedBy=FlyBase).
