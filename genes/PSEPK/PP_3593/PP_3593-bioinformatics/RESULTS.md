# KT2440 lysine importer evidence

Thompson et al. measured competitive fitness after growth on D-lysine, L-lysine, 5-aminovalerate or glucose. The source is the authors’ Table S1. The manuscript text prints PP_3394 and PP_3395. The underlying table identifies the two permeases as PP_3594 and PP_3595. Searching the complete Table S1 for PP_3394 and PP_3395 returns no row for either locus. The table lists selected fitness hits, so a missing row supplies no score. [Published supplementary data](https://pmc-oa-opendata.s3.amazonaws.com/PMC6509195.1/mBio.02577-18-st001.csv) and [reproduce the extraction](read_table_s1.py)

Locus | D-lysine | L-lysine | 5-aminovalerate | Glucose
--- | ---: | ---: | ---: | ---:
PP_3593 | -4.855428106 | -5.033232764 | -0.089564824 | -0.146882127
PP_3594 | -5.49364674 | -4.66363518 | -0.106528383 | -0.082300348
PP_3595 | -4.035927615 | -3.452963096 | -0.201702205 | 0.099289594
PP_3597 | -4.263081021 | -6.623276055 | 0.24740066 | 0.123057681

Insertion strains for all four components lost fitness on both lysine stereoisomers. Their scores were close to zero on glucose and 5-aminovalerate. The results support a lysine acquisition role in competitive growth. Ligand affinity, stereoselectivity and direct transmembrane flux were not measured. [Thompson et al., Figure 1 and Table S1](https://doi.org/10.1128/mBio.02577-18)

PP_3593 encodes a family-3 ligand receptor with a signal peptide ending at residue 21. PP_3594 and PP_3595 encode separate type-1 ABC membrane domains. The associated ATPase is PP_3597 and the intervening PP_3596 encodes AmaD. Revelles et al. tested transcription across this cluster. The ATPase disruption did not significantly inhibit growth on either lysine stereoisomer under their single-strain conditions. [Revelles et al., Figure 2 and Results](https://doi.org/10.1128/JB.01538-06)

For PP_3594, PTN000765010 is a gammaproteobacterial speciation node in the ArtQ-related PTHR30133:SF2 subfamily. For PP_3595, PTN002024090 is a gammaproteobacterial speciation node in the ArtM-related PTHR30614:SF10 subfamily. Both nodes list plasma membrane. PTN002024090 also lists amino acid transport. These are structural and process comparisons. The cargo prediction for KT2440 rests on the native locus and the native fitness experiments. [Reproduce both node lookups](read_panther_nodes.py) · [ArtQ tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30133) and [ArtM tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30614)

Barrientos-Moreno et al. identified PP_3593 as OccT. The KT2440 occT deletion lost growth on L-lysine as carbon and energy source but retained use of L-lysine as nitrogen source. The authors proposed uptake of D-lysine following periplasmic racemization. Their study assayed growth and left the transported stereoisomer unresolved. [Barrientos-Moreno et al., Figure S6 and Discussion](https://doi.org/10.1038/s41598-020-70675-x)
