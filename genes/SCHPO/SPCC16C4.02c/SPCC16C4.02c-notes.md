# SPCC16C4.02c notes

## ND literature-search citations (2026-11-06)

- existing_annotations[1], GO:0008150 biological_process (ND, ACCEPT): may be stale. The Falcon deep research reports Tay et al. 2013 (PLoS ONE, doi:10.1371/journal.pone.0055041), which lists SPCC16C4.02 among S. pombe Ino80 complex subunits and tested single and double mutants of iec1, SPCC16C4.02c and nht1 on doxorubicin plates (epistatic, no additive sensitivity). That is S. pombe literature tying a mutant phenotype of this gene to a process (Ino80-dependent doxorubicin resistance / chromatin remodelling). Not in the publications cache; verify before acting. Action left unchanged.
- Resolution (2026-12-13): NOT STALE, ACCEPT kept (nd_case INFERABLE, as on the MF row). Tay et al. 2013 is PMID:23365689 (now cached, full text). Its deletion mutants and epistasis spot assays use Spcc16c4.20c [source: PMID:23365689 "Epistasis analyses were carried out between mutants of the subunits within the Ino80 and DASH complexes (Ino80: Δnht1, Δspcc16c4.20c and Δiec1,"], i.e. the distinct ORF SPCC16C4.20c (hap2, Ino80 HMG-box subunit); "SPCC16C4.02" occurs only in a GOLEM GO-enrichment legend. The paper identifies no process for SPCC16C4.02c, and a PubMed search for SPCC16C4.02c returns nothing else.
- existing_annotations[0], GO:0003674 molecular_function: cited to SPCC16C4.02c-deep-research-falcon.md, which states that no direct biochemical activity is supported.

- 2026-12-22 (review of PR 9255): the MF and BP ND rows are `nd_case: TRUE_GAP`, not INFERABLE. GOA carries no IBA/ISO/ISS/IEA row in either aspect, so nothing is inferred from orthologs, and the gene is a genuinely dark neurochondrin-family protein. A WHOLLY_DARK BIOLOGY knowledge gap now records it.

- 2026-12-22 (second review round): the knowledge gap now states that the gene is essential, since PomBase records the deletion as inviable. Its resolution proposes conditional depletion instead of a deletion.

## Viability check (2026-12-22)

PomBase's phenotype annotation file (phenotype_annotations.pombase.phaf, downloaded 2026-12-22 from pombase.org/data/annotations/Phenotype_annotations/) records the SPCC16C4.02c deletion as inviable:

- PomBase SPCC16C4.02c FYPO:0002061 asi1delta deletion, microscopy evidence, PMID:20473289 (2010-04-06)
- PomBase SPCC16C4.02c FYPO:0002061 asi1delta deletion, microscopy evidence, PMID:23697806 (2012-01-01)

FYPO:0002061 is inviable vegetative cell population. PomBase's gene_IDs_names_products.tsv (same date) confirms that the standard name asi1 and the synonym ceo6 belong to SPCC16C4.02c (UniProt O74447). Three 2023 CRISPRi knockdown phenotypes (PMID:37162093) are also recorded. So the OpenAI deep-research statement that the gene is "non-essential for viability" is outdated. PomBase's current GO file still has only the two ND rows and the three HDA location rows for this gene, so its "implicated in calcium mediated signalling" product wording is not backed by a GO annotation from a paper.
