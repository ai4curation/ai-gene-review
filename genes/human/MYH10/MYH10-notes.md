# MYH10 review notes

## 2026-09-27 (claude-code)

- Identity: human MYH10 (P35580), non-muscle myosin heavy chain IIB (not MYO10).
- Motor: [source: PMID:15845534 "we characterized the in vitro activity of mutated and wild-type baculovirus-expressed heavy meromyosin (HMM) II-B and II-C"]; [source: PMID:24072716 "RLC phosphorylated NM IIB filaments are capable of binding to and translocating along actin filaments as a processive unit"].
- Cytokinesis: [source: PMID:15774463 "62.4 +/- 8.8% of the NMHC II-B RNAi-treated cells were multinucleated 72 h after transfection"].
- Neuronal migration: mouse motor-domain mutant [source: PMID:15034141 "These studies demonstrate that NMHC II-B is particularly important for normal migration of distinct groups of neurons during mouse brain development."] (cached, PubMed-verified); CGN leading process [source: PMID:19607793 "By immunocytochemistry, Myosin IIB localizes to the leading process of migrating CGNs in vitro and in vivo"]; blebbistatin blocks MGE nucleokinesis [PMID:15958735].
- Decisions: RNA stem-loop binding and mRNA 5'-UTR binding (PMID:20603131) REMOVE — full text says LARP6 is the only direct 5'SL binder and myosin is tethered via LARP6. Positive regulation of protein secretion MARK_AS_OVER_ANNOTATED (pharmacological, collagen-specific). Nucleus (sperm proteomics), exosome (HDA), spindle (IEA) marked over-annotated.
- NEW: GO:0001764 neuron migration (mouse Myh10 carries it by IMP; human lacks it because acts_upstream_of_or_within rodent rows are not propagated).
- Module check: GO:0000146 microfilament motor activity agrees. Paralog assignment for nucleokinesis rear contraction (IIA vs IIB) is not resolved by the pharmacological studies.
- Deep research (falcon) arrived later and was incorporated: consistent (tension-bearing NM2-B motor; neuronal soma/nuclear translocation).

## 2026-12-13 mechanobiology force-generation pass

- MYH10 fits the Cytoskeletal force transmission module of the mechanobiology project as
  a force-transducing component. The review already records NM IIB as a high-duty-ratio myosin II heavy chain whose RLC-phosphorylated
  filaments translocate actin, generate cortical and stress-fiber tension, and provide
  contractile force for cytokinesis, cell-shape control, and neuronal migration/nucleokinesis
  contexts.
- No `GO:0050982` detection of mechanical stimulus or `GO:0009612` response to mechanical
  stimulus row was added. MYH10 is a downstream force-producing motor in mechanically
  responsive actomyosin networks: mechanochemical inputs converge through Rho-family and
  myosin light-chain regulators to bipolar NM IIB filaments, whose actin-based tension
  maintains cell shape and powers cytokinetic or neuronal nucleokinetic movements. The cached
  evidence supports microfilament motor activity, actomyosin structure organization, cell-shape
  control, and neuron migration rather than direct sensing of stretch, shear, stiffness, or
  membrane tension.
- The Falcon report calls NM2-B a "strongly mechanosensitive motor" and notes that "Resisting
  load alters NM2-B ADP release about 12-fold"; that describes load-dependent product release
  during the myosin motor cycle, making NM IIB a tension-maintaining mechanochemical endpoint
  rather than a stimulus-detection channel, receptor, or sensory transducer.

## Load on the two heads of myosin IIB

Kim et al. attribute the extreme ADP affinity to the mutant. PMID:15845534, abstract: “Analysis of the transient kinetics of the HMM II-B R709C mutant shows an extremely tight affinity of HMM for ADP and a very slow release of ADP from acto-HMM.” Wang et al. establish the affinity of the human motor independently. PMID:12704189, abstract: “Here we report the kinetic characterization of a human non-muscle myosin IIB subfragment-1 construct produced in the baculovirus expression system.” “The ADP affinity of subfragment-1 is unusually high even in the presence of actin filaments, and the rate of ADP release is close to the steady-state ATPase rate.”

Kovács et al. measured the effect of internal strain in actin-bound human myosin heads. PMID:17548820, abstract: “In a study that directly measures properties of internally strained myosin 2 heads bound to actin, we find that human nonmuscle myosins 2A and 2B show marked load-dependent changes in kinetics of ADP release but not in nucleotide binding.” “We show that the ADP release rate constant is increased 4-fold by the assisting load on one head and decreased 5-fold (for 2A) or 12-fold (for 2B) by the resisting load on the other.” This experiment explains how the motor can sustain tension. It measures a kinetic step of GO:0000146 and does not test a cellular response to externally applied force.

## Localizing the motor

Maupin et al. resolved the cortex by antibody staining. PMID:7699007, abstract: “We used purified polyclonal antibodies to human cytoplasmic myosin-IIA and myosin-IIB directly labeled with fluorescent dyes to localize these myosin-II isozymes in HeLa cells, melanoma cells and blood cells.” “A low concentration of diffuse myosin-IIB is present in the cortex, both in lamellar regions around the periphery of the cell and over the free surface.” The cell cortex IDA from this study already covers the broad cytoplasm IDA. The study also has separate accepted rows for stress fiber and cleavage furrow.

Figure 6 distinguishes spine enrichment from motor activity. PMID:30123108, Methods and Results: “Briefly, the hippocampi of embryonal day 17 Wistar rat fetuses of either sex were dissected and brains obtained.” “Characterization of protein localization, dendritic spine density and morphology in DIV14-15 hippocampal neurons expressing EGFP and mCherry (control), myosin-IIb-mCherry or mutated myosin-IIb-Y265C-mCherry.” “As expected from earlier work (Korobova and Svitkina, 2010; Rubio et al., 2011), wild-type myosin IIb localized to the base of the spine head, showing enrichment in spines vs. dendrites (Figures 6A,B).” “The mutated myosin IIb exhibited similar localization (Figures 6A,B).” The comparison of shape adds a different readout: “Mutant-expressing neurons showed an increased fraction of wider spines and a decreased proportion of long spines compared to wild-type myosin IIb-expressing neurons.” QuickGO's three SynGO records (P35580!88570838, !88570839 and !88570840, checked 2026-12-29) all carry part_of hippocampal formation. The two IDA records identify two evidence types for the same experiment.
