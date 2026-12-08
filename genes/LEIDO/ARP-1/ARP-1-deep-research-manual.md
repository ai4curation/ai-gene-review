# ARP-1 manual deep research

Automated deep research was unavailable for this review: the frozen runtime had
only the `claude_code` provider, so the Falcon provider and the
Perplexity-lite fallback could not run. This file records the evidence checked
manually for the L. donovani ARP-1 review.

## Direct L. donovani evidence

- ARP-1 is represented by reviewed UniProtKB accession O43940 and TriTrypDB
  accessions LdBPK_303780.1, LdCL_300043200 and LDHU3_30.5030. Its Swiss-Prot
  record identifies the protein as 60S acidic ribosomal protein P2 / acidic
  ribosomal protein 1 and assigns it to the eukaryotic ribosomal protein P1/P2
  family with a conserved role in the elongation step of protein synthesis.
- PMID:16177384 used sera from kala-azar patients to screen an L. donovani
  AG83 cDNA expression library. Its full text table, visible in the online
  article but not present in the locally cached abstract-only file, reports
  ARP-1 as a 10.4 kDa L. donovani acidic ribosomal protein with GenBank
  accession AY702008 and cites AF034539 as the earlier ARP-1/LiP/P2beta
  sequence. Because the cache is abstract-only and the abstract does not name
  ARP-1, this paper was kept as a contextual direct-species reference and not
  used as supporting text for a GO row.

## Ortholog and family evidence

- PMID:8408038 cloned the L. infantum LiP and LiP' loci and reported that
  both proteins have characteristic sequence features of eukaryotic P2 acidic
  ribosomal proteins. Reviewed UniProtKB places ARP-1 and L. infantum LiP
  (Q06383) in the same PTHR21141:SF58 PANTHER subfamily.
- The O43940 sequence carries the P2-specific eukaryotic InterPro signature
  IPR044076, the broader eukaryotic P1/P2 signature IPR001859, and the P1/P2
  family signature IPR027534. These are the three InterPro records that
  generated the six GOA rows reviewed here.
- PTHR21141 had no node-level PAINT annotations in the current PAINT snapshot
  fetched by `just fetch-panther-paint PTHR21141`; 496 family nodes were
  resolved but no IBD/IRD/IKR rows were present. Unlike some other L. donovani
  no-IBA cases in this batch, ARP-1 therefore has no concrete family-level
  PAINT term that should have propagated.

## Curation conclusions

- The structural constituent of ribosome, cytosolic large ribosomal subunit
  and cytoplasmic translational elongation rows are the core GO assertions.
- Generic `ribosome`, `translation` and `translational elongation` rows are
  biologically correct but less specific than the P2-specific cytosolic 60S
  acidic-stalk role; each should be modified to the specific accepted row that
  is already seeded in GOA.
- No PMID found in this pass directly perturbed L. donovani ARP-1 or mapped
  its assembly with P0/P1 paralogs, so stage-specific essentiality and stalk
  exchange remain open experimental questions.
