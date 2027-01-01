# RpS21 / Q4PM64 review notes

## 2026-12-11 curation

`just fetch-gene IXOSC Q4PM64` seeded 13 GOA rows for the reviewed
UniProtKB/Swiss-Prot entry Q4PM64, whose record names the Ixodes scapularis
gene RpS21 and the protein as small ribosomal subunit protein eS21 / 40S
ribosomal protein S21. UniProt traces the 83 amino acid sequence to the Ribeiro
et al. salivary-gland EST catalog (PMID:16431279), where the cached abstract
reports a transcriptomic survey of Ixodes scapularis salivary glands rather
than a direct molecular assay of RpS21 function.

`just deep-research IXOSC Q4PM64 --provider perplexity` failed because this
Rosalind runtime exposed only the `claude_code` provider, and
`just mod-description-deep-research IXOSC Q4PM64` skipped the gene because no
MOD provider is configured for IXOSC. `just fetch-gene-pmids IXOSC Q4PM64`
found no PMIDs in the GOA-derived review.

I found no paper that directly assayed I. scapularis RpS21/Q4PM64 molecular
activity, small-subunit incorporation, cytoplasmic-translation function, or
pre-rRNA-processing role; the only accession-specific publication in UniProt is
the Ribeiro et al. salivary-gland EST catalog.

`gene_phylo` placed Q4PM64 in PANTHER PTHR10442:SF0, small ribosomal subunit
protein eS21. All five IBA rows descend from the PTHR10442 root PTN000047682.
The structural-constituent and cytosolic-small-ribosomal-subunit rows are seeded
by broad eukaryotic sets spanning both root branches; the cytoplasmic-translation
row is single-seeded from human RPS21. The two SSU-rRNA cleavage rows are seeded
from the Saccharomyces cerevisiae paralogs RPS21A and RPS21B and were placed by
PAINT at the Eukaryota root. `just paint-losses IXOSC Q4PM64` reported no IRD
or IKR loss on the Q4PM64 lineage; this was the no-loss success line, not the
alternate result for a missing tree.

The core rows are the conserved eS21 structural molecular function, membership
in the cytosolic small ribosomal subunit, and direct participation of that
complex in cytoplasmic translation. The specific rRNA-processing PAINT rows are
kept as non-core conserved 40S biogenesis roles: they plausibly reflect
participation of eS21 in pre-40S particles but remain secondary to the mature
40S structural function. Their support has a TOO_DEEP-like shape, with the two
extant seeds in the Saccharomyces RPS21A/RPS21B duplication under PTN000047741,
10 steps below the Eukaryota IBD node; this review retains the terms because
the tree still places those yeast seeds as orthologs across later duplications
and PAINT has not added a loss on the tick lineage.

The broad cytoplasm rows are marked TOO_GENERAL under the eukaryotic cytoplasm
policy because this review accepts the more specific cytosolic small ribosomal
subunit row. Cytosol is accepted as the core location where the cytosolic 40S
subunit acts; rough endoplasmic reticulum is kept as non-core because the
pig-based rough-ER transfer describes eS21 in ribosomes associated with the
rough ER, while the core functional complex remains the cytosolic 40S subunit.

The generic InterPro2GO `ribosome` and `translation` rows are correct but too
broad for a eukaryotic small-ribosomal-subunit eS21 protein, so they are
modified to `GO:0022627` cytosolic small ribosomal subunit and `GO:0002181`
cytoplasmic translation respectively.
