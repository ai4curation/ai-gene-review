# PP_3394 curation notes

- UniProt evidence: The fetched UniProt record contains an alpha-isopropylmalate/homocitrate-synthase signature, in conflict with its electronic HMG-CoA lyase assignment. [source: file:PSEPK/PP_3394/PP_3394-uniprot.txt "InterPro; IPR002034; AIPM/Hcit_synth_CS."].
- The same record contains an HMGL-like family assignment but, unlike MvaB, has the AIPM/homocitrate-synthase PROSITE signature rather than the HMG-CoA-lyase signature. [source: file:PSEPK/PP_3394/PP_3394-uniprot.txt "PROSITE; PS00815; AIPM_HOMOCIT_SYNTH_1; 1."].
- OpenScientist reports 78.6% identity for MvaB versus characterized P. aeruginosa LiuE and 41.8% for MvaB versus PP_3394. It does not report direct PP_3394-versus-LiuE identity, and the provider alignments were not independently reproduced. [source: file:PSEPK/mvaB/mvaB-deep-research-openscientist.md "| mvaB (PP_3540) vs. *P. aeruginosa* LiuE/PA2011 (characterized HMG-CoA lyase) | **78.6%** |"] [source: file:PSEPK/mvaB/mvaB-deep-research-openscientist.md "| mvaB vs. KT2440 paralog PP_3394 | 41.8% |"].
- These comparisons strengthen MvaB as the terminal-step exemplar but do not resolve PP_3394's substrate. The substrate-specific molecular-function and leucine-pathway annotations therefore remain UNDECIDED pending direct biochemistry.

## Full-gene metabolic-scope re-review, 2026-09-20

Catalytic activity is retained: uncertainty between HMGL-like and synthase-family reaction assignments does not establish loss of catalysis. Oxo-acid lyase is separately UNDECIDED because its definition specifies C-C cleavage of a 3-hydroxy acid, not any DRE-TIM reaction. The existing mvaB report and the actual BCAA module report both leave PP_3394 unresolved. The latter explicitly states: "Both are candidates for the displaced leucine terminal step; choice is **unresolved** and should be flagged." TreeGrafter PTN000031316 supports the original HMG-CoA-lyase/leucine/ketone annotations, but the target-specific reaction is not settled by a paralog comparison. A focused reaction adjudication is coordinated by the parent reviewer; no duplicate was launched.

## Focused DRE-TIM reaction report, 2026-10-10

OpenScientist resolved the specific PP_3394/MvaB split that was left open in the first full-gene re-review. The report assigns the leucine/terpene HMG-CoA-lyase activity to MvaB/PP_3540, not PP_3394, and finds that PP_3394 fails the HMG-CoA-lyase-specific PS01062 signature while matching the isopropylmalate/homocitrate-synthase site-1 motif. [source: file:PSEPK/PP_3394/PP_3394-hypotheses/dre-tim-reaction-and-pathway-specificity/openscientist.md "PP_3394 FAILS the HMG-CoA-lyase-specific PROSITE active-site signature PS01062 (SVAGLGGCPY)"]

The same report cautions that the PP_3394-specific discrimination is computational, with no direct PP_3394 biochemical assay or mutant phenotype available. [source: file:PSEPK/PP_3394/PP_3394-hypotheses/dre-tim-reaction-and-pathway-specificity/openscientist.md "All of the discriminating evidence is *computational*"]

The appropriate PP_3394 curation stance is now more asymmetric: retain generic catalytic activity and keep oxo-acid lyase/acyltransferase specificity unresolved, but remove the specific HMG-CoA lyase, leucine catabolism, and ketone-body biosynthesis rows. Even for a true bacterial HMG-CoA lyase, acetoacetate formation alone does not establish a dedicated ketone-body biosynthetic pathway; in KT2440, the supported leucine/terpene HMG-CoA-lyase reaction maps to MvaB/PP_3540.
