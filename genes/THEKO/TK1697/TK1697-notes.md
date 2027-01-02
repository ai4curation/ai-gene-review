# TK1697 (Q5JIY7, Thermococcus kodakarensis) notes

## Session 2026-12-14: new review, RHEA:61156 backing

The UniProt entry (DPCKG_THEKO) has no gene name, only the ordered locus name
TK1697, so the folder and `gene_symbol` use TK1697.

### Deep research

Perplexity deep research is unavailable in this environment (failed on
2026-12-14: "Provider 'perplexity' not available. Available: asta,
openscientist, claude_code"); no other provider was run. Built from the UniProt
record, PMID:31337720 (full text cached) and PMID:38235908 (abstract only).

### Biology

- [source: PMID:31337720 "We purified the recombinant TK1697 protein, a standalone member of arCOG04076 from T. kodakarensis, and demonstrated its GTP-dependent DPCK activity."]
- [source: PMID:31337720 "Disruption of the TK1697 resulted in CoA auxotrophy, indicating that TK1697 encodes a DPCK that contributes to CoA biosynthesis in T. kodakarensis"]
- Donor preference: [source: PMID:31337720 "When other nucleotides (UTP, GTP, or CTP) were used as the phosphate donor instead of ATP, the TK1697 protein showed the highest activity with GTP"].
- The classical DPCK homologues are inactive: [source: PMID:31337720 "We purified the recombinant TK1334 and TK2192 proteins and found that they lacked DPCK activity."]
- Structure: [source: PMID:38235908 "The crystal structure demonstrates why GTP is the preferred substrate of this kinase."]
- UniProt RHEA:61156, EC 2.7.1.237 (HAMAP + ECO:0000269 both papers), kinetics,
  monomer; no PhysiologicalDirection.

### GOA rows (3) and decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0005525 GTP binding | IEA UniRule | KEEP_AS_NON_CORE |
| GO:0015937 coenzyme A biosynthetic process | IEA | ACCEPT (core process) |
| GO:0016301 kinase activity | IEA InterPro/UniRule | MODIFY -> NTR GTP-dependent dephospho-CoA kinase activity |

Added NEW GO:0005737 cytoplasm (IC) to anchor the core function location.
GO:0004140 dephospho-CoA kinase activity was not used: it is defined with ATP
(RHEA:18245), which TK1697 uses only weakly.

### Gap check: is there a GO term for RHEA:61156?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy; case-insensitive regexes over `[Term]`
stanzas.

| query | hits |
|---|---|
| `RHEA:61156\b` | 0 |
| `RHEA:6115[789]\b` (directional children) | 0 |
| `EC:2\.7\.1\.237\b` | 0 |
| `GTP-dependent dephospho` | 0 |
| `dephospho-CoA \+ GTP` | 0 |
| `^name: .*dephospho-CoA kinase` | 1 (GO:0004140, ATP-defined) |
| POSITIVE CONTROL `RHEA:18245\b` | 1 (GO:0004140 dephospho-CoA kinase activity) |
| control `EC:2\.7\.1\.24\b` | 1 (GO:0004140) |

GO:0004140 is `is_a GO:0016301` and `is_a GO:0016773` (read from its stanza).

### Proposal

`GTP-dependent dephospho-CoA kinase activity`, parent GO:0016773, exactMatch
RHEA:61156 and EC:2.7.1.237 (ENZYME "GTP-dependent dephospho-CoA kinase").
Matches the SSSOM staging comment, which also mentions generalising GO:0004140
to NTP as an alternative (recorded in the justification).
