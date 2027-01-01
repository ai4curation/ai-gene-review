# nanM (P39371, E. coli K-12) notes

## Session 2026-12-14: new review, RHEA:25233 backing

### Deep research

`just deep-research ECOLI nanM --provider perplexity` failed on 2026-12-14
("Provider 'perplexity' not available. Available: asta, openscientist,
claude_code"). No deep-research file exists; this review is built from the UniProt
record and the cached primary papers (PMID:18063573 abstract; PMID:33895133 full
text).

### Biology

- NanM (formerly YjhT) is a periplasmic Kelch-type six-bladed beta-propeller that
  accelerates the equilibration of the alpha- and beta-anomers of
  N-acetylneuraminate (Neu5Ac): [source: PMID:18063573 "This protein is able to accelerate the equilibration of the alpha- and beta-anomers of the sialic acid N-acetylneuraminic acid, thus describing a novel sialic acid mutarotase activity."]
- Structure and location: [source: PMID:18063573 "The structure of this periplasmic protein, solved to 1.5A resolution, reveals a dimeric 6-bladed unclosed beta-propeller"]. Glu-209 and Arg-215 are important for activity [source: PMID:18063573 "Mutagenesis of conserved residues in YjhT demonstrated an important role for Glu-209 and Arg-215 in mutarotase activity."]
- Physiological rationale: sialic acid is released from host sialoconjugates as the
  alpha-anomer, and NanM gives a growth advantage on alpha-Neu5Ac [source: PMID:18063573 "the ability to utilize alpha-N-acetylneuraminic acid released from complex sialoconjugates in vivo provides a physiological advantage to bacteria containing YjhT"].
- Mechanism: the anomerisation passes through the open (linear) form, which is
  also the true substrate of the cytoplasmic aldolase NanA [source: PMID:33895133 "NanM interconverts the alpha and the beta-anomers via the open form."]. NanM cannot
  supply NanA in vivo because of its periplasmic location [source: PMID:33895133 "Due to its location in the periplasmic space, NanM cannot provide the aldolase, a cytoplasmic enzyme, with the linear form of Neu5Ac."]; the cytoplasmic anomerase is YhcH
  (NanQ), which is about tenfold less efficient [source: PMID:33895133 "These experiments demonstrated that YhcH catalyzes a full anomerase reaction, though less efficiently than NanM."].
- UniProt CATALYTIC ACTIVITY: RHEA:25233, EC 5.1.3.24, ECO:0000269 PubMed:33895133,
  with PhysiologicalDirection lines for both directions (a mutarotase equilibrates
  anomers; neither direction is privileged).

### GOA rows

- GO:0016857 (IDA PMID:18063573; IEA UniRule): the evidence identifies the exact
  reaction (Neu5Ac mutarotation), so both rows are MODIFY to the proposed
  N-acetylneuraminate mutarotase activity term.
- GO:0019262 N-acetylneuraminate catabolic process (IMP): accepted as the process
  the activity serves (supply of the anomer consumed by uptake/NanA pathway).
- GO:0042597 periplasmic space (EXP, IEA): MODIFY to GO:0030288 outer
  membrane-bounded periplasmic space, which the gene already carries (IDA x2) and
  which is_a GO:0042597 (checked in the go-edit.obo snapshot below).
- GO:0042803 protein homodimerization (IDA): crystal structure dimer; non-core.

### Gap check: is there a GO term for RHEA:25233?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy. Queries (`grep -c -i -E`):

| query | hits |
|---|---|
| `RHEA:25233` | 0 |
| `RHEA:2523[45]` (directional children) | 0 |
| `EC:5.1.3.24` | 0 |
| `neuraminate (mutarotase\|anomerase\|epimerase)` | 0 |
| `sialic acid (mutarotase\|anomerase\|epimerase)` | 0 |
| `^name: .*mutarotase` | 2 (GO:0036373 L-fucose mutarotase, GO:0062192 L-rhamnose mutarotase) |
| POSITIVE CONTROL `RHEA:25580` (L-fucose mutarotation) | 2 (def and xref of GO:0036373) |

Conclusion: no GO term for Neu5Ac mutarotation. The positive control and the
`mutarotase` name query show the query style finds the existing per-sugar
mutarotase terms, both `is_a GO:0016857` (checked by reading their stanzas), so
the proposed term goes beside them under GO:0016857.

### Proposal

`N-acetylneuraminate mutarotase activity`, parent GO:0016857, exactMatch
RHEA:25233 and EC:5.1.3.24 (ENZYME 5.1.3.24 "N-acetylneuraminate epimerase" has
the single reaction N-acetyl-alpha-neuraminate = N-acetyl-beta-neuraminate).
Definition written in the RHEA:25233 direction.

## 2026-12-14 revision (PR review)

- GO:0042597 IEA row reason now states that the refinement to GO:0030288 rests on
  the taxon (diderm E. coli) and the EXP/IDA rows, not on the SubCell keyword.
