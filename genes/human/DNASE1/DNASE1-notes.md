# DNASE1 curation notes

Automated deep research was attempted on 2026-12-13 with the Falcon provider and Perplexity Lite fallback, but both providers were unavailable in this environment; manual review used GOA, UniProt, PTHR11371 PAINT/phylogeny outputs, and cached publications instead.

PMID:11241278 reports that targeted DNASE1 disruption made Jurkat JA3 cells resistant to apoptotic stimuli, while DNASE1 overexpression accelerated or induced internucleosomal DNA degradation in several human cell lines; PMID:11141064 found that transient DNase I overexpression did not produce extensive apoptotic DNA fragmentation in HeLa S3 cells, so this process annotation is disputed and cell-context-dependent.

GO:0006309 comparator check: DFFB, DNASE1L3, DNASE2, ENDOG, DICER1, and DFFA carry apoptotic-DNA-fragmentation rows in the repository's human GOA snapshots, confirming that term-id lookups recover established nuclease/apoptosis positives while DNASE1 lacks the specific child term.

PMID:2251263 cloned and expressed recombinant human DNase I and showed that catalytic rhDNase reduced cystic fibrosis sputum viscosity by decreasing sputum DNA size.

PMID:2277032 purified human urinary DNase I as a glycoprotein whose N-terminal sequence and catalytic properties closely resembled DNase I from other sources.

PMID:2349940 identified the same serum DNase I polymorphism patterns in urine and in kidney, liver, and pancreas extracts, consistent with a secreted enzyme distributed among body fluids.

PMID:29191910 showed in mouse sterile neutrophilia and septicemia models that DNase1 and DNase1l3 degrade circulating NETs, with double deficiency causing intravascular NET clots.

PMID:12849983 is an actin-expression methods paper that used DNase I affinity purification to test recombinant skeletal muscle alpha-actin behavior; it supports DNASE1 actin-monomer binding but not a specific native regulatory partner.

PMID:23533145 detected DNASE1 in a pooled proteomics survey of extracellular vesicle preparations from expressed prostatic secretions in urine; the study supports vesicle detection, not a prostate-specific DNASE1 function.

PTHR11371 places the GO:0004530 IBD at PTN000889801 even though all six seeds sit in the DNASE1-like amniote clade rooted at PTN002604182; DNASE1 itself is an experimental seed, so the term is safe for the human SF27 branch.

PTHR11371 places the GO:0005634 nucleus IBD at PTN000889801 from three DNASE1L3/SF32 seeds; DNASE1 is in SF27 and outside that seed clade, so the propagated nucleus row is not a DNASE1 inference.
