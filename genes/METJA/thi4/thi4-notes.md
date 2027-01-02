# thi4 (Q58018, MJ0601, Methanocaldococcus jannaschii) notes

## Session 2026-12-14: new review, RHEA:55704 backing

### Deep research

Perplexity deep research is unavailable in this environment (`just deep-research
METJA ribK --provider perplexity` failed on 2026-12-14: "Provider 'perplexity'
not available. Available: asta, openscientist, claude_code"); no other provider
was run. Built from the UniProt record and the two primary papers, both with
full text cached (PMID:26928142, PMID:26919468).

### Biology

- Sulfide-dependent, catalytic thiazole synthase: [source: PMID:26928142 "we demonstrate that the Thi4 ortholog from Methanococcus jannaschii uses exogenous sulfide and is catalytic"]; [source: PMID:26928142 "Unlike the ScThi4, MjThi4 can catalyze multiple turnovers because the sulfide is not enzyme derived."]
- The yeast sulfur-donor cysteine is replaced: [source: PMID:26928142 "In the ortholog from Methanococcus jannaschii (Mj0601, MjThi4), the active site cysteine of the yeast enzyme, is replaced by a histidine residue."] UniProt MUTAGEN H164C:
  still requires free sulfide.
- Iron: [source: PMID:26928142 "ADT was not formed in the absence of iron"]; about one
  iron per monomer after reconstitution; Mn, Co, Zn, Ni, Mg, Ca also support
  activity.
- Context: [source: PMID:26928142 "many Archaeal species contain an ortholog of the eukaryotic thiazole synthase (THI4p) and lack the bacterial thiazole biosynthesis genes"].
- Not an RuBP synthase: [source: PMID:26919468 "we were unable to demonstrate RuBP synthase activity using purified MjThi4, suggesting that in archaea the only function for the Thi4 orthologs is biosynthesis of the thiamin thiazole"].
- UniProt CATALYTIC ACTIVITY RHEA:55704, EC 2.4.2.59, ECO:0000269 from both
  papers; no PhysiologicalDirection line; homo-octamer.

### GOA rows (8) and decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0005506 iron ion binding | IBA, IDA, IEA | KEEP_AS_NON_CORE (all three) |
| GO:0009229 thiamine diphosphate biosynthetic process | IEA | ACCEPT |
| GO:0016763 pentosyltransferase activity | IEA UniRule | MODIFY -> NTR sulfide-dependent ADP thiazole synthase activity |
| GO:0052837 thiazole biosynthetic process | IBA, IDA, IEA | ACCEPT (all three) |

Added NEW GO:0005737 cytoplasm (IC) to anchor the core function location.

### Consistency with related reviews

- `genes/yeast/THI4` and `genes/SCHPO/thi2`: both MODIFY GO:0016763 to GO:0160205
  cysteine-dependent ADP thiazole synthase activity. This review deliberately
  differs: MjThi4 lacks the donor cysteine and uses free sulfide, so GO:0160205
  (EC 2.4.2.60, single turnover) would be wrong; the replacement is the proposed
  sulfide-dependent sibling. Stated in the GO:0016763 reason.
- Iron ion binding is KEEP_AS_NON_CORE in both yeast and S. pombe reviews; kept
  the same here.

### Gap check: is there a GO term for RHEA:55704?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy; case-insensitive regexes over `[Term]`
stanzas.

| query | hits |
|---|---|
| `RHEA:55704\b` | 0 |
| `RHEA:5570[567]\b` (directional children) | 0 |
| `EC:2\.4\.2\.59\b` | 0 |
| `sulfide-dependent` | 0 |
| `hydrogen sulfide \+ glycine` | 0 |
| `^name: .*thiazole synthase` | 3 (GO:0160205 cysteine-dependent ADP thiazole synthase; GO:1902507 thiazole synthase complex; GO:1990107 thiazole synthase activity, the bacterial ThiG reaction) |
| POSITIVE CONTROL `RHEA:55708\b` | 1 (GO:0160205) |
| control `EC:2\.4\.2\.60\b` | 1 (GO:0160205) |

GO:0160205 is `is_a GO:0016763 pentosyltransferase activity` (read from its
stanza); the proposed term goes beside it under GO:0016763.

### Proposal

`sulfide-dependent adenosine diphosphate thiazole synthase activity`, parent
GO:0016763, exactMatch RHEA:55704 and EC:2.4.2.59 (ENZYME name identical).
Matches the SSSOM staging comment.
