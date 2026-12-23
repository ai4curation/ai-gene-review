# TPRKB curation notes

## 2026-12-17 — Location qualifiers on the PAINT rows

QuickGO lists experimental `located_in` annotations for human TPRKB in the nucleus (PMID:12659830, PMID:22912744, PMID:28805828) and cytosol (PMID:12659830 and the Human Protein Atlas). The second nuclear seed, the T. brucei ortholog Q57YP7, comes from a nuclear enrichment proteomics study. The propagated `is_active_in` rows at PTN000406667 add a claim about where TPRKB acts. The two GO Central queries ask what evidence supports that added claim. [Human immunocytochemistry](https://pubmed.ncbi.nlm.nih.gov/12659830/) · [Trypanosome nuclear proteome](https://pubmed.ncbi.nlm.nih.gov/28727848/) · [GO annotation relations](https://github.com/geneontology/go-annotation/blob/master/specs/gpad-gpi-2-0.md)

For the biochemical rationale and the human CCA-probe and intact-tRNA assays, see the [primary evidence notes](TPRKB-deep-research-manual.md).

## Human KEOPS substrate recruitment

UniProt describes TPRKB as an allosteric effector and says tRNA modification can proceed without it. The two cited studies have different readouts. The 2012 paper measured association among human EKC subunits. The 2017 disease study cited earlier work for obligatory accessory subunits in the paragraph describing its structural model. Neither passage quantifies human KEOPS activity after removing TPRKB. [Human EKC architecture](https://pubmed.ncbi.nlm.nih.gov/22912744/) · [Disease study](https://pubmed.ncbi.nlm.nih.gov/28805828/)

The later reconstitution study tested human TPRKB and PRPK with CCA probes, intact tRNA and CCA-deleted tRNA. Supplementary Figure 4h measured roughly 90% lower modification efficiency for tail-deleted substrate. That experiment establishes a requirement for efficient substrate recognition and leaves residual activity after human TPRKB removal unquantified. The archaeal subunit-omission assays are separate. [Human KEOPS experiments](https://pubmed.ncbi.nlm.nih.gov/33277478/)

The gene-scoped HPA table contains the database's Ensembl identifier, immunofluorescence reliability and main subcellular location fields. [HPA protein record](https://www.proteinatlas.org/ENSG00000144034-TPRKB/subcellular) · [Source table](https://www.proteinatlas.org/api/search_download.php?search=ENSG00000144034&format=tsv&columns=g%2Ceg%2Crelce%2Cscml&compress=no)
