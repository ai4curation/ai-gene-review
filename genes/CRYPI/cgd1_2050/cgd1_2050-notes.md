# cgd1_2050 and the tRNA m7G46 methyltransferase

The Iowa II protein Q5CSM6 has the Trm82 family signature and belongs to PTHR16288:SF0. The UniProt entry describes a 266-residue fragment and marks position 1 as non-terminal. IPR028884 and PTHR16288:SF0 identify the family on the available sequence. The extent of the native propeller and its RNA-contacting surface remain unverified. The Iowa II genome also encodes A3FPL7 (cgd7_160), a Trm8-family catalytic subunit. The UniProt tabular export records each accession, locus and family assignment. [UniProt records and selected fields](https://rest.uniprot.org/uniprotkb/search?query=%28accession%3AQ5CSM6%20OR%20accession%3AA3FPL7%29&format=tsv&fields=accession,gene_orf,xref_interpro,xref_panther)

[Local UniProt export](cgd1_2050-database-excerpts.tsv)

## Evidence for the subunit assignment

In budding yeast, Trm82 copurified with Trm8. Cleavage mapping identified G46 as the modified site in pre-tRNA. Yeast Trm8 abundance drops upon loss of Trm82. Overproduction supplied Trm8 in cells lacking Trm82, but the recovered protein was inactive. These findings support a role for Trm82 in maintaining the active enzyme. [PMID:12403464](https://pubmed.ncbi.nlm.nih.gov/12403464/) · [PMID:15811913](https://pubmed.ncbi.nlm.nih.gov/15811913/)

The human structure places WDR4 against METTL1 and the tRNA T-arm. In Arabidopsis, disruption of the Trm82 homolog At1g03110 eliminated detectable tRNA m7G. Together the yeast, human and plant studies distinguish a conserved role in tRNA modification from evidence for a physical complex, which was directly obtained in yeast and human. The Iowa II assignment is an inference from these experiments and the presence of both subunit families. [PMID:36599985](https://pubmed.ncbi.nlm.nih.gov/36599985/) · [PMID:20836892](https://pubmed.ncbi.nlm.nih.gov/20836892/)

A PubMed search on 22 December 2026 for “cgd1_2050”, “Q5CSM6”, or Cryptosporidium together with Trm82 or WDR4 in the title or abstract returned zero records. The Iowa II genome publication establishes sequence provenance. No locus-specific assay of the interaction or compartment of methylation surfaced in that search. The external research provider was unavailable, and the primary papers were read directly. [PMID:15044751](https://pubmed.ncbi.nlm.nih.gov/15044751/)

## Tree placement and compartment evidence

Four of the five QuickGO rows are electronic TreeGrafter assignments at PTN007660310. In the release tree this Bikonts node is one of two daughters of eukaryotic root PTN000418221. The remaining row comes from the Trm82-specific InterPro2GO mapping. The Iowa II export contains no IBA row. [PTHR16288 node records](../../../interpro/panther/PTHR16288/PTHR16288-tree-nodes.yaml) · [InterPro2GO](../../../rules/arba/_interpro2go.txt)

The nuclear gain has experimental seeds on both sides of the root, including the trypanosome protein on the Bikonts branch. This supports a nuclear pool by descent. The cytosol gain has a single budding-yeast seed ten nodes below the root. The human cytosolic observation also falls on the opisthokont branch. There is insufficient evidence to place a cytosolic pool in the common ancestor of these proteins and Q5CSM6. Neither inference locates native Iowa II catalysis. [Family review](../../../interpro/panther/PTHR16288/PTHR16288-review.yaml) · [Localization seed records](../../../interpro/panther/PTHR16288/PTHR16288-seed-evidence.tsv)

The human and yeast G46 enzyme experiments identify the complex carried by the family. The plant Trm82 perturbation supplies independent evidence for the modification on the Iowa II side of the root. A PAINT coverage check can therefore distinguish the process, complex and nuclear gains from the still unresolved placement of the cytosol gain. [PAINT assertions](../../../interpro/panther/PTHR16288/PTHR16288-paint.tsv)

The human WDR4 review uses enzyme activator activity (GO:0008047). Its METTL1 assays are a candidate for reassessment against the more specific tRNA methyltransferase activator term (GO:0141106). [Human WDR4 review](../../human/WDR4/WDR4-ai-review.yaml)
