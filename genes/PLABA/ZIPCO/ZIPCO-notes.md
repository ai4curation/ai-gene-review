# ZIPCO in Plasmodium berghei ANKA

PbZIPCO is A0A509AFM3 (PBANKA_0506500, called PBANKA_050650 in the 2014 paper). Swiss-Prot entry version 22 assigns it to the ZIP family (IPR003689) and PANTHER PTHR11040:SF198. The 14 December 2026 QuickGO snapshot has seven IEA rows, including two from TreeGrafter, and zero experimental or IBA rows. [UniProt](https://www.uniprot.org/uniprotkb/A0A509AFM3/entry) · [QuickGO](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=A0A509AFM3)

## Evidence in the focal organism

Figure 4B of Sahu et al. shows partial overlap between tagged PbZIPCO and the parasite plasma membrane marker MSP-1 in liver-stage schizonts. Swiss-Prot attributes the location to that experiment (CC SUBCELLULAR LOCATION, “Cell membrane {ECO:0000269|PubMed:25257508}”). The published figure can be checked in PMC. The cached abstract establishes the developmental stage [source: PMID:25257508 "a ZIP protein having a crucial role in Plasmodium liver-stage development"]. [Figure 4B](https://pmc.ncbi.nlm.nih.gov/articles/PMC4237467/#fig04)

The physiological experiments implicate iron and possibly zinc. They do not measure flux through PbZIPCO, substrate preference or transport direction. The authors characterize the transport inference as indirect in Results. The family assignment and phenotype together support the metal ion class [source: PMID:25257508 "utilization of iron and possibly zinc, consistent with its predicted function as a metal transporter"]. [Primary study](https://doi.org/10.15252/emmm.201403868)

## Phylogenetic evidence and candidate PAINT request

The PANTHER 19 PTHR11040 topology identifies PTN000867806 as the terminal node for *P. falciparum* PF3D7_1022300 (Q8IJI1), the donor cited by both PbZIPCO TreeGrafter rows. Its molecular function GO slim lists GO:0046873 and its biological process GO slim lists GO:0098655. Each is an ancestor of the corresponding zinc-specific term. The slim would therefore display the same categories if the underlying annotations specified zinc. [PANTHER 19 tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11040)

| PANTHER 19 field at PTN000867806 | Verbatim entry |
| --- | --- |
| PANTHER_GO_SLIM_MF | `(REVIEWED)-GO:0046873=metal ion transmembrane transporter activity` |
| PANTHER_GO_SLIM_BP | `(REVIEWED)-GO:0098655=monoatomic cation transmembrane transport` |

| Record | Family and evidence |
| --- | --- |
| [Repository PANTHER membership](../../../interpro/panther/PTHR11040/PTHR11040-entries.csv) | PbZIPCO A0A509AFM3 and PfZIPCO Q8IJI1 both map to PTHR11040:SF198. The subfamily label “METAL HOMEOSTASIS FACTOR ATX2” alone cannot establish one-to-one orthology with yeast ATX2. |
| Repository PAINT assertions | The `PTHR16133` snapshot read on 14 December 2026 filed PTN000115815 (membrane and metal ion transporter activity) and PTN008510849 (manganese ion transporter activity, seed SGD:S000005605) under PTHR16133. That slice has since been withdrawn, because PANTHER's node table lists no annotated node for PTHR16133; neither PTN now appears in any repository slice, which is consistent with the API-tree row below. The repository has no PTHR11040 PAINT TSV. |
| [PANTHER 19 PTHR11040](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11040) and [PTHR16133](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR16133) | On 14 December 2026 the PTHR11040 API tree placed both the PfZIPCO and yeast ATX2 leaves below PTN008510849, with PTN000115815 at the root. The PTHR16133 API tree contained none of those three cited PTNs. The local PAINT family label and the live topology disagree. |

QuickGO reports manganese activity (GO:0005384) and membrane (GO:0016020) as IBAs on PfZIPCO. The yeast ATX2 manganese seed has IMP evidence. The project survey found no *P. berghei* PAINT reference leaf, so placement beside PfZIPCO and inheritance from its ancestors remain hypothetical for PbZIPCO. [PfZIPCO annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q8IJI1) · [ATX2 annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q12067) · [Taxon survey](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

**Candidate PAINT request for PTHR11040 (PANTHER 19).** Verify the release mapping of PTN008510849, then assess whether the yeast seed supports manganese specificity on the descendant branch containing PfZIPCO or whether the broader metal ion transporter term is warranted there. The zinc-specific PbZIPCO rows are separate TreeGrafter transfers. Figure 4B supports independent curation of plasma membrane in *P. berghei*. [PANTHER family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11040)

## GO term checks

QuickGO's current descendants of GO:0098655 include processes for individual ions. The search found no active biological process for transmembrane transport of divalent cations as a class. GO:0030001 separately captures the metal substrate class. GO:0005887, formerly “integral component of plasma membrane”, resolves to the already accepted GO:0005886. The multipass topology remains recorded in Swiss-Prot. [QuickGO descendants](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0098655/descendants?relations=is_a,part_of) · [GO term record](https://www.ebi.ac.uk/ols4/ontologies/go/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FGO_0005887)
