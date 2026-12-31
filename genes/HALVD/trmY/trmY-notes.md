# trmY (D4GTL8, HVO_1989, Haloferax volcanii) notes

## Session 2026-12-14: new review, RHEA:55292 backing

### Deep research

Perplexity deep research is unavailable in this environment (failed on
2026-12-14: "Provider 'perplexity' not available. Available: asta,
openscientist, claude_code"); no other provider was run. Built from the UniProt
record and the two primary papers (both abstract-only in cache:
PMID:22274953, PMID:22274954).

### Backer choice

Two Swiss-Prot entries carry RHEA:55292 with ECO:0000269: D4GTL8 (H. volcanii,
HVO_1989) and Q59034 (M. jannaschii, MJ1640). Both cite the same two papers.
The in vitro reconstitution used the M. jannaschii protein; the gene deletion
(loss of m1Psi from tRNA, complemented by the Halobacterium orthologue) is on
HVO_1989. Kept D4GTL8, the suggested backer, since its own evidence is
experimental and it carries the GOA IMP rows.

### Biology

- [source: PMID:22274953 "Analyses of modified base contents indicated that while m(1)Ψ was present in tRNA extracted from the wild-type strain, it was absent from tRNA extracted from the mutant strain."]
- [source: PMID:22274953 "The methylation reaction is AdoMet dependent."] and the pathway
  is sequential, Pus10 then TrmY: [source: PMID:22274953 "the sequential pathway of m(1)Ψ54 formation in Archaea was reconstituted."]
- [source: PMID:22274954 "Here, we present biochemical and genetic evidence that the two homologous proteins, Mja_1640 (COG 1901, Pfam DUF358) and Hvo_1989 (Pfam DUF358) from Methanocaldococcus jannaschii and Haloferax volcanii, respectively, are representatives of the methyltransferase responsible for this modification."]
- No growth phenotype: [source: PMID:22274954 "the in-frame deletion of the pseudouridine N1-methyltransferase gene in H. volcanii did not result in a discernable phenotype"].
- UniProt: RHEA:55292, EC 2.1.1.257 (HAMAP + ECO:0000269 both papers); cytoplasm
  and homodimer by HAMAP rule; no PhysiologicalDirection.

### GOA rows (8) and decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0005737 cytoplasm | IEA | ACCEPT |
| GO:0008175 tRNA methyltransferase activity | IEA, IMP x2 | MODIFY -> NTR tRNA (pseudouridine(54)-N1)-methyltransferase activity |
| GO:0008757 SAM-dependent methyltransferase activity | IEA | MODIFY -> NTR |
| GO:0030488 tRNA methylation | IEA, IMP x2 | ACCEPT (core process) |

GO:0016300 tRNA (uridine) methyltransferase activity was considered as a
replacement and rejected: it is defined on uracil residues, and GO keeps the
pseudouridine methyltransferases apart (GO:0070037 rRNA (pseudouridine)
methyltransferase is is_a GO:0008649, not under an rRNA uridine term).

### Gap check: is there a GO term for RHEA:55292?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy; case-insensitive regexes over `[Term]`
stanzas.

| query | hits |
|---|---|
| `RHEA:55292\b` | 0 |
| `RHEA:5529[345]\b` (directional children) | 0 |
| `EC:2\.1\.1\.257\b` | 0 |
| `pseudouridine.{0,20}methyltransferase` | 3 (all rRNA: GO:0070037, GO:0070038, GO:7770167) |
| `methylpseudouridine` | 3 (GO:0070038, GO:0106388, GO:7770167; none tRNA) |
| POSITIVE CONTROL `RHEA:46696\b` (rRNA Psi N1-methylation) | 1 (GO:7770167 rRNA (pseudouridine-N1-)-methyltransferase activity) |
| control `EC:2\.1\.1\.260\b` | 1 (GO:7770167) |

GO:0008175 has the per-nucleoside children GO:0016300 (uridine), GO:0016423
(guanine), GO:0016426 (adenine), GO:0016427 (cytidine). GO:7770167 is
`is_a GO:0008170` and `is_a GO:0070037`.

### Proposal

`tRNA (pseudouridine(54)-N1)-methyltransferase activity`, parent GO:0008175,
exactMatch RHEA:55292 and EC:2.1.1.257 (ENZYME "tRNA
(pseudouridine(54)-N(1))-methyltransferase"). Matches the SSSOM staging comment.
Justification suggests GO may also add is_a GO:0008170, as for GO:7770167.
