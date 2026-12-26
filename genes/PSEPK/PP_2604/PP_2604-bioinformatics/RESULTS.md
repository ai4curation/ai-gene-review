# PP_2604 and PP_2837 in the ExuT/GudP-like transporter family

Both KT2440 proteins match the ExuT/GudP-like CDD domain cd17319. Phobius predicts ten transmembrane helices in PP_2604 and nine in PP_2837. Their MFS profiles span residues 35–438 and 11–419, respectively. E. coli K-12 ExuT (P0AA78) shares the CDD profile and has experimental inner-membrane localization. The exact number of membrane spans in either KT2440 protein remains unmeasured. [PP_2604 sequence](https://www.uniprot.org/uniprotkb/Q88JP5/entry) · [PP_2837 sequence](https://www.uniprot.org/uniprotkb/Q88J12/entry) · [E. coli topology study](https://pubmed.ncbi.nlm.nih.gov/15919996/)

## Substrate comparisons

| KT2440 protein | ExuT (P0AA78) | GudP (Q46916) | GarP (P0AA80) | DgoT (P0AA76) |
| --- | ---: | ---: | ---: | ---: |
| PP_2604 | 123/463 (26.6%) | 120/481 (24.9%) | 126/477 (26.4%) | 123/475 (25.9%) |
| PP_2837 | 124/456 (27.2%) | 127/460 (27.6%) | 142/467 (30.4%) | 135/468 (28.8%) |

Each entry counts identical residues across all columns of a global alignment, including terminal and internal gaps. The four E. coli proteins recognize different sets of sugar acids. These similar alignment scores alone do not distinguish substrate classes for either KT2440 carrier. [Bartels et al., genetics, binding and transport assays](https://doi.org/10.1371/journal.pbio.3004132)

PP_2604 shares 365 of 445 alignment columns (82.0%) with P. aeruginosa PAO1 PA0241 (Q9I6P7). In PANTHER v20, the PP_2604 graft PTN002268379 is the PA0241 leaf in SF285. Its parent PTN002268378 also contains E. coli K-12 ExuT (P0AA78, leaf PTN000184801). PA0241 is annotated from its genome sequence, while the E. coli exuT mutants and revertants establish transport of free glucuronate and galacturonate. The branch supports an inferred hexuronate carrier in KT2440. Neither the sequence identity with PA0241 nor the E. coli assay measures which substrates PP_2604 itself carries. [PANTHER v20 tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11662) · [PA0241](https://www.uniprot.org/uniprotkb/Q9I6P7/entry) · [Nemoz et al.](https://pubmed.ncbi.nlm.nih.gov/783117/)

PP_2837 belongs to SF399, which includes E. coli GudP, GarP and the L-galactonate carrier LgoT. The subfamily thus spans several substrate assignments. The KT2440 genome record calls PP_2837 a uronate transporter. Its neighboring gene PP_2836 encodes a dehydratase implicated in pentose metabolism. Neither the name nor the neighbor determines the transported solute. [PANTHER member records](../../../../interpro/panther/PTHR11662/PTHR11662-entries.csv) · [PP_2836 study](https://pubmed.ncbi.nlm.nih.gov/32010683/)

## Fitness on free hexuronates

| Experiment | Carbon source | PP_2604 | PP_2837 | PP_3600 (comparison) |
| --- | --- | ---: | ---: | ---: |
| set6IT065 | D-glucuronate | 0.026 | 0.062 | −0.194 |
| set29IT057 | D-galacturonate | −0.135 | −0.292 | −3.328 |
| set29IT058 | D-galacturonate | −0.210 | 0.102 | −3.695 |

The three free-hexuronate samples show no large fitness defect for PP_2604 or PP_2837. Disruption of PP_3600 produced a marked defect in both D-galacturonate samples. These are pooled mutant growth measurements. They do not measure uptake, and alternative carriers can mask an individual carrier's contribution. [Borchert et al.](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Deposited matrix and sample metadata](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

## Why GO generates two biological-process annotations

GO:0015134 has separate part_of edges to GO:0015736 (hexuronate transmembrane transport) and GO:0015778 (hexuronide transmembrane transport). The former concerns free hexuronates. The latter concerns compounds glycosidically linked at the anomeric carbon of a hexuronate. Activity on a free acid does not establish activity on a conjugate. The E. coli ExuT (b3093, P0AA78) GOA row also assigns GO:0015778 by GO_REF:0000108 with GO:0015134 as its basis. The older MF term merger also left “hexuronide transmembrane transporter activity” as an exact synonym. [Hexuronate edge](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0015134/paths/GO%3A0015736?relations=part_of) · [Hexuronide edge](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0015134/paths/GO%3A0015778?relations=part_of) · [Hexuronide definition](https://www.ebi.ac.uk/QuickGO/term/GO:0015778) · [E. coli ExuT GOA row](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AP0AA78&goId=GO%3A0015778&goUsage=exact) · [E. coli comparison table](../../../../projects/REFSEQ_GO/results/ECOLI_wp/experimental_cases.tsv) · [GO term merger](https://github.com/geneontology/go-ontology/issues/10617)

## Reproduction

Run `uv run python genes/PSEPK/PP_2604/PP_2604-bioinformatics/compare_carriers.py` from the repository root. The script aligns the deposited sequences with BLOSUM62 (gap open −10, extension −0.5) and joins the published fitness matrix to primary carbon-source conditions by experiment name. Supply `--data-dir PATH` to use local copies of the two CSV files at the linked revision.

To inspect the graft, download the linked PANTHER tree and check the descendants of PTN002268378. The command prints the PA0241 and ExuT leaf identifiers from that subtree.

```sh
curl -fsSL 'https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11662' |
  jq -r '.. | objects | select(.persistent_id? == "PTN002268378") | .. | objects |
    select(.persistent_id? == "PTN002268379" or .persistent_id? == "PTN000184801") |
    [.persistent_id, .node_name, .prop_sf_id] | @tsv'
```
