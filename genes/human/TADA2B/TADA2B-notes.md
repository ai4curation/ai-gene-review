# TADA2B manual notes

Deep-research generation was unavailable for this pass: the Falcon and Perplexity
providers were not installed in the shared runtime. The review therefore used cached
primary literature, the Swiss-Prot record, the Reactome SAGA deubiquitination record,
and the PTHR12374 PAINT slice directly.

TADA2B is ADA2-B, the ADA2 paralog specific to human STAGA/SAGA rather than ATAC.
Barlev et al. identified hADA2beta, showed selective association with TFTC/STAGA, and
showed that ADA2-B can coactivate PAX5-dependent transcription with GCN5 or BRG1.
Wang et al. then separated the two human GCN5/PCAF complex branches by placing
ADA2-B in STAGA and ADA2-A in ATAC.

The STAGA association paper was read conservatively. Its abstract shows that STAGA is a
chromatin-acetylating coactivator and associates with SAP130 and DDB1, but that
physical association is a lead about the complex, not evidence that ADA2-B itself
regulates RNA splicing or DNA repair. Those two NAS rows were therefore marked
over-annotated.

The Reactome `R-HSA-5690080` event explains USP22/SAGA deubiquitination of histone
H2A/H2B, but the local cache does not expose the Reactome nucleoplasm compartment.
The TADA2B nucleoplasm row was kept using the cached AATF/ADA2B human-cell
colocalization evidence plus human SAGA promoter recruitment.
