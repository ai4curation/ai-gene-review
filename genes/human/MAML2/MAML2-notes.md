# MAML2 (human, Q8IZL2) review notes

## Identity
- Mastermind-like protein 2; PANTHER PTHR15692:SF9.
- IBA rows from PTN000403192; MAML2 is itself a seed for coactivator/nucleoplasm (see MAML2-phylo.yaml).

## Key findings
- Efficient coactivator with each Notch receptor on HES1 [source: PMID:12370315 "whereas MAML1 and MAML2 functioned efficiently as coactivators with each of the Notch receptors to transactivate a Notch target HES1 promoter construct"].
- NOTCH3/NOTCH4 preference [source: PMID:12386158 "the activation of the target promoter by Notch3 and Notch4 is more efficiently potentiated by hMam-2 than by hMam-1 or -3"].
- CRTC1-MAML2 fusion activates HES1 independently of ligand/CSL sites [source: PMID:12539049 "MECT1-MAML2 activated transcription of the Notch target gene HES1 independently of both Notch ligand and CSL binding sites."]; this is a fusion oncoprotein property, not annotated to wild-type MAML2.

## Decisions
- Core: transcription coactivator activity, positive regulation of transcription of Notch receptor target, nucleus/nucleoplasm.
- Bare protein binding REMOVE as uninformative; Notch signaling pathway KEEP_AS_NON_CORE in favour of the precise target-transcription term, following MAML1.
- Nuclear body/speckle KEEP_AS_NON_CORE on direct punctate localization, with overexpression caveat.
- No deep-research file was generated; calls rest on fetched GOA, UniProt, phylo and cached primary abstracts.
