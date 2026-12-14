# ARHGEF3 (XPLN) notes

## Biology
- XPLN is a GEF for RhoA/RhoB, not RhoC (RhoC I43 confers the selectivity), RhoG, Rac1 or Cdc42; it drives ROCK-dependent stress fibres [PMID:12221096].
- An endogenous mTORC2 inhibitor [PMID:24043828]:
  - Purified XPLN inhibits mTORC2 kinase toward Akt; the N-terminal 125 aa are necessary and sufficient; the effect is GEF-independent.
  - XPLN restrains myoblast differentiation.
  - DEPTOR is the comparator and carries GO:0004860 IDA and GO:1903940.
- Transferrin uptake in erythroid cells [PMID:21715309].
- Knockout mice: muscle regeneration via autophagy, GEF-dependent [PMID:33406419].

## GOA calls
- **Protein binding (15 rows, all Y2H screens) → REMOVE.** Partners: TRIM27, TRIM23, CEP70, HSF2BP, TERF1, DDIT4L, PBX4, PICK1.
- **GEF activity:** The two Reactome exchange reactions identify RHOA and RHOB as separate inputs. The core function connects exchange to positive regulation of stress fiber assembly (GO:0051496). The cell assay measured the response to XPLN expression and did not resolve the contribution of each GTPase independently. [PMID:12221096](https://pubmed.ncbi.nlm.nih.gov/12221096/)
- **Family-level processes:** Under option C, the RhoGEF64C-seeded PAINT row, the ARBA rule and the Reactome cycle projection are over-annotated. Their switch information is preserved in the GEF activity and its substrates. The cloning-paper TAS is UNDECIDED: Thiesen et al. measured expression and mapped ARHGEF3, leaving its downstream process unresolved. [Thiesen et al., full text](https://uol.de/f/6/dept/neuro/ag/neurogen/download/Thiesen_-_BBRC_2000.pdf)
- **Non-core:** The general InterPro intracellular signaling row and the reviewed cytosol and cytoplasm rows.
- **NEW:** protein kinase inhibitor activity (IDA) and negative regulation of TORC2 signaling (IDA), both from PMID:24043828.
- Review round (PR #4167):
  - NEW kinase-inhibitor term changed to GO:0030291 (Ser/Thr kinase inhibitor). Comparator: DEPTOR (Q8TB45) carries GO:0030291 by IDA and IBA (QuickGO, 2026-10-04).
  - Cytosol and cytoplasm changed to KEEP_AS_NON_CORE. UniProt's cytoplasm is by similarity only, and U937 cells show mainly nuclear ARHGEF3 that moves to the cytoplasm on HDACi [PMID:25494542].
  - RHOA and RHOB are recorded as substrates in core_functions. A NEW IDA GO:0005085 row could not be added, because validation rejects NEW for a term already present in GOA.
  - Declined, not annotated:
    - Muscle regeneration/autophagy [PMID:33406419]: a knockout phenotype downstream of RhoA; erratum not checked.
    - Transferrin uptake [PMID:21715309]: zebrafish and K562 knockdown, an indirect phenotype.
    - ACLY stabilization [PMID:36241648]: single study, GEF-independent.
