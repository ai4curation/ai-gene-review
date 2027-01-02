# Src review notes

Falcon deep research attempt was not completed on 2026-05-04 after the provider
timed out during the batch run; no `Src-deep-research-falcon.md` file was
produced. Review decisions used the cached UniProt record, cached publications,
and BioReason research.

Core function judgment: SRC is a non-receptor protein tyrosine kinase with
SH3-SH2-kinase architecture. UniProt describes activation after engagement of
many receptor classes and phosphorylation of receptor/adaptor/cytoskeletal
substrates [source: file:mouse/Src/Src-uniprot.txt "Non-receptor protein tyrosine kinase... activated following engagement of many different classes of cellular receptors"]. The
BioReason report independently supports the same domain-based call
[source: file:mouse/Src/Src-bioreason-rl-predictions.md "A cytoplasmic non-receptor tyrosine kinase"].

Key local evidence for pathway and localization calls includes Src kinase
activation in growth factor-like signaling [source: PMID:8910389 "rapidly and transiently activate Src family tyrosine kinases"], osteoclast function via
Src/Cbl/PI3K signaling "Src kinase activity is essential for osteoclast function" (PMID:14739300), Src-induced podosome formation [source: PMID:21525037 "Src-induced podosome formation"], inflammation-induced epithelial regeneration
through a gp130-Src-YAP module [source: PMID:25731159 "gp130-Src-YAP module"], and
laminin-induced Rac/JNK activation by Src family kinases [source: PMID:18044967 "initiated by Src family kinases"].

Curation stance: protein tyrosine kinase activity, non-membrane spanning
protein tyrosine kinase activity, tyrosine phosphorylation, and major
cytoplasmic/plasma-membrane signaling localizations are core. Receptor-specific,
adhesion, osteoclast, podosome, epithelial, mitochondrial, and developmental
terms are kept as non-core pathway contexts. Generic protein-binding and broad
binding labels are marked over-annotated unless the term describes an
informative domain-mediated recognition mode.

## 2026-12-21 bone resorption and GTPase evidence

The osteoclast experiments establish bone resorption as a core physiological output of mouse Src [source: PMID:14739300 "Kinase-dead Src, unlike kinase-dead Pyk2, markedly inhibited the bone-resorbing activity of wild type osteoclasts"]. The angiotensin experiment documents a Src-dependent Ras–Raf-1 response in rat vascular smooth muscle [source: PMID:8626602 "Anti-pp60c-src antibody also blocked angiotensin II-stimulated Ras activation and Ras-Raf-1 complex formation"]. The separate PC6 experiment places Rin activation downstream of Src [source: PMID:18541665 "expression of activated Src was sufficient to induce Rin activation"]. The specific neurite outcome attributable to Src remains open.

## Follow-up for remaining pathway summaries

When a row is revisited, replace the generic pathway wording with the perturbation, readout and attribution that its own source supports. In particular, distinguish an assay of mouse Src from a shared Src-family inhibitor result.

## Mouse Src in PACAP38 neuropeptide signaling

The two GO:0051057 transfers point to a named neuropeptide response. Shi et al. measured Rin-GTP in PC6 cells [source: PMID:18541665 "Consistent with a role for Src signaling in PACAP38-mediated Rin activation, expression of a dominant inhibitory Src mutant (DN-Src [Src K296R/Y528F ]) suppressed PACAP38-mediated Rin activation, while expression of an activated Src (CA-Src [Src Y529F ]) mutant alone resulted in strongly elevated Rin-GTP levels in PC6 cells (Fig. 5A )."] (Figure 5A). Their neurite assay used PP2 [source: PMID:18541665 "To examine the requirement of Src and PKA signaling for PACAP38-mediated neuronal differentiation, PC6 cells seeded at a low density (1 × 10 3 /cm 2 ) were pretreated with PP2 (10 μM), PP3 (10 μM), H89 (10 μM), Rp-cAMP (50 μM), or dimethyl sulfoxide (DMSO) before initiation of neurite outgrowth by PACAP38 (10 nM), and the percentages of neurite-bearing cells were analyzed on days 3 and 7 as described above."] (Methods).

Macdonald et al. tested the recipient species directly [source: PMID:16339032 "To confirm that PACAP38 induces an Src-dependent potentiation of synaptic currents, we also examined spontaneous mEPSCs recorded in cultured mouse hippocampal neurons."] (Results). PACAP38 enhanced NMDA-receptor currents [source: PMID:16339032 "PACAP enhanced the NMDAR component of mEPSCs by 45 ± 16% (n = 6) (Fig. 6 E)."] (Figure 6E), and a Src-selective peptide blocked the response [source: PMID:16339032 "Inclusion of the selective Src kinase peptide inhibitor Src(40-58) in the patch pipette completely blocked the modulatory effect of PACAP38 (fractional change, 2 ± 13%; n = 6) (Fig. 6 E)."] (Figure 6E). GO:0007218 captures the process common to these two studies. The mouse current measurement leaves Rin’s role in that preparation open.
