# SOX12 notes

## 2026-12-07 SOXC review

- `just deep-research-falcon human SOX12 --fallback perplexity-lite` could not run in this checkout because the only configured provider was `claude_code`; the `falcon` provider and the `perplexity-lite` fallback were unavailable. I reviewed the seeded GOA rows against cached publications, the UniProt record, and the local PTHR10270 PAINT slice instead.
- The original human SOX12/SOX22 cloning paper identified SOX12 as a human SOX gene and reported that the "SOX22 mRNA is expressed in various fetal and adult tissues, with highest expression levels found in brain, heart and skeletal muscle" [PMID:9215677].
- SOX12 has conserved SOXC molecular features but weak direct process evidence. The SOXC comparison describes Sox12/SOX22 as "structurally similar to Sox4 and Sox11" and later demonstrates that the three SOXC proteins share a conserved HMG box and C-terminal transactivation domain [PMID:18403418].
- The same comparison is explicit that "no studies have yet been reported on the roles of Sox12 in vivo" [PMID:18403418]. For that reason, I accepted or kept molecular rows supported by the HMG box, SOXC-family transactivation data, and UniProt's curated mouse-Sox12 FOXP3-promoter statement, but left developmental PAINT/ISS/IEA transfers such as negative regulation of Pol II transcription, brain development, neuron differentiation, spinal cord development, and camera-type eye morphogenesis undecided unless the row had direct SOX12 support.
- The Ensembl `protein-DNA complex` cellular-component row was kept as contextual because a DNA-bound SOXC transcription factor can satisfy the term, but this location is peripheral to SOX12's nuclear sequence-specific DNA-binding activity.
- The HPA SOX12 subcellular page reports, "Localized to the Nucleoplasm (enhanced)." This supports keeping the direct GO_REF:0000052 HPA nucleoplasm row without using UniProt's DR GO cross-reference as evidence.
- QuickGO source-side checks for mouse Sox12 Q04890 found that the remaining SOX12 developmental rows are still orthology transfers from mouse Sox12 rather than direct human SOX12 evidence, so the exact spinal-cord rows remain `UNDECIDED`.
