# Notes: aadK

Focused AMR batch review. UniProt accession: P17585. Source organism: Bacillus subtilis (strain 168).

- UniProt/CARD provenance: `DR   CARD; ARO:3002627; aadK; ARO:0001004; antibiotic inactivation.`
- ARO-to-GO candidate: GO:0034068 (aminoglycoside nucleotidyltransferase activity) from `projects/ANTIMICROBIAL_RESISTANCE/data/candidate_new_annotations.tsv` and `projects/ANTIMICROBIAL_RESISTANCE/aro2go.sssom.yaml`.
- This is a DRAFT focused review intended to cover the AMR annotation gap; it has not had a gene-specific deep-research pass.

## Deep research (2026-12-27)

`just deep-research-claude-code BACSU aadK` was run for this gene and its report is committed verbatim as
`aadK-deep-research-claude-code.md`. It is cited as a `references` entry with quoted findings and a
`reference_review`, and from `core_functions.supported_by`. It is recorded as **corroboration**, not as
a primary source: its account of the reaction, the narrow substrate and donor specificity, and the small deletion
phenotype all agree with the curated UniProt statements already cited.

It is explicit about reading depth — which references it read as abstracts, which only as search
extracts — and marks its own inferences; nothing asserted in this review rests on an item it flagged as
inference. Two contributions are worth keeping:

- It states the regiochemistry plainly: AadK transfers **AMP from ATP onto the 6-hydroxyl of the
  streptidine ring** of streptomycin.
- It warns against confusing *aadK* with the similarly named **aadA** products, which are ANT(3″)(9)
  enzymes modifying streptomycin **at a different position**. That is exactly the distinction the
  proposed `streptomycin 6-adenylyltransferase activity` term is meant to make expressible — GO already
  has `GO:0009012` for the 3″ reaction and `GO:0050300` for phosphorylation at the same O-6, so 6-O
  adenylylation is the obvious gap in an otherwise position-resolved set.

## Two template rows removed, and why GO:0046677 was the wrong ask (2026-12-29)

Two leftover rows from the ARO-to-GO template draft survived the rewrite, both `RCA` with one-line
reasons. Both are now deleted.

- **`NEW GO:0034068`** was simply redundant: the four `MODIFY` rows on `GO:0070566` already propose
  `GO:0034068` as their replacement term, so the review was asking for the same term twice.
- **`NEW GO:0046677`** was worse than redundant. Checked against QuickGO on 2026-12-29,
  **`GO:0046677` is an ancestor of `GO:0071239` cellular response to streptomycin** (ancestor list:
  GO:0008150, GO:0046677, GO:0042221, GO:1901701, GO:1901700, GO:0046679, GO:1903416, GO:0009987,
  GO:0051716, GO:0071236, GO:0050896, GO:0070887). AadK already carries `GO:0071239` **by IDA twice
  and IMP**. Proposing the ancestor of an experimentally supported descendant is exactly what
  CLAUDE.md forbids: "Reject a term that is an ancestor or descendant of another you are proposing,
  or of one the gene already carries. That is redundancy, not added coverage."

`core_functions.directly_involved_in` named `GO:0046677` for the same reason and is repointed to
`GO:0071239`, the term the gene actually carries. That also cleared a real validator warning
(`Process term GO:0046677 is not reflected in existing_annotations`) which only appeared once the
row was gone — the warning was latent while the redundant row propped it up.

### A query artifact this exposed, affecting three other reviews

The `hph`, `strB` and `apmA` reviews each cited **"AadK P17585 (IDA and IMP)"** in their `GO:0046677`
comparator lists. That is wrong. Queried per accession, P17585 carries **no direct `GO:0046677` row at
all** — it carries `GO:0071239` by IDA and IMP, and nothing else in the biological-process aspect. The
claim came from a term-id query that returns *descendant* annotations as hits, so AadK appeared under
`GO:0046677` because of `GO:0071239`. A false positive produced by the query shape, not by the data.

All three reviews now state the descendant and its codes instead. The other seven comparators in those
lists were re-checked one accession at a time and **all carry `GO:0046677` directly** (P00551 IEA,
P00552 IEA, P0A0D2 IEA+IMP, P05058 IEA, A8Z522 IEA, P05789 IEA, Q06DK7 IEA), so the comparator
conclusion stands; only the AadK item was overstated.

Worth recording as a method note: the campaign has now hit the inverse error twice. A malformed query
returning a clean *negative* is the documented trap in CLAUDE.md; this is a descendant-inclusive query
returning a false *positive*, which is harder to notice because a positive is what you were hoping for.

