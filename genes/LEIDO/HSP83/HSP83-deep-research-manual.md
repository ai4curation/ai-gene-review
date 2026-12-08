# HSP83 manual deep research fallback

Automated provider research was attempted with:

```bash
just deep-research-falcon LEIDO HSP83 --fallback perplexity-lite
```

Both configured API providers were unavailable in this checkout, so this manual fallback synthesizes the accessible sources used for the HSP83 review.

## Source synthesis

- `just fetch-gene LEIDO HSP83` seeded five GOA rows for P27890: Hsp90-family InterPro mappings to `GO:0005524`, `GO:0006457`, `GO:0016887` and `GO:0140662`, plus a UniProtKB-SubCell IEA row to `GO:0005737`.
- de Andrade et al. 1992 (PMID:1537901) reported that roughly 70% of L. donovani cDNA clones recovered by immunoscreening a kala-azar patient serum expression library encoded Hsp90 or Hsp70-family proteins. The local cache is abstract-only, so the review uses the abstract only to verify that the reviewed UniProt P27890 fragment represents an L. donovani Hsp90/HSP83 cDNA.
- P27890 is a reviewed 452-aa HSP83 fragment with a PANTHER PTHR11528 family assignment, HSP90 middle/C-terminal signatures, an ATP-contacting residue projected by similarity and a terminal TPR-repeat-binding motif. The clone is N-terminally incomplete (`FT CHAIN <1..452`), so the review treats this record as evidence for the full HSP83 gene product represented by the TriTrypDB cross-references rather than as a standalone complete polypeptide.
- Brandau et al. 1995 (PMID:7646449) analyzed Leishmania heat-shock-gene transcription and showed from the abstract that HSP83 is constitutively transcribed, synthesized at elevated rates during heat stress and abundant in unstressed promastigotes. The abstract's cytoplasmic-localization sentence refers only to HSP70, so it was not applied to HSP83.
- PTHR11528 has PAINT IBD rows for `GO:0005524`, `GO:0016887` and `GO:0006457` at the broad Hsp90-family node `PTN000163527`, and a `GO:0005829` IBD at the eukaryotic cytosolic-Hsp90 node `PTN000163629`. L. donovani currently lacks GO-Central IBA rows from this family because the taxon is not in the PAINT export set, so the review records a candidate PAINT/GO-Central export-coverage question.
- The PTHR11528 cytosolic-Hsp90 node also has PAINT rows for plasma membrane, protein-containing complex, perinuclear region, cellular response to heat and protein stabilization. Those annotations may be appropriate for many eukaryotic cytosolic Hsp90s, but the L. donovani HSP83 review added only the cytosol row because it is directly aligned with the existing cytoplasm GOA row and did not recover direct L. donovani client or surface-localization evidence.
