# HMG1 (At1g76490, P14891) notes

## Identity

- UniProt P14891 (HMDH1_ARATH), TAIR symbol HMG1 (protein HMGR1). Two isoforms from alternative
  promoters: HMGR1S (P14891-1, 592 aa, displayed; the main form, expressed everywhere) and HMGR1L
  (P14891-2, 50 extra N-terminal residues; seedlings, roots, inflorescences) [PMID:7496400].
- Class I (NADPH, EC 1.1.1.34) HMG-CoA reductase, PANTHER PTHR10572:SF24. N-terminal region with two
  transmembrane helices (47-69, 97-117), a linker and a cytosolic catalytic domain (172-592), unlike
  the 7-8 TM sterol-sensing membrane domain of yeast and animal HMGRs [source: PMID:2491679 "The hydropathy profile of the protein indicates the presence of two highly hydrophobic domains near the N-terminus."].
- Paralog HMG2 (At2g17370) from a Brassicales-Malvales duplication (PTN008501413), 74% identity in the
  aligned region; divergent N-terminus.

## Literature search (2026-12-19)

Europe PMC REST `(HMG1 OR HMGR1 OR At1g76490) AND Arabidopsis AND (reductase)` sorted by citations
(958 hits, mostly other species) plus UniProt's curated bibliography for P14891 (20 papers), PubMed
queries on HMGR ER membrane domain (2 hits: PMID:26015445, PMID:34502042), and the PDB entry 7ULI
(citation PMID:36137996). Primary Arabidopsis papers used: 2491679, 2649893, 8302869, 7496400,
7588795, 10318703, 14871314, 15618432, 17917299, 19041104, 19363204, 21478440, 22247288, 23404890,
26015445, 28263378, 34502042, 36137996, 31892826. Full text cached for 19363204, 34502042 and
36137996; the rest abstract-only. The Leivar et al. 2005 full text (PMC548838) could not be
retrieved (PMC and publisher pages blocked or paywalled from this environment).

## Activity

- Yeast complementation [source: PMID:2649893 "Expression of the Arabidopsis gene from the yeast GAL1 promoter in a yeast mutant lacking HMG-CoA reductase activity suppresses the growth defect of the yeast mutant."].
  (That abstract cites EC 1.1.1.88; the plant enzyme is the NADPH class I reductase, EC 1.1.1.34.)
- Catalytic domain in E. coli [source: PMID:7588795 "The catalytic domain of 3-hydroxy-3-methylglutaryl-CoA reductase isoform 1 (HMGR1cd) from Arabidopsis thaliana has been expressed in Escherichia coli in a catalytically active form and purified."];
  Km NADPH 71 uM, HMG-CoA 8.3 uM; inhibited by mevinolin.
- Crystal structure of the AtHMG1 core domain (PDB 7ULI), class I tetramer; WT Km 69 uM, kcat
  10.7 s-1 [source: PMID:36137996 "Without inhibitors, AtHMG1-L558T had reduced catalytic activity (WT Km 69 µM ± 19 µM and kcat 10.7 ± 1.0 s−1"].
- NADPH-dependent: GO:0004420 (NADPH) is the right MF, not the NAD-dependent class II term.

## Regulation

- Inactivated by SnRK1 phosphorylation at Ser577 [source: PMID:7588795 "The site of phosphorylation is Ser577 in the complete sequence of A. thaliana HMGR1."];
  [source: PMID:28263378 "The recombinant AKIN10 phosphorylates and inactivates AtHMGR1S using recombinant GRIK1 as the AKIN10 activator."].
- PP2A B'' subunits (B''alpha At5g44090, B''beta At5g28850) bind HMGR1S/1L; PP2A is a negative
  post-translational regulator [source: PMID:21478440 "In unchallenged plants, PP2A is a posttranslational negative regulator of HMGR activity with the participation of B''β."].
  These are the IPI protein-binding rows: the interaction is regulatory (HMGR is the target), so the
  bare protein-binding rows are removed under the protein-binding policy.
- Post-translational down-regulation in response to sterol and sphingolipid pathway changes
  (PMID:19041104); SUD1 (Doa10-like E3) positively regulates activity without changing protein level
  (PMID:23404890).

## Genetics

- hmg1: [source: PMID:14871314 "In contrast, the hmg1 mutant exhibited dwarfing, early senescence, and sterility."];
  [source: PMID:14871314 "The sterol levels in hmg1 mutants were lower than in the WT."]; squalene rescues.
- Triterpenoids 65% lower in hmg1 (PMID:17917299).
- hmg1-1 microsomes retain about 20% of wild-type HMGR activity (from HMGR2) (PMID:19363204); HMG1
  is therefore the major activity. hmg1 hmg2 double mutants are male-gametophyte lethal (PMID:19363204).
- mad3 (miRNA action deficient) is an HMG1 allele (PMID:22247288); hmg1 knockout aggregates ER at the
  nuclear envelope (PMID:26015445). Both downstream of isoprenoid/sterol supply; not annotated.

## Localization

- In vitro co-translational insertion into ER microsomes (HMGR1S, HMGR2: PMID:8302869; HMGR1L:
  PMID:7496400).
- Leivar et al. 2005 (abstract): endogenous HMGR in ER and in ER-derived spherical vesicles in the
  cytoplasm and vacuole; the N-terminal region with the TM domain is necessary and sufficient. The
  abstract does not mention peroxisomes or plastids; TAIR's IDA rows for peroxisome and plastid cite
  this paper, presumably from a figure, fractionation or immunogold result I cannot see. Left
  UNDECIDED with full-text requests.
- 2021 OSER paper (full text): [source: PMID:34502042 "Immunochemical confocal and electron microscopy studies demonstrate that the 1S:GFP chimera co-localizes with high levels of endogenous HMGR in several ER compartments, such as the ER network, the nuclear envelope, the outer and internal membranes of HMGR vesicles and the OSER structures, which we name ER-HMGR domains."]
- The membrane domain of HMGR1S drives ER proliferation into OSER structures (PMID:26015445).
- Catalytic domain faces the cytosol (consistent with the in vitro topology work and the cytosolic
  SnRK1 and PP2A regulators).

## Phylogeny (HMG1-phylo.yaml)

- GO:0004420, GO:0008299, GO:0016126 IBAs from PTN000060346 (Archaea-Eukaryota); ER membrane from
  PTN000060347 (Eukaryota), HMG1 itself a seed. All sound.
- GO:0005778 peroxisomal membrane from PTN000060347, single seed human HMGCR (P04035), 19 steps
  below the node; HMG1 is not in a seed clade. The PTHR10572 family review already assesses this IBD
  as NEEDS_PRUNING (fungal reviews remove it). No plant evidence for a peroxisomal membrane pool
  beyond the unverifiable Leivar IDA row. MARK_AS_OVER_ANNOTATED.

## Decisions (summary)

- MF GO:0004420 (IBA, IEA): ACCEPT. GO:0016616 (IEA): TOO_GENERAL.
- Protein binding IPI x2: REMOVE (policy; interaction is real and regulatory).
- ER (IDA), ER membrane (EXP x2, IBA, IDA, IEA): ACCEPT. Membrane (TAS): TOO_GENERAL.
- Peroxisome (IDA) and plastid (IDA): UNDECIDED. Peroxisomal membrane (IBA): MARK_AS_OVER_ANNOTATED.
- Isoprenoid biosynthetic process (IBA, IEA, ISS, TAS), sterol biosynthetic process (IBA, IEA, IMP),
  GO:0019287 (IDA): ACCEPT. CoA metabolic process (IEA): MARK_AS_OVER_ANNOTATED.
