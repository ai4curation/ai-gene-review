# HSP90AB1 (P08238, HSP90-beta) review notes

2026-12-22. De novo review. No provider deep-research file was available, so the literature work below is
from the cached publications, PubMed abstracts and PMC full text.

## What the protein does

- ATPase, measured for the beta isoform: slow and strongly AHA1-stimulated
  [source: PMID:18400751 "ATP hydrolysis by human Hsp90alpha and Hsp90beta is 10-fold slower than that of yeast Hsp90."]
- Kinase clients are held in a partly unfolded state with CDC37. The CDK4 structure was modelled as human HSP90beta
  [source: PMID:27339980 "Hsp90 clamps around the unfolded kinase β5 strand and interacts with exposed N- and C-lobe interfaces, protecting the kinase in a trapped unfolded state"],
  and the BRAF V600E structure also contains HSP90beta
  [source: PMID:36446791 "The structure of the HSP90–CDC37–BRAFV600E complex consists of two molecules of human HSP90β arranged in the ATP-bound closed conformation"].
- p23 reads the ATP state [source: PMID:10543959 "p23 binds to Hsp90 in its ATP-bound state"].
- TPR co-chaperones dock on the C-terminal MEEVD motif
  [source: PMID:16531226 "several proteins that bind to the Hsp90 chaperone via a tetratricopeptide repeat (TPR) domain"].
- PP5 is activated on the complex [source: PMID:36446791 "reveal how PP5 is activated by recruitment to HSP90 complexes"].

## What is specific to beta

- c-IAP1 (BIRC2) stability
  [source: PMID:18239673 "This chaperone function of HSP90 towards c-IAP1 is specific of its beta isoform as specific depletion of HSP90alpha does not affect c-IAP1 content."]
- Placental labyrinth formation in mice
  [source: PMID:10654595 "HSP90beta has a key role in placenta development that cannot be performed by the endogenous HSP90alpha alone"].
  Not proposed as an annotation: it is a mouse phenotype, and the step HSP90beta performs there is unknown.
- AHA1 prefers alpha
  [source: PMID:25486457 "Hsp90 co-chaperone Aha1 interacts preferentially with Hsp90α"].

## Decisions worth recording

- **Protein binding (373 GO:0005515 rows).** Most come from large screens and are removed as uninformative.
  Where the paper itself characterises the contact, the row is MODIFY to the specific term: TPR domain binding (PP5,
  AIP, TTC4, SGTA, RPAP3, FKBP51), protein kinase binding (TSSK6, ERK5, SRC), ubiquitin protein ligase binding (CHIP,
  c-IAP1), tau protein binding, p53 binding, SMAD binding, ATP-dependent protein binding (p23), or the chaperone
  activity itself (CHK1 reconstitution, CDK4 structure). The HSP90AA1 review removed all of its protein-binding rows.
  I differ because the replacement is more useful to GO than a removal when the evidence supports it.
- **protein folding chaperone and protein-containing complex** are TOO_GENERAL here where HSP90AA1 used MODIFY. The
  specific child is asserted in this review, and these rows' own evidence (transfers, or AP-MS) does not reach it.
- **cytoplasm** is TOO_GENERAL throughout, because the cytosol is asserted (including an is_active_in row). None of the
  experimental rows resolves the cytosol by itself. HSP90AA1 used MODIFY for these.
- **GO:0030511** (positive regulation of TGF-beta signalling, PMID:24613385) is UNDECIDED. The abstract says that HSP90
  protects SMAD3 from CHIP but "desensitizes cells in response to TGF-β signaling". The full text is not available.
- **GO:0003725** double-stranded RNA binding (PMID:21266579). I read the results on PMC: poly(I:C)-Sepharose
  eluates from Raji lysate gave 127 proteins by mass spectrometry. HSP90 is not named in the main text. Marked as over-annotated.
- **GO:0045296** cadherin binding (PMID:25468996) rests on proximity biotinylation, so it shows vicinity, not binding.
- **GO:0031396** from PMID:16809764. Read on PMC: the authors conclude that HSP70, "but not Hsp90", determines EST1B
  ubiquitination. The term is kept as non-core because c-IAP1 and SMAD3 support it.
- **GO:0006986** from PMID:2768249 is a heat-inducible promoter study, so MODIFY to cellular response to heat.
- **NEW GO:0051604** protein maturation from PMID:27339980. CDC37 and HSP90AA1 carry the term from this paper although
  the isoform modelled is HSP90beta.

## Not verified

- PAINT losses could not be checked: the PANTHER API serves release 20 while the repository is pinned to 19.0. No IBA
  row is disputed in this review.
- Papers cached as abstracts only were judged on the abstract; the row's `reason` says so where it matters.
