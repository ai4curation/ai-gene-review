# LipL2 curation notes

## Evidence summary

LipL2/Q8I2S0, also called LplA2, is a lipoate-protein ligase homolog in
*P. falciparum*. The Falcon and Perplexity deep-research providers were not
available for this review, so the synthesis here uses the seeded GeneDB
publications, the Spalding and Prigge lipoate-metabolism review [PMID:20508247],
and the later UniProt-cited Afanador et al. paper.

The original 2007 scavenging paper reported that LipL1 and LipL2 restored
lipoate scavenging in lipoylation-deficient *E. coli*, but that cache is
abstract-only [PMID:17244193]. Guenther et al. localized LplA2/LipL2 to both
the mitochondrion and apicoplast in blood-stage parasites and argued that
apicoplast LplA2 could explain the residual PDH-E2 lipoylation in LipB
knockout parasites [PMID:18069893].

The key update is the 2014 Afanador et al. reconstitution paper. It showed that
purified LipL2 cannot form lipoyl-AMP and cannot lipoylate H-protein, BCDH or
KDH on its own. It also explained why LipL2's weak heterologous activity should
not be curated as its direct molecular function: LipL2 lacks the active-site
lysine corresponding to LipL1 K160, and both C93A and C276A LipL2 variants were
still competent in the LipL1/LipL2 BCDH/KDH route [PMID:25116855]. LipL1 forms
lipoyl-AMP and lipoylates H-protein, while BCDH and KDH lipoylation require
both LipL1 and LipL2 under strongly reducing conditions [PMID:25116855]. The
existing `GO:0016979 lipoate-protein ligase activity` row therefore overstates
the direct activity that was later measured. The well-supported positive
annotation is `GO:0009249 protein lipoylation`.

## Annotation decisions

| Term | Decision | Notes |
| --- | --- | --- |
| `GO:0005739 mitochondrion` | `ACCEPT` | Direct localization and UniProt SubCell mapping both support the organelle of the better-defined LipL1/LipL2 BCDH/KDH lipoylation route. I stayed at the root mitochondrion term because the matrix evidence is plausible but conflicting: UniProt infers an unresolved mitochondrial transit peptide and BCDH/KDH are mitochondrial substrates, whereas Spalding and Prigge noted that PfLipL2 lacks an identifiable mitochondrial transit peptide. |
| `GO:0016979 lipoate-protein ligase activity` | `REMOVE` | The 2007 bacterial complementation lead does not survive the 2014 direct biochemical test: LipL2 can weakly lipoylate *E. coli* PDH, but it lacks the LipL1 active-site lysine, cannot form lipoyl-AMP, and cannot lipoylate any tested parasite substrate on its own. |
| `GO:0020011 apicoplast` | `KEEP_AS_NON_CORE` | Directly observed dual targeting, but the wild-type biochemical role of the apicoplast LipL2 pool is unresolved and the mitochondrial BCDH/KDH function is better defined. |
| `GO:0009249 protein lipoylation` | `NEW` | LipL2 is required with LipL1 for the mitochondrial lipoylation of BCDH and KDH lipoyl domains. |

## Knowledge gaps

The direct molecular role of LipL2 remains the main unresolved point.
Afanador et al. leave open whether LipL2 catalyzes transfer of the
LipL1-generated lipoyl group to BCDH/KDH, recognizes those lipoyl domains and
presents them to LipL1, or acts as an effector. That unresolved activity is why
the review removes the exact `GO:0016979` ligase activity but keeps a new
`GO:0009249` process annotation.
