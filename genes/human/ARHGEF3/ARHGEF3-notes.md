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
- **Family-level processes:** Under option C, the RhoGEF64C-seeded PAINT row, the ARBA rule and the Reactome cycle projection are over-annotated. Their switch information is preserved in the GEF activity and its substrates. The cloning-paper TAS also overstates the evidence. Thiesen et al. identified a NET1-related RhoGEF by cloning, expression analysis and chromosomal mapping. [Thiesen et al., full text](https://uol.de/f/6/dept/neuro/ag/neurogen/download/Thiesen_-_BBRC_2000.pdf)
- **Non-core:** The InterPro intracellular signaling row and the five cytosol rows. Cytoplasm is TOO_GENERAL beside the documented cytosol location.
- **NEW:** protein kinase inhibitor activity (IDA) and negative regulation of TORC2 signaling (IDA), both from PMID:24043828.
- Review round (PR #4167):
  - NEW kinase-inhibitor term changed to GO:0030291 (Ser/Thr kinase inhibitor). Comparator: DEPTOR (Q8TB45) carries GO:0030291 by IDA and IBA (QuickGO, 2026-10-04).
  - Cytosol and cytoplasm changed to KEEP_AS_NON_CORE. UniProt's cytoplasm is by similarity only, and U937 cells show mainly nuclear ARHGEF3 that moves to the cytoplasm on HDACi [PMID:25494542].
  - RHOA and RHOB are recorded as substrates in core_functions. A NEW IDA GO:0005085 row could not be added, because validation rejects NEW for a term already present in GOA.
  - Declined, not annotated:
    - Muscle regeneration/autophagy [PMID:33406419]: a knockout phenotype downstream of RhoA; erratum not checked.
    - Transferrin uptake [PMID:21715309]: zebrafish and K562 knockdown, an indirect phenotype.
    - ACLY stabilization [PMID:36241648]: single study, GEF-independent.

## Reactome compartment evidence

The event participant lists and their set membership records were checked on 2026-12-14. Each set lists human ARHGEF3 (UniProt Q9NR81) as a member. These are curated model assignments. The U937-cell immunofluorescence study resolves nuclear and cytoplasmic staining. [PMID:25494542](https://pubmed.ncbi.nlm.nih.gov/25494542/)

- R-HSA-205039 uses GEFs [cytosol] (R-HSA-194849), whose members include ARHGEF3 [cytosol] (R-HSA-2976629). [Event participants](https://reactome.org/ContentService/data/participants/R-HSA-205039) · [Set membership](https://reactome.org/ContentService/data/query/R-HSA-194849)

- R-HSA-419166 uses GEFs [cytosol] (R-HSA-194849), whose members include ARHGEF3 [cytosol] (R-HSA-2976629). [Event participants](https://reactome.org/ContentService/data/participants/R-HSA-419166) · [Set membership](https://reactome.org/ContentService/data/query/R-HSA-194849)

- R-HSA-8980691 uses RHOA GEFs [cytosol] (R-HSA-8980694), whose members include ARHGEF3 [cytosol] (R-HSA-2976629). [Event participants](https://reactome.org/ContentService/data/participants/R-HSA-8980691) · [Set membership](https://reactome.org/ContentService/data/query/R-HSA-8980694)

- R-HSA-9013023 uses RHOB GEFs [cytosol] (R-HSA-9013035), whose members include ARHGEF3 [cytosol] (R-HSA-2976629). [Event participants](https://reactome.org/ContentService/data/participants/R-HSA-9013023) · [Set membership](https://reactome.org/ContentService/data/query/R-HSA-9013035)
