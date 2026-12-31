# Hmgcr (mouse) review notes

UniProt Q01237 (HMDH_MOUSE), MGI:96159, 887 aa, 3-hydroxy-3-methylglutaryl-coenzyme A reductase
(EC 1.1.1.34). PANTHER PTHR10572:SF24. No deep-research provider file exists (no provider keys
in this environment); these notes are my own literature work. The human ortholog review is
`genes/human/HMGCR`; fungal family members are `genes/yeast/HMG1`, `genes/yeast/HMG2`,
`genes/SCHPO/hmg1`, `genes/CANAL/HMG1`, `genes/ASPFU/hmg1`, `genes/ASPFU/hmg2`.

## Literature search (2026-12-19)

Europe PMC queries:

- `(Hmgcr OR "HMG-CoA reductase") AND (mice OR mouse) AND (conditional OR "liver-specific" ...)
  AND TITLE:(Hmgcr OR "HMG-CoA reductase" OR "3-hydroxy-3-methylglutaryl")`: 46 hits. The mouse
  genetic papers are the germline knockout (PMID:12920113), liver-specific (PMID:22701022,
  and the acute AAV-Cre deletion PMID:33109681), skeletal muscle (PMID:26381177), beta cell
  (PMID:32796082), myeloid (PMID:30354246) and T cell (PMID:28542128) knockouts, plus the
  ubiquitination-resistant knock-in (PMID:27129778) and the UBIAD1 knock-in (PMID:30785396).
- `TITLE:"Liver-specific deletion of 3-hydroxy-3-methylglutaryl coenzyme A reductase"`: 1 hit
  (PMID:22701022).
- QuickGO by gene product for the rat (P51639) and human (P04035) sources of the ISO rows, then
  each rat source paper: PMID:17192694, PMID:12713866, PMID:21907337, PMID:19505369,
  PMID:19298698, PMID:17161379, PMID:15385411, PMID:19221211, PMID:19388010, PMID:18413661,
  PMID:20610886, PMID:4019513, PMID:18031790. All are statin-pharmacology studies except the
  last two (radiation-inactivation size; PP2A/AMPK regulation).
- Reference-level QuickGO queries on PMID:12409258 and PMID:16271875 to understand the
  Nf1-related IGI rows.

All cached copies are abstract-only except PMID:30785396 and PMID:28542128.

## Mouse genetics: an unusually complete set

- Germline null is embryonic lethal [source: PMID:12920113 "the embryos homozygous for the Hmgcr mutant allele were recovered at the blastocyst stage, but not at E8.5, indicating that HMG-CoA reductase is crucial for early development of the mouse embryos"]. Heterozygotes have reduced
  activity in fibroblasts but normal liver activity [source: PMID:12920113 "Although HMG-CoA reductase activities were reduced in Hmgcr+/- embryonic fibroblasts, the enzyme activities and cholesterol biosynthesis remained unaffected in the liver from Hmgcr+/- mice"].
- Liver deletion is lethal and mevalonate-rescuable [source: PMID:22701022 "The hepatic steatosis and death were completely reversed by providing the animals with mevalonate, indicating its essential role in normal liver function."]; acute AAV-Cre deletion depletes both branches
  [source: PMID:33109681 "At the biochemical level, we observed decreased levels of sterols and depletion of the nonsterol isoprenoids, dolichol and ubiquinone."].
- Skeletal muscle deletion causes a mevalonate-rescuable myopathy [source: PMID:26381177 "Knockout mice exhibited postnatal myopathy with elevated serum creatine kinase levels and necrosis."]
  [source: PMID:26381177 "Myopathy in knockout mice was completely rescued by the oral administration of MVA."], the mouse counterpart of the human HMGCR limb-girdle muscular dystrophy.
- Beta-cell deletion causes overt diabetes [source: PMID:32796082 "Mice lacking Hmgcr in β-cells (β-KO) exhibited hypoinsulinemic hyperglycemia as early as postnatal day 9 (P9) due to decreases in both β-cell mass and insulin secretion."]. This matters for one of the rat-derived ISO rows
  (below): the mouse genetics say Hmgcr is *required for* insulin secretion, the opposite sign
  from the rat pravastatin row.
