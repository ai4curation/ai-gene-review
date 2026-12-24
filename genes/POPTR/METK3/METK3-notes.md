# METK3 notes

- Reviewed GOA against `METK3-uniprot.txt` and `METK3-goa.tsv`.
- Core interpretation: Cytosolic S-adenosylmethionine synthase that converts L-methionine and ATP to S-adenosyl-L-methionine.
- Main evidence source: [file:POPTR/METK3/METK3-uniprot.txt].

## Re-review 2026-12-22 (second look, no history record existed)

Refetched UniProt and GOA. GOA had **two new rows** since the first review: an IBA for
`GO:0004478` methionine adenosyltransferase activity and an IBA `is_active_in` `GO:0005829`
cytosol, both from GO_REF:0000033. Both reviewed (ACCEPT) and no PENDING left. The earlier review
had no tree evidence at all; `just phylo POPTR METK3` was run and the three IBA rows now cite the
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

METK3 and METK5 differ at only two residues (Pro102/Val187 vs Ser102/Ile187), which prompted a check
of whether they are two genes. They are not, as far as one assembly can show: both cDNAs map to a
single locus on chromosome 8, and the assembled genome carries the METK5 base at eight of the eleven
positions where the cDNAs differ and the METK3 base at two — one heterozygous locus, sequenced twice.
See `genes/POPTR/METK5/METK5-bioinformatics/RESULTS.md`. Recorded as a SUSPECTED gene-model issue in
both reviews rather than acted on: exact-match mapping cannot exclude a tandem duplication that this
assembly collapsed.

### PR review follow-up (2026-12-22): identity figure now has provenance

The ISS row's reason quoted a percent identity to Q96551 that no committed analysis produced. Added
`pairwise_identity.py` to `genes/POPTR/METK5/METK5-bioinformatics/`, which globally aligns the five
poplar proteins, the ISS donor and the four Arabidopsis MATs (standard library, sequences fetched at
run time), and the row now cites the result table: METK3 is **93.4%** identical to Q96551 over the
length of the longer sequence. The reason also now leads with the real evidence for the transfer,
which is the `ECO:0000250|UniProtKB:Q96551` tags on this record's own FUNCTION, CATALYTIC ACTIVITY
and COFACTOR lines, rather than with the number.

The calculation also settles the identity question the locus analysis raised: METK3 and METK5 are
99.5% identical (393 of 395), which is their two-residue difference and nothing else, while the next
closest pair of poplar paralogues is 94.4% and the two genuinely distinct Arabidopsis type I
paralogues SAM1 and SAM2 are 96.4%.

Corrected in a second review round: the identity table printed the alignment's match-state column
count where its header said "longer length", so four of five rows did not divide out to the stated
percent (METK5's `367 / 393` evaluated to 93.4%, which is METK3's figure — it looked like a
transposition). The percentages were right all along; the column label was not. The table now gives
identities, aligned columns and longer length separately, so every row reconciles from its own
numbers, and the script asserts the percent is over the longer length.

Also corrected: the new identity finding had been inserted above the existing locus quote, leaving
that quote attached to the identity statement it does not support. Each finding now carries its own
evidence. `just validate-quotes` could not have caught this — the quote is verbatim either way.
