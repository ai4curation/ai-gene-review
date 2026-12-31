# OMP decarboxylase in Plasmodium falciparum

Q8T6J6 is the active, species-level ompdc protein record (taxon 5833). It cross-references the reference-strain locus PF3D7_1023200. The former 3D7 entry Q8IJH3 is deleted. Both records identify UniParc UPI0000078FF3. Comparing the two protein sequences gave 323 identical residues and SHA-256 `75b5cc61a95034f3e9eaadbb7a3d2134014443fba8bd9500953c8cc1e8f2df4d`. These identifiers link the species-level enzyme record to the 3D7 locus. The review uses the species mnemonic PLAFA. [Species record](https://rest.uniprot.org/uniprotkb/Q8T6J6.json) · [Archived 3D7 accession](https://rest.uniprot.org/uniprotkb/Q8IJH3.json) · [UniParc](https://rest.uniprot.org/uniparc/UPI0000078FF3.json) · [3D7 locus](https://www.ncbi.nlm.nih.gov/gene/810382)

## Biochemistry

- PfOMPDC catalyzes the final decarboxylation in de novo UMP synthesis. Tokuoka et al. describe the “decarboxylation of orotidine 5'-monophosphate (OMP) to uridine 5'-monophosphate (UMP).” UniProt’s automated pathway comment labels the step “UMP from orotate: step 2/2.” [PMID:17981823, abstract](https://pubmed.ncbi.nlm.nih.gov/17981823/) · [UniProt pathway comment](ompdc-uniprot.txt)
- The isolated enzyme is active as a dimer. Krungkrai et al. report “Recombinant PfOMPDC was catalytically active in a dimeric form.” [PMID:15683248, abstract](https://pubmed.ncbi.nlm.nih.gov/15683248/)
- PfOMPDC also associates with OPRT in an active assembly. The authors identify the “heterotetrameric 140-kDa complex, (PfOPRT)2(PfOMPDC)2” and compare its kinetics to those of “the native P. falciparum enzymes”. These observations support complex membership and binding to the named enzyme. Whether OMP moves directly between the two active sites remains open. [PMID:15683248, abstract](https://pubmed.ncbi.nlm.nih.gov/15683248/)
- Tokuoka et al. originally reported “the X-ray analysis of apo, substrate or product-complex forms of OMPDC”. Novak et al. subsequently re-refined 2ZA1 and found that “the bound ligand is the product rather than the substrate”. The revised assignment supports product recognition. [PMID:17981823, abstract](https://pubmed.ncbi.nlm.nih.gov/17981823/) · [PMID:30279319, abstract](https://pubmed.ncbi.nlm.nih.gov/30279319/)

The existing pyrimidine module lists Q8T6J6 at the OMP decarboxylation step. [Module, step 6](../../../modules/de_novo_pyrimidine_synthesis.yaml)

## Coverage and accession history

QuickGO on 25 December 2026 returned four IEA rows for Q8T6J6. The separate Q8IJH3 query returned seven rows, including two IDAs and an IPI. The table records the archived-accession query. Its IPI names Q8I3Y0 (PF3D7_0512700), the OPRT enzyme. The proposed enzyme-binding row records that partner, as supported by the complex evidence quoted above (PMID:15683248, “(PfOPRT)2(PfOMPDC)2”). [PfOPRT, UniProtKB Q8I3Y0](https://www.uniprot.org/uniprotkb/Q8I3Y0/entry) · [Current GOA](ompdc-goa.tsv) · [Archived-accession query](https://www.ebi.ac.uk/QuickGO/services/annotation/downloadSearch?geneProductId=Q8IJH3)

| GO term | Evidence | Reference | WITH/FROM |
| --- | --- | --- | --- |
| GO:0004590 | IDA | PMID:15683248 | — |
| GO:0004590 | IEA | GO_REF:0000120 | InterPro:IPR001754\|InterPro:IPR011995\|InterPro:IPR018089\|RHEA:11596\|EC:4.1.1.23 |
| GO:0005515 | IPI | PMID:15683248 | UniProtKB:Q8I3Y0 |
| GO:0006207 | IDA | PMID:15683248 | — |
| GO:0006207 | IEA | GO_REF:0000002 | InterPro:IPR001754\|InterPro:IPR018089 |
| GO:0006221 | IEA | GO_REF:0000002 | InterPro:IPR011995 |
| GO:0044205 | IEA | GO_REF:0000041 | UniPathway:UPA00070 |

Both accessions lack an exported IBA row in these queries. PANTHER 19.0 indexes the reference protein under Q8IJH3. The PTHR43375:SF1 path to the 3D7 leaf is PTN000444619 → PTN002458739 → PTN001060199. The parent of the parasite leaf has 4 descendants and includes archaeal proteins. The parasite activity supports GO:0004590 at this leaf (PMID:15683248, “Recombinant PfOMPDC was catalytically active in a dimeric form.”). A candidate PAINT request is to reconcile the active and archived identifiers and evaluate that activity using the parasite papers. A broader ancestral assignment requires evidence for members outside the parasite. The path can be reproduced from `PantherRelease.tree('PTHR43375')` using `lineage(find_leaf('UniProtKB:Q8IJH3'))` on the release-19 tree. [Protein family](https://www.ebi.ac.uk/interpro/entry/panther/PTHR43375/) · [UniProt record](ompdc-uniprot.txt)

The UniPathway reaction UER00120 belongs to UPA00070. The GOA mapping reads

> UniPathway:UPA00070 UMP biosynthesis via de novo pathway > GO:'de novo' UMP biosynthetic process ; GO:0044205

[UniPathway mapping](https://ftp.ebi.ac.uk/pub/databases/GO/goa/external2go/unipathway2go)
