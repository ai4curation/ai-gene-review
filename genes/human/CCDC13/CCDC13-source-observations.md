# CCDC13 source observations

## UniProt subcellular location mapping

The GO Consortium's UniProt subcellular location mapping file gives this line. [Mapping file](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

```text
UniProtKB-SubCell:SL-0485 Centriolar satellite > GO:centriolar satellite ; GO:0034451
```

## Human cell experiments

Staples et al., Figure 3A, identified CEP131 in the FLAG–Ccdc13 sample. The four columns are gene symbol, unique peptides without induction, unique peptides after induction, and peptide coverage. Figure 3D shows reciprocal co-immunoprecipitation. [PMID:24816561, Figure 3A; quoted from the paper, not in our copy: Cep131 | 0 | 18 | 16%] ([link](https://doi.org/10.1242/jcs.147785))

```text
Cep131 | 0 | 18 | 16%
```

Staples et al. report that Ccdc13 “does not play a substantial role in the activation and/or maintenance of the DDR” in the Results accompanying Figure 1. This is their interpretation of the effector-kinase phosphorylation and survival assays. [PMID:24816561](https://doi.org/10.1242/jcs.147785)

## Orthology transfer

CCDC13-mouse-donor.tsv contains the three mouse QuickGO annotations underlying the human Ensembl Compara transfers to Q8IYE1. The source records retain the ependymal-cilium context on the two axonemal annotations. [Mouse annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=D3YV10)

The authors followed YFP–Ccdc13 through the cell cycle. Their Results report “Ccdc13 is a centrosomal protein with dynamic localisation”. [PMID:24816561, Figure 2](https://doi.org/10.1242/jcs.147785)

Selected Ensembl Compara fields in order: human gene, human protein, homology type, mouse gene, mouse protein. [Ensembl homology record](https://rest.ensembl.org/homology/symbol/homo_sapiens/CCDC13?target_species=mus_musculus;type=orthologues;sequence=none;content-type=application/json)

```text
ENSG00000244607	ENSP00000309836	ortholog_one2one	ENSMUSG00000079235	ENSMUSP00000114787
```
