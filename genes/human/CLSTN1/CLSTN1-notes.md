# CLSTN1 notes

## 2026-12-04

- Seeded with `just fetch-gene human CLSTN1`; the GOA file has 27 data rows and is not header-only.
- `just deep-research-falcon human CLSTN1 --fallback perplexity-lite` could not create a provider report because the Falcon and Perplexity providers were unavailable in this runtime. This review uses the cached UniProt flat file, GOA, PANTHER/PAINT data, and cached PMIDs.
- PTHR14139 places five IBAs at the calsyntenin root PTN001020450. Cell surface, postsynaptic density membrane, cell-cell adhesion mediator activity, and positive regulation of synapse assembly fit the human CLSTN1, CLSTN2, and CLSTN3 branches; homophilic cell-cell adhesion does not, because the direct calsyntenin family assays in PMID:24613359 found no homo- or heterophilic calsyntenin adhesion.
- CLSTN1-specific rows from the cached abstracts support the kinesin-light-chain and APBA2/X11-like interactions. The original amyloid-beta-binding row from PMID:17332754 is left `UNDECIDED` because the abstract supports APP-containing vesicle transport but does not show direct amyloid-beta peptide binding.
- No cached production GO-CAM references CLSTN1, CLSTN2, or CLSTN3. The existing `neurexin_transsynaptic_adhesion` module deliberately models neurexin with neuroligin/LRRTM/cerebellin partners and lists calsyntenins as out of scope, so this family PR does not edit a ModuleReview.
