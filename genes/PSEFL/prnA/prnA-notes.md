# prnA (P95480, tryptophan 7-halogenase PrnA, Pseudomonas fluorescens) notes

## Session 2026-12-17: new review, RHEA:26494 backing

### Backer choice

P95480 is the entry named in the staged SSSOM comment for RHEA:26494 and is the
right backer: it carries the reaction in CC CATALYTIC ACTIVITY with experimental
evidence (ECO:0000269 PubMed:33465708 and PubMed:9537395) plus a
PhysiologicalDirection line (left-to-right, RHEA:26495, ECO:0000269
PubMed:9537395), and it is the structurally characterised reference enzyme for
tryptophan 7-halogenation (PDB 2APG, 2AQJ, 2AR8, 2ARD, 2JKC).

### Deep research

`just deep-research PSEFL prnA --provider perplexity` is unavailable in this
environment (the provider is not registered). `--provider asta` ran but returned
20 papers unrelated to this gene (database and genome-annotation papers), so the
output was discarded and no deep-research file is kept. This review is built from
the UniProt record (fetched 2026-12-17) and the cited primary papers; the
structural paper (PMID:16195462) and the mechanism paper (PMID:33465708) are
cached with full text, the rest abstract-only.

### Biology

- Function: [source: PMID:9537395 "The prnA gene product catalyzes the chlorination of L-tryptophan to form 7-chloro-L-tryptophan."] This is the first committed step
  of pyrrolnitrin biosynthesis; prnB, prnC and prnD carry out the following
  steps, and the operon order matches the pathway order.
- Pathway requirement: [source: PMID:9172332 "Deletion mutations in any of the four genes resulted in a pyrrolnitrin-nonproducing phenotype."] and the four genes
  transferred to E. coli suffice for pyrrolnitrin production.
- Regiospecificity and mechanism: [source: PMID:16195462 "PrnA catalyzes the regioselective chlorination of the 7-position of tryptophan (15)."];
  [source: PMID:16195462 "Tryptophan and flavin adenine dinucleotide (FAD) are separated by a 10 angstrom-long tunnel and bound by distinct enzyme modules."];
  [source: PMID:16195462 "The resulting HOCl is guided through the tunnel to tryptophan, where it is activated to participate in electrophilic aromatic substitution."]
- Chloride site and FAD module: [source: PMID:16195462 "Cl− is bound in a pocket on one face of the isoalloxazine ring (Fig. 1B) and makes contacts with the amide nitrogen atoms of T348 and G349."]; [source: PMID:16195462 "The FAD module is conserved in halogenases and is related to flavin-dependent monooxygenases."] The relation
  to monooxygenases is a fold relation, not a shared reaction outcome: no oxygen
  atom is incorporated into the product (O2 leaves as water; see the Rhea
  equation).
- Comparative kinetics with other tryptophan halogenases: [source: PMID:33465708 "To explore whether Thal represents a halogenase which can catalyze a reasonable halogenation reaction, multiple turnover reactions of Thal were carried out and compared with the reactions of PrnA and PyrH."] That paper is primarily about
  Thal (tryptophan 6-halogenase), with PrnA assayed as a comparator; UniProt
  cites it with ECO:0000269 on the PrnA reaction line, so the full text does
  cover this enzyme.
- UniProt CC MISCELLANEOUS records the HOCl-versus-chloramine mechanistic debate
  with RebH; not an annotation issue here.
- Quaternary structure: homodimer (ECO:0000269 PubMed:16195462, PubMed:18979475).
- No SUBCELLULAR LOCATION in the record, and no location row in GOA. A cytoplasm
  row was considered and not added: nothing in the record or the papers bears on
  the compartment beyond the absence of a signal peptide, which on its own is a
  single line of evidence.

### Related reviews checked

