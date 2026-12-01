# recQ curation notes

## 2026-08-08 pathway pass

The target catalytic description couples ATP hydrolysis to 3'-5' duplex-DNA
unwinding [file:PSEPK/recQ/recQ-uniprot.txt, "translocating in the 3'-5'
direction.; EC=5.6.2.4;"]. E. coli genetics supports cooperation of RecQ and
RecJ in presynaptic gap extension [PMID:35653392, "the extension of the ssDNA
gap (mediated by the nuclease RecJ and the helicase RecQ)"].

The imported replisome `part_of` annotation is not retained. It comes from a
broad TreeGrafter node, whereas the locally grounded RecQ PAINT node supports
chromosome/cytoplasm locations and helicase functions but not stable replisome
membership. Replication-associated activity alone is insufficient for a
complex-membership assertion.

## 2026-12-01 correction: the replisome provenance argument above is inverted

The paragraph above has the two PAINT nodes the wrong way round, and the
`GO:0030894` row has been changed from `REMOVE` to `UNDECIDED` accordingly.
Reading `interpro/panther/PTHR13710/PTHR13710-paint.tsv` directly:

- `PTN000345099` is the **bacteria-restricted** node, `taxon:2`. It carries
  exactly the two bacterial location terms — `GO:0030894` replisome, seeded on
  `UniProtKB:P15043`, and `GO:0043590` bacterial nucleoid, seeded on
  `UniProtKB:O34748|UniProtKB:P15043` [file:interpro/panther/PTHR13710/PTHR13710-paint.tsv,
  "PTHR13710\tPTN000345099\tGO:0030894\tC\tIBD\tfalse\tUniProtKB:P15043\ttaxon:2"].
  P15043 is *E. coli* RecQ and O34748 is *B. subtilis* RecQ; `panther-members.tsv`
  places P15043 and this protein Q88EE9 both in `PTHR13710:SF105`. So this is the
  most lineage-appropriate node for *P. putida* RecQ, not a broad one.
- `PTN000344873` is the node with **no taxon restriction**, and its seeds are
  overwhelmingly eukaryotic — AGI, FB, MGI, PomBase, SGD, WB, plus human BLM
  (`P54132`) and WRN (`Q14191`). It is this node, not a bacterial one, that
  supplies the `GO:0005694` chromosome row the review retains.

Treating `PTN000345099` as authoritative for nucleoid while dismissing it for
replisome was inconsistent, and the retained chromosome row was attributed to
"the locally grounded RecQ PAINT node" when it comes from the eukaryote-seeded
one. Per the repo's IBA guidance, a short `WITH/FROM` list is not weak support
and challenging an IBA means arguing with the node placement — which here is
sound.

**Why UNDECIDED rather than a corrected REMOVE.** The P15043 seed is not itself
a propagated row: QuickGO returns an `IDA` for `P15043` / `GO:0030894` assigned
by UniProt, alongside the `IBA` from `PTN000345099`. Overruling an experimental
annotation requires reading its basis, and that paper is not in `publications/`.
The biological instinct may still be right — bacterial RecQ acting at
replication intermediates does not earn `part_of` the replisome complex — but
that case has to be made against the E. coli IDA, not against the node.

**Attribution query to check, not an assertion.** The reference on that `IDA` is
`PMID:16385024`, whose PubMed title is "Recruitment of *Bacillus subtilis* RecN
to DNA double-strand breaks in the absence of DNA end processing" — a different
organism and a different gene from the annotated *E. coli* RecQ. That is a lead
worth checking and nothing more: the full text is not cached, and a title that
foregrounds another gene does not establish that the curator got the gene wrong.
Flagging it as a wrong-reference defect would need the full text read, or a
record-level check of how UniProt annotated that paper across entries. Noting it
here so the next pass on this gene starts from the query rather than rediscovering
it. (This branch's schema predates `source_defects`, so there is no structured
slot for it yet.)

**To close this row**, fetch `PMID:16385024` (and, if it is the wrong reference,
find the intended one), read what it shows about RecQ and the replisome, then
either `ACCEPT`/`KEEP_AS_NON_CORE` the term or `REMOVE` it with that evidence
quoted.