- Myeloid deletion reduces macrophage cholesterol synthesis and migration [source: PMID:30354246 "Hmgcr m-/ m- macrophages and granulocytes had significantly lower Hmgcr mRNA expression and cholesterol biosynthesis than Hmgcr fl/fl cells."].
- T-cell deletion kills lymphocytes, and the rescue identifies the relevant output
  [source: PMID:28542128 "We were able to prevent the death of HMGCR-deficient lymphocytes by the addition of either the direct metabolite of HMGCR, namely mevalonate, or the downstream metabolite geranylgeranyl pyrophosphate"] - prenylation, not cholesterol.

The pattern across all of these is the same: the gene is required, in every tissue tested, and
the requirement is for mevalonate and its non-sterol products. That is strong evidence for the
catalytic activity and for the mevalonate-pathway and sterol processes, and it is **not**
evidence that the enzyme participates in the many downstream processes whose perturbation it
causes.

## Enzyme-activity rows

Nine IDA rows cite mouse papers that measured hepatic or tissue HMG-CoA reductase activity as a
readout: peroxisome-deficient liver (PMID:11792727), leptin-treated ob/ob liver
(PMID:12114517), Hmgcr+/- fibroblasts and liver (PMID:12920113), strain variation
(PMID:1352323), Pctp-/- liver (PMID:15845870), Insig1/Insig2 double-knockout liver
(PMID:16100574), regenerating nerve (PMID:7798939), apoA-I-null steroidogenic tissue
(PMID:8647961) and apoA-I-null peripheral tissue (PMID:9186920). Each is a genuine direct assay
of the mouse enzyme, whatever the paper's own subject, so all are accepted.

## Localization

- ER membrane is the core location: UniProt annotates eight transmembrane helices with the
  C-terminal catalytic region cytoplasmic [source: file:mouse/Hmgcr/Hmgcr-uniprot.txt "TOPO_DOM 340..887 /note= ... Cytoplasmic"], and the sterol-sensing domain and INSIG-binding motif sit in
  the membrane region. The GO-CAM row GO:0098554 (cytoplasmic side of ER membrane,
  is_active_in) is the most informative of the location rows and matches that topology; GO's
  definition of that term covers "any protein embedded in, attached to, or peripherally
  associated with" the cytosolic leaflet, so it fits a polytopic protein whose active site faces
  the cytosol. Its evidence is the liver gp78 knockout (PMID:22863805), an ERAD study rather
  than a topology study, but the topology is not in doubt.
- Peroxisomal membrane: all four rows are synthesis from human HMGCR (the Krisans-lab immuno-EM
  work behind P04035). The one mouse-specific datum argues the other way, though it is about
  enzyme activity rather than location [source: PMID:11792727 "We found that all enzymes measured, including putative peroxisomal enzymes, are at least as active in the peroxisome-deficient Zellweger mice as in control mice"]. The IBA (PTN000060347, Eukaryota) has a single seed,
  human P04035, 19 steps below the node, so the node asserts peroxisomal-membrane activity for
  all eukaryotes from one contested human annotation. Kept as non-core in each case, as the
  human review does, with the single-seed placement and the Pex5 result recorded in the reason;
  not removed, because the human immuno-EM evidence is real and no mouse localization study has
  been done.

## The Nf1-related rows, and a wrong reference

Four rows come from the lovastatin/NF1 study (PMID:16271875) and one from PMID:12409258.

- PMID:12409258 is "Glycogen stored in skeletal but not in cardiac muscle in acid
  alpha-glucosidase mutant (Pompe) mice is highly resistant to transgene-encoded human enzyme"
  [source: PMID:12409258 "We have addressed the issue of reversibility of the disease in the Gaa(-/-) mouse model."]. It has nothing to do with Nf1, Hmgcr or MAP kinase. A reference-level QuickGO
  query shows it supports exactly three annotations, all from MGI on 2007-02-12: Hmgcr
  GO:0043407 IGI (WITH Nf1), Nf1 GO:0043407 IMP and Nf1 GO:0043407 IGI (WITH Hmgcr). The only
  mouse paper that pairs these two genes is the lovastatin study, from which MGI later curated
  three more Hmgcr IGI rows with Nf1, so PMID:16271875 is the obvious candidate. Recorded as a
  CONFIRMED wrong-reference defect with the replacement named as a candidate.
