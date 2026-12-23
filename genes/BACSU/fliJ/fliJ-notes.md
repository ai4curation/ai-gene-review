# fliJ (P20487, BSU35320) — curation notes

CACAO batch 4. Two CACAO rows, both IMP from PMID:25313396 (strain DS7359). Both sound.
Six rows: five kept, one removed.

The partner of flhA, and the reciprocal half of the same IntAct interaction. See
`genes/BACSU/flhA/flhA-notes.md` for the mechanism: this protein binds the linker
region of the FlhA cytoplasmic domain and changes which chaperone–substrate complex
that adaptor accepts, favouring FliD/FliT over flagellin/FliS and retaining the emptied
chaperone afterwards.

## Why the binding row is removed here with no replacement

On flhA the bare `GO:0005515` row was replaced by `GO:0030674` adaptor activity. Here
it is removed with nothing in its place, deliberately. What this protein does is
*modulate a partner's substrate preference*. That is not adaptor activity — the adaptor
is FlhA — and it is not obviously activator activity either, since what is modulated is
a binding preference rather than a rate. Choosing a term would commit the review to a
mechanism the paper describes but does not resolve. Recorded as a `suggested_questions`
entry instead, which notes that the Salmonella fliJ review in this repository proposed
`GO:0140677` molecular function activator activity for the orthologous protein, and asks
whether that frame is right.

## The two locations, and the one that is accepted at the organelle

- **plasma membrane** (SubCell) → `KEEP_AS_NON_CORE`. This protein has no transmembrane
  segment; it reaches the membrane only by binding FlhA's cytoplasmic domain, on the
  inner face. True, and functionally where it works, but a flat `located_in` row
  suggests a membrane protein and this is not one.
- **bacterial-type flagellum** (IPR012823) → `ACCEPT`, not `TOO_GENERAL`. This is the
  same organelle-wide term that was marked too general on flgB, flgC, flgG, fliE, fliF,
  fliG and flhA — and accepted here for the same reason it was accepted on flhO: there
  is nothing finer to assert. GO has no component term for the flagellum's type III
  export apparatus, and the basal body would be wrong for a soluble modulator that
  associates with the structure from outside. The term takes a different verdict on
  different genes of one batch precisely because the verdict is about what *else* the
  review asserts.

## A signature that does not match, and the row that therefore never arose

Proteobacterial FliJ is matched by **IPR018006**, which InterPro2GO maps to
`GO:0003774` cytoskeletal motor activity — the mapping that cost PSEPK/fliJ and
SALTY/fliJ a `REMOVE` each. IPR018006 does not match this Firmicute protein, so the row
is simply absent here. Worth recording: the batch's motor-activity analysis (see
`genes/BACSU/fliE/fliE-notes.md`) predicted a removal on this gene, and the reason it
is not needed is a signature boundary, not a judgement.

## UniProt

FUNCTION reads "Flagellar protein that affects chemotactic events", untagged, and the
gene carries the synonym **cheF** — both relics of its first placement in the chemotaxis
locus. Not filed as a source defect: "affects chemotactic events" is vague enough to be
unfalsifiable rather than false. Raised as a `suggested_questions` entry, since it
points a reader at chemotaxis rather than at export-substrate delivery.

## Correction after review (PR #9419)

The `suggested_questions` entry about the UniProt FUNCTION line originally attributed
"Flagellar protein that affects chemotactic events" to **P39752**. That accession is
`flhO`, reviewed earlier in this same batch; the line is on **P20487**, this gene.
Straightforward cross-contamination from writing the two files in sequence, and the
worst place for it: a question addressed to UniProt curators, in a batch whose whole
argument is that upstream records contain misattributions. Corrected, and the rest of
the file's accessions were checked against `fliJ-uniprot.txt`. The entry now also notes
that the FUNCTION line carries `ECO:0000250` rather than no tag at all.