- genes/DICDI/chlA and genes/DICDI/dmtA (Dictyostelium flavin-dependent
  halogenase of DIF-1 biosynthesis). chlA ACCEPTs GO:0140907 flavin-dependent
  halogenase activity as its core MF and marks the InterPro-derived GO:0004497
  monooxygenase activity row as over-annotated, with the reasoning that the
  enzyme chlorinates rather than incorporating oxygen. I use the same action and
  the same reasoning for the GO:0004497 row here, and add GO:0140907 as a NEW row,
  so the two reviews agree. chlA additionally has per-substrate GO terms
  (GO:0106266); the equivalent per-substrate term for tryptophan 7-chlorination
  does not exist, which is what this review proposes.
- genes/ECOLI/pyrH is the pyrimidine kinase, not the tryptophan 5-halogenase of
  the same name; no overlap.

### GOA rows (2) and decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0003824 catalytic activity | IEA ARBA00027533 | TOO_GENERAL (GO:0140907 asserted below; precedent genes/SCHPO/ade5) |
| GO:0004497 monooxygenase activity | IEA InterPro:IPR006905 | MARK_AS_OVER_ANNOTATED; source defect on the IPR006905 mapping |

NEW rows: GO:0140907 flavin-dependent halogenase activity (IDA), GO:0071949 FAD
binding (IDA), GO:0017000 antibiotic biosynthetic process (IC).

InterPro2GO line verified in `rules/arba/_interpro2go.txt`:
`InterPro:IPR006905 Flavin-dependent halogenase > GO:monooxygenase activity ;
GO:0004497`. Since GO:0140907 flavin-dependent halogenase activity now exists
(created 2022), this mapping should be repointed; recorded as a source defect
with requested_change REPOINT and confidence CONFIRMED. No other review in
genes/ records a defect on IPR006905 (checked by grep), so there is no earlier
entry to match.

### Gap check: is there a GO term for RHEA:26494?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy. Case-insensitive regexes over every `[Term]`
stanza (stanza-aware Python grep; obo-grep.pl not installed).

| query | hits |
|---|---|
| `RHEA:2649[4-7]\b` (RHEA:26494 and its directional children) | 0 |
| `EC:1\.14\.19\.9\b` | 0 |
| `tryptophan 7-halogenase\|7-chloro-L-tryptophan\|tryptophan halogenase` | 0 |
| `tryptophan.*(chlor\|halogen)\|(chlor\|halogen).*tryptophan` | 0 |
| `pyrrolnitrin` | 0 |
| `^name: (.*[^e]\|)halogenase` | 2 (GO:0140906 halogenase activity, GO:0140907 flavin-dependent halogenase activity) |
| `^is_a: GO:0140907\b` (existing children) | 0 |
| POSITIVE CONTROL `RHEA:13881\b` | 1 (GO:0047113 aldehyde dehydrogenase (quinone) activity) |
| control `EC:1\.14\.19\.-` via `^id: GO:0016717$` | 1 (GO:0016717, the EC 1.14.19.- class) |

Conclusion: no GO term for tryptophan 7-halogenase. GO:0140907 is the generic
flavin-dependent halogenase and has no children yet, so the new term becomes its
first child. Also noted: GO has no pyrrolnitrin biosynthetic process term
(0 hits); the review therefore uses GO:0017000 antibiotic biosynthetic process
for the pathway role and raises the missing pathway term as a question rather
than proposing a second term in this PR.

### Proposal

`tryptophan 7-halogenase activity`, parent GO:0140907 (checked in the obo
snapshot: GO:0140907 is_a GO:0140906, which is_a GO:0016705), exactMatch
RHEA:26494 and EC:1.14.19.9. Matches the SSSOM staging comment for RHEA:26494.
The definition is written in the RHEA left-to-right direction, which UniProt also
records as the physiological direction (RHEA:26495, ECO:0000269 PubMed:9537395).
Rhea and UniProt write the halide as "chloride" and the product as
"7-chloro-L-tryptophan"; EC 1.14.19.9 uses the same wording, so no naming
mismatch to reconcile.