- The sign is also wrong. Lovastatin, which inhibits HMGCR, *lowered* Ras-MAPK activity
  [source: PMID:16271875 "We report that lovastatin decreased the enhanced brain p21Ras-MAPK activity of the nf1+/- mice, rescued their LTP deficits, and reversed their spatial learning and attention impairments."], so HMGCR activity supports rather than negatively regulates MAP kinase
  signalling. GO:0043407 negative regulation of MAP kinase activity describes neurofibromin's
  role (it is a RasGAP), and the Hmgcr row is the reciprocal half of an MGI IGI pair. Removed,
  with a second defect on the term.
- GO:0030695 GTPase regulator activity (IGI, PMID:16271875) is likewise neurofibromin's
  molecular function, not HMGCR's: HMGCR is an NADPH-dependent oxidoreductase, and its link to
  Ras is that mevalonate-derived farnesyl and geranylgeranyl groups are needed to prenylate
  small GTPases. Removed, with a wrong-term defect.
- The three remaining rows from that paper (visual learning, long-term synaptic potentiation,
  regulation of ERK1 and ERK2 cascade) are organism-level pharmacological results in a
  sensitized background, correct in direction, and are kept as non-core.

## The rat-derived ISO rows

Nine process rows come by ISO from rat Hmgcr (RGD:2803) and every one of them rests on a statin
experiment: a drug inhibits the enzyme, cells change, and the enzyme is then annotated as a
regulator of what changed. Because the enzyme's product is needed for protein prenylation in
every cell, this design can produce a row for almost any process. They are marked
over-annotated as a cohort, with the rat experiment named on each row. The exception is
GO:0048643 positive regulation of skeletal muscle tissue development, which is kept as non-core
because mouse genetics support it independently of any drug (PMID:26381177). GO:0061179
negative regulation of insulin secretion is the clearest failure: the beta-cell knockout shows
that mouse Hmgcr is *required* for insulin secretion (PMID:32796082), the opposite sign.

Two rat MF rows are different and are kept as non-core: GO:0042802 identical protein binding
(radiation inactivation gives a 200 kDa functional unit, consistent with the homodimer and
homotetramer UniProt records) and GO:0051721 protein phosphatase 2A binding (PP2A
dephosphorylates Ser871, which UniProt records as the phosphosite that lowers activity).

## Annotation decisions (summary)

- GO:0004420 (14 rows): accept, core. GO:0019287 (3 rows): accept, core process. GO:0006695 (7
  rows) and GO:0016126: accept - this is the rate-limiting, committed step for sterol synthesis.
  GO:0008299: accept.
- ER membrane (4 rows), ER (3 rows) and GO:0098554: accept; GO:0098554 is where the activity
  happens. Peroxisomal membrane (4 rows): KEEP_AS_NON_CORE.
- GO:0006743 ubiquinone metabolic process: KEEP_AS_NON_CORE (mouse liver deletion depletes
  ubiquinone). GO:0033386 GGPP: KEEP_AS_NON_CORE. GO:0036197 zymosterol: over-annotated.
- GO:0016616: TOO_GENERAL. GO:0050661 NADP binding: TOO_GENERAL beside the kept NADPH binding.
  GO:0070402 NADPH binding and GO:0120225 coenzyme A binding: KEEP_AS_NON_CORE.
  GO:0015936 coenzyme A metabolic process: over-annotated.
- ARBA signalling rows (GO:0010648, GO:0023057, GO:0070372, GO:0050709): over-annotated, except
  GO:0070372, kept non-core because the IGI row carries the same term with real evidence.
- Statin-derived regulatory rows: over-annotated, with the exceptions above.
- GO:0030695 and GO:0043407: REMOVE, with source defects.
- No NEW rows: GOA already covers the activity, both locations, the pathway and the branch
  outputs, and the remaining mouse findings are necessity results that do not establish
  participation in the processes they perturb.
