# YY2 manual review notes

Automated Falcon/Perplexity deep research was unavailable in this checkout, so
this review used the seeded GOA rows, cached publications, UniProt text, PAINT
node summaries, and `YY2-phylo.yaml` as primary inputs.

YY2 is a mammalian retroposed paralog of YY1 that retains the YY-family C2H2
DNA-binding region. Its cloning paper reports the main positive evidence used
here for core function: [PMID:15087442, "The most pronounced similarity between
YY1 and YY2 exists within the zinc finger regions of the two proteins, and
consistent with this observation, YY2 can bind to and regulate some promoters
known to be controlled by YY1. Similar to YY1, YY2 contains both transcriptional
activation and repression functions."]

The IFNB1 promoter paper provides the other direct YY2 GOA support, placing YY2
at the far-upstream HS1/HS2 regulatory sites and showing that it antagonizes
YY1 in that promoter context: [PMID:16260628, "Our present study delineates the
interplay of factors YY1 and YY2 as it occurs at the sites at -3 kb and -2 kb
(otherwise called HS1 and HS2), consistent with the idea that the novel factor
YY2 antagonizes the negative actions exerted by YY1."]

The PTHR14003 PAINT rows for generic chromatin association, RNA polymerase
II-specific DNA-binding transcription-factor activity and transcription
regulation descend to YY2 plausibly. In contrast, the transcription-regulator
complex, PcG-complex, DNA-damage and cell-development PAINT rows are seeded from
YY1/Pho/ZFP42 branches and lack direct evidence on YY2, so the review marks the
broad transcription-regulator-complex row as over-propagated and leaves the PcG,
DNA-damage and cell-development transfers unresolved rather than inheriting YY1's
INO80, Polycomb, Xist and repair biology wholesale.
