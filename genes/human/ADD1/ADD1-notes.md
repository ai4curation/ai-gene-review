# ADD1 notes

ADD1 is the alpha adducin subunit, forms alpha/beta and alpha/gamma heterodimers, and has the strongest human-specific process rows in this family. The core rows kept here are the spectrin-actin membrane-skeleton and F-actin binding/capping activities plus the alpha-specific endothelial adherens-junction/barrier rows. Bare AP-MS protein-binding rows are removed under the protein-binding policy, and the large ARBA developmental/process parents are treated as over-annotations.

The older barbed-end capping and 1987 actin-bundling PMIDs are now cached and support the direct capping and bundle-assembly rows. The 1987 purified-adducin paper supports actin bundle assembly by the erythrocyte alpha/beta complex, while the 1996 paper supports barbed-end capping and the PAINT capping node shared by ADD1 and ADD2.

2026-12-08 review fixes:

- PMID:1840603 supports the old TAS actin-binding row only at the generic motif/sequence level, so ADD1 GO:0003779 stays ACCEPT on its own evidence while the direct F-actin-binding and barbed-end capping rows carry the specific activity.
- PMID:7642559 is abstract-only in the local cache and supports alpha/beta adducin heterodimers plus tetramers, but the cached text does not prove direct ADD1-ADD1 or ADD2-ADD2 homodimer contacts; the ADD1 self-IPI row is therefore UNDECIDED, while alpha/beta and alpha/gamma heterodimerization remain supported by the curated UniProt SUBUNIT line.
- PMID:8626479 shows adducin caps barbed actin-filament ends, but GO:0008290 names the CAPZA/CAPZB-type F-actin capping protein complex; the row is an over-extension of real adducin capping activity rather than a literal complex-membership assertion.
- PMID:25978380 and PMID:29862265 now back the endothelial junction and spectrin-associated cytoskeleton rows they were already assigned to, so the ADD1 summary keeps an alpha-specific endothelial barrier role and spectrin-actin membrane-skeleton localization as core.
