# P. vivax Sal-1 lactate dehydrogenase (PVX_116630)

## Which Sal-1 protein was characterized?

Chaikuad et al. solved the P. vivax LDH structure and reported its cofactor binding. [PMID:16331982, abstract] “In this study, the crystal structure of the lactate dehydrogenase protein from P. vivax has been solved and is compared to the equivalent structure from the P. falciparum enzyme.” [PMID:16331982, abstract] “The unusual cofactor binding site in these Plasmodium enzymes is found to readily accommodate both NADH and APADH, explaining why the Plasmodium enzymes retain enzymatic activity in the presence of this synthetic cofactor.”

[PDB 2A92, entity 1](https://www.rcsb.org/structure/2A92) links the NADH-bound protein to Q4PRK9. The locus assignment follows a sequence comparison: Q4PRK9 and Sal-1 A5K2Y9 are identical across 316 residues. The deposited construct contains residues 2–316 followed by six histidines. Neither A5K221 nor A5K2Y6, two other Sal-1 proteins with LDH product names, has that 315-residue sequence. The accession comparison, URLs and matching intervals are in PVX_116630-mappings.txt.

## Reaction evidence

Brown et al. compared recombinant enzymes from four malarial parasites. Their pyruvate, lactate and cofactor measurements support reversible NAD-dependent LDH activity in P. vivax. [PMID:15147206, abstract] “The pLDH from all four species of human malarial parasites were cloned, expressed, and analyzed for structural and kinetic properties that might be exploited for drug development. pLDH from Plasmodium vivax, malariae, and ovale exhibit 90-92% identity to pLDH from Plasmodium falciparum.” [PMID:15147206, abstract] “Michaelis constants for pyruvate and lactate differ 8-9-fold; Michaelis constants for NADH, NAD(+), and the NAD(+) analogue 3-acetylpyridine adenine dinucleotide differ up to 4-fold.”

Sundaram et al. independently measured pyruvate turnover. The expressed protein came from a clinical isolate, so this measurement should be cited at species level. [PMID:25048245, abstract] “The LDH cDNA generated from total RNA of a clinical isolate of the parasite was cloned into pRSETA plasmid.” [PMID:25048245, abstract] “Recombinant his-tagged PvLDH was over-expressed in E. coli Rosetta2DE3pLysS and purified using Ni(2+)-NTA resin giving a yield of 25-30 mg/litre bacterial culture.” [PMID:25048245, abstract] “The recombinant protein was enzymatically active and its catalytic efficiency for pyruvate was 5.4 × 10(8) min(-1) M(-1), 14.5 fold higher than a low yield preparation reported earlier to obtain PvLDH crystal structure.”

Pyruvate reduction regenerates NAD+ and accounts for the lactate-metabolism annotation. Neither kinetic study measures net carbon flux in Sal-1 cells. The NADH complex supports the cofactor assignment within the LDH reaction.

## Domain mappings and PAINT follow-up

All five Sal-1 GOA rows are electronic. The partial EC and domain mappings establish successively more specific enzyme classes. PTHR43128:SF16 includes both lactate and malate dehydrogenases, making the measured substrate decisive. The [family review](../../../interpro/panther/PTHR43128/PTHR43128-review.yaml) also records this distinction for P. berghei LDH and P. putida Mdh.

The With/From on the LDH activity and lactate metabolism rows names PTN002454946. The [19.0 TreeGrafter table](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) lists this as AN9 with PC00092 and no GO terms. The release tree places AN9 among archaea. The exact mapping line is in PVX_116630-mappings.txt. PTN000166277, the PAINT node recorded by the family review for GO:0004459, is a different node. Sal-1 has no exported IBA in the project survey. Ask PAINT to reconcile the cited graft with its release and assess the experimentally characterized parasite LDHs as a group before transferring substrate specificity.
