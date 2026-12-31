# MME review notes

Deep research was unavailable in this workspace because the only configured provider was `claude_code`.
The review was therefore built from the fetched UniProt/GOA records, the PANTHER phylogenetic context,
Reactome summaries and cached primary papers.

MME/CD10 is well supported as a type II cell-surface M13 zinc endopeptidase. Human kidney neprilysin
cleaves substance P and neurotensin and can release a C-terminal dipeptide from substance P [source: PMID:6208535 "NEP cleaved substance P (SP) at Gln6-Phe7,-Phe8, and Gly9-Leu10 and neurotensin (NT) at Pro10-Tyr11 and Tyr11-Ile12"], purified human
enkephalinase was classified as a broad neutral metalloendopeptidase [source: PMID:6349683 "human ... enkephalinase ... can be classified as a neutral metalloendopeptidase with a broad substrate specificity"],
and recombinant human NEP cleaves angiotensin peptides under defined kinetic conditions
[source: PMID:15283675 "Ang I was effectively cleaved by NEP to Ang (1-7)"].

The amyloid-beta annotations are also direct for the protease branch: wild-type neprilysin and targeted
chimeras clear intracellular and extracellular Abeta in cortical neurons [PMID:15100223; quoted from the paper, not in our copy: Wild-type neprilysin cleared both intracellular and extracellular Abeta more efficiently than Sec12-NEP], and human
MME gene transfer lowers amyloid deposits in APP-transgenic mice [source: PMID:12657655 "unilateral intracerebral injection of Lenti-Nep reduced amyloid-beta deposits by half"]. Downstream rescue of learning, synapses or
neurogenesis by a brain-penetrating ASN12 neprilysin protein is phenotypic context, not evidence that MME
itself executes those neuronal processes [source: PMID:24825898 "Treatment of either APPtg mouse resulted in reduced Abeta, increased neuronal synapses, and improved learning and memory"].

The lipid-raft, phosphatidylserine and homodimerization rows come from a mature NEP raft-localization
paper [source: PMID:22183801 "only the mature form of NEP ... exists in lipid rafts"], and are retained as
non-core modulatory features. CD9 can increase release of CD10 with exosomes [source: PMID:23289620 "enhanced the level of CD10 released with exosomes five-fold"], supporting a secondary exosomal pool. In contrast,
generic stimulus-response rows from the fibroblast elastase paper report NEP expression/activity changes
after UV or cytokine treatment [source: PMID:20876573 "the activity of NEP was markedly enhanced"], so they are
over-annotations rather than direct response processes.
