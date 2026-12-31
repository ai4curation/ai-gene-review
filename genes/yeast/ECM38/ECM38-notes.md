# ECM38 notes (YLR299W, CIS2, Q05902)

- Gamma-glutamyltransferase / glutathione hydrolase, EC 2.3.2.2 / 3.4.19.13 [source: file:yeast/ECM38/ECM38-uniprot.txt "Reaction=glutathione + H2O = L-cysteinylglycine + L-glutamate;"].
- Vacuolar membrane glycoprotein: [source: PMID:11672438 "In the yeast Saccharomyces cerevisiae, the enzyme gamma-glutamyl transpeptidase (gamma-GT; EC 2.3.2.2) is a glycoprotein that is bound to the vacuolar membrane."]; [source: PMID:6143574 "We have subsequently shown that this enzyme activity followed accurately the distribution of vacuolar markers."]
- Vacuolar GSH turnover: [source: PMID:11672438 "It is proposed that gamma-GT and a L-Cys-Gly dipeptidase catalyse the complete hydrolysis of GSH stored in the central vacuole of the yeast cell"]
- Xenobiotic conjugates: [source: PMID:16857395 "gammaGT of both H. polymorpha and S. cerevisiae are involved in detoxification of electrophilic xenobiotics"]
- Induced by nitrogen starvation, repressed by ammonium [source: file:yeast/ECM38/ECM38-uniprot.txt "INDUCTION: Induced upon nitrogen starvation."].

## Curation observations
- YeastPathways RCA cytosol rows (PWY3O-114, PWYQT-4432) REMOVED: enzyme is on the vacuolar membrane.
- plasma membrane IBA REMOVED: animal/plant GGT location; yeast GGT is vacuolar.
- GO:0003840 gamma-glutamyltransferase activity is obsolete, so the EC 2.3.2.2 transpeptidation is represented only via GO:0036374.
