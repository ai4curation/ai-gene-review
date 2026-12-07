# LAP notes

## Summary

LAP/PVX_118180 encodes *Plasmodium vivax* M17 leucine aminopeptidase, also
called Pv-M17. The protein is a soluble cytosolic metalloaminopeptidase that
removes N-terminal residues from short peptides, with a preference for bulky
hydrophobic P1 residues such as leucine. Lee et al. first cloned and
characterized recombinant PvLAP; Malcolm et al. later showed that active-site
metals promote catalysis and active hexamer formation, solved Pv-M17 structures,
mutated metal-binding residues, measured manganese-dependent Cys-Gly
dipeptidase activity, and mapped the conserved Plasmodium M17 preference for
hydrophobic P1 residues.

Deep research using Falcon with a Perplexity-lite fallback failed because
neither provider is configured in this runtime, so this review relies on the
cached Swiss-Prot record and the cached PMID:19931315, PMID:33303633 and
PMID:34133730 publication files. PMID:19931315 is abstract-only, so the review
quotes only the abstract from that paper.

## Annotation review

- `GO:0004177` aminopeptidase activity: modify direct rows to
  `GO:0070006`, the child metalloaminopeptidase term, when the row's own
  paper establishes metal-dependent N-terminal peptide cleavage; accept the
  electronic EC mapping that stops at aminopeptidase activity.
- `GO:0070006` metalloaminopeptidase activity: accept the direct and ARBA rows.
  Pv-M17 directly cleaves N-terminal leucine substrates, and active-site
  metal-binding mutants strongly reduce Leu-Mec catalytic efficiency.
- `GO:0004180` carboxypeptidase activity: remove both rows. PMID:33303633 shows
  hydrolysis of a dipeptide, Cys-Gly, not cleavage of a single C-terminal
  residue from a polypeptide chain.
- `GO:0070573` metallodipeptidase activity: keep as non-core. The Cys-Gly
  activity is real and Mn(2+)-dependent in vitro, but its Plasmodium
  glutathione-breakdown role remains postulated rather than directly tested.
- `GO:0005737` cytoplasm: do not modify the PMID:19931315 EXP row because the
  cached abstract does not show the localization assay; propose a separate
  `GO:0005829` cytosol IC row from UniProt's curated cytoplasmic localization,
  the absence of signal, transit or transmembrane features, and the PANTHER and
  PROSITE cytosolic-aminopeptidase signatures; mark both cytoplasm rows too
  general beside that IC row.
- `GO:0008233` peptidase activity and `GO:0046872` metal ion binding: mark both
  true but too general beside the metalloaminopeptidase and metal-specific rows.
- `GO:0006508` proteolysis and `GO:0043171` peptide catabolic process: retain
  these as supported, and propose `GO:0042540` hemoglobin catabolic process.
  Pv-M17 directly releases N-terminal residues from the hemoglobin-derived
  LDPENF oligopeptide, supporting both generic peptide catabolism and the
  host-hemoglobin pathway context.
- `GO:0008270` zinc ion binding and `GO:0030145` manganese ion binding: retain
  both as non-core while the native Pv-M17 active-site metal remains unresolved.
  Zn(2+) is curated by UniProt and present in solved structures; Mn(2+) and
  Co(2+) stimulate the highest Leu-Mec activity in vitro, and Mn(2+) uniquely
  supports the assayed Cys-Gly dipeptidase activity.

## PANTHER and PAINT follow-up

LAP is classified in PANTHER `PTHR11963` / `PTHR11963:SF23`, the broad leucine
aminopeptidase-related family. The current *P. vivax* GOA includes TreeGrafter
and combined-automatic projections from `PANTHER:PTN000943982`, but no IBA rows
because `PLAVS` is absent from the GO/PANTHER terminal export set documented in
`projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md`. The candidate PAINT
follow-up is to check whether `PTHR11963` should use the more specific
metalloaminopeptidase activity for the Plasmodium M17 branch once terminal
`PLAVS` export is repaired.
