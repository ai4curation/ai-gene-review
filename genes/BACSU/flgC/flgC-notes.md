# flgC (P24501, BSU16190) — curation notes

CACAO batch 4. Two CACAO rows, both IMP from PMID:25313396 (strain DS7303):
flagellum assembly and swarming motility. Both sound. Seven rows, all kept.

The near-twin of `flgB`: the second subunit of the proximal rod, encoded beside it,
identified with it in the same purified complex, and carrying the same two correct
electronic mappings (here from IPR006299, the FlgC signature itself). All verdicts
match flgB's, including the whole-organelle row as too general and the basal body
row accepted alongside the rod.

## The one difference from flgB, and it is a finding

Every comment on P24501 carries `ECO:0000250`, by similarity, and the entry's
protein existence is **level 3, inferred from homology**. P24500 (flgB) cites
`PubMed:9159525` with `ECO:0000269` on its FUNCTION, SUBUNIT and SUBCELLULAR
LOCATION lines.

But that paper identifies *both* proteins, in the same gel band:
[source: PMID:9159525 "The band at 20 kDa was a mixture of FIgB and FIgC, as revealed by two-dimensional gel analysis."] [source: PMID:9159525 "FIgB"] (the cached abstract renders both as) [source: PMID:9159525 "FIgC"].
So UniProt has the paper, has already read it for the partner protein in the same
band, and this entry still presents its content as a homology transfer.

Filed as a `MISSING_STATEMENT` defect against UNIPROT, `requested_change: CHECK`,
confidence `PROBABLE`. Deliberately not stronger: the abstract reports the band as a
mixture resolved by 2D gel and does not state separately which N-terminal sequence
came from which protein, so whether that meets UniProt's bar for a per-protein
experimental tag is their call. The request is to check the location line and the
protein existence level against the paper they already cite next door.

Calvo & Kearns independently name the rod of this organism as FlgB and FlgC
(PMID:25313396, Discussion), which is the second line supporting the rod term.
