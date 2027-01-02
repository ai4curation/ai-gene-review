# Human MESD

MESD is a soluble ER chaperone involved in maturation of low-density lipoprotein receptor family proteins. Work on fly Boca identifies the paired β-propeller and EGF repeat as a folding unit. Human disease-associated variants distinguish the retention of the chaperone in the ER from its ability to assist folding of LRP5. Patient fibroblast and biochemical work also identifies type I procollagen as a client. The human Swiss-Prot entry Q14696 has a signal peptide at residues 1–33 and an ER-retention motif at residues 231–234. [Boca and the receptor folding module](https://pubmed.ncbi.nlm.nih.gov/15014448/) · [Human MESD and LRP5](https://pubmed.ncbi.nlm.nih.gov/31564437/) · [Procollagen and ER residence](https://pubmed.ncbi.nlm.nih.gov/36526215/) · [Swiss-Prot](https://www.uniprot.org/uniprotkb/Q14696/entry)

The Human Protein Atlas lists endoplasmic reticulum as the main location and cytosol and nuclear bodies as additional locations. Its overall immunofluorescence reliability is Supported. The extra locations do not establish where MESD chaperones receptor ectodomains. [HPA record ENSG00000117899](https://www.proteinatlas.org/ENSG00000117899.json)

## Tracing the mouse evidence

The mouse donor paper compares Mest and Mesd side by side in transfected cells. Figure 2B shows increased mature LRP6 with ectopic Mesd and a decrease with Mest. Figure 4C confirms that Mest reverses the increase produced by Mesd. QuickGO has separate mouse IDA rows for Mest and Mesd on GO:0010561 from the same PMID. The human electronic annotation transfers this negative regulation term from mouse Mesd Q9ERE7. The matched comparison in the paper supports a source query specific to the Mesd row. [Original Figures 2 and 4](https://doi.org/10.1042/BJ20101512) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/21375506/)

The phagocytosis study supplied extracellular Mesd to retinal pigment epithelial cells and measured uptake of photoreceptor outer segments. The LRP6 surface-binding study tested binding of exogenous Mesd to an already mature receptor. A separate myotube study links intracellular Lrp4 maturation to downstream postsynaptic receptor clustering. Each experiment concerns a different protein pool or a different cellular consequence. [Retinal pigment epithelial uptake](https://pubmed.ncbi.nlm.nih.gov/27184668/) · [Surface LRP6](https://pubmed.ncbi.nlm.nih.gov/16263759/) · [Lrp4 maturation in myotubes](https://pubmed.ncbi.nlm.nih.gov/24140340/)

## Interactions and phylogeny

All 63 partner-specific GOA records from the human binary interactome and both records from the neurodegeneration interactome have matching unnegated IntAct records for MESD Q14696, the original partner and the original PMID. The assays establish physical interactions under the screen conditions. Their individual partners must be retained when assessing the informative value of the protein binding annotation. [Human reference interactome](https://pubmed.ncbi.nlm.nih.gov/32296183/) · [Neurodegeneration interactome](https://pubmed.ncbi.nlm.nih.gov/32814053/)

The 33-leaf PTHR17600 tree has one PAINT gain in the release snapshot. The LDL receptor binding gain is at the Amniota node PTN000426587. Its mouse donor MGI:1891421 and human MESD are SF2 orthologs. Fly Boca provides independent evidence for a deeper chaperone function. Whether a protein binds an LDL-receptor-family ectodomain and whether that particular receptor binds LDL particles are distinct questions for interpreting GO:0050750. [Mouse donor experiment](https://pubmed.ncbi.nlm.nih.gov/16263759/) · [Boca/Mesd structural study](https://pubmed.ncbi.nlm.nih.gov/21397184/)

HPA039414 detects MESD in nuclear bodies in A-431, U-251MG and U2OS cells. HPA041721 gives cytosolic staining in A-431 and U-251MG cells. Both antibodies give an ER pattern in U2OS cells. The atlas classifies all three locations as supported and the ER as the main location. [Human Protein Atlas, antibody and cell-line results](https://www.proteinatlas.org/ENSG00000117899-MESD/subcellular)

Human MESD has a cleavable signal peptide at residues 1–33 and a C-terminal ER retrieval motif at residues 231–234. Wild-type MESD is retained when expressed in human cells, whereas loss of the C-terminal motif permits secretion. Together with folding of secretory-pathway ectodomains, these observations place its chaperone activity in the ER lumen. [Human retention experiment](https://pubmed.ncbi.nlm.nih.gov/31564437/) · [Human LRP6 maturation](https://pubmed.ncbi.nlm.nih.gov/17488095/)

LRP6 can bind lipid-associated apoB and participate in LDL uptake. Its effect on uptake includes cooperation with LDLR. The mature-receptor binding experiment with Mesd identifies LRP5 and LRP6 specifically. Binding to one of these receptors does not establish binding to all LDL receptor family members or to the LDL particle itself. [LRP6 ligand binding](https://pubmed.ncbi.nlm.nih.gov/18948618/) · [LDLR-dependent uptake](https://pubmed.ncbi.nlm.nih.gov/22128165/) · [Mesd binding to LRP6](https://pubmed.ncbi.nlm.nih.gov/16263759/)

The direct pro-α1(I) chaperone experiment assessed aggregation of a recombinant fragment in solution. Separately, the proband fibroblasts accumulated type I collagen and showed reduced secretion. [Collagen assays](https://pubmed.ncbi.nlm.nih.gov/36526215/)

The [human HPA XML record](https://www.proteinatlas.org/ENSG00000117899.xml) lists the individual ICC/IF subassays for HPA039414 and HPA041721 as uncertain. The overall atlas release calls the grouped localization Supported. The accompanying TSV transcribes the seven human antibody, cell-line and location combinations. Both antibodies localize MESD to the ER in U2OS.

## Binary interaction records

The PSICQUIC IntAct queries used `identifier:Q14696 AND pubid:32296183` and `identifier:Q14696 AND pubid:32814053`, requested MITAB 2.7, and matched each nonnegative record to its partner accession and publication. The interaction IDs below refer to the experimental pairs.

- IntAct EBI-24720233 (IM-25472-152205) records MESD Q14696 with A0A0B4J1Y2 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24720233)
- IntAct EBI-24763339 (IM-25472-156004) records MESD Q14696 with A0A1B0GUV7 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24763339)
- IntAct EBI-24767772 (IM-25472-156395) records MESD Q14696 with C9JCN9 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24767772)
- IntAct EBI-24642622 (IM-25472-145340) records MESD Q14696 with O15481 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24642622)
- IntAct EBI-24772425 (IM-25472-156806) records MESD Q14696 with O95363 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24772425)
- IntAct EBI-24772008 (IM-25472-156769) records MESD Q14696 with P05019-2 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24772008)
- IntAct EBI-24642725 (IM-25472-145349) records MESD Q14696 with P07951-2 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24642725)
- IntAct EBI-24694810 (IM-25472-149957) records MESD Q14696 with P08123 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24694810)
- IntAct EBI-24790207 (IM-25472-158379) records MESD Q14696 with P08582-2 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24790207)
- IntAct EBI-24690145 (IM-25472-149544) records MESD Q14696 with P0C5Z0 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24690145)
- IntAct EBI-24744616 (IM-25472-154353) records MESD Q14696 with P12319 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24744616)
- IntAct EBI-24790141 (IM-25472-158373) records MESD Q14696 with P19971 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24790141)
- IntAct EBI-25283319 (IM-25472-161777) records MESD Q14696 with P20674 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-25283319)
- IntAct EBI-25287742 (IM-25472-162166) records MESD Q14696 with P26196 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-25287742)
- IntAct EBI-24650617 (IM-25472-146047) records MESD Q14696 with P31749 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24650617)
- IntAct EBI-25267001 (IM-25472-160337) records MESD Q14696 with P47897 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-25267001)
- IntAct EBI-24761711 (IM-25472-155861) records MESD Q14696 with P55040 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24761711)
- IntAct EBI-24726095 (IM-25472-152722) records MESD Q14696 with P57059 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24726095)
- IntAct EBI-25286286 (IM-25472-162038) records MESD Q14696 with Q03692 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-25286286)
- IntAct EBI-24795759 (IM-25472-158870) records MESD Q14696 with Q08AG5 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24795759)
- IntAct EBI-24724875 (IM-25472-152615) records MESD Q14696 with Q12824-2 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24724875)
- IntAct EBI-24786318 (IM-25472-158036) records MESD Q14696 with Q17R98 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24786318)
- IntAct EBI-24678443 (IM-25472-148509) records MESD Q14696 with Q53H80 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24678443)
- IntAct EBI-24805954 (IM-25472-159769) records MESD Q14696 with Q5T1N1-2 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24805954)
- IntAct EBI-24741598 (IM-25472-154088) records MESD Q14696 with Q5T7P2 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24741598)
- IntAct EBI-25278735 (IM-25472-161373) records MESD Q14696 with Q5W5X9-3 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-25278735)
- IntAct EBI-24791202 (IM-25472-158466) records MESD Q14696 with Q6DHV7-2 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24791202)
- IntAct EBI-24763558 (IM-25472-156023) records MESD Q14696 with Q6IN84 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24763558)
- IntAct EBI-24782952 (IM-25472-157738) records MESD Q14696 with Q6P1K2 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24782952)
- IntAct EBI-24790509 (IM-25472-158405) records MESD Q14696 with Q6ZR52-3 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24790509)
- IntAct EBI-25278867 (IM-25472-161385) records MESD Q14696 with Q7Z5G4 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-25278867)
- IntAct EBI-24752717 (IM-25472-155068) records MESD Q14696 with Q86UT8 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24752717)
- IntAct EBI-24733084 (IM-25472-153339) records MESD Q14696 with Q86X02 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24733084)
- IntAct EBI-24802846 (IM-25472-159495) records MESD Q14696 with Q8IYK2 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24802846)
- IntAct EBI-24753874 (IM-25472-155169) records MESD Q14696 with Q8IZ69 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24753874)
- IntAct EBI-24653192 (IM-25472-146275) records MESD Q14696 with Q8N6N7 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24653192)
- IntAct EBI-24641514 (IM-25472-145242) records MESD Q14696 with Q8NE31 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24641514)
- IntAct EBI-24724897 (IM-25472-152617) records MESD Q14696 with Q8WUF8 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24724897)
- IntAct EBI-24779464 (IM-25472-157430) records MESD Q14696 with Q92600-3 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24779464)
- IntAct EBI-24780751 (IM-25472-157543) records MESD Q14696 with Q92917 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24780751)
- IntAct EBI-24791735 (IM-25472-158513) records MESD Q14696 with Q92989 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24791735)
- IntAct EBI-24793560 (IM-25472-158676) records MESD Q14696 with Q969Y2 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24793560)
- IntAct EBI-24725267 (IM-25472-152649) records MESD Q14696 with Q96A05 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24725267)
- IntAct EBI-24764385 (IM-25472-156096) records MESD Q14696 with Q96BP2 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24764385)
- IntAct EBI-24800668 (IM-25472-159304) records MESD Q14696 with Q96FH0 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24800668)
- IntAct EBI-24799186 (IM-25472-159174) records MESD Q14696 with Q96I36 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24799186)
- IntAct EBI-24777513 (IM-25472-157258) records MESD Q14696 with Q9BQ50 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24777513)
- IntAct EBI-24671960 (IM-25472-147936) records MESD Q14696 with Q9BXU0 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24671960)
- IntAct EBI-24760582 (IM-25472-155762) records MESD Q14696 with Q9GZQ8 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24760582)
- IntAct EBI-24695524 (IM-25472-150020) records MESD Q14696 with Q9H0I2 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24695524)
- IntAct EBI-24713339 (IM-25472-151595) records MESD Q14696 with Q9H221 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24713339)
- IntAct EBI-24701176 (IM-25472-150519) records MESD Q14696 with Q9H3R5 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24701176)
- IntAct EBI-24691662 (IM-25472-149679) records MESD Q14696 with Q9H7Z3 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24691662)
- IntAct EBI-24754726 (IM-25472-155245) records MESD Q14696 with Q9HAS0 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24754726)
- IntAct EBI-24802686 (IM-25472-159481) records MESD Q14696 with Q9HBH9-2 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24802686)
- IntAct EBI-24800814 (IM-25472-159317) records MESD Q14696 with Q9HBI6 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24800814)
- IntAct EBI-24647570 (IM-25472-145777) records MESD Q14696 with Q9NTM9 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24647570)
- IntAct EBI-24752947 (IM-25472-155088) records MESD Q14696 with Q9NX38 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24752947)
- IntAct EBI-25269348 (IM-25472-160547) records MESD Q14696 with Q9NXL9-3 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-25269348)
- IntAct EBI-24644516 (IM-25472-145507) records MESD Q14696 with Q9P2K3-2 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24644516)
- IntAct EBI-24711080 (IM-25472-151394) records MESD Q14696 with Q9UBL3 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24711080)
- IntAct EBI-25278790 (IM-25472-161378) records MESD Q14696 with Q9UMX0 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-25278790)
- IntAct EBI-24693790 (IM-25472-149867) records MESD Q14696 with Q9Y6Y9 by validated two hybrid in PMID:32296183. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-24693790)
- IntAct EBI-26214303 (IM-28217-10927) records MESD Q14696 with O14901 by validated two hybrid in PMID:32814053. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-26214303)
- IntAct EBI-26213005 (IM-28217-22821) records MESD Q14696 with P46379-2 by validated two hybrid in PMID:32814053. [Interaction](https://www.ebi.ac.uk/intact/interaction/EBI-26213005)
