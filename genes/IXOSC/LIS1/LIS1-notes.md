# LIS1 curation notes

## Setup

- `just fetch-gene IXOSC B7PS00 --alias LIS1` created the seed review, GOA and
  UniProt files for the reviewed I. scapularis entry B7PS00/LIS1_IXOSC.
- `just fetch-gene-pmids IXOSC LIS1` found no PMIDs in the seeded B7PS00
  annotations.
- Deep research could not run in this runtime: `just deep-research-openai IXOSC
  LIS1 --fallback perplexity-lite` reported that the `openai` provider was not
  available and that the `perplexity` fallback was also unavailable.
- `just paint-losses IXOSC LIS1` reported that no IRD or IKR loss occurs on the
  B7PS00 lineage. Its first status line also reported that B7PS00 was not a
  leaf of PTHR22847, the broad current family in UniProt, so losses were checked
  from the PTHR44129 PAINT rows extracted in the GOA seed.
- `just phylo IXOSC LIS1` could not run at first because this checkout lacked
  `.cache/panther_release/PANTHER19.0.sqlite`. I regenerated
  `LIS1-phylo.yaml` with the same local code and a read-only PANTHER19 database
  retained in an active VectorBase checkout.

## Literature and database triage

B7PS00 is a 411-residue reviewed I. scapularis LIS1 homolog with an N-terminal
LisH domain, seven WD40 repeats, the HAMAP `MF_03141` LIS1 rule, the InterPro
`IPR017252` dynein-regulator-LIS1 signature, and a PIRSF
`Dynein_regulator_Lis1` assignment. UniProt propagates LIS1-family function and
localization from HAMAP: positive regulation of the minus-end-directed
microtubule motor dynein, possible enhancement of dynein-mediated microtubule
sliding, and localization to cytoskeleton and centrosome.

No paper in the seed directly assays tick B7PS00. The strongest experimental
evidence comes from human PAFAH1B1/LIS1 and other LIS1-family orthologs. The
human review had already curated the same mechanistic picture: LIS1 dimers bind
cytoplasmic dynein and dynactin, regulate the dynein motor rather than merely
binding it, and act in microtubule-dependent mitotic and transport processes.

NudF/Pac1/LIS1's eponymous nuclear-distribution or nuclear-migration role is
deeply conserved in fungi and animals, but the B7PS00 GOA seed has no nuclear
migration row and this review does not add a tick-specific ISS row without a
stronger arthropod or tick anchor.

The core molecular-function row added here is GO:0140659 cytoskeletal motor
regulator activity. As in the human PAFAH1B1 review, I did not choose
GO:0140660 cytoskeletal motor activator activity because LIS1 promotes assembly
of active dynein-dynactin-adaptor complexes while also restraining dynein
motility in other mechanistic states.

## PAINT and family placement

The five existing IBA rows are mechanistically consistent with LIS1 biology.
The PANTHER19 tree extract places B7PS00 in `PTHR44129:SF13` and below the
PTN002336971, PTN008687761 and PTN002891240 nodes that account for the
kinetochore, cytoplasm, microtubule cytoskeleton, retrograde axonal transport
and maintenance of centrosome location rows.

The current reviewed UniProt record instead lists B7PS00 in
`PTHR22847:SF637`, a broad WD-repeat group that also contains Mdv1, WDR5-family
members and other unrelated WD-repeat proteins, and it flags the submitted
EEC09372.1 translation as an erroneous gene model prediction even though the
current 411 aa B7PS00 sequence looks consistent with full-length LIS1 homologs.
The review therefore records a candidate PANTHER/InterPro triage question:
B7PS00 should either remain in the LIS1/NudF PAINT family or the PAINT and
current family data should otherwise be reconciled so the existing LIS1-family
IBA coverage is not lost.
