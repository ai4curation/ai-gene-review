# mec-4 (worm, UniProtKB:P24612) — Research & Curation Notes

## Core picture
- MEC-4 with MEC-10 forms the pore of the DEG/ENaC mechanotransduction channel in the six touch receptor neurons [PMID:26941331 "gentle touch via a mechanotransduction channel formed from the DEG/ENaC proteins MEC-4 and MEC-10."].
- Two pore-forming subunits (MEC-4, MEC-10) plus auxiliary MEC-2/MEC-6 in the classic model [PMID:18094248 "such channels contain two pore-forming subunits (MEC-4 and MEC-10)"]; later work places MEC-6/POML-1 primarily in the ER controlling functional surface expression rather than as plasma-membrane stoichiometric subunits, so complex composition is an open question in the review.
- Amiloride-sensitive Na+ currents [PMID:12478294 "MEC-6 increases amiloride-sensitive Na+ currents produced by MEC-4(d)/MEC-10(d)"]; mutant channels also conduct Ca2+ [PMID:18670436 "The MEC-4(A149V)+MEC-10(d) channel conducts elevated Na(+) and Ca(2+) currents"].

## Key curation calls
- GO:0015280 ligand-gated sodium channel activity (IDA x3) MODIFY -> GO:0140135 mechanosensitive monoatomic cation channel activity: gating is mechanical; amiloride is a blocker, not a gating ligand. Source defects (WORMBASE, PROBABLE, REPOINT) recorded on each row.
- IGI positive-regulation rows (GO:1905789 x7, GO:1905792 x7) MODIFY to the detection/behavior terms themselves: MEC-4 is a channel component performing detection, not an upstream regulator.
- IBA plasma membrane and sodium transmembrane transport (PTN000189658) ACCEPT: node spans DEG/ENaC/ASIC family but terms are granularity-appropriate and mec-4 is itself a seed; no phylo run (no IBA REMOVE/MODIFY; .cache/panther_release absent in this checkout).
- NEW GO:0034706 sodium channel complex (part_of, IDA PMID:18094248): no complex term was seeded.
- Male mating turning (GO:0061096) KEEP_AS_NON_CORE with sign as annotated [PMID:17611271 "the MEC-4/MEC-10 channel complex is required for inhibition of repetitive turning"].
- WormBase description verified accurate; UniProt verified, noting its complex composition predates the MEC-6 ER reinterpretation.
