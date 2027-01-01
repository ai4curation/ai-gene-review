# ribK (Q60365, MJ0056, Methanocaldococcus jannaschii) notes

## Session 2026-12-14: new review, RHEA:25021 backing

### Deep research

`just deep-research METJA ribK --provider perplexity` failed on 2026-12-14
("Provider 'perplexity' not available. Available: asta, openscientist,
claude_code"). No other provider was run; no deep-research file exists. This
review is built from the UniProt record (fetched 2026-12-14) and the two primary
papers, both abstract-only in the cache (PMID:18073108, PMID:18245297).

### Biology

- MJ0056 is the riboflavin kinase of M. jannaschii and uses CTP as the donor:
  [source: PMID:18245297 "The riboflavin kinase in Methanocaldococcus jannaschii has been identified as the product of the MJ0056 gene."] and [source: PMID:18245297 "The unexpected features of the purified recombinant enzyme were its use of CTP as the phosphoryl donor and the absence of a requirement for added metal ion to catalyze the formation of FMN."]
- Independent structural and biochemical study: [source: PMID:18073108 "Mj0056 is unusual in utilizing CTP rather than ATP as the donor nucleotide, and sequence conservation in the relevant residues suggests that this is a general feature of archaeal riboflavin kinases."]
- In vivo effect of overexpression: [source: PMID:18245297 "Recombinant expression of the MJ0056 gene in Escherichia coli led to a large increase in the amount of flavin mononucleotide (FMN) in the E. coli cell extract."]
- Family: [source: PMID:18245297 "The enzyme represents a unique CTP-dependent family of kinases."] UniProt: archaeal riboflavin kinase family (Pfam PF01982
  CTP-dep_RFKase, HAMAP MF_01285).
- UniProt CATALYTIC ACTIVITY: RHEA:25021, EC 2.7.1.161, ECO:0000269 from both
  papers; no PhysiologicalDirection line, so the definition is written in the
  RHEA left-to-right direction. UniProt FUNCTION notes the papers disagree on
  whether ATP/GTP can serve as donors.
- Mg2+: UniProt FT BINDING Thr39/Asn41 for Mg2+ (ECO:0000269 PMID:18073108);
  the Mashhadi paper found no metal requirement and inhibition by some divalent
  metals. Treated as non-core.

### GOA rows (7) and decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0000166 nucleotide binding | IEA UniRule | MODIFY -> GO:0002135 CTP binding |
| GO:0000287 magnesium ion binding | IEA UniRule | KEEP_AS_NON_CORE |
| GO:0008531 riboflavin kinase activity | IEA InterPro2GO | MODIFY -> NTR CTP-dependent riboflavin kinase activity; source defect on IPR023470 mapping (wrong donor) |
| GO:0009231 riboflavin biosynthetic process | IEA InterPro2GO | REMOVE; source defects on IPR023470 and IPR023465 (repoint to GO:0009398) |
| GO:0009398 FMN biosynthetic process | IEA UniRule | ACCEPT (core process) |
| GO:0016301 kinase activity | IEA UniRule | MODIFY -> NTR |
| GO:0016773 phosphotransferase, alcohol acceptor | IEA InterPro/UniRule | MODIFY -> NTR |

Added NEW GO:0005737 cytoplasm (IC) to anchor the core function location
(soluble monomer, no signals; not assayed).

InterPro2GO lines verified in `rules/arba/_interpro2go.txt`:
IPR023465 and IPR023470 each map to GO:0008531 and GO:0009231; IPR023602 maps to
GO:0016773. GO:0008531 is defined `riboflavin + ATP = FMN + ADP + H+`
[RHEA:14357]; GO:0009231 has primary output riboflavin.

### Gap check: is there a GO term for RHEA:25021?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy. Queries are case-insensitive regexes run over
every `[Term]` stanza (stanza-aware Python grep; obo-grep.pl not installed).

| query | hits |
|---|---|
| `RHEA:25021\b` | 0 |
| `RHEA:2502[234]\b` (directional children) | 0 |
| `EC:2\.7\.1\.161\b` | 0 |
| `CTP-dependent riboflavin` | 0 |
| `riboflavin \+ CTP` | 0 |
| `^name: .*riboflavin kinase` | 1 (GO:0008531, ATP-defined) |
| POSITIVE CONTROL `RHEA:14357\b` | 1 (GO:0008531 riboflavin kinase activity) |
| control `EC:2\.7\.1\.26\b` | 1 (GO:0008531) |
| precedent `^name: .*(CTP\|GTP\|UTP)-dependent.*kinase` | 5, incl. GO:0141035 CTP-dependent diacylglycerol kinase activity (is_a GO:0016773) |

Conclusion: no GO term for CTP-dependent riboflavin kinase. The proposal goes
under GO:0016773 (EC 2.7.1.-; GO:0008531 is also under it), following the
GO:0141035 precedent.

### Proposal

`CTP-dependent riboflavin kinase activity`, parent GO:0016773, exactMatch
RHEA:25021 and EC:2.7.1.161 (ENZYME 2.7.1.161 "CTP-dependent riboflavin kinase",
reaction riboflavin + CTP = CDP + FMN + H(+)). Matches the SSSOM staging comment
for RHEA:25021 (projects/RHEA/rhea2go.sssom.yaml).
