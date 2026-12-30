# Manual literature and family synthesis for L. major Q4FXY8

Automated Perplexity deep research was unavailable for `LEIMA Q4FXY8`; the local wrapper exposed only the `claude_code` provider, so this file records the manual synthesis used for the review.

## Identity and family

UniProtKB:Q4FXY8 is the reviewed Swiss-Prot representative for *Leishmania major* LmjF.29.0720, a 276-aa mitochondrial elongation factor Ts. UniProt links the entry to the UBA-like EF-Ts region `IPR001816`, the EF-Ts dimerization-family signature `IPR014039`, and the PANTHER `PTHR11741` elongation factor Ts family.

The UniProt entry is assigned by HAMAP MF_03135 as a mitochondrial EF-Ts: a soluble factor that associates with EF-Tu-GDP, promotes GDP-to-GTP exchange, and remains bound to the aminoacyl-tRNA.EF-Tu.GTP complex until GTP hydrolysis on the ribosome. The record notes that an N-terminal mitochondrial transit peptide would be expected but has not been predicted.

## Literature and publication caching

The only L. major-specific publication in the UniProt record is the Friedlin genome paper, not a functional assay for Q4FXY8. Literature search recovered the T. brucei study of trypanosomatid mitochondrial translation elongation factors by Cristodero and colleagues as the most relevant experimental paper: it identifies EF-Tu, EF-Ts, EF-G1 and RF1 in trypanosomatids and tests T. brucei EF-Ts / Tb927.3.3630 by RNAi and epitope tagging. NCBI publication caching returned HTTP 429 for both the T. brucei EF-Ts paper and the L. major genome paper during this review, so the Q4FXY8 YAML combines UniProt/PANTHER local records with already-cached mammalian EF-Ts papers that support the inherited exchange-factor activity.

## Existing annotations

- `GO:0003746` translation elongation factor activity: accept both the IBA and IEA rows as broad but conventional EF-Ts molecular-function annotations. The new `GO:0005085` row records the more precise EF-Tu-directed guanine-nucleotide exchange activity.
- `GO:0005085` guanyl-nucleotide exchange factor activity: add as the specific EF-Ts molecular function described by the reviewed UniProt/HAMAP annotation but absent from the seeded GOA snapshot.
- `GO:0005739` mitochondrion: accept both the PAINT and UniProt rows as root organelle annotations. The current evidence supports a mitochondrial EF-Ts, but without direct subcompartment evidence it is not enough for a separate `GO:0005759` mitochondrial matrix proposal.
- `GO:0005737` cytoplasm: mark too general under the eukaryotic cytoplasm policy because the mitochondrion rows are accepted and a propagated root-cytoplasm ISO does not itself resolve cytosol.
- `GO:0005929` cilium: remove as a wrong-compartment propagation. The ISO row transfers a cilium annotation from the mitochondrial EF-Ts ortholog Tb927.3.3630, the primary source for that donor annotation remains untraced, and Q4FXY8's conserved function is mitochondrial translation elongation.
- `GO:0006414` translational elongation: modify to `GO:0070125` mitochondrial translational elongation, the more precise process term already asserted by GO-Central.
- `GO:0070125` mitochondrial translational elongation: accept as the core biological process for the mitochondrial EF-Ts.
