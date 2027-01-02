# InR (Drosophila melanogaster, UniProtKB:P09208) - review notes

## Sources and their limits

- No provider deep-research file exists for InR, and FlyBase has no curated gene
  description to fetch (the MOD-description recipe returned none). These notes replace
  both. They are literature notes from the cached publications (`publications/PMID_*.md`),
  the UniProt record (`InR-uniprot.txt`) and the PANTHER extract (`InR-phylo.yaml`).
- Most GOA PMIDs are cached as abstracts only; full text was available for PMID:38071609,
  29491510, 22068330, 21750678, 17264888, 20585550, 22242005, 27525480, 36730473,
  19692410, 29514084, 26205122, 21464442, 19412543, 25367037, 16086608, 24690889,
  20739318, 27689881, 25101872, 27713427, 24068890 and 22876196.
- Newly cached for this review: PMID:37805602 (cryoEM structure of the InR ectodomain with DILP5).

## Molecular identity and activity

- Single insulin/IGF receptor of the fly; receptor for DILP1-7
  [source: PMID:29491510 "with DILPs 1-7 interacting with a sole insulin-like receptor tyrosine kinase (DInR)"]
  [source: PMID:37805602 "In Drosophila, this signalling engages seven insulin-like hormones (DILP1-7) and a single receptor (dmIR)."]
- Processing: [source: PMID:7628438 "These subunits assemble into mature INR receptors with the structures alpha 2(beta 170)2 or alpha 2(beta 90)2."]
  The beta170 form carries a ~60 kDa C-terminal extension; beta90 lacks it.
- Ligand binding: [source: PMID:20974844 "Reciprocally, human insulin binds to the Drosophila insulin receptor and induces negative cooperativity as in the human receptor."]
  [source: PMID:37805602 "However, dmIR binds three DILP5 molecules in a distinct arrangement, showing also dmIR-specific features."]
- Ligand-activated tyrosine kinase:
  [source: PMID:3934169 "We conclude that the insulin-binding and insulin-dependent protein tyrosine kinase activities of the mammalian insulin receptor are conserved in Drosophila."]
  [source: PMID:29491510 "The synthetic DILP2 was shown to induce significant DInR phosphorylation and downstream signalling, with it being more potent than human insulin."]
  [source: PMID:38071609 "We show that longevity-associated mutations reduce D-IR catalytic activity."]
  PANTHER extract: catalytic triad retained (K1405, N1524, D1537).
- Substrate docking: [source: PMID:10455177 "INR beta-Myc co-immunoprecipitated a phosphoprotein of 170 kDa identified as insulin receptor substrate-1 (IRS-1), whereas INR betaDelta did not, suggesting that the site of interaction was within the carboxyl-terminal extension."]
  Direct PI3K docking on beta170: [source: PMID:7628438 "Mammalian insulin stimulates tyrosine phosphorylation of both types of beta subunits, which in turn allows the beta 170, but not the beta 90 subunit, to bind directly to p85 SH2 domains of PI-3 kinase."]
  In a chimeric receptor this did not increase PI3K binding over human IR
  [source: PMID:7711018 "The chimeric drosophila receptors did not bind more phosphatidylinositol 3-kinase than the human IR"].
- Negative regulation of the receptor: PTP61F/Dock dephosphorylate InR [source: PMID:21707536 "We demonstrate that the PTP1B orthologue PTP61F dephosphorylates the Drosophila IR in S2 cells in vitro and attenuates IR-induced eye overgrowth in vivo."]; Lar associates with InR in the lymph gland niche [PMID:31784462].

## Biological roles (mostly from mutant phenotypes)

- Growth: [source: PMID:11250149 "We demonstrate that varying the activity of the Drosophila insulin receptor homolog (DInr) during development regulates organ size by changing cell size and cell number in a cell-autonomous manner."]
  [source: PMID:8603594 "The growth deficiency appears to be due to a reduction in cell number, suggesting a role for inr in regulation of cell proliferation during development."]
  Temporal/organ-specific requirements and allometry [PMID:16086608]; prothoracic gland growth sets critical weight [PMID:16182527].
- Lifespan: [source: PMID:11292875 "We describe a heteroallelic, hypomorphic genotype of mutant InR, which yields dwarf females with up to an 85% extension of adult longevity and dwarf males with reduced late age-specific mortality."]
- Metabolism: [source: PMID:16086608 "Reducing Inr activity after pupariation results in an approximate doubling of free-sugar concentration"];
  nutrition coupling [PMID:11832249]; fat body adiposity [PMID:19822665]; oenocyte fasting response [PMID:25472843].
- Axon guidance (chico-independent): [source: PMID:12702880 "DInR functions as a guidance receptor for the adapter protein Dock/Nck."]
- Stem cells and niches: female GSC niche [PMID:19136634, PMID:29549109], GSC division [PMID:19336466], male GSCs [PMID:19384053], ISCs [PMID:25367037], NSC reactivation [PMID:30245208], lymph gland [PMID:22510984, PMID:31784462].
- Many other rows (sleep, remating, diapause, feeding, wound healing, border cell migration) are tissue-specific outputs of IIS from mutant/RNAi data.

## Curation judgements

- Necessity is not participation: phenotype-only rows where InR acts indirectly through endocrine
  feedback or metabolic state (circadian rhythm, locomotor behaviour via JH, response to cocaine,
  response to anoxia, peptide hormone secretion, cholesterol homeostasis screen, tracheal screen)
  were MARK_AS_OVER_ANNOTATED. Tissue-specific outputs of InR signalling were KEEP_AS_NON_CORE.
- PMID:24068890 (full text) shows activation of InR/PI3K/TOR inhibits ddaC dendrite pruning:
  [source: PMID:24068890 "activation of the InR/PI3K/TOR pathway alone is sufficient to inhibit ddaC dendrite pruning"].
  The GOA row "positive regulation of neuron remodeling" was MODIFIED to negative regulation (GO:1904800).
- PMID:28829944 abstract says TORC1 activation in the eye second mitotic wave is independent of
  insulin; the row (positive regulation of TORC1 signaling) was kept as non-core on general pathway
  evidence (PMID:23935447) and deference to the curator.
- Positive regulation of MAPK cascade IBA: all seeds are vertebrate and InR is outside the seed
  clade (phylo extract); supported independently by PMID:7711018 in mammalian cells. Kept non-core.
- Membrane (IEA) marked TOO_GENERAL under the 2026-11-14 ruling (row evidence does not resolve the
  membrane). The daf-2 review MODIFIED the equivalent row to plasma membrane before that ruling.
- Core MF chosen as insulin receptor activity (GO:0005009) rather than the daf-2 choice of
  transmembrane receptor protein tyrosine kinase activity (GO:0004714), because fly ligand-binding
  and activation data are direct.

## 2026-12-26 audit of REMOVE and over-annotated calls

- The tracheal row is supported by sprout, an allele of InR (PMID:30735663). Embryonic, circadian and locomotor rows are
  also KEEP_AS_NON_CORE now, and two broad ARBA parents are TOO_GENERAL.
- Negative regulation of peptide hormone secretion (PMID:25101872): KEEP_AS_NON_CORE was considered, because the
  systemic effect is real. It was rejected because InR acts in the opposite direction in the secreting cells.
