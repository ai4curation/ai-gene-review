# Aedes aegypti pyrokinin 1 receptor (PK1-R, DH-R)

AAEL012796 is the PK1-R locus (NCBIGene 5576812, alias GPRGHP3). A0A903UT81 is its 682-residue LVP_AGWG reference-proteome product, linked to EnsemblMetazoa AAEL012796-PB and -PC. The historical sequence cited in the functional study shares the complete seven-helix receptor domain. Evidence for the activity of this particular protein model is inferred from that match. The PK1-R step in the mosquito pyrokinin module likewise identifies the locus. [NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/5576812) · [Sequence comparison](PK1-R-bioinformatics/RESULTS.md) · [Pyrokinin signaling module](../../../modules/mosquito_pyrokinin_signaling.yaml)

## Ligands and tissue evidence

Choi et al. functionally expressed the *Aedes* diapause hormone receptor and PBAN receptor. The 2020 paper identifies the peptides tested in that earlier work as products of the hugin precursor (AAEL012060). The receptor name DH-R describes recognition of the DH-like pyrokinin. Neither study establishes induction of diapause in this mosquito. [PMID:23727337](https://pubmed.ncbi.nlm.nih.gov/23727337/) · [PMID:32528310, introduction](https://doi.org/10.3389/fphys.2020.00490)

Lajevardi and Paluzzi measured a dose-dependent response to the mosquito **capa**-derived PK1, a distinct ligand, in CHO-K1 cells expressing PK1-R. Its EC50 was 37.6 nM. Two *Rhodnius* PK2 peptides also activated PK1-R at higher concentrations. The authors found PK1-R RNA enriched in the adult rectum. The peptide staining visualized innervation, and CAPA-PK1 had no detectable effect on spontaneous rectal contractions under the tested conditions. The response to extracellular peptide supports cell-surface access in the receptor assay. The native protein compartment remains unresolved. [PMID:32528310, Figures 1–4](https://doi.org/10.3389/fphys.2020.00490)

## Annotation and PAINT

The IPR005390 signature generates an electronic neuromedin U receptor annotation. GO:0001607 specifies neuromedin U as the ligand, whereas both *Aedes* studies measured insect pyrokinin responses. Protein-family membership cannot establish the vertebrate ligand as an input in mosquitoes. The UniProt caution on conserved residues concerns PROSITE feature transfer. The receptor assay independently establishes activity at this locus. [InterPro2GO](../../../rules/arba/_interpro2go.txt) · [UniProt A0A903UT81](https://www.uniprot.org/uniprotkb/A0A903UT81/entry) · [PMID:32528310](https://doi.org/10.3389/fphys.2020.00490)

Candidate PAINT request for AAEL012796: check inheritance of GO:0008188 and GO:0007218 from PTHR24243 node PTN002797693 when *Aedes aegypti* receives reference-leaf coverage. Drosophila PK1-R (CG9918, FBgn0038201) seeds both ancestral annotations. The Aedes entries through PTN008610497 are electronic. PAINT would still need to check the mosquito leaf placement and any intervening loss. [PAINT export](../../../interpro/panther/PTHR24243/PTHR24243-paint.tsv) · [FlyBase PK1-R](https://flybase.org/reports/FBgn0038201.html) · [Aedes coverage diagnosis](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

## Sources checked

The manual literature search covered PubMed and Europe PMC using *Aedes aegypti*, pyrokinin, diapause hormone receptor and AAEL012796. The 2013 abstract and 2020 full text were already cached. Falcon and Perplexity were unavailable. QuickGO returned eight annotations; its optional term-label service failed, so the labels came from OLS. All eight source rows were checked against the independent QuickGO download before seeding the review.
