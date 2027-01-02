# MAML3 (human, Q96JK9) review notes

## Identity
- Mastermind-like protein 3; PANTHER PTHR15692:SF8.
- IBA rows from PTN000403192; MAML3 is itself a seed for coactivator/nucleoplasm (see MAML3-phylo.yaml).

## Key findings
- Receptor preference and weaker activity [source: PMID:12370315 "MAML3 functioned more efficiently with ICN4 than with other forms of ICN"] and [source: PMID:12370315 "However, MAML3 bound less efficiently to the ankyrin repeat domain of Notch1."].
- Still a positive regulator [source: PMID:12386158 "Both hMam-2 and hMam-3 enhanced the activation of transcription from a target promoter by Notch signaling."].

## Decisions
- Core: transcription coactivator activity, positive regulation of transcription of Notch receptor target, nucleus/nucleoplasm. Weak/ligand-induced activity is quantitative, not a sign reversal, so ACCEPT rather than REMOVE/MARK.
- Bare protein binding REMOVE as uninformative; Notch signaling pathway KEEP_AS_NON_CORE, following MAML1.
- Nuclear speckle KEEP_AS_NON_CORE on direct punctate localization, with overexpression caveat.
- No deep-research file was generated; calls rest on fetched GOA, UniProt, phylo and cached primary abstracts.
