# SRPK1 manual review notes

## Family and PAINT

- SRPK1 is a human member of PTHR47634. Current PAINT rows place the SRPK branch at
  spliceosomal complex assembly, protein serine/threonine kinase activity, cytoplasm,
  regulation of mRNA processing and intracellular signal transduction; no PAINT loss on
  the human SRPK1 lineage argues against these terms.
- The conserved SRPK activity is RS-domain serine phosphorylation of splicing factors
  that drives SR-protein trafficking, nuclear-speck reorganization, spliceosomal
  assembly and mRNA processing.
- `GO:0035556` intracellular signal transduction is too broad for the PAINT node and the
  derivative SRPK1 rows. The family evidence supports RS-domain phosphorylation and
  mRNA-processing roles rather than a generic signaling-process annotation.

## Literature calls

- The original SRPK1 cloning paper supports a cell-cycle-regulated kinase specific for
  SR proteins and a direct role in nuclear speck and splicing-factor organization
  [PMID:8208298].
- Multiple biochemical papers support protein serine kinase activity and peptidyl-serine
  phosphorylation of RS-domain or viral substrates, including ASF/SF2 and hepatitis B
  virus core protein [PMID:11509566; PMID:12134018; PMID:12565829; PMID:14555757].
- Reactome models SRPK1/2 in cytosolic phosphorylation of SARS-CoV-2 nucleoprotein. That
  supports the specific cytosol and viral genome replication branch but is peripheral to
  the host SRPK core; the Reactome ContentService record for `R-HSA-9729330` places the
  event in the GO compartment `"displayName":"cytosol","accession":"0005829"`.
- The HPA subcellular page for `ENSG00000096063-SRPK1` states "Mainly localized to the
  nucleoplasm and cytosol", supporting the HPA `GO:0005829` row.
- GOA cites `PMID:12417631` on negative regulation of viral genome replication, but that
  paper is an apoptosis/autoantigen study and has no viral-genome content. The closest
  SRPK1/SRPK2 hepatitis B virus candidate evidence is `PMID:16122776`, whose cached
  record is abstract-only.
- `PMID:30745339` is also abstract-only in the local cache. Its abstract is explicitly
  about Drosophila SRPK79D and Bruchpilot, so the corresponding SRPK1 ERC1 row was kept
  only as generic protein serine kinase activity, without treating the cache as evidence
  for a human ERC1 substrate claim.
- Chromatin, toposome/chromosome-segregation and sperm chromatin rows describe specialized
  branches or unresolved review-level statements rather than the core splicing-factor
  kinase function.
