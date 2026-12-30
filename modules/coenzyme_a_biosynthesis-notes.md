# Coenzyme A biosynthesis

## Type II pantothenate kinase in *Plasmodium falciparum*

Tjhin et al. identified PfPanK1, PfPanK2 and Pf14-3-3I in the native kinase complex. Liu et al. reported one functional active site in the complex and found that activity requires both PanK proteins. They suggested Pf14-3-3I may help stabilize the complex. The module assigns the phosphorylation of free pantothenate to the two required active units. Tjhin et al. also reported an active TgPanK1–TgPanK2 complex in *T. gondii*. The modeled branch covers *P. falciparum*. [Complex composition](https://pubmed.ncbi.nlm.nih.gov/34324601/) · [Complex activity](https://pubmed.ncbi.nlm.nih.gov/43044821/)

The two cited abstracts identify the species and omit the experimental strain. UniProtKB release 2026_04 identifies the following loci in 3D7 (taxon 36329). The two PanK entries retain “putative” in their protein names. Both active units currently lack a PLAF7 gene review in this repository.

| Complex member | 3D7 locus | UniProtKB | PANTHER 19.0 PanK leaf |
| --- | --- | --- | --- |
| PfPanK1 | PF3D7_1420600 | [Q8ILP4](https://www.uniprot.org/uniprotkb/Q8ILP4/entry) | PTN000958010 |
| PfPanK2 | PF3D7_1437400 | [Q8IL92](https://www.uniprot.org/uniprotkb/Q8IL92/entry) | PTN000958009 |
| Pf14-3-3I | PF3D7_0818200 | [C0H4V6](https://www.uniprot.org/uniprotkb/C0H4V6/entry) | — |

### Which proteins satisfy the kinase step?

PANTHER 19.0 places both PfPanKs in PTHR12280:SF20 alongside budding-yeast Cab1 (PTN000264454) and fission-yeast ptk1 (PTN000264459). Human PANK4, a pseudokinase, is also in SF20. The module lists three human kinases and two yeast kinases as explicit gene-product alternatives. These five establish the scope of accession matching for the single-product branch. Other independently active members may be added on evidence. The PANTHER 19.0 tree supplies the Pf leaf IDs, and the tracked membership table records the yeast and human subfamilies. [PANTHER 19.0 tree data](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz) · [PTHR12280 entries](../interpro/panther/PTHR12280/PTHR12280-entries.csv) · [Family assessment](../interpro/panther/PTHR12280/PTHR12280-review.yaml)

The fission-yeast ptk1 GO-CAM lists both Pf accessions with PTN000957942 in its evidence. QuickGO also assigns each Pf accession an IBA for `enables GO:0004594` from that node (checked 2026-12-25). A lookup that tests only whether this function is present therefore returns true with either protein alone. Testing the Pf subunit requirement needs accession-aware matching. [GO-CAM source, activity 67b1629100002546](../gocams/67b1629100001098/67b1629100001098-src.yaml) · [QuickGO annotations for both accessions](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q8ILP4%2CQ8IL92&goId=GO%3A0004594)

The table records the result for the whole `pantothenate_kinase_step`. The check used `module_logic.compile_node`, `is_satisfied` and `active_routes`, matching each input against atom accessions and PANTHER 19.0 family or subfamily identifiers. Nesting under type II while keeping the family-wide selector still admitted either PfPanK alone through `pank_activity`.

| Proteins present | Step satisfied after narrowing the selector? |
| --- | --- |
| Neither PfPanK, with or without Pf14-3-3I | No |
| Only PfPanK1 or only PfPanK2, with or without Pf14-3-3I | No |
| Both PfPanKs, with or without Pf14-3-3I | Yes, through the two active units |
| Any one of human PANK1, PANK2, PANK3, budding-yeast Cab1 or fission-yeast ptk1 | Yes, through the single-product type II branch |
| *E. coli* CoaA or *B. subtilis* CoaX | Yes, through type I or type III, respectively |
