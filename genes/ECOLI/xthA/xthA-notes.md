# xthA (P09030) review notes

- Reviewed 2026-10-23 as the reference protein for PANTHER PTHR43250 (exonuclease III family), which also
  contains the catalytically inactive Pseudomonas co-repressor Crc. No deep research was generated (provider
  authentication failed in this environment); review built from UniProt and cached abstracts.
- AP endonuclease: [source: PMID:8948651 "The Escherichia coli exonuclease III (AP endonuclease VI) is a DNA-repair enzyme that hydrolyzes the phosphodiester bond 5' to an abasic site in DNA."]
- Multifunctional repair nuclease: [source: PMID:7885481 "The major apurinic/apyrimidinic (AP) DNA-repair endonuclease in Escherichia coli is the multifunctional enzyme exonuclease III, which also exhibits 3'-repair diesterase, 3'-->5' exonuclease, 3'-phosphomonoesterase and ribonuclease activities."]
- Physiological role: [source: PMID:2429316 "An important physiological function for exonuclease III is thus the activation of blocked 3' ends for DNA repair synthesis."]
- Decisions: generic nuclease/DNA-binding IEAs MODIFY to the specific AP endonuclease and dsDNA 3'-5' exonuclease
  activities; DNA repair -> base-excision repair; DNA damage response kept as non-core; NEW GO:0003906 and GO:0006284.
