# Ada (mouse) review notes

- **GO:0140928 removed on both rows (source defect, CONFIRMED).** The two ISO rows carry
  `UniProtKB:P29274` and `UniProtKB:P30542` in With/From. Checked against UniProt: these are
  AA2AR_HUMAN (ADORA2A) and AA1R_HUMAN (ADORA1), adenosine receptors, not ADA orthologs, so no
  orthology transfer to Ada is possible. PMID:25644539 also has receptor-mediated adenosine
  *promoting* mineralization, the opposite of the term. Filed to MGI as `WRONG_WITH_FROM`,
  `DELETE_ROW`.

- **Salvage and downstream-metabolite rows marked as over-annotation**, diverging from the human
  ADA review which accepts several of them: GMP salvage, AMP salvage, IMP salvage,
  `GO:0046101` hypoxanthine biosynthetic process, `GO:0046111` xanthine biosynthetic process and
  `GO:0009168` purine ribonucleoside monophosphate biosynthetic process. ADA's product is a
  nucleoside; the phosphoribosyltransfer steps are HPRT's and the oxidations are Xdh's.
  `GO:0032261` purine nucleotide salvage is kept ACCEPT as the pathway-level claim.

- **About a hundred phenotype rows kept as non-core.** Every organismal phenotype (germinal centre
  failure, thymocyte differentiation block, lung inflammation and alveolar destruction, priapism,
  heart rate, Peyer's patch development, embryonic lethality) follows from accumulated adenosine,
  deoxyadenosine and dATP, in most cases demonstrably through adenosine receptors (A1, A2A, A2B,
  A3 knockouts and antagonists). PMID:12163459 shows the toxic species in thymocytes is a
  phosphorylated derivative, which is why the dATP rows are non-core rather than core.

- **Two cytoplasm IDA rows queried.** PMID:11940672 (AP-2 gamma regulating the Ada gene) and
  PMID:7691243 (retroviral transfer of murine Ada into rhesus monkey cells) report no localisation
  experiment in their abstracts. The rows are `TOO_GENERAL` under the cytoplasm policy anyway;
  a `SUSPECTED` `CHECK` defect records the reference query. Abstract-only, hence not a correction.

- **`GO:0043103` obsolete hypoxanthine salvage kept as non-core, not marked.** GO has obsoleted the
  class, which would ordinarily argue for `MARK_AS_OVER_ANNOTATED`, but the row is an IBA and
  PANTHER tree data is unreachable here, so the node placement could not be read and the row is not
  overruled. Same reasoning for the `GO:0033632` obsolete adhesion rows, which are IEA/ISO and so
  are marked.

- **`GO:0019239` deaminase activity and `GO:0016020` membrane marked `TOO_GENERAL`** where the human
  review used MODIFY: both rows are propagated, and propagated rows are never MODIFY under the
  2026-11-14 ruling.

- **`GO:0060205` cytoplasmic vesicle lumen kept as non-core** (human review: UNDECIDED), because the
  mouse record carries experimental evidence for it (UniProt cites PubMed:8783262, not cached).

- Undecided: `GO:0001821` histamine secretion, `GO:0033197` response to vitamin E, `GO:0032839`
  dendrite cytoplasm (rat transfers with no readable donor evidence), `GO:0070161` anchoring
  junction, `GO:0014074` response to purine-containing compound.

- PMID:14607964 was newly cached (its reference entry had a "TODO: Fetch title" placeholder).
