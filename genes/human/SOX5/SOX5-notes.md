# SOX5 review notes

Manual SOXD review for PTHR45789. Automated deep research through the Perplexity
recipe was unavailable in this checkout, so the review uses the fetched GOA rows,
the cached SOX5 UniProt record, cached publication abstracts, the PTHR45789 member
inventory, and existing SOX-family reviews.

Key evidence:

- Human SOX5 is a SOXD HMG-box transcription factor. UniProt summarizes the
  conserved chondrogenic role as SOX5/SOX6 cooperation with SOX9 at active
  cartilage enhancers: "SOX5 and SOX6 cooperatively bind with SOX9 on active
  enhancers and super-enhancers associated with cartilage-specific genes".
- PMID:21262861 directly links human SOX5 and SOX6 to SHOX in chondrogenic
  enhancer regulation: "Co-immunoprecipitation assays confirmed the existence
  of the SHOX-SOX5 and SHOX-SOX6 interactions in human cells" and "SHOX
  cooperates with SOX5/SOX6 and SOX9 in the activation of the upstream Agc1
  enhancer".
- PMID:21401405 assayed SOX5/SOX6/SOX9 as a trio in human MSC pellet cultures:
  "GAG level significantly increased 7-fold in MSCs co-transfected with SOX
  trio" and "SOX trio co-transfection significantly increased COL2A1 gene and
  protein and decreased COL10A1 protein in MSCs." The trio assay supports the
  chondrogenic direction but not SOX5-only or SOX6-only TGF-beta response rows.
- PMID:26525805 is a mouse spinal-cord paper. Its abstract says "Sox13 can bind
  to the same sites in myelin gene promoters as Sox5 and Sox6 in vitro" and
  that Sox13 functionally overlaps with Sox5/Sox6 in oligodendrocyte
  development, so it supports SOXD cis-regulatory DNA binding but only a
  transferred oligodendroglial process for human SOX5.
- PMID:23946438 demonstrates a C. elegans EGL-13 role in Q-neuroblast lineage
  progression. EGL-13 belongs to the distant PTHR45789:SF2 branch, so this is
  not enough to transfer asymmetric neuroblast division to human SOX5.

Row-level decisions:

- Keep sequence-specific Pol II DNA-binding and DNA-binding transcription-factor
  molecular functions as the core SOX5 activities.
- Remove bare GO:0005515 rows under the generic protein-binding policy; the SHOX
  interaction remains in the evidence and core-function rationale.
- Remove cartilage condensation because SOX5/SOX6 act after precartilaginous
  condensation.
- Treat broad DNA-binding, DNA-binding TF, cartilage-development regulation, and
  RNA Pol II transcription-process rows as true-but-too-general or
  over-annotated relative to the supported chondrocyte-differentiation activity.
