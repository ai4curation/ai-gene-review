# CHS3 manual deep research

Automated deep research was attempted on 2026-11-30 with the Perplexity provider,
but `deep-research-client` reported that only `claude_code` was available. This
manual note records the primary evidence used for the CHS3 GO review.

## Core C. albicans CHS3 evidence

- Sudoh et al. cloned the C. albicans CHS3 homolog of S. cerevisiae CAL1/CHS3
  and found strong CHS3 transcriptional induction during the yeast-to-hyphal
  transition [PMID:8246889, abstract].
- Bulawa et al. disrupted CHS3 and reported a roughly five-fold reduction in
  cellular chitin, reduced Calcofluor staining of yeast chitin rings, and
  attenuated mouse virulence in chitin-deficient mutants [PMID:7479842,
  abstract; full text is PMC-hosted but could not be fetched into the local
  cache].
- Mio et al. disrupted CHS2 and CHS3 and concluded from chitin and Calcofluor
  resistance assays that CHS1 primarily handles septal synthesis whereas CHS3
  is responsible for overall chitin synthesis outside the septum [PMID:8636047,
  abstract; full text is PMC-hosted but could not be fetched into the local
  cache].
- Lenardon et al. imaged chitin ghosts from a panel of C. albicans chitin
  synthase mutants and found that chs3 mutants specifically lacked the short
  chitin rodlets that comprise most cell-wall chitin. The same paper expressed
  Chs-YFP fusions and used their localization to corroborate the inferred
  synthesis sites of the different chitin forms [PMID:17971081].

## Annotation decisions

- Accepted both GO:0004100 rows. PTHR22914 node PTN001115588 asserts chitin
  synthase activity for the broad chitin-synthase family, and CHS3 is directly
  supported in C. albicans by loss of CHS3-dependent wall chitin.
- Accepted GO:0006031 chitin biosynthetic process because the chs3-null
  phenotype is a direct loss of the chitin polymer produced by the enzyme.
- Accepted the plasma-membrane rows as electronic/phylogenetic rows rather than
  as direct C. albicans IDA annotations: PAINT propagates plasma membrane from
  the class IV chitin-synthase node, A0A1D8PFK5 is a predicted multipass
  membrane protein, and Chs3-YFP appears at the cell-wall synthesis sites.
- Modified the InterPro2GO GO:0016758 hexosyltransferase parent to the exact
  GO:0004100 chitin synthase activity term, following the same decision in the
  CANAL/CHS1 review for IPR004835.
