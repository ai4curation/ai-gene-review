# METK2 notes

- Fetched with `just fetch-gene POPTR METK2`.
- Curated as a cytosolic S-adenosylmethionine synthase. The core function is methionine adenosyltransferase activity in S-adenosylmethionine biosynthesis; ATP binding is retained as non-core co-substrate binding.

- Addressed PR #469 review on 2026-05-10: replaced the uninformative catalytic-activity section header with the full UniProt reaction string: `Reaction=L-methionine + ATP + H2O = S-adenosyl-L-methionine + phosphate`.

## Re-review 2026-12-22 (second look, no history record existed)

Refetched UniProt and GOA. GOA had **two new rows** since the first review: an IBA for
`GO:0004478` methionine adenosyltransferase activity and an IBA `is_active_in` `GO:0005829`
cytosol, both from GO_REF:0000033. Both reviewed (ACCEPT) and no PENDING left. The earlier review
had no tree evidence at all; `just phylo POPTR METK2` was run and the three IBA rows now cite the
extract.

Changes to earlier actions:

- **`GO:0005737` cytoplasm: ACCEPT → TOO_GENERAL.** `projects/CYTOPLASM.md` forbids accepting a
  cytoplasm row in a eukaryote, and the review now asserts cytosol (which GO places under cytoplasm)
  with the stronger `is_active_in` qualifier. The row is a keyword mapping with no evidence of its
  own that could resolve the location, so it is not MODIFYed.
- **`core_functions.locations`: cytoplasm → cytosol**, for the same reason; the new IBA row
  supports it.
- **ATP binding** stays KEEP_AS_NON_CORE, with its reason reworded to say it is part of the catalytic
  activity rather than a separate function.

Quote problems fixed. The ISS row was supported by the UniProt `EC=2.5.1.6` line, a label rather
than evidence; it now cites the FUNCTION and SIMILARITY text, and names the actual ISS donor
(Catharanthus roseus Q96551), which the earlier review did not mention even though it is the entry
every by-similarity line in this record points to.

The description was rewritten to say what is and is not known for the poplar protein: the enzyme has
not been assayed, and its function rests on family inference plus a curator ISS. Added
[PMID:32057875], a structural paper on Arabidopsis and Medicago MATs, which establishes that plant
MATs are dimers (not the tetramers of the bacterial and animal enzymes), that plants have type I and
type II MATs, and that plants lack the MAT regulatory subunit — none of which was in the earlier
review. A knowledge gap records that no poplar paralogue has been perturbed, so their division of
labour is unknown.

All five poplar reviews were rewritten from one template in the same pass, so their actions, reasons
and evidence are now consistent; before this they ranged from a 326-line review with retrospective
SPKW analysis to a 146-line stub, with different actions on the same rows.

The falcon report's SAMS2 co-expression claim is now cited from the primary paper
([PMID:31781142] "genes encoding S-adenosylmethionine synthetase 2, PAL, COMT, 4-coumarate:CoA
ligase 4CL, and laccase were up-regulated in PS2 and PS3 samples"), not from the report. That paper
identifies the gene only by name on a microarray, with no accession or Potri identifier, so it
cannot be attached to A9PDZ7; the description now says so. The falcon claim that plant MATs are
nuclear as well as cytoplasmic is not used: it traces to a secondary review and no poplar data
support it. Because neither claim is now cited from the report itself, `just validate` warns that no
annotation references the deep-research file; that is deliberate.

### PR review follow-up (2026-12-22): identity figure now has provenance

The ISS row's reason quoted a percent identity to Q96551 that no committed analysis produced. Added
`pairwise_identity.py` to `genes/POPTR/METK5/METK5-bioinformatics/`, which globally aligns the five
poplar proteins, the ISS donor and the four Arabidopsis MATs (standard library, sequences fetched at
run time), and the row now cites the result table: METK2 is **94.7%** identical to Q96551 over the
length of the longer sequence. The reason also now leads with the real evidence for the transfer,
which is the `ECO:0000250|UniProtKB:Q96551` tags on this record's own FUNCTION, CATALYTIC ACTIVITY
and COFACTOR lines, rather than with the number.

Corrected in a second review round: the identity table printed the alignment's match-state column
count where its header said "longer length", so four of five rows did not divide out to the stated
percent (METK5's `367 / 393` evaluated to 93.4%, which is METK3's figure — it looked like a
transposition). The percentages were right all along; the column label was not. The table now gives
identities, aligned columns and longer length separately, so every row reconciles from its own
numbers, and the script asserts the percent is over the longer length.
