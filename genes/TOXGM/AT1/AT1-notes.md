# AT1 evidence notes

AT1 is the reviewed symbol for the ME49 locus TGME49_215940 (A0A125YUW9). The accession maps to the acetyl-CoA transporter 1 subfamily PTHR12778:SF9 and InterPro IPR024371. The gene folder includes the original QuickGO export and machine-retrieved UniProt fields. The TSV contains the location and similarity statements used in the review. [UniProt record](https://www.uniprot.org/uniprotkb/A0A125YUW9/entry) · [UniProt TSV query](https://rest.uniprot.org/uniprotkb/stream?query=accession%3AA0A125YUW9&format=tsv&fields=accession,id,gene_names,protein_name,cc_subcellular_location,cc_similarity,xref_panther,xref_interpro) · [IPR024371](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR024371/)

## Localization and transport evidence

Qin et al. report TgAT1 overlap with SERCA by confocal microscopy in Figure 1e. Apparent proximity to other organelles in lower-resolution images does not establish residence there. Figure 1a predicts nine membrane spans; together with the localization result this supports an integral ER membrane protein. Their lipid measurements report a metabolic consequence. They do not measure TgAT1-mediated acetyl-CoA flux or establish an independent fatty acid synthesis activity. The gene review assigns transport by homology, with ER import as the predicted direction. [Qin et al., Results 2.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11557232/#s2-1)

Jonas et al. tested the mammalian protein. Reconstitution demonstrated acetyl-CoA transport, providing a biochemical anchor for the specific SLC33A assignment. The broader IPR004752 signature also includes AmpG permeases and by itself does not specify the substrate. [Jonas et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2939804/) · [IPR004752](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR004752/)

## PAINT coverage

All four ME49 GOA rows are electronic. In the PTHR12778 PAINT snapshot, eukaryotic node PTN000299691 carries the ER membrane, acetyl-CoA transporter activity and acetyl-CoA transport terms, each seeded by human O00400. The family also has a broader node with generic membrane and transporter terms. Candidate PAINT request: check whether a future ME49 leaf falls below PTN000299691 before transferring its specific terms. The current strain export has no IBA and the taxon diagnostic found no reference leaf. [Family assertions](../../../interpro/panther/PTHR12778/PTHR12778-paint.tsv) · [ME49 taxon diagnostic](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)
