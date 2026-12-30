# fliF (P23447, BSU16300) — curation notes

CACAO batch 4. Two CACAO rows, both IMP from PMID:25313396 (strain DS7080). Both
sound. Seven rows: six kept, one refined.

## The MS ring, and why this protein is more than a structural subunit

FliF oligomerises into the ring embedded in the plasma membrane on which everything
else is built — the C-ring switch on its cytoplasmic face, the export apparatus
within it, the rod on its outer face through FliE. The screen puts it in the set of
nine proteins **strictly** required for FlgM secretion, alongside the rotor and the
export apparatus and against the merely-enhancing structural parts
[source: PMID:25313396 "nine gene products, including the flagellar baseplate FliF, the flagellar rotor FliG, the flagellar type III export apparatus components FliO, FliP, FliQ, FliR, FlhB, and FlhA, and the substrate specificity switch mediator FliK constituted the minimal set of proteins strictly required to secrete FlgM."] (— full text, not cacheable). So the assembly row is not a downstream consequence here: the
export machinery itself does not work without this ring.

It was also identified in this organism's purified basal body as its 82 kDa major
component (PMID:9159525).

## *cytoskeletal motor activity* refined, not removed

The full argument for the family is in `genes/BACSU/fliE/fliE-notes.md`. In short:
the term's definition explicitly covers flagellar rotation driven by the
proton-motive force, so it is not wrong for the rotor; `GO:0140605` *proton motive
force-driven motor activity* is its `is_a` child and names the mechanism. FliF is the
base of the rotor, so it may **contribute to** that activity, and the row is refined.
FliE, which only transmits the resulting torque, has the row removed instead — that
is where the line falls.

Two caveats recorded on the row itself:

1. The qualifier should be `contributes_to`, not `enables`. Torque arises from the
   rotor turning against the stator units; no single subunit enables it.
2. The entry's own FUNCTION line — "The M ring **may be** actively involved in energy
   transduction" — is hedged and carries no evidence tag, so it is explicitly *not*
   used as support. The argument is from the protein's identity as the rotor base.

This agrees with the existing PSEPK/fliF review, which reached MODIFY by the same
reading of the definition.

## Granularity

The basal body row is accepted alongside the MS ring row rather than demoted, on the
same reasoning as flgB's: the basal body is the structure that was purified and in
which the protein was identified, and the MS ring is the placement within it.
The plasma membrane row is accepted as core-adjacent and specific — this is a
multi-pass membrane protein and the ring spans the only membrane the organism has.

## Sharpening after review (PR #9419)

Two changes, neither altering a verdict.

The rotor boundary is now argued from **complex membership** rather than from "may
contribute": the motor activity belongs to the rotor as a complex, FliF is a subunit of
it, and `contributes_to` is GO's device for a subunit of a complex that bears an
activity. The full statement is in `genes/BACSU/fliE/fliE-notes.md`.

The core function's receipt was the purified-HBB quote, which establishes that the MS
ring exists but says nothing about motor activity. Repointed to UniProt's
`PTHR30046; FLAGELLAR M-RING PROTEIN`, which establishes the membership the
`contributes_to` claim rests on, with the HBB quote kept as the second line of support.
The entry's own hedged "may be actively involved in energy transduction" is still not
used — it carries no evidence tag, and the argument does not need it.