## 2026-12-30: finished the four under-reviewed parts of this file

Round 5 made this file's template rows load-bearing by repointing
`core_functions.directly_involved_in` to `GO:0071239`, and the round-5 review was right that the
three rows it now rests on had never actually been reviewed. Fixed here, with no action or term
changed:

- **The three `GO:0071239` rows** carried one boilerplate reason — "The CARD/ARO determinant
  identity supports an antibiotic-resistance biological role" — which justifies an annotation by a
  resource's classification rather than by anything shown about the gene, the same shape as the `DR
  CARD` support on the row deleted in round 5. Each row now argues from its own reference:
  PMID:17609790 is the decoy-acceptor experiment (occupying the enzyme's acceptor site with free
  streptidine restores streptomycin's activity, which is what ties the drug response causally to
  this enzyme); PMID:3137862 identified the adenylylated streptomycin that *B. subtilis* makes;
  PMID:8293959 is the deletion mutant. The participation test in CLAUDE.md is answered explicitly —
  the gene product is the entity that modifies the drug, so `involved_in` is right, and the IMP row
  says so, since a mutant phenotype alone shows only that the gene is required.
- **The two cytoplasm rows** said only that the location "is consistent with the protein type".
  The actual provenance is in the deep research and the UniProt record: the cytoplasmic call comes
  from the 1987 purification (Ref.5), which UniProt cites as `ECO:0000305|Ref.5`. Both rows now say
  that, and say why `ACCEPT` rather than a general-term demotion is right here — BACSU is a
  prokaryote, where cytoplasm is the main localisation contrast and therefore informative
  (`projects/CYTOPLASM.md`). There is no imaging or fractionation study resolving anything finer.
- **The five primary references** had `findings: []` and no `reference_review`, although all four
  PMIDs are cached with abstracts, as `ant` and `knt` already adjudicate theirs. Each now carries
  findings and a verdict. Two caveats worth keeping visible: PMID:3137862 is a half-page note whose
  cache holds the title and header with no abstract body, so its finding carries no quotation
  rather than a fabricated one; and the 1987 paper has no PMID and is not cached at all, so its
  claims are attributed to the UniProt record that cites it. The two kinetic datasets on the record
  (Ref.5 and PMID:17609790) differ by about 500-fold in KM and 15,000-fold in Vmax and must not be
  combined — that is recorded on the 1987 reference.
- **The top-level description** was still the template ("UniProt/CARD identify this entry as…",
  naming the accession), the provenance framing cleaned from seven other files in round 4. It now
  states the chemistry: adenylyl transfer from ATP to the 6-hydroxyl of streptomycin's streptidine
  ring, the narrow specificity on both the acceptor and the donor side, the fold and homodimer, and
  the fact that the gene is chromosomal and confers only low-level resistance.

`just validate BACSU aadK` passes, and `record_section` values were filled by
`just backfill-record-sections` rather than written by hand.

## Three corrections from the round-6 review's non-blocking suggestions (2026-12-31)

**The term request contained a false claim, and correcting it strengthens the request.** It said
"neither rhea2go nor ec2go can reach the entry". ec2go *can*: line 2705 of the cached mapping file is
`EC:2.7.7.- > GO:nucleotidyltransferase activity ; GO:0016779`, and this entry's `DE` line carries
`EC=2.7.7.-`. The accurate version is the better argument — the only mapping that reaches aadK lands
**three levels above the reaction**, and `GO:0016779` is **not on the GOA** (checked: zero rows), so
the mapping does not fire in practice. Now quoted from the committed file rather than asserted.

**aadK has its own crystal structure, which the review did not mention.** `DR PDB; 2PBE; X-ray; 2.65 A;
A=2-284`. The `suggested_questions` entry had said the active site "is assigned only by fold
similarity", which understates the position: the fold is not inferred, it is solved. What is missing is
functional assignment *within* it — the record carries **no `ACT_SITE` and no `BINDING` feature**
(checked: zero of each) and no catalytic residue has been tested. That makes the proposed mutagenesis a
narrow, targeted experiment rather than a survey, which is a better proposal than the original wording
conveyed.

**Agersø, not Agerso.** The deep research spells it with the slashed o; the review had dropped it. It is
a real person's name, so the spelling is not cosmetic.

None of the three was blocking, and the reviewer said in terms that no curation item remained
outstanding. The first is fixed regardless, because a verified false statement in a curated file is not
something to leave standing once it has been pointed out.
