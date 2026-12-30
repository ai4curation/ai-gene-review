# Human GPANK1

The human G-patch, ankyrin repeats and the DHX15 interaction are recorded in UniProtKB O95872. The InterPro2GO mapping from IPR000467 is evaluated against the experimental distinction between the helicase and the cofactor.

The inducible constructs used a common human cell background. [source: DOI:10.64898/2026.06.30.735655 "To systematically identify cognate helicases of the human G-patch proteins, stably transfected HEK293 cell lines for the inducible expression of C-terminally FLAG-tagged versions of each of these proteins were generated (Supplementary Fig. S1b)."] ((Memet et al., preprint))

Figure 2b identifies the purified GPANK1 G-patch, and Figure 2e tests it against both helicases. In Supplementary Data 3, the DHX15+GPs and DHX16+GPs sheets each list “+GPANK1” in A7. E7 gives mean fold changes of 5.26 and 1.19, respectively, relative to the no-cofactor controls in row 3. [Memet et al., Supplementary Data 3](https://www.biorxiv.org/content/biorxiv/early/2026/07/01/2026.06.30.735655/DC3/embed/media-3.xlsx). [source: DOI:10.64898/2026.06.30.735655 "The G-patch domains of all the DHX15-interacting G-patch proteins ... stimulated the ATPase activity of DHX15 but not DHX16, with the exception of the RBM6 GP, which did not influence the activity of either helicase (Fig. 2e)."] ((Memet et al., preprint))

Stable RNA binding by the isolated DHX15-interacting domains was absent under the tested conditions. [source: DOI:10.64898/2026.06.30.735655 "Strikingly, fluorescence anisotropy experiments revealed that while the DHX15-interacting G-patches do not stably interact with RNA (Supplementary Data 4), the G-patches of both GPKOW and GPATCH1 ... bound the RNA substrate with _K_ _d_ values in the low mM range (Fig. 2j)."] ((Memet et al., preprint))

Full-length GPANK1 recovered few cellular RNAs. [source: DOI:10.64898/2026.06.30.735655 "GPATCH11, GPANK1, GPATCH1 and GPATCH3, for example, recovered only minimal numbers RNAs whereas >500 transcripts were co-purified with both SUGP2 and GPATCH8 (Supplementary Fig. S2a)."] ((Memet et al., preprint))

Tagged GPANK1 was nucleoplasmic. [source: DOI:10.64898/2026.06.30.735655 "The human G-patch proteins AGGF1, CHERP, CMTR1, GPANK1, GPATCH3, GPATCH11, GPKOW, RBM5, RBM6, RBM10, RBM17, SUGP1, SUGP2 and TFIP11 were all present in the nucleoplasm and excluded from nucleoli (Fig. 3)."] ((Memet et al., preprint))

The splicing perturbations used RNAi in human HEK293 cells. [source: DOI:10.64898/2026.06.30.735655 "RNAi-mediated depletion of proteins from HEK293 Flp-In T-REx cells was performed by transfecting 20-50 nM siRNAs (Supplementary Table S2) with Lipofectamine RNAiMAX (Thermo Fisher Scientific) following manufacturer’s protocol for reverse transfections."] ((Memet et al., preprint))

GPANK1 depletion shifted the direction of exon inclusion. [source: DOI:10.64898/2026.06.30.735655 "Depletion of AGGF1, GPATCH8, GPANK1 or ZGPAT yielded less exon inclusion overall, whereas reduction of SON, DHX15, SUGP1, RBM5, RBM10 and RBM17 led to the reverse trend (Fig. 6b, d)."] ((Memet et al., preprint))

HPA006301 is the only antibody supporting the ER call (Approved) across A-431, U-251MG and U2OS. The tagged-protein imaging directly supports nucleoplasmic localization in HEK293. The HPA XML reports only ER for this antibody in each of the three lines. Endogenous GPANK1 localization and the site of DHX15 stimulation remain open. [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000204438-GPANK1/subcellular).

Human exact-term QuickGO queries (taxon 9606, goUsage=exact): NKRF has GO:0001671 by IDA. SAP18 and SRRM4 have GO:0000381 by IMP and IDA respectively. Existing GPANK1 rows cover generic protein binding and predicted nucleic acid binding. There was no GPANK1 match in gocams/index.tsv.


Human SART3 and TCERG1 also have IDA annotations to nucleoplasm in the exact-term QuickGO query. Figure 3 supplies the independent GPANK1-specific evidence. [QuickGO annotations](https://www.ebi.ac.uk/QuickGO/annotations?goId=GO%3A0005654&goUsage=exact&geneProductId=Q15020%2CO14776).

UniProtKB O95872 places the G-patch at 255–301 and the SUMO2 crosslink at Lys290 (FT DOMAIN and CROSSLNK). Its effect on DHX15 binding has not been established.

## Reproducing the evidence tables

Run `python GPANK1-extract-evidence.py intact.tab25 hpa.xml` from this directory with the two source downloads below. For each imported protein-binding partner and PMID, the extractor selects a matching IntAct record, preferring validated two-hybrid evidence and breaking ties by assay name and interaction ID. The HPA extract includes every ICC/IF location for each antibody and cell line in the XML.

- [IntAct MITAB](https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/identifier%3AO95872?format=tab25&firstResult=0&maxResults=10000), SHA-256 `a7a2f3a044d3e9782a7c5138fa204cc38e66a0f40edf19aa1a9b0c722a4769b4`.
- [Human Protein Atlas XML](https://www.proteinatlas.org/ENSG00000204438.xml), SHA-256 `1d6d8d87ebfa9c58ac1211faa078d6ea369d78d930b359f7700eaa2ac0fbe01d`.
