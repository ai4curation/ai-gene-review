# SPCC16C4.02c notes

## ND literature-search citations (2026-11-06)

- existing_annotations[1], GO:0008150 biological_process (ND, ACCEPT): may be stale. The Falcon deep research reports Tay et al. 2013 (PLoS ONE, doi:10.1371/journal.pone.0055041), which lists SPCC16C4.02 among S. pombe Ino80 complex subunits and tested single and double mutants of iec1, SPCC16C4.02c and nht1 on doxorubicin plates (epistatic, no additive sensitivity). That is S. pombe literature tying a mutant phenotype of this gene to a process (Ino80-dependent doxorubicin resistance / chromatin remodelling). Not in the publications cache; verify before acting. Action left unchanged.
- Resolution (2026-12-13): NOT STALE, ACCEPT kept (nd_case INFERABLE, as on the MF row). Tay et al. 2013 is PMID:23365689 (now cached, full text). Its deletion mutants and epistasis spot assays use Spcc16c4.20c ["Epistasis analyses were carried out between mutants of the subunits within the Ino80 and DASH complexes (Ino80: Δnht1, Δspcc16c4.20c and Δiec1,"], i.e. the distinct ORF SPCC16C4.20c (hap2, Ino80 HMG-box subunit); "SPCC16C4.02" occurs only in a GOLEM GO-enrichment legend. The paper identifies no process for SPCC16C4.02c, and a PubMed search for SPCC16C4.02c returns nothing else.
- existing_annotations[0], GO:0003674 molecular_function: cited to SPCC16C4.02c-deep-research-falcon.md, which states that no direct biochemical activity is supported.

- 2026-12-22 (review of PR 9255): the MF and BP ND rows are `nd_case: TRUE_GAP`, not INFERABLE. GOA carries no IBA/ISO/ISS/IEA row in either aspect, so nothing is inferred from orthologs, and the gene is a genuinely dark neurochondrin-family protein. A WHOLLY_DARK BIOLOGY knowledge gap now records it.

- 2026-12-22 (second review round): the knowledge gap now states that the gene is essential, since PomBase records the deletion as inviable. Its resolution proposes conditional depletion instead of a deletion.
