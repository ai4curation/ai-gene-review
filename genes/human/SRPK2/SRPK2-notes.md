# SRPK2 manual review notes

## Family and PAINT

- SRPK2 is a human PTHR47634 SR protein kinase. The PAINT spliceosomal-complex-assembly,
  protein serine/threonine kinase, cytoplasm and regulation-of-mRNA-processing rows fit
  the SRPK branch and have no current PAINT loss for human SRPK2.
- The broad PAINT `GO:0035556` intracellular signal transduction row is over-scoped for
  the same reason as SRPK1 and SRPK3: the conserved family evidence points to RS-domain
  serine phosphorylation and mRNA processing, not a generic signaling-process role.

## Literature calls

- `PMID:18425142` is abstract-only locally, but the abstract directly supports SRPK2
  phosphorylation of PRP28/DDX23 and tri-snRNP integration into spliceosomal B complex,
  making spliceosomal complex assembly a core SRPK2 process.
- SRPK2 directly phosphorylates SRSF/SR proteins and other serine-rich substrates
  [PMID:9472028; PMID:12134018; PMID:18559500]. These rows support the protein serine
  kinase molecular function and the peptidyl-serine phosphorylation branch.
- ACIN1/cyclin A1, 14-3-3, AKT-dependent relocalization, apoptosis and viral-substrate
  rows are real but context-specific branches. They were kept as non-core or marked
  over-annotated where a GO row turns an upstream regulation event into a direct SRPK2
  process.
- The chromatin/R-loop rows from the 2017 SRPK2 paper are retained as a specialized
  non-core branch. They do not make chromatin a core location for the synthesized
  RS-domain kinase function.
- The HPA subcellular page for `ENSG00000135250-SRPK2` states "Mainly localized to the
  nucleoplasm and cytosol", supporting the HPA `GO:0005829` row; the Reactome
  ContentService record for `R-HSA-9729330` places the viral nucleoprotein-phosphorylation
  event in the GO compartment `"displayName":"cytosol","accession":"0005829"`.
- As for SRPK1, the `PMID:12417631` negative viral genome replication rows appear to
  intend the hepatitis B virus SRPK paper `PMID:16122776`; the former paper has no
  viral-genome content, while the latter is abstract-only but names SRPK1/SRPK2 in
  hepatitis B virus replication control.
