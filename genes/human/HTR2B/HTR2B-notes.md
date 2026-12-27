# HTR2B (5-HT2B serotonin receptor) — review notes

Reviewed 2026-12-23. Status DRAFT. 118 existing annotations, all reviewed.

## Sources used

- `HTR2B-uniprot.txt` (UniProtKB P41595): the FUNCTION block (serotonin and
  ergoline ligands, Gq/G11 coupling to phospholipase C-beta, beta-arrestin
  signalling, the regulation of dopamine and serotonin release, and the
  by-similarity developmental, cardioprotective, pulmonary, vasoconstrictor,
  bone and interstitial-cell-of-Cajal roles), SUBCELLULAR LOCATION (Cell
  membrane from seven papers; Synapse/synaptosome by similarity), TISSUE
  SPECIFICITY, DOMAIN, POLYMORPHISM (the Finnish stop codon) and MISCELLANEOUS.
- Cached publications, full text: PMID:23519210, PMID:23519215, PMID:28129538,
  PMID:30127358, PMID:36087581, PMID:21179162, PMID:12970106, PMID:19023134 (in
  part), PMID:8882600, PMID:39083597. Abstract-only: PMID:7582481, PMID:7926008,
  PMID:8078486, PMID:8143856, PMID:15625277, PMID:15831837, PMID:15862800,
  PMID:15925089, PMID:16517693, PMID:17609583, PMID:18566482, PMID:18703043,
  PMID:19057895, PMID:19307114, PMID:19308295, PMID:20099302, PMID:28258217,
  PMID:7599919, PMID:9186750, PMID:12761501.
- QuickGO REST: annotation search by gene product to trace every
  GO_REF:0000024 / GO_REF:0000107 row to the mouse paper behind it, and the
  ontology ancestor service for the TOO_GENERAL calls (GO:0003007 is under
  GO:0007507; GO:0014827 under GO:0006939; GO:0007208 under GO:0098664 and
  GO:0007200; GO:0051209 is *not* under GO:0006874).
- PubMed eutils for the abstracts of the uncached mouse source papers
  (PMID:9165122, PMID:8621713, PMID:17325130, PMID:20450948).

## Decisions worth recording

- **Core function**: Gq/11-coupled serotonin receptor activity (GO:0001587) at
  the plasma membrane, acting through the phospholipase C-activating serotonin
  receptor signalling pathway and release of sequestered calcium.
- **GO:0005096 GTPase activator activity REMOVEd on both rows, with a source
  defect.** The mouse annotation behind them (UniProtKB:Q02152, IMP from
  PMID:8621713) rests on "a rapid and transient activation of the proto-oncogene
  product p21ras as measured by an increase in GTP-bound Ras". Increased GTP
  loading is not GAP activity, and the receptor acts on Ras indirectly through
  Gq/PLC/PKC. Recorded as `WRONG_TERM`, `CHECK`, `PROBABLE` against UNIPROT: the
  direction of the effect is explicit in the abstract, but the full text was not
  read, so this is filed as a query. The paper's proliferation and ERK claims
  are kept on their own rows.
- **GO:0010513 positive regulation of phosphatidylinositol biosynthetic process
  MARK_AS_OVER_ANNOTATED.** The assay (PMID:19057895) measures phosphoinositide
  *hydrolysis* — inositol phosphate accumulation downstream of phospholipase C —
  which is close to the opposite of biosynthesis. (HTR2A carries the same row;
  that gene was not reviewed here.)
- **GO:0043123 positive regulation of canonical NF-kappaB signalling
  MARK_AS_OVER_ANNOTATED.** The IEP rests on a 150,000-cDNA overexpression
  screen with a luciferase reporter in HEK 293 cells, with no agonist,
  antagonist or knockdown control.
- **GO:0005654 nucleoplasm (HPA) MARK_AS_OVER_ANNOTATED**: no mechanism for a
  7TM receptor in the nucleoplasm. The two cytoplasm rows are KEEP_AS_NON_CORE
  under the cytoplasm policy (agonist-driven internalisation and tissue
  immunostaining, neither resolving the compartment).
- **GO:0009410 response to xenobiotic stimulus MARK_AS_OVER_ANNOTATED**: the
  "xenobiotics" are serotonergic drugs, i.e. ligands of this receptor, and the
  response measured is its own binding and calcium signalling. Same reasoning as
  in the three ADRA1 reviews; CLAUDE.md has no dedicated drug-response policy,
  so this follows the participation test and `projects/IEP.md`. Not removed —
  5-HT2B really is the off-target receptor behind fenfluramine valvulopathy.
- **GO:0007187 (coupled to cyclic nucleotide second messenger) left UNDECIDED.**
  HTR2B is Gq-coupled and the companion structural paper contrasts it explicitly
  with Gi-coupled 5-HT1B and Gs-coupled 5-HT7A; in human pulmonary artery
  endothelium the cAMP response runs through 5-HT1D beta, not 5-HT2B. The row is
  an IBA from the broad aminergic node PTN000664111, which spans serotonin
  receptors of all three coupling classes — but overruling it needs the tree.
  See Limits. (Note the contrast with HTR5A, where the same term was ACCEPTed
  because that receptor genuinely inhibits adenylate cyclase.)
- **Five GO:0005515 rows removed** (HTR2A, HTR2C, RAMP1, RAMP2, RAMP3), partners
  named; the receptor-complex claim is carried by the accepted GO:0098666 rows.
- **PMID:23519210** (the 5-HT1B structure) carries 5-HT2B rows. It is the
  companion paper of PMID:23519215 (the 5-HT2B structure) and the two were
  curated together; said so in the row and the reference review rather than
  filing a wrong-reference defect, since the location claim is independently
  supported.

## Limits

- The PANTHER tree could not be fetched (PANTHER data unreachable), so the
  GO:0007187 IBA row is left UNDECIDED with a `propagation_review` recording the
  node mismatch rather than overruled. **Unresolved**: it wants
  `just phylo human HTR2B` where the PANTHER release is available.
- Most of the pharmacology papers are abstract-only in the cache; each affected
  `reason` says so, and the quotes are from abstracts.
- The mouse-sourced rows (GO_REF:0000024, GO_REF:0000107) rest on papers absent
  from the cache. Their abstracts were read through PubMed and are described in
  the `reason` fields, but carry no quote, since `supporting_text` must be
  verbatim from a cached source.
- reactome.org is unreachable; all four cited Reactome titles were filled from
  the repository's committed Reactome cache.
- No `NEW` rows were proposed. A beta-arrestin-dependent signalling row is
  tempting — both arrestin recruitment and an arrestin-coupled structure exist —
  but the existing GPCR-signalling rows cover the mechanism and GO's
  arrestin-dependent pathway terms are receptor-specific (e.g. GO:0160213 for
  dopamine receptors), so proposing one would need a term request rather than an
  annotation.
