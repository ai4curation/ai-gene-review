# LPG3 manual deep research fallback

Automated provider research was attempted with:

```bash
just deep-research-falcon LEIDO LPG3 --fallback perplexity-lite
```

Both configured API providers were unavailable in this checkout, so this manual fallback synthesizes the accessible sources used for the LPG3 review.

## Source synthesis

- `just fetch-gene LEIDO LPG3` seeded six GOA rows for Q8T7E0: Hsp90-family InterPro mappings to `GO:0005524`, `GO:0006457`, `GO:0016887` and `GO:0140662`; a UniProtKB-SubCell IEA row to `GO:0005783`; and the UniProt EXP row to `GO:0005783`.
- The only GOA-cited publication is Descoteaux et al. 2002, PMID:12198148. The local publication cache is abstract-only, but the primary full text was accessible from the publisher PDF.
- Descoteaux et al. identified `LPG3` by complementing the L. donovani OB1 mutant, which accumulated truncated LPG with only the first mannose-phosphate of the phosphoglycan repeat. LPG3 encoded a 771-aa GRP94/Hsp90-family protein rather than the expected galactosyltransferase. The paper mapped a Gly159-to-Asp substitution in the Hsp90 nucleotide-binding region of one OB1 allele and then confirmed causality with homologous `lpg3` replacement.
- A functional LPG3-GFP fusion restored LPG synthesis in OB1 cells and colocalized with BiP/GRP78, directly supporting the seeded ER row. The predicted N-terminal signal peptide, absence of a transmembrane segment, ER-resident GRP94 homology, and C-terminal EGDL-like retention motif together support adding `GO:0005788` endoplasmic reticulum lumen.
- The `lpg3` null mutants were viable in promastigote culture but lost LPG and protein phosphoglycosylation; LPG3 expression restored CA7AE reactivity, in vitro GalT activity in OB1 microsomal membranes, and phosphoglycan addition to secreted acid phosphatase. Descoteaux et al. argue that, because phosphoglycan biosynthesis occurs in the Golgi, the ER-localized LPG3 chaperone probably folds at least one LPG biosynthetic enzyme before transit.
- The observed mutant phenotypes support LPG3 as a chaperone required upstream of phosphoglycan repeat assembly, not as a direct phosphoglycan biosynthetic enzyme. The review therefore keeps the conserved Hsp90 molecular-function rows but does not add a direct lipophosphoglycan biosynthetic process term.
- PTHR11528 has PAINT IBD rows for `GO:0005524`, `GO:0016887` and `GO:0006457` at the broad Hsp90-family node `PTN000163527`, and for `GO:0005783` at the GRP94/endoplasmin node `PTN000163530`. L. donovani currently lacks GO-Central IBA rows from this family because the taxon is not in the PAINT export set, so the review records a candidate PAINT/GO-Central export-coverage question. The family has no existing PAINT IBD for the newer `GO:0140662` ATP-dependent protein folding chaperone term that InterPro2GO already assigns via IPR001404.
