# TSC2 manual review notes

Deep research via Falcon with Perplexity fallback was unavailable for this pass, so this review was built from the GOA rows, the UniProt record, the fetched primary papers, the PTHR10063 Panther family metadata, and the local GO-CAM index.

## Core function

- The direct conserved activity is the TSC2 GAP domain in the TSC-TBC complex. PMID:33436626 resolves the human TSC complex as a 2:2:1 TSC1:TSC2:TBC1D7 assembly with two TSC2 GAP domains and a structural mechanism for Rheb GTP hydrolysis.
- PMID:12906785, PMID:12842888, PMID:22819219, PMID:24529379, and PMID:33436626 all support the same Rheb GAP / mTORC1 inhibition branch. Negative regulation of TOR signaling rows were narrowed to `GO:1904262 negative regulation of TORC1 signaling` where the row or the same Tuberin-specific source supports mTORC1.
- The current spatial model is lysosomal-membrane recruitment of the TSC complex to encounter Rheb and mTORC1, with insulin/AKT signaling dissociating the complex back to the cytosol; PMID:24529379 is the key direct paper.
- TSC2 also has older direct evidence as a Rab5GAP in endocytosis and reported Rap1/Golgi localization. The Rab5/endocytosis branch was kept as non-core. The Golgi rows were treated as over-annotated because the durable consensus and later direct studies localize the TSC complex to cytosol and lysosome/lysosomal membrane, and one later row is explicitly NOT Golgi.

## Propagated and peripheral rows

- Mouse ISS rows for neural tube closure, heart development, proliferation, GLUT trafficking, insulin-receptor feedback, and PI3K/AKT feedback were kept as non-core only where the accessible mouse or human evidence supported the claim.
- The `protein import into nucleus` and `positive chemotaxis` mouse-propagated rows could not be verified from accessible abstracts, so they remain undecided.
- Postsynaptic-density rows from PMID:27898073 were marked over-annotated. The paper is a PSD-enriched proteomics study in human anterior cingulate cortex; it does not show TSC2 activity at the PSD.
- The ParkinsonsUK-UCL `negative regulation of mitophagy` NAS row from PMID:26735435 has the wrong sign and scope: the abstract says EZH2 down-regulates TSC2, activates MTOR, and inhibits autophagy, which points to positive, not negative, autophagy regulation by TSC2.

## Small-GTPase process decision

The GO:0051056 InterPro row left open in PR #7541 is over-annotated under the [local small-GTPase decision](../../../projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION.md#decision). IPR000331 and IPR035974 identify a GAP domain. The substrate and downstream process come from TSC2 experiments. Purified human TSC complex stimulates RHEB GTP hydrolysis. In HEK293A cells, wild-type TSC2 with TSC1 reduced S6K1 Thr389 phosphorylation, and catalytic-helix mutations impaired that effect. The review pairs RHEB with negative regulation of TORC1 signaling on the GAP activity from this study. Its existing GO:1904262 row records the process directly. [Yang et al., Fig. 3k and Supplementary Fig. 1b](https://pubmed.ncbi.nlm.nih.gov/33436626/)
