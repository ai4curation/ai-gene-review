# TDP1 review notes

## 2026-12-13

Manual review of TDP1 focused on primary papers behind the GOA rows.

- Core activity: human TDP1 hydrolyzes 3'-phosphotyrosyl bonds to release 3'-phosphate DNA and tyrosine from topoisomerase I-DNA adducts. PMID:15811850 states that Tdp1 "hydrolyzes 3'-phosphotyrosyl bonds to generate 3'-phosphate DNA and tyrosine in vitro" and measured human TDP1 binding and kinetics on single-stranded and blunt duplex substrates.
- Core pathway: TDP1 acts in single-strand break repair after abortive topoisomerase I lesions and oxidative damage. PMID:15744309 reports that "in human cells TDP1 is required for repair of chromosomal single-strand breaks arising independently of DNA replication from abortive top1 activity or oxidative stress"; PMID:17600775 extends this to ionizing-radiation-induced SSBs and explicitly reports no measurable requirement for ionizing-radiation-induced DSB repair.
- Secondary DSB-end processing: purified human TDP1 can remove 3'-phosphoglycolate from 3' overhangs on DNA double-strand breaks (PMID:12023295), but later human-cell work found no measurable requirement for TDP1 in ionizing-radiation-induced DSB repair (PMID:17600775). The DSB row is kept as a non-core repair branch rather than folded into the core function.
- Protein-binding IPI rows were treated under the repository's bare `GO:0005515` policy. The LIG3alpha and XRCC1 interactions are biologically relevant to SSBR recruitment (PMID:15744309; PMID:19851285), but they do not define a more specific molecular function for TDP1; the large-scale AP-MS hits from PMID:24981860, PMID:32814053, PMID:33961781, and PMID:35271311 likewise remain uninformative bare binding.
- PANTHER PTHR12415 is currently a single reviewed Swiss-Prot subfamily, PTHR12415:SF0, containing yeast, plant, metazoan and vertebrate TDP1 proteins. `just phylo-family PTHR12415` reported no PAINT slice/tree, so the family review records the family/subfamily scope but does not assert PAINT node assessments.
