# UHRF1 curation notes

## Manual literature pass

Deep-research providers were unavailable for this pass, so the review was built from the seeded GOA rows, the UniProt record, and cached primary papers.

## Core biology

- UHRF1 is a nuclear/chromatin UHRF-family reader and RING E3 ubiquitin ligase that couples hemimethylated CpG sensing to histone H3 ubiquitylation and DNMT1 recruitment during maintenance DNA methylation. Bostick et al. showed that UHRF1 is required for maintaining mammalian DNA methylation, colocalizes with DNMT1 through S phase, and contains an SRA domain "that shows strong preferential binding to hemimethylated CG sites" [PMID:17673620].
- The RING activity is central to the methylation-maintenance mechanism. Nishiyama et al. found that "Uhrf1-dependent histone H3 ubiquitylation has a prerequisite role in the maintenance DNA methylation" and that RING-mutant Uhrf1 failed to recruit Dnmt1 to replication sites and maintain methylation in mammalian cells [PMID:24013172].
- Hemimethylated DNA directly activates UHRF1 E3 activity toward the H3 tail. Harrison et al. describe UHRF1 as "a histone- and DNA-binding RING E3 ubiquitin ligase that recruits DNMT1 to sites of newly replicated DNA through ubiquitylation of histone H3" and showed that HeDNA recognition activates H3-tail ubiquitylation on multiple lysines adjacent to the UHRF1 histone-binding site [PMID:27595565].
- UHRF1 and UHRF2 are also early sensors at interstrand cross-links. Motnenko et al. showed that UHRF2 works with UHRF1 to recruit and retain FANCD2 at ICLs and that UHRF1/UHRF2 stimulate FANCD2 monoubiquitination indirectly through FANCD2 retention rather than by acting as the direct FANCD2 E3s [PMID:30335751].

## Annotation decisions

- Bare `GO:0005515` protein-binding IPI rows were removed under the protein-binding policy even when the interaction is credible, because the rows do not name a more specific molecular function.
- Generic chromosome and nucleus rows were retained where they are supported by chromatin-localization data. Existing heterochromatin and pericentric-heterochromatin rows were kept only where the primary evidence or UniProt summary supports those precise compartments rather than just chromatin.
- The broad transcription and cell-cycle phenotypes from tumor-suppressor and G1/S papers were kept peripheral or over-annotated unless the evidence showed a direct UHRF1 activity. ICBP90 binds methyl-CpG and recruits HDAC1 to methylated promoters [PMID:15361834], and Np95 can participate in CMV promoter silencing with Dnmt3a/Dnmt3b/G9a in embryonic stem cells [PMID:19798101], but these are outputs of chromatin binding and DNA/histone methylation maintenance rather than separate core molecular functions.
