# XAC1 manual deep-research fallback

Automated deep research was unavailable for XAC1 on 2026-12-05: the Falcon command could not run from the sparse checkout, and the configured fallback provider was unavailable. I therefore synthesized the cached PMID records, the UniProt Q57Y88 flat file, the accessible 2016 and 2020 primary-paper full texts, and the live TrypTag record manually.

## Functional synthesis

XAC1 is a short kinetoplastid protein encoded at Tb927.7.2780. The UniProt record carries a single Pfam entry, PF28133, for the XAC1 family, and no PANTHER cross-reference. The 2020 biochemical study named the protein eXpression ACtivator 1 after the Tb927.7.2780 product emerged from earlier tethering screens as a strong post-transcriptional expression activator.

The earliest GOA process annotation comes from the Lueong et al. 2016 mRNA-fate screen. In that study, ORFs or ORF fragments were tethered to reporter RNAs; Tb927.7.2780 appeared in Table 1 among proteins that increased BLA reporter resistance. This supports a post-transcriptional regulatory effect, but by itself did not establish the physical complex or direct mechanism.

Melo do Nascimento et al. 2020 supplied the complex-level interpretation. The paper showed that XAC1 associates with PBP1 and LSM12 in at least two alternative complexes: one with MKT1, and one with MKT1L. Bloodstream-form tandem affinity purification of XAC1 recovered MKT1, LSM12, PBP1, PABP2, and MKT1L as the strongest partners, and reciprocal V5-tag purifications in procyclic forms recovered XAC1 with both MKT1 and MKT1L. The MKT1-containing branch associated with multiple RNA-binding proteins and mRNAs and with the EIF4E6-EIF4G5 initiation complex, whereas the MKT1L branch had no clear RNA-binding-protein or mRNA association. XAC1 itself was not recovered in the mRNP proteome, so there is no direct evidence that it binds mRNA independently.

The same 2020 paper also established functional importance: RNAi against V5-tagged XAC1 in bloodstream-form parasites depleted the protein rapidly and stopped population growth. XAC1 is therefore an essential component of cytoplasmic post-transcriptional regulatory complexes, but the direct molecular activity or binding surface that it contributes remains unknown. The best current GO process is the broad `GO:0010608` post-transcriptional regulation of gene expression; no molecular-function term is justified.

## Localization

UniProt curates XAC1 as cytoplasmic from Melo do Nascimento et al. 2020. TrypTag independently supports a cytoplasmic procyclic-form localization: the live Tb927.7.2780 record reports a failed N-terminal tagging attempt and a successful C-terminal tag with five cytoplasm, patchy fields. No source resolves the signal to a GO child of cytoplasm such as cytosol or a named RNA granule.
