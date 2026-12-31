# MATN2 primary evidence

Muratoglu and colleagues isolated human MATN2 cDNAs and detected transcripts in human fibroblastic and epithelial cell lines. The precursor contains two von Willebrand factor A-like domains, ten EGF-type modules and a terminal oligomerization module. The human transcript data establish expression and domain architecture. [PMID:11124542](https://pubmed.ncbi.nlm.nih.gov/11124542/)

Piecha and colleagues expressed mouse Matn2 cDNA fragments in 293-EBNA cells and visualized an extracellular filamentous network. This distinguishes the origin of the protein from the cells used to express it. The human sequence study and the mouse biochemical work provide complementary evidence for the matrix role. [PMID:10224097](https://pubmed.ncbi.nlm.nih.gov/10224097/)

Piecha and colleagues measured collagen I binding using recombinant mouse matrilin-2 produced in HEK cells. The same study examined human skin sections for localization of endogenous MATN2, including overlap with collagen IV and fibrillin-containing structures. The human staining and mouse binding measurements are distinct lines of evidence. [PMID:12180907, Results and Figure 4](https://doi.org/10.1042/BJ20021069)

Naba et al., Supplementary Table S1D (D. Omentum_Frac.), rows 5855 and 7058, identifies MATN2/O00339 in Normal_Crude_1 and Normal_Urea-soluble_2 from human omentum. Each identification has one unique peptide. [PMID:28675934](https://doi.org/10.1021/acs.jproteome.7b00191.s002)

Zanivan et al., Supplementary Table S6, row 127, identifies MATN2 in matrix produced by human umbilical vein endothelial cells. The protein group includes O00339 and several isoforms, is marked as a HUVEC matrixome component and has 32 unique peptides. [PMID:23979707](https://www.ebi.ac.uk/biostudies/files/S-EPMC3861710/supp_M113.031344_mcp.M113.031344-9.xlsx)

Naba et al., Additional file 2, sheet B. Matrisome, row 44, lists MATN2 as an ECM glycoprotein. Normal colon from patient 1 sample 1 yielded 22 spectra and 14 unique peptides. [PMID:25037231](https://pmc-oa-opendata.s3.amazonaws.com/PMC4223627.1/1471-2407-14-518-S2.xlsx)

Didangelos et al. list matrilin-2 (MATN2_HUMAN) among the extracellular proteins recovered from human aortic specimens. Their tissue methods identify the sampled segment as the ascending aorta. [PMID:20551380](https://doi.org/10.1074/mcp.M110.001693)

Barallobre-Barreiro et al. identify matrilin-2 in the pig heart matrix data on page 18, in the MATN2_HUMAN row. The database accession label reflects the protein identification. The measured tissue is porcine. QuickGO independently records pig F1S0M0 in left ventricular matrix (HDA) and its structural constituent assignment (RCA) from this study. [PMID:22261194](https://www.vascular-proteomics.com/pub/2012/Barallobre-BarreiroJ_Circulation_2012.pdf#page=18)

In the PXD002555 normal saphenous vein guanidine extract Normal_GU_6, human MATN2 (O00339) has five rank-one peptide-spectrum matches representing four distinct peptides. Each match maps to a single protein in the deposited search. The acquisition scan numbers are 38006, 59102, 59121, 50098 and 44096. The MATN2 protein score is 149.63 with 7.22% sequence coverage. [Deposited search result](https://ftp.pride.ebi.ac.uk/pride/data/archive/2016/05/PXD002555/Normal_GU_6.msf) · [PMID:27068509](https://pubmed.ncbi.nlm.nih.gov/27068509/)

The InterPro2GO row for MATN2 derives calcium binding from the EGF-like signature IPR001881. Wagener and colleagues compared the matrilin repeats with calcium-binding EGF sequences and found neither the canonical consensus nor the noncanonical site they examined. This limits the inference from the EGF repeats. A metal-dependent VWA-domain interaction is a separate observation. [PMID:15943978, section 2](https://doi.org/10.1016/j.febslet.2005.03.018)

IntAct EBI-3868562 records a pull-down involving human MATN2 (O00339) and O00555 from PMID:21078624. [IntAct record](https://www.ebi.ac.uk/intact/interaction/EBI-3868562)

IntAct EBI-3868202 records a pull-down involving human MATN2 (O00339) and O15265 from PMID:21078624. [IntAct record](https://www.ebi.ac.uk/intact/interaction/EBI-3868202)

## Deposited saphenous vein search

The original file is [Normal_GU_6.msf in PRIDE PXD002555](https://ftp.pride.ebi.ac.uk/pride/data/archive/2016/05/PXD002555/Normal_GU_6.msf). Its SHA-256 digest is `0f959155f1a91e13fae3a590ef2a9606eb718888c021e1eaa3baacd1b0be37d8`. In the deposited SQLite database, `SELECT ProteinID, Description FROM ProteinAnnotations WHERE ProteinID = 187856` returns the following identification.

```text
187856  >sp|O00339|MATN2_HUMAN Matrilin-2 OS=Homo sapiens GN=MATN2 PE=1 SV=4
```

Filtering PeptidesProteins on this ProteinID and joining Peptides on PeptideID and ProcessingNodeNumber gives the five peptide-spectrum matches below. FirstScan is from SpectrumHeaders, joined on SpectrumID.

| PeptideID | SpectrumID | FirstScan | SearchEngineRank | Sequence |
| ---: | ---: | ---: | ---: | --- |
| 6574 | 28309 | 38006 | 1 | VGLLQYGSTVK |
| 30279 | 45313 | 59102 | 1 | AIEEELQEIASEPTNK |
| 30285 | 45328 | 59121 | 1 | AIEEELQEIASEPTNK |
| 41131 | 38004 | 50098 | 1 | VIMIVTDGRPQDSVAEVAAK |
| 50422 | 33133 | 44096 | 1 | GICEALEDSDGRQDSPAGELPK |
