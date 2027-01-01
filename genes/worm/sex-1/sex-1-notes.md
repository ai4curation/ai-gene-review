# sex-1 notes

- Carmi et al. 1998 (PMID:9823896, abstract-only cache, new publication file on this PR): dose changes cause
  sexual transformation + dosage-compensation death; in vivo xol-1 promoter association, repression in XX.
- Farboud et al. 2013 (PMID:23666922, full text): direct EMSA binding to five xol-1 sites, site disruption
  derepresses in vivo; SEX-1 also acts downstream of xol-1 promoting DCC association.
- Sign check: IBA positive-regulation row REMOVED — family node PTN001182089 has both signs, worm evidence is
  uniformly repression. Hormone/intracellular-receptor signaling IBA rows REMOVED (orphan receptor, no ligand);
  nuclear receptor activity MARK_AS_OVER_ANNOTATED. Splicing row MARK_AS_OVER_ANNOTATED (FOX-1 does the splicing).
- Phylo: PTHR24082 SF502 (fetch PANTHER assignment PTHR45805 differs; phylo tree is PTHR24082), 8 IBA rows.
- Module: XSE annoton in nematode_sex_determination part 1 (PR #8406).
- GO:0042464 reconciliation (claude-review): both rows KEEP_AS_NON_CORE (fox-1 standard), removed from
  core_functions; downstream activator claim now quoted verbatim from PMID:23666922 full text.
