# DTD2 / ATD review notes

Deep research generation failed for DTD2 because the local command reported only
the unavailable `claude_code` provider. This manual note is based on the cached
UniProt entry, GOA rows, the PANTHER/PAINT slice, and the full-text ATD primary
paper.

## Primary ATD evidence

PMID:29410408 is the key primary report for DTD2/ATD. It renamed the "probable
DTD2" proteins as Animalia-specific tRNA deacylases because they are distinct
from archaeal DTD2, separated ATD and canonical DTD/DTD1 sequences
phylogenetically, solved the mouse ATD homodimer structure, and showed that the
DTD-like cross-subunit selector is Gly-transPro rather than Gly-cisPro.

The best direct human row is GO:0106105 Ala-tRNA(Thr) deacylase activity. The
paper tested human HsATD, chicken GgATD and zebrafish DrATD and observed that
"all these ATDs can act on L-Ala-tRNAThr(G4.U69) more efficiently than on
L-Thr-tRNAThr(G4.U69)" [PMID:29410408]. That supports both the MF and
GO:0106074 translational-fidelity process row.

The D-tyrosyl-tRNA(Tyr) and glycine panels were performed with mouse ATD. Mouse
and human DTD2 are close SF1 orthologs in the PANTHER tree, so D-tyrosyl
activity is acceptable by PAINT and by UniProt's mouse-to-human similarity
transfer. The mouse experiment directly showed D-Tyr-tRNA(Tyr) activity.

The Gly-tRNA(Ala) rows are weaker. PMID:29410408 says mouse ATD "also
deacylates Gly-tRNAGly" and the methods describe glycylation of tRNA(Gly), not
of tRNA(Ala). UniProt's human DTD2 FUNCTION line treats Gly-tRNA(Ala)
hydrolysis as "By similarity", yet the CATALYTIC ACTIVITY line for the exact
RHEA:53744 reaction cites PMID:29410408 as experimental evidence. The exact
GO:0106026 substrate should stay MARK_AS_OVER_ANNOTATED until a direct ATD
Gly-tRNA(Ala) assay is identified.

## PAINT

The PTHR10472 PAINT slice has three PTN000049487 root IBD rows:

- GO:0051500 D-tyrosyl-tRNA(Tyr) deacylase activity: sound at the root; seeds
  span DTD1/SF5 and mouse DTD2/SF1.
- GO:0006399 tRNA metabolic process: sound but broad; for human DTD2, the more
  specific GO:0106074 row is available.
- GO:0005737 cytoplasm: unresolved. All direct seeds sit under the eukaryotic
  PTN000049488 branch, while the PAINT row is placed one node higher at the
  LUCA root and has no bacterial seed.

## Scope

DTD2/ATD does not form a multi-protein module, and no GO-CAM focused on this
single proofreading reaction appears in the local index. The L-Ala-tRNA(Thr)
correction is therefore captured as a core function rather than as a module or a
GO-CAM review.
