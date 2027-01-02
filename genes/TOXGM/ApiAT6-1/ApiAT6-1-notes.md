# ApiAT6-1 notes

Manual notes were used because Falcon and the Perplexity fallback were not
available through the local deep-research wrapper. The target is UniProt
`A0A125YQS6`, the reviewed ME49 entry for `TGME49_240810`.

## Literature

- Parker et al. 2019 placed TgApiAT6-1 in the newly renamed Apicomplexan Amino
  acid Transporter family, detected HA-tagged TgApiAT6-1 in tachyzoites, and
  reported TgApiAT6-1 at the parasite periphery with the plasma-membrane marker
  P30 [source: PMID:30742695 "IFAs demonstrated that TgApiAT2, TgApiAT3-1, TgApiAT3-2, TgApiAT3-3, TgApiAT5-3, TgApiAT6-1 (as reported previously; [23]), and TgApiAT6-3 localized to parasite periphery, overlapping with the plasma membrane marker P30"] (The tyrosine transporter of Toxoplasma gondii is a member of the newly defined apicomplexan amino acid transporter (ApiAT) family).
- The same 2019 family paper could not recover TgApiAT6-1 frameshift
  disruptions despite guide activity at the locus, suggesting an essential
  tachyzoite-growth role later confirmed by conditional depletion
  [source: PMID:30742695 "We were unable to generate frameshift mutations in TgApiAT6-1 after screening 12 clones from three separate transfections of a guide RNA targeting the TgApiAT6-1 locus"].
- Fairweather et al. 2021 identified TgApiAT6-1 as the general cationic
  amino-acid transporter that explains ApiAT1-independent uptake, with
  high-affinity L-lysine uptake and lower-affinity L-arginine uptake in
  Xenopus oocytes [source: PMID:34432856 "TgApiAT6-1 is a general cationic amino acid transporter that mediates both the high-affinity uptake of lysine and the low-affinity uptake of arginine"] (Coordinated action of multiple transporters in the acquisition of essential cationic amino acids by the intracellular parasite Toxoplasma gondii).
- In parasite uptake assays, conditional TgApiAT6-1 knockdown reduced
  L-lysine and L-arginine uptake without impairing 2-deoxyglucose uptake or
  ATc-treated wild-type controls [source: PMID:34432856 "These data are consistent with TgApiAT6-1 mediating the uptake of both Lys and Arg into the parasite"].
- Fairweather et al. also detected transport of methionine, leucine and other
  neutral amino acids in TgApiAT6-1-expressing oocytes at high concentration,
  but knockdown in parasites specifically reduced lysine among the 17 amino
  acids quantified by GC-MS. I kept the core function to the cationic
  amino-acid transporters that were demonstrated in both oocytes and parasites.
- Rajendran et al. 2021 used the rTgApiAT6-1 strain to show that
  TgApiAT6-1-dependent arginine uptake modulates TgApiAT1 expression, while
  TgApiAT6-1 abundance itself does not change across the Arg/Lys concentrations
  tested [source: PMID:34352043 "TgApiAT6-1-HA3 did not differ in any of the Arg or Lys concentrations tested"] (Substrate-mediated regulation of the arginine transporter of Toxoplasma gondii).

## Annotation decisions

- The existing `GO:0005886 plasma membrane` row is accepted because endogenous
  HA-tagged TgApiAT6-1 localizes to the parasite periphery and overlaps the P30
  plasma-membrane marker.
- New direct activity rows are warranted for `GO:0015189 L-lysine
  transmembrane transporter activity` and `GO:0061459 L-arginine transmembrane
  transporter activity`. Oocytes transported both substrates, and parasite
  uptake of each fell after conditional knockdown.
- `GO:0097639 L-lysine import across plasma membrane` and `GO:0097638 L-arginine
  import across plasma membrane` record the directly measured parasite uptake
  processes. The activity is bidirectional in oocytes, but the parasite assays
  establish import of Lys and Arg across the plasma membrane as ApiAT6-1's
  physiological direction.
- No methionine or leucine transporter row is proposed in this first review:
  their oocyte uptake supports the possibility of a broader neutral
  amino-acid activity, but the in-parasite evidence is weaker than for Lys and
  Arg.

## Open points

- It remains unclear whether TgApiAT6-1-mediated neutral amino-acid transport
  makes a physiological contribution in parasites, or is only a permissive
  activity visible when the transporter is challenged in oocytes.
