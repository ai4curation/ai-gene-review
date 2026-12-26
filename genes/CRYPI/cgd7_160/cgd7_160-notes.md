# cgd7_160 and tRNA guanosine-46 methylation

A3FPL7 is the Iowa II Trm8 homolog. Its sequence contains the eukaryotic Trm8 signature IPR025763 as well as the TrmB-family signature IPR003358. The UniProt record flags the N terminus as incomplete. The record predicts a catalytic residue at 150 and SAM contacts at 73 and 147. Those assignments come from a profile match. The genome paper identifies the type II isolate as the source of the sequence. [UniProt A3FPL7](https://www.uniprot.org/uniprotkb/A3FPL7/entry) · [PMID:15044751](https://pubmed.ncbi.nlm.nih.gov/15044751/)

## Experimental basis for transfer

Alexandrov and colleagues mapped the yeast Trm8–Trm82 product to G46 of pre-tRNA by cleavage analysis. Purification of Trm8 recovered Trm82 in roughly equal amounts. The authors also found that human METTL1 and WDR4 together supplied activity. [PMID:12403464](https://pubmed.ncbi.nlm.nih.gov/12403464/)

Ruiz-Arroyo and colleagues resolved the human enzyme with tRNA and methyl donor or product. METTL1 participates directly in tRNA recognition and presents G46 to its active site. The Trm8 signature and eukaryotic family placement support the same reaction in Iowa II. Sequence incompleteness limits residue-by-residue comparison of the N terminus. [PMID:36599982](https://pmc.ncbi.nlm.nih.gov/articles/PMC9930641/)

The candidate Iowa II Trm82 partner is Q5CSM6 (cgd1_2050). Its UniProt entry contains this cross-reference:

```text
DR   InterPro; IPR028884; Trm82.
```

A PubMed search on 22 December 2026 for “cgd7_160”, “A3FPL7”, or Cryptosporidium together with Trm8 or METTL1 in the title or abstract returned zero records. The native interaction and the identities of methylated Iowa II tRNAs remain open. The research provider was unavailable, so the primary literature was checked directly. [Q5CSM6 flat file](https://rest.uniprot.org/uniprotkb/Q5CSM6.txt)

## Automated mappings and PAINT coverage

InterPro2GO maps IPR003358 to both tRNA modification and the specific G46 methyltransferase activity. UniRule UR000415443 uses the PS51625 TrmB profile in bacteria and eukaryotes. Its reaction specifies G46 of tRNA and S-adenosylmethionine as methyl donor. These mappings support refinement of the tRNA modification and processing rows to tRNA guanine-N7 methylation. Consumption of SAM is part of the chemistry. The evidence identifies tRNA modification as the enzyme's biological role. [IPR003358](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR003358/) · [UniRule UR000415443](https://rest.uniprot.org/unirule/UR000415443)

TreeGrafter anchor PTN001158849 is the P. falciparum PF3D7_1127300 leaf in SF16. Its path and the yeast Trm8 and human METTL1 paths pass through eukaryotic node PTN000602516. Budding yeast Trm8 is also in SF16. Human METTL1 is in SF24 within that eukaryotic branch. The family PAINT table places the G46 catalytic activity and both methylation processes at root PTN000602515, with bacterial and eukaryotic seeds. The root complex annotation has only fly, yeast and human seeds. The root's substrate chemistry can apply across both branches, whereas complex composition is better supported on the eukaryotic branch. A3FPL7 has TreeGrafter IEA coverage and no exported IBA row in the nine-row QuickGO snapshot. Whether Iowa II can inherit the existing catalytic and process gains through PAINT is a coverage question. [PANTHER family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR23417) · [PAINT gains and seed list](../../../interpro/panther/PTHR23417/PTHR23417-paint.tsv)
