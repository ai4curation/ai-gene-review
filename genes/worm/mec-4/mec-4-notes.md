# mec-4 (worm, UniProtKB:P24612) — Research & Curation Notes

## Core picture
- MEC-4 with MEC-10 forms the pore of the DEG/ENaC mechanotransduction channel in the six touch receptor neurons [source: PMID:26941331 "gentle touch via a mechanotransduction channel formed from the DEG/ENaC proteins MEC-4 and MEC-10."].
- Two pore-forming subunits (MEC-4, MEC-10) plus auxiliary MEC-2/MEC-6 in the classic model [source: PMID:18094248 "such channels contain two pore-forming subunits (MEC-4 and MEC-10)"]; later work places MEC-6/POML-1 primarily in the ER controlling functional surface expression rather than as plasma-membrane stoichiometric subunits, so complex composition is an open question in the review.
- Amiloride-sensitive Na+ currents [source: PMID:12478294 "MEC-6 increases amiloride-sensitive Na+ currents produced by MEC-4(d)/MEC-10(d)"]; mutant channels also conduct Ca2+ [source: PMID:18670436 "The MEC-4(A149V)+MEC-10(d) channel conducts elevated Na(+) and Ca(2+) currents"].

## Key curation calls
- GO:0015280 ligand-gated sodium channel activity (IDA x3) MODIFY -> GO:0140135 mechanosensitive monoatomic cation channel activity: gating is mechanical; amiloride is a blocker, not a gating ligand. Source defects (WORMBASE, PROBABLE, REPOINT) recorded on each row.
- IGI positive-regulation rows (GO:1905789 x7, GO:1905792 x7) MODIFY to the detection/behavior terms themselves: MEC-4 is a channel component performing detection, not an upstream regulator.
- IBA plasma membrane and sodium transmembrane transport (PTN000189658) ACCEPT: node spans DEG/ENaC/ASIC family but terms are granularity-appropriate and mec-4 is itself a seed; no phylo run (no IBA REMOVE/MODIFY; .cache/panther_release absent in this checkout).
- NEW GO:0034706 sodium channel complex (part_of, IDA PMID:18094248): no complex term was seeded.
- Male mating turning (GO:0061096) KEEP_AS_NON_CORE with sign as annotated [source: PMID:17611271 "the MEC-4/MEC-10 channel complex is required for inhibition of repetitive turning"].
- WormBase description verified accurate; UniProt verified, noting its complex composition predates the MEC-6 ER reinterpretation.

## Revision (claude-review yellows, 2026-12-31)
- Mechanical gating now grounded directly on O'Hagan, Chalfie & Goodman 2005 [source: PMID:15580270 "external force evokes rapidly activating mechanoreceptor currents (MRCs) carried mostly by Na(+) and blocked by amiloride-characteristics consistent with direct mechanical gating of a DEG/ENaC channel"] [source: PMID:15580270 "Null mutations in the DEG/ENaC gene mec-4 and in the accessory ion channel subunit genes mec-2 and mec-6 eliminated MRCs."]. Hung on the three ligand-gated MODIFY rows, the detection MODIFY rows, their source defects, and core_functions.
- NEW GO:0034706 regrounded from PMID:18094248 background framing onto PMID:12478294 interaction evidence [source: PMID:12478294 "MEC-6 physically interacts with all three channel proteins."]; evidence type IPI. GO has no mechanosensitive-cation-channel-complex term, so sodium channel complex is retained beside the Na+-selectivity rows.
- Per-row quotes: neuron projection membrane now quotes the immuno-EM result [source: PMID:18094248 "Although channels decorate all sides of TRN neurites;"]; axon row quotes its own paper [source: PMID:24567339 "MEC-4::GFP localizes in puncta along the process length"]; PMID:7227647 marked UNVERIFIED (cached stub, no abstract).
- UniProt positive-regulation IGI rows now carry source defects (UNIPROT, PROBABLE, REPOINT) like the WormBase gating defects. No provider deep-research run in this pass; notes expanded instead. No phylo run (no PANTHER cache).
