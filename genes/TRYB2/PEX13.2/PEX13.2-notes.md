# PEX13.2 - Trypanosoma brucei TREU927 - curation notes

Automated deep research was not retried in this workspace because the REL2 run
had already established that `falcon`, `perplexity-lite`, and `claude_code` were
unavailable. This review uses manual literature review of the GOA-cited cached
papers instead.

## Key findings

- Brennand et al. identified PEX13.2 as a second, divergent kinetoplastid PEX13
  isoform associated with glycosomes. The cache is abstract-only, but it supports
  the glycosome location and RNAi glycosome-biogenesis phenotype.
- Crowe et al. showed that PEX13.2 is an integral glycosome membrane protein,
  interacts with PEX13.1 and PEX14, appears in multiple glycosome membrane
  complexes with PEX13.1/PEX14, and localizes to small peripheral foci that only
  partly overlap PEX13.1.
- PEX13.2 depletion in procyclic cells changes glycosome number, size, and
  density and preferentially disrupts PTS2 reporter import. GO:0044743 is
  therefore too broad and should be replaced by GO:0016560, while the
  glycosome-organization phenotype is kept as non-core because it may be
  downstream of importomer defects.
- The bare PEX13.2-PEX13.1 protein-binding row is removed as uninformative; the
  biologically meaningful complex is the PEX13-PEX14 glycosomal importomer.
- PEX13.2's interaction with PEX13.1 and PEX14 in parasite co-IPs supports an
  explicit `GO:0030674` protein-macromolecule adaptor activity row for its
  accessory role in the PEX13-PEX14 importomer when paired with UniProt's
  curated direct PEX5 interaction from the abstract-only Brennand et al. paper.
  PEX13.2 is not essential for the primary PEX13.1-PEX14 membrane association,
  so the row is grounded as accessory receptor-docking rather than required
  PEX13.1/PEX14 bridging.
- UniProt places PEX13.2 in PANTHER family PTHR19332, but there is no current
  PEX13.2 IBA row. This looks like a candidate PAINT propagation gap for
  kinetoplastid PEX13.2 members.

## Recheck of localization, interaction evidence and PAINT placement

- The published atlas describes the procyclic assay and cell line. [source: PMID:36804636 "We generated cell lines and microscopy data in the procyclic life cycle stage by endogenous N- or C-terminal tagging, using the workflow outlined in the project announcement12."] [source: PMID:36804636 "We used the SmOxP9 line, which expresses T7 polymerase and Tet repressor74."] TableS3 identifies Tb927.9.9430 in A1858. N1858 (C-terminal) reads `glycosome`. O1858/P1858 (fainter than parental/classified as faint) are y/n. Y1858 (N-terminal) reads `cytoplasm[<10%],glycosome,flagellar cytoplasm[<10%],nuclear lumen[<10%]`, with Z1858/AA1858 n/n. Directed microscopy independently supports the glycosome localization. [source: PMID:32075879 "To define Pex13.2 localization in PF parasites, we used immunofluorescence assays of cells expressing Pex13.2 fused to a myc epitope tag (myc.Pex13.2). Antibodies against the glycosome protein aldolase and myc both labeled punctate structures consistent with glycosome staining (Fig. 1A)."]
- Crowe et al. describe the earlier two-hybrid tests. [source: PMID:32075879 "In two of three yeast two-hybrid screens, Pex13.2 interacted with Pex13.1. Interactions between Pex14 and Pex13.2 were not detected, although the authors indicated they could not rule out technical reasons for this lack of interaction."] Their reciprocal co-immunoprecipitations demonstrate association in the tagged parasite line. [source: PMID:32075879 "Pex13.2 and Pex14 were detected in anti-HA co-IP of cells expressing HA.Pex13.1/myc.Pex13.2 but not in parental PF 2913 cells (Fig. 2A, left). Additionally, Pex13.1 and Pex14 were detected in anti-myc co-IPs of HA.Pex13.1/myc.Pex13.2 cells but not parental 2913 cells (Fig. 2A, right)."] These data do not resolve a direct PEX14 contact. The PEX5 contact in the review comes from UniProt CC:SUBUNIT citing PMID:22641036. The cached abstract establishes the domain difference. [source: PMID:22641036 "Here we report the identification of a very different trypanosomatid PEX13, not containing the commonly encountered PEX13 SH3 domain but having other typical features."]
- The GO:0044743 refinement is revised to GO:0016558. The PTS2 reporter experiment measures matrix import. Receptor docking is the authors’ proposed explanation. [source: PMID:32075879 "It is reasonable to propose that silencing of Pex13.2 reduces the number of Pex7 docking sites, which leads to compromised import of PTS2 proteins."] The separate GO:0016560 decision also considers the docking-complex interactions.
- PAINT follow-up. UniProt assigns Q38E51 to PTHR19332:SF1. The [PANTHER v20 reference tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR19332) contains 107 leaves. None names T. brucei, Q38E51, Tb927.9.9430 or Tb09.211.1050. The three IBD gains at PTN001063987 in `interpro/panther/PTHR19332/PTHR19332-paint.tsv` cover peroxisomal membrane, importomer complex and docking. The exact-accession QuickGO result contains ten rows and no IBA. Check placement before requesting propagation. The family review leaves adaptor activity unresolved across the family.

## Correction after reading the original two-hybrid results

Brennand et al. section 3.4 reports repeated positives with PEX13.1 and PEX5. The PEX14 experiments gave one positive with the N-terminal PEX13.2 construct and full-length PEX14, “while several other attempts were negative.” The authors discuss technical limits. This qualifies Crowe et al.’s account of the earlier screen. The parasite co-immunoprecipitations establish PEX14 association with the complex. The proposed adaptor links the PEX5 receptor to the PEX13.1 docking subunit; simultaneous occupancy remains an open question. [PMID:22641036, section 3.4](https://doi.org/10.1016/j.febslet.2012.05.019) [PMID:32075879, Fig. 2A](https://pmc.ncbi.nlm.nih.gov/articles/PMC7031615/#fig2)
