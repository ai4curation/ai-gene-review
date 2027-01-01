# mglA (P0AAG8, E. coli K-12) notes

## Session 2026-12-14: new review, RHEA:72531 backing

### Deep research

Perplexity deep research is not available in this environment (2026-12-14:
"Provider 'perplexity' not available. Available: asta, openscientist,
claude_code", tried for nanM in the same session). This review uses the UniProt
record and the cached abstracts of the GOA papers.

### Biology

- MglA is the nucleotide-binding (ATPase) subunit of the MglABC ABC importer for
  D-galactose and methyl beta-D-galactoside. MglB is the periplasmic
  galactose-binding protein (also the galactose chemoreceptor), MglC the integral
  membrane permease subunit.
- Operon and domain structure: [source: PMID:1719366 "The amino-terminal and carboxyl-terminal halves of this protein are homologous to each other and each half contains a putative nucleotide binding site."]
- mglA is required for transport: [source: PMID:6807987 "Three genes (mglA, mglB, and mglC) required for active transport of substrate by the methylgalactoside permease were identified"]; [source: PMID:4359648 "they must be components of the galactose transport machinery since mutants defective in mglA or mglC, or both, showed strongly reduced transport"].
- Membrane association and inferred energy-coupling role: [source: PMID:6294056 "a peripheral membrane protein that may be involved in energy linkage"]; the mglA
  product is "tightly associated with the membrane" (same paper).
- No purified-protein ATPase or reconstitution study of MglABC is cached; the ATP
  hydrolysis role rests on the ABC domain architecture (Walker A at 46-53, two ABC
  domains) and the family.

### Consistency with other ABC ATPase reviews in the repo

genes/ECOLI/metN and genes/ECOLI/rbsA (the closest relative: carbohydrate-importer
NBD with two fused ABC domains) both: ACCEPT the substrate transporter-activity
rows for the NBD while noting that the activity belongs to the complex; give the
core function as molecular_function GO:0016887 ATP hydrolysis activity with
contributes_to the transporter activity; MODIFY generic `membrane` to plasma
membrane; MODIFY ARBA `monosaccharide transmembrane transport` to the specific
sugar process. metN records a SUSPECTED/CHECK WRONG_QUALIFIER source defect
(enables -> contributes_to) on its transporter rows. This review follows the same
pattern. Unlike rbsA, there is no existing ABC-type term for the substrate to
MODIFY towards, so the transporter rows are accepted at GO:0015592 / GO:0005354
(as metN does for GO:0015191) and the ABC-type methylgalactoside term is proposed.

### Gap check: GO term for RHEA:72531

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy. Queries (`grep -c -i -E`):

| query | hits |
|---|---|
| `RHEA:72531` | 0 |
| `RHEA:7253[23]` | 0 |
| `EC:7.5.2.11` | 0 |
| `methyl[- ]beta[- ]D[- ]galactoside` | 2 (GO:0015592 logical definition; an unrelated fucosidase definition) |
| `methylgalactoside` | 14 (GO:0015592, GO:0015765 and their synonyms; no ABC-type term) |
| `^name: .*galactose.*(ABC\|ATPase\|importing)` | 1 (GO:0102014 beta-D-galactose-importing ATPase activity, RHEA:30011) |
| POSITIVE CONTROL `RHEA:29903` (ABC-type D-ribose) | 2 (def/xref of GO:0015611) |

Conclusion: no ABC-type methyl-beta-D-galactoside term. GO:0015592 is the
non-energy-specific transporter term (logical definition: transmembrane
transporter activity with has_primary_input CHEBI:17540 methyl beta-D-galactoside).
Existing ABC-type sugar terms (GO:0015611 D-ribose, GO:0015612 L-arabinose,
GO:0015614 D-xylose, GO:0015423 maltose, GO:0103116 D-galactofuranose) are all
defined as GO:0140359 ABC-type transporter activity plus has_primary_input; the
proposal uses the same pattern, which would also classify it under GO:0015592.

### Related gap, not proposed here

The D-galactose half of EC 7.5.2.11 (RHEA:60156) is staged in the RHEA SSSOM as
broadMatch GO:0015407 ABC-type monosaccharide transporter activity. GO:0102014
"beta-D-galactose-importing ATPase activity" is anomer-specific and its definition
text says "beta-D-galactoside", so it does not fit cleanly either. Left as a
suggested question.

## 2026-12-14 revision (PR review)

- Dropped the second core function that carried the complex-level
  proposed_molecular_function ("ABC-type methyl-beta-D-galactoside transporter
  activity"): MglA alone does not carry the transporter activity. The first core
  function's description now names RHEA:72531 as the complex-level reaction backing
  the proposal; the proposed_new_terms entry is unchanged.
- Added a BIOLOGY knowledge gap (MF_DARK) for the missing purified MglA ATPase /
  MglABC reconstitution, resolved by the existing suggested experiment.
