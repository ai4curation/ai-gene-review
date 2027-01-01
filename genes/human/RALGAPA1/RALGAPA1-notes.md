# RALGAPA1 manual review notes

Deep research was not run separately for this compact side of PTHR10063; review decisions use the RALGAPA1 GOA rows, the UniProt record, the Panther family slice, and the primary literature fetched with the family.

- PMID:19520869 identified the RalGAP1 and RalGAP2 heterodimers and showed that recombinant RalGAP1 accelerates RalA GTP hydrolysis by 280,000-fold in a beta-subunit-dependent assay. The GAP activity rows are therefore kept as the core RALGAPA1 function.
- The initial review deferred the PAINT and InterPro process rows. The decision below records their current MARK_AS_OVER_ANNOTATED actions and the alpha-1-specific experimental evidence.
- UniProt records cytoplasmic and nuclear localization by similarity, with the nucleus dependent on TCF3/E12 association. Both locations were retained; only the cytoplasmic site is core to Ral GAP signaling.
- The MAF1b IPI row from PMID:38141762 is a real Toxoplasma effector interaction with the RALGAPA1 GAP domain, but it is a generic `GO:0005515` row and does not add an informative host molecular function.

## Small-GTPase decision follow-up

The local decision resolves both family-level BP rows left open in #7541. On the GO:0007264 PAINT row, human RALGAPA1 sits within the seed clade, but its nearest seed is mouse Ralgapa2 (A3KGS3, subfamily SF2). The mouse alpha-1 ortholog supplying the muscle evidence is Q6GYP7 (SF3, the human alpha-1 subfamily). The GO:0051056 InterPro mappings establish the GAP mechanism. Neither propagated source supplies the muscle process. [Project decision](../../../projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION.md#decision) · [Mouse Ralgapa1](https://www.uniprot.org/uniprotkb/Q6GYP7/entry)

- Chen et al. measured increased surface GLUT4 and CD36 in insulin-stimulated Ralgapa1-knockout mouse muscle (Fig. 5C,F), alongside increased uptake of glucose and long-chain fatty acids. The RalA and catalytic-mutant experiments connect GAP activity to transporter trafficking (Fig. 3F,I). The existing ISS GAP row records RALA as input based on the porcine donor study (PMID:19520869). The PAINT GAP activity row carries the paired RALA input and muscle-process extensions as curator inferences from mouse Q6GYP7. The RALA core entry records that pairing. A separate biochemical entry records RALB as a substrate of recombinant human RalGAP1 (PMID:19520869, Fig. 2B). The ISO BP proposal records the signed process directly with mouse Q6GYP7 as donor. [PMID:30989113](https://pubmed.ncbi.nlm.nih.gov/30989113/)
- Wagner et al. found increased RalA activity and increased surface levels of raft components in detached RALGAPA1-deficient human fibroblasts. This establishes human RalA dysregulation. The surface measurement alone cannot distinguish altered internalization from altered delivery. The transporter-specific evidence comes from muscle. [PMID:32004447](https://pubmed.ncbi.nlm.nih.gov/32004447/)
