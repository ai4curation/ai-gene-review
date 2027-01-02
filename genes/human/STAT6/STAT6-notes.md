# STAT6 notes

## Literature and family-review synthesis

Deep research could not be generated in this checkout: `just deep-research-falcon human STAT6 --fallback perplexity-lite` exited before research because the installed provider set only exposed `claude_code`, not `falcon` or `perplexity`. The review below therefore uses the cached PTHR11801 STAT family review, the UniProt Swiss-Prot record, the seeded GOA rows and their cached primary references.

- STAT6 is the tetrapod IL-4/IL-13 STAT subfamily in PTHR11801:SF48. The PTHR11801 review describes SF48 as "Tetrapod STAT6, the IL-4/IL-13 transducer for Th2 differentiation and alternative macrophage activation" and scopes the general STAT transcription factor, nucleus, cytoplasm, JAK-STAT, cytokine-mediated signaling, defense, proliferation and RNA polymerase II transcription-regulator-complex PAINT rows onto this subfamily.
- The family review calls the growth-hormone PAINT assertion on `PANTHER:PTN002623856` `TOO_DEEP`: that node predates the STAT5/STAT6 split, has only STAT5 seeds, and reaches STAT6 only because STAT6 sits under the same euteleostome STAT5/STAT6 branch. STAT6 should remove `GO:0060397`.
- Baris et al. identify a germline STAT6 E372K gain-of-function variant with severe allergy and show increased IL-4-responsive STAT6 phosphorylation, accelerated nuclear translocation and increased STAT6 reporter activation [source: PMID:36758835 "The mutation resulted in increased STAT6 activation as evidenced by increased phospho-STAT6 both at baseline and following IL-4-treatment and accelerated p-STAT6 translocation to the nucleus."].
- Sharma et al. extend the human gain-of-function series to 16 individuals from 10 families and assay patient STAT6 variants on IL-4/STAT6 transcriptional reporters [source: PMID:36884218 "To investigate STAT6 transcription factor activity, we conducted luciferase assays with three different reporter plasmids containing STAT6 binding sites"].
- The classic IL-4 promoter work shows STAT6 as a sequence-specific transcription activator: PMID:8810328 reports a STAT6 binding site in the IL4R promoter and IL-4-dependent reporter activation, and PMID:8816495 maps loss of reporter activation to the STAT6 transactivation, DNA-binding, SH2 and Tyr-641 regions.
- STAT6 has an intrinsic phosphotyrosine-binding SH2 domain. PMID:9651359 directly assayed mutant STAT6 SH2 proteins for DNA binding, transcription activation, phosphorylation and interaction with tyrosine-phosphorylated IL4R peptides.
- NCOA1 binding is directly supported as a transactivation-domain coactivator interaction by a structural full-text paper [source: PMID:29203888 "the interaction of STAT6 with nuclear coactivator 1 (NCoA1) is mediated by a short region of the STAT6 transactivation domain that includes the motif LXXLL"].
- STAT6 has several generic `GO:0005515` IPI rows. Those are reviewed under the protein-binding policy: the NMI, STING, TBK1, EP300 and most IL4R rows report real or plausible interactions but the bare term is not informative enough to keep. The two IL4R rows backed by STAT6 SH2-domain papers are modified to `GO:0001784`.
- The STING/TBK1 antiviral branch is real but JAK-independent: PMID:22000020 states that viruses or cytoplasmic nucleic acids trigger STING recruitment of STAT6 to the ER, TBK1 phosphorylation of Ser-407 and Tyr-641 phosphorylation independently of JAKs. That evidence supports STAT6 dimerization and transcriptional activity, but not the JAK-specific `GO:0007259` row.

## Annotation decisions

- Core molecular function: RNA polymerase II sequence-specific DNA-binding transcription factor activity, including activator activity after IL-4/IL-13 stimulation.
- Core pathway context: IL-4- and IL-13-mediated JAK-STAT signaling.
- Core locations: latent cytosol and activated nucleoplasm/chromatin. Reactome rows are preserved row-by-row but marked non-core because they are pathway-event locations, not additional functional assertions.
- Propagation pruning: remove the STAT5-derived growth hormone receptor signaling IBA; keep the PTHR-reviewed vertebrate STAT JAK-STAT and cytokine-mediated signaling IBAs; keep broad defense and cell-population-proliferation IBAs as non-core.
- Peripheral/uncertain biology: do not accept the mouse cold-induced thermogenesis transfer without full-text support for the specific mouse Stat6 role; leave the two rows undecided rather than treating the abstract-level IL-4/13 macrophage circuit as enough for a direct human STAT6 process assertion.

## HPA subcellular page check

The Human Protein Atlas v26 STAT6 subcellular page for `ENSG00000166888-STAT6` was inspected on 2026-11-30. The page reports the gene-level antibody ICC-IF locations as "Localized to the Nucleoplasm (supported), Cytosol (supported)" and summarizes STAT6 as "Mainly localized to the nucleoplasm and cytosol. In addition localized to the connecting piece." The imported 2025 HPA GOA rows map the supported nucleoplasm and cytosol calls to `GO:0005654` and `GO:0005829`, respectively.
