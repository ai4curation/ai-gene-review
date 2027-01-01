# ureC curation notes

## 2026-08-11

- Q88J04 is reviewed UniProt UreC/PP_2845, the 567-aa alpha chain with EC
  3.5.1.5 and nickel-binding annotation [source: file:PSEPK/ureC/ureC-uniprot.txt "Urease subunit alpha"].
- The UreC-equivalent alpha chain contains the urease binickel active center
  [source: PMID:8718850 "each alpha-subunit having an (alpha beta)8-barrel domain containing a binickel active center"]. Nickel binding is therefore retained
  for UreC but removed from UreA.
- `hydrolase activity` and `hydrolase activity, acting on carbon-nitrogen (but
  not peptide) bonds` are true and uninformative beside accepted urease
  activity, so both are TOO_GENERAL.
- 2026-12-13: PMID:8718850 is the Klebsiella structure, not a structure of
  Q88J04. Q88J04 keeps the Klebsiella ligand and catalytic numbers in its own
  sequence (His134, His136, Lys217, His246, His272, Asp360, His219, Asp221,
  His320, Arg336).
- The mature activity belongs to UreABC, but UreC supplies the catalytic center
  and is represented as enabling urease activity rather than merely contributing.
