# Ixodes scapularis GatB

GatB (A0ACM8E4S4) belongs to PTHR11659:SF0. A Europe PMC title and abstract search for Ixodes together with GatB, GatCAB, A0ACM8E4S4 or glutamyl-tRNA amidotransferase retrieved no direct tick study. The mitochondrial activity in this review is an ortholog and family inference. In human mitochondria the upstream synthetase attaches glutamate to tRNA(Gln), and purified recombinant proteins reconstitute glutamine charging [PMID:19805282]. The yeast structure distinguishes the GatA and GatB sites [PMID:24692665]. Perturbation of human GatCAB reduces the supply of charged tRNA and affects translation [PMID:30283131].

The phosphorylation substrate is the side chain of the amino acid on tRNA. The tick entry assigns RHEA:57908 (activation with ATP) and RHEA:57912 (aminolysis). The glutamine-hydrolyzing activity describes the combined three-subunit assembly. The organelle assignment is supported by family and functional evidence. A tick-specific suborganellar localization assay or annotated targeting presequence was not identified.

## Candidate PAINT request

Release 19 has no leaf for A0ACM8E4S4 or other Ixodes scapularis member in this family. The QuickGO TreeGrafter source PTN000910252 is a Hexapoda-Crustacea internal node. It cannot establish the tick's precise placement. On the path to that node, the 2026-08-28 IBD GAF has gains at PTN000183793 for GO:0050567 (contributes_to) and the now-obsolete GO:0070681, and at the eukaryotic node PTN008523158 for mitochondrion, mitochondrial translation and the GatCAB complex. Ask PAINT to reconcile the chelicerate sequence, reassess the obsolete biological process, and check the missing qualifier before applying any gains.


## Comparison with human GATB

The human and tick reviews both accept the subunit contribution to GO:0050567. For the tick, InterPro2GO maps the broad catalytic domain IPR014746 to catalytic activity and the specific B/E-subunit catalytic domain IPR006075 to ligase activity. The latter mapping stops at the general GO term even though its signature identifies the subunit family. The more informative GO:0016884 row combines domain mappings with a GatB-specific UniRule, which supports refinement to the complex activity. RHEA:57908 in the tick record describes a partial reaction and supports the separate kinase inference.

The Perplexity provider was unavailable on 2026-12-20. The Europe PMC search and the ortholog papers cited above provide the literature basis.

## HAMAP feature check

The A0ACM8E4S4 record flags a conserved residue missing for feature propagation without naming the residue or feature. A global protein alignment against human GatB (O75879) pairs every tick ATP/Mg²⁺ binding residue with an identical human residue annotated for the same ligand. The tick positions 45, 47, 165, 193, 235, 239, 248, 250 and 252 correspond to human positions 70, 72, 191, 219, 261, 265, 274, 276 and 278, respectively. The tick EVHVQ segment starts at position 45 (one-based). These checks support the inferred kinase activity while leaving the subject of the HAMAP caution unresolved.

The molecular-function field represents the phosphorylation step (RHEA:57908). The record also assigns subsequent aminolysis (RHEA:57912) to GatB. The review records that second step in the reaction description and the subunit contribution to the overall GatCAB activity.
