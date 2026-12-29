# CENPP evidence notes

Human CENP-P is part of the inner kinetochore. Foltz and colleagues recovered CENP-P among the nucleosome-distal proteins assembled on the CENP-A-associated network (PMID:16622419). Live-cell experiments resolved a stepwise assembly mechanism. CENP-O/P heterodimers and individual subunits are recruited to the kinetochore, and the assembled material exchanges slowly with a free nucleoplasmic pool (PMID:23028590). Reconstitution assigned a distinct microtubule-binding surface to the amino-terminal tail of CENP-Q (PMID:30174292). That result supports a division of labor between the docking subunits and the tubulin contact. CENP-P has no demonstrated tubulin-binding or centromeric DNA-binding activity in these experiments.

The InterPro family description cites incorporation of the distal subunits into the network. This establishes inner-kinetochore assembly on existing centromeric chromatin. It does not establish that human CENP-P deposits new CENP-A. Okada and colleagues reported impaired deposition in a subset of knockout mutants (PMID:16622420). The reviewed human entry describes the proposed role of CENP-P itself as tentative.

## Compartment evidence

All 19 Reactome events were checked against their input/output complexes, event compartments and participant reference entities. Q6IPU0 occurs in every participant list. The four nucleoplasmic events agree with imaging and with the measured nucleoplasmic pool. The other 15 use cytosol for a mitotic reaction, a kinetochore complex or both. In several cohesin events the CENPP-containing entity is explicitly centromeric. A cytosolic event compartment does not establish free soluble CENP-P or a second site of CENP-P action. The row-level decisions retain the event and particle identities. HPA also describes a nucleolar signal; a functional nucleolar role has not been established.

## Source trail

The adjacent source-observations file records HPA localization, the Reactome queries and entity identifiers, the InterPro entry and the human 7PKN entity list. The deposited structure is used for subunit identity. The biochemical and imaging claims derive independently from the primary studies cited above.

The reconstitution study provides a subunit-specific molecular-function test. Substituting glycine at CENP-P Phe116 strongly impaired binding of the isolated dimer to the CCAN acceptor without appreciably destabilizing the dimer. Wild-type CENP-P rescued chromosome alignment after depletion and the mutant failed to do so (PMID:30174292, Figure 2E–F and Figure S3G–H). The functional molecular annotation is kinetochore binding. The complementary microtubule contact belongs to CENP-Q.

## Candidate terms and comparative annotations

The production GO-CAM index contains no Q6IPU0 annoton. CENP-O (Q9BU64) is the dimer partner; CENP-Q (Q7L2Z9) carries the microtubule-binding site.

GO:0043515 is a descendant of GO:0005488. Exact human QuickGO counts for CENP-P, CENP-O and CENP-Q respectively: 0, 0, 0.

GO:0051382 is a descendant of GO:0022607. Exact human QuickGO counts for CENP-P, CENP-O and CENP-Q respectively: 0, 1, 0.

GO:0051310 is a descendant of GO:0007059. Exact human QuickGO counts for CENP-P, CENP-O and CENP-Q respectively: 0, 0, 2.

## Expanded kinetochore binding comparison

Exact human GO:0043515 annotations were absent for SPC24 and SPC25. CENPH had three, including an IDA from PMID:11092768. QuickGO was queried on 2026-12-22 with taxonId=9606, goId=GO:0043515 and goUsage=exact. Reviewed human accessions came from UniProt gene_exact.

- CENPP (Q6IPU0): 0
- CENPO (Q9BU64): 0
- CENPQ (Q7L2Z9): 0
- SPC24 (Q8NBT2): 0
- SPC25 (Q9HBM1): 0
- NDC80 (O14777): 0
- CENPC (Q03188): 0
- CENPH (Q9H3R5): 3
- CENPK (Q9BS16): 0
- CENPN (Q96H22): 0
- CLASP1 (Q7Z460): 2

CENP-H supplies an inner-kinetochore annotation precedent. The SPC24/SPC25 analogy concerns RWD-mediated recruitment. Neither comparator demonstrates the CENP-P contact. That assignment rests on the isolated CENP-P F116G docking experiment. The parent binding term alone does not distinguish the CCAN acceptor from the microtubule-binding surface on CENP-Q. This review used primary papers and the listed database records. No provider deep-research report was generated.

PubMed identifies PMID:11092768 as the Sugata et al. study of human CENP-H at active centromere–kinetochore complexes. The QuickGO record supplies the annotation precedent. The experimental evidence for human CENP-P comes from PMID:30174292.
