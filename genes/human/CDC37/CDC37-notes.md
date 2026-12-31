# CDC37 (Q16543, p50cdc37) review notes

2026-12-22. De novo review, reviewed together with HSP90AB1. No provider deep-research file was available; the
literature below is from cached publications, PubMed abstracts and PMC full text.

## Mechanism

- CDC37 tests kinases and keeps the unstable ones
  [source: PMID:27105117 "Cdc37 recognizes kinase specificity determinants in both clients and nonclients and acts as a general kinase scanning factor."],
  by local unfolding
  [source: PMID:27105117 "Kinase sorting within the client-to-nonclient continuum relies on the ability of Cdc37 to challenge the conformational stability of clients by locally unfolding them."].
  Its N-domain is a helical bundle, not a regular coiled coil
  [source: PMID:27105117 "the lack of a regular coiled-coil repeat pitch results in a loosely packed structure"].
- In the complex it takes the place of part of the kinase N-lobe
  [source: PMID:27339980 "Cdc37 mimics part of the kinase N lobe, stabilizing an open kinase conformation by wedging itself between the two lobes."]
  and bridges kinase and chaperone
  [source: PMID:38431713 "CDC37 bridges the HSP90-RAF1 interaction"].
- It slows the HSP90 ATPase while the client is loaded
  [source: PMID:23569206 "The inhibition of the ATPase activity is caused by a reduction in the closing rate of Hsp90"],
  [source: PMID:11916974 "also suppresses ATP turnover by Hsp90"].
- Ser13 phosphorylation is needed and is reversed only on HSP90
  [source: PMID:18922470 "it is efficiently dephosphorylated by the chaperone-targeted protein phosphatase 5 (PP5/Ppt1), which does not affect isolated Cdc37"].
- It binds HSP90 through its middle domain
  [source: PMID:19073599 "NMR and mutagenesis experiments reveal Leu-205 in Cdc37 as a key residue enabling complex formation."].

## Decisions worth recording

- **Protein binding (291 rows).** Removed as uninformative, except where the paper characterises the contact: those
  become protein kinase binding (CDK4/CDK6, HRI, AKT, ERK5, TAK1) or Hsp90 protein binding.
- **HuRI (PMID:32296183) contributes 96 of these rows.** About half of its partners are keratins, golgins, TRAFs,
  centrosomal and synaptonemal coiled-coil proteins. That class pairs promiscuously in yeast two-hybrid, and the
  LUMIER survey found CDC37 binding kinases and not transcription factors or E3 ligases
  [source: PMID:22939624 "CDC37 interacted with kinases, but not with transcription factors or E3 ligases."]. Each row is still
  judged individually, by partner.
- **GO:0006605 protein targeting (TAS, PMID:8666233)** is MODIFY to protein stabilization. The paper calls CDC37 a
  "protein kinase-targeting subunit of Hsp90", which is not the GO sense of targeting (delivery to an organelle); what
  it shows is stabilisation of newly made CDK4.
- **Two NEW rows.** GO:0030674 protein-macromolecule adaptor activity (PMID:38431713) for the bridging, following
  STIP1 in this repository, with yeast CDC37's GO:0140597 protein carrier activity as the precedent that curators
  recognise the activity; and GO:0042030 ATPase inhibitor activity (PMID:23569206). Comparator check for the latter:
  TSC1, FNIP1, FNIP2 and yeast STI1 all carry GO:0042030 by direct assay for the same effect on HSP90, so its absence
  on CDC37 is a gap rather than a convention.
- **GO:0019887 protein kinase regulator activity** is kept as non-core: CDC37 is "not an inhibitor nor an activator of
  the Cdk4/cyclin D1 kinase" [PMID:9150368], it is a folding factor; the contributes_to qualifier makes the row acceptable.
- **PMID:19026643** (TAK1 as client) carries an expression of concern published in 2026, recorded in its
  reference_review. The claim is independently supported by screens, so no row depends on it alone.
- **PMID:9660753** (IPI for heat shock protein binding) is about TPR co-chaperones on the HSP90alpha C-terminus and its
  abstract does not mention CDC37. ACCEPT with deference to the curator, since the interaction is beyond doubt from
  other work; marked UNVERIFIED in reference_review.
- **Reactome TAS rows.** 70 of them place CDC37 in the cytosol, nearly all in mutant EGFR and ERBB2 pathways where it
  is a passenger in the receptor-HSP90-CDC37 complex. The location is right, so these are ACCEPT, with the reason
  saying that CDC37 has no part of its own in most of those steps.

## Not verified

- PAINT losses were not checked (PANTHER API serves release 20, repository pinned to 19.0). No IBA row is disputed.
- The IBA rows for interferon signalling have CDC37 itself as their only seed, which is noted in those rows.
