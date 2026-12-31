# ApiAT1/NPT1 notes

Manual notes were used because the local deep-research wrapper did not expose
the Perplexity provider. The target is one UniProt entry, S8EZA7: UniProt uses
`NPT1` as the primary gene name and `ApiAT1` as a synonym, while the 2019 ApiAT
family paper proposed `ApiAT1` for the former `TgNPT1` transporter.

## Literature

- Rajendran et al. 2017 identified TGME49_215490 as `TgNPT1`, observed
  endogenous TgNPT1-HA at the parasite periphery with SAG1 overlap, and then
  showed in Xenopus oocytes that TgNPT1 is a selective arginine transporter with
  a Km of 88 uM [source: PMID:28205520 "TgNPT1-mediated uptake of arginine showed Michaelis-Menten kinetics, with an apparent Km of 88±15 μM for arginine"] (Cationic amino acid transporters play key roles in the survival and transmission of apicomplexan parasites).
- The same paper showed that TgNPT1 contributes to arginine uptake in T.
  gondii: Δnpt1 parasites had reduced initial [14C]arginine uptake, and ectopic
  TgNPT1 restored uptake above the wild-type rate [source: PMID:28205520 "The initial rate of [14C]Arg uptake in Δnpt1 parasites was reduced to 71±5% (mean±s.e.m., P<0.05, Student's t test, n=3) of that in the WT strain"].
- Parker et al. 2019 renamed the Novel Putative Transporter family to
  Apicomplexan Amino acid Transporters and renamed TgNPT1 as TgApiAT1
  [source: PMID:30742695 "we propose that the family be renamed the Apicomplexan Amino acid Transporter (ApiAT) family"] (The tyrosine transporter of Toxoplasma gondii is a member of the newly defined apicomplexan amino acid transporter (ApiAT) family).
- Rajendran et al. 2021 showed that TgApiAT1 abundance and
  TgApiAT1-dependent arginine uptake increase when extracellular arginine is low
  and that regulation is post-transcriptional through an ApiAT1 uORF
  [source: PMID:34352043 "Arg-dependent regulation of TgApiAT1 expression is post-transcriptional, mediated by an upstream open reading frame (uORF) in the TgApiAT1 transcript"] (Substrate-mediated regulation of the arginine transporter of Toxoplasma gondii).
- Fairweather et al. 2021 identified TgApiAT6-1 as the previously unknown
  broad cationic transporter that provides lower-affinity arginine uptake beside
  selective ApiAT1 [source: PMID:34432856 "TgApiAT6-1 is a general cationic amino acid transporter that mediates both the high-affinity uptake of lysine and the low-affinity uptake of arginine"] (Coordinated action of multiple transporters in the acquisition of essential cationic amino acids by the intracellular parasite Toxoplasma gondii).
- Rajendran et al. 2017 also used TgNPT1 to probe the substrate specificity of
  P. berghei NPT1, which they framed as a plasma-membrane protein essential for
  sexual-stage gametocyte development; that direct comparison is the stable hook
  for future ApiAT1 stage-specificity tests. The local
  `interpro/panther/PTHR20772/PTHR20772-entries.csv` table places both proteins
  in `PTHR20772:SF2`, but that sample subfamily is broader than cationic
  amino-acid transport and is not the basis for the comparison.

## Annotation decisions

- `GO:0005886 plasma membrane` is accepted on both direct and SubCell rows
  because TgNPT1-HA colocalizes with the SAG1 plasma-membrane marker and this is
  the expected site of parasite arginine uptake.
- `GO:0061459 L-arginine transmembrane transporter activity` and `GO:0097638
  L-arginine import across plasma membrane` are accepted as the core function.
  The 2017 oocyte and parasite-uptake assays and the 2021 ApiAT1 oocyte
  trans-stimulation and net-accumulation assays establish direct L-arginine
  transport; the 2019 ApiAT1 mutant result is kept with those papers as the
  direct biochemical support.
- No `GO:0005887 integral component of plasma membrane` row is added in this
  review because that term is obsolete and has been merged into `GO:0005886`
  plasma membrane.
- The InterPro2GO rows for `GO:0022857 transmembrane transporter activity` and
  `GO:0055085 transmembrane transport` are true but too generic beside the
  experimentally demonstrated arginine-specific rows.
- The fetched `PTHR20772-metadata.yaml` file records the InterPro integrated
  entry name for `IPR052599`, not PANTHER's own family label. Use
  `interpro/panther/panther.obo` as the source of PANTHER term labels; it lists
  `PANTHER:PTHR20772` as `PROTEIN FMP42`.

## Open points

- TgApiAT6-1 explains the residual, lysine-sensitive cationic amino-acid uptake
  in Δnpt1 parasites; the upstream sensor or ribosome-associated factor that
  acts on the ApiAT1 uORF remains unknown.
- The direct substrate specificity and stage-specific requirement of ApiAT1
  outside tachyzoites remain untested.
