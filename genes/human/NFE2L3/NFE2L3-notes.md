# NFE2L3 manual notes

Deep research through Perplexity-lite was unavailable in this child checkout. A retry during the first AI review round on 2026-12-03 failed with `Provider 'perplexity' not available. Available: claude_code`, so the NFE2L3 review was manually extended from cached primary papers.

- PMID:10037736 is the foundational human Nrf3 paper. The cached abstract states that Nrf3 heterodimerizes with MafK, that the complex binds the MARE in the chicken beta-globin enhancer, and that it can activate transcription.
- PMID:17976382 and PMID:19047052 add the NRF3 precursor biology: the human protein is ER-associated and N-glycosylated, while the Nrf3 NHB1 signal that targets the membrane-bound glycoprotein to the ER was mapped in transfected mouse Nrf3. The review therefore proposes root `GO:0005783` endoplasmic reticulum for human NFE2L3 and not a stronger ER-membrane term.
- PMID:32123008 establishes a direct cancer-cell NRF3-POMP connection: NRF3 binds the POMP promoter, induces POMP expression, increases 20S proteasome assembly, and promotes p53/Rb degradation. I used it to document NRF3/POMP core evidence without proposing a downstream tumorigenesis term.
- The PTHR24411 PAINT root supports the conserved NFE2L3 terms for nucleus, RNA polymerase II cis-regulatory DNA binding, DNA-binding transcription factor activity and regulation of Pol II transcription.
- PMID:15385560 resolves the mouse-derived repressor rows: human NRF3 can repress ARE-mediated NQO1 transcription in Hep-G2 cells, whereas PMID:10037736 shows that NRF3 can activate MARE-driven beta-globin-enhancer transcription with MafK. The review therefore keeps repression as a non-core, context-specific activity.
- The `PMID:28566324` integrated-stress-response NAS row is marked over-annotated and records a ComplexPortal source-defect query. The full text identifies ATF4 as the main effector of mitochondrial stress signaling, and the cached text does not mention NFE2L3.
