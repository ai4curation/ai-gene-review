# fliE (P24502, BSU16280) — curation notes

CACAO batch 4. Two CACAO rows, both IMP from PMID:25313396 (strain DS7308):
flagellum assembly and swarming motility. Both sound.

## The *cytoskeletal motor activity* mapping — worked out here for the whole family

Four genes in this batch carry, or were expected to carry, `GO:0003774` from an
InterPro signature, so the question was settled once and applied across them.

**First, a correction to my own starting assumption.** I began by reading the term
as myosin/kinesin/dynein territory and was ready to file a sweeping defect against
every flagellar signature carrying it. That was wrong. The current definition reads:

> Generation of force resulting in movement, for example along a microfilament or
> microtubule, or in torque resulting in membrane scission or rotation of a
> flagellum. The energy required is obtained either from the hydrolysis of a
> nucleoside triphosphate or by an electrochemical proton gradient (proton-motive
> force).

Flagellar rotation is explicitly in scope, and the energy source explicitly includes
the proton-motive force. The term is not misapplied to flagellar motors as a class.
`GO:0140605` *proton motive force-driven motor activity* is an `is_a` child of it
(checked in OLS), so refining to that term is a genuine refinement and not a lateral
move.

**What the term does require is *generation* of force or torque.** That is the line,
and the signature set divides on it:

| Signature | Protein | Generates torque? | Verdict |
|---|---|---|---|
| IPR000067 | FliF, MS ring | rotor base; contributes | refine to PMF-driven motor activity |
| IPR000090 | FliG, motor switch | **yes** — the stator pushes on it | refine to PMF-driven motor activity |
| IPR001689 | FliM | C-ring; contributes | (not in this batch) |
| IPR001172 | FliN / HrcQb | C-ring; contributes | (not in this batch) |
| IPR001624 | **FliE** | transmits only — no stator contact | **remove** |
| IPR000527 | L ring | a bushing; a bearing by function | (not in this batch) |
| IPR000563 | FliH | export ATPase regulator | (not in this batch) |
| IPR018006 | FliJ, proteobacteria | export ATPase central stalk | (not in this batch) |

FliE sits in the torque *path* — it joins the MS ring to the rod — but it makes no
contact with the stator units and no mechanism has it converting an ion gradient or
a nucleotide into movement. Transmitting a torque is not generating one, any more
than a drive shaft is an engine. So this row is removed and a `WRONG_TERM` defect
filed against `InterPro:IPR001624` with `requested_change: DELETE_VALUE`.

Note that B. subtilis FliJ (P20487) does **not** carry the row: IPR018006 is the
proteobacterial FliJ signature and does not match the Firmicute protein.

## The corpus has already split on this row, 4–3

Seven earlier reviews hit the same mapping on other members of the family, and
they disagree:

- `REMOVE`: BACSU/fliM, BACSU/fliY, PSEPK/fliJ (the only one that filed an InterPro
  defect), SALTY/fliJ
- `MODIFY` to `GO:0140605`: PSEPK/fliF, PSEPK/fliG, PSEPK/fliM

The MODIFY reviews got the definition right and said so explicitly; the REMOVE
reviews mostly argued from the term's *name*. This review follows the MODIFY reading
on the mechanism and then draws the rotor boundary, which none of the seven did:
refine inside the rotor, remove outside it. That agrees with PSEPK/fliF and
PSEPK/fliG, agrees with PSEPK/fliJ and SALTY/fliJ, and **disagrees with BACSU/fliM,
BACSU/fliY and PSEPK/fliM**, which removed the row from C-ring proteins that on this
reading should have refined it.

That disagreement is recorded, not acted on: those three reviews are merged and a
corpus sweep is a separate pass, not a condition of this batch. Flagged for the
maintainers because a 4–3 split on a mechanical mapping, with both sides reasoning
from different things, is the kind of inconsistency a single ruling would settle.

## Everything else on this entry

- *structural molecule activity* is the honest counterpart of the removed row and is
  accepted as the core function — GO has no term for "couples the rotor to the drive
  shaft".
- The organelle-wide and cross-domain motility terms (`archaeal or bacterial-type`)
  are both too general once the basal body and the bacterial-type motility terms are
  asserted. The cross-domain term is a union over two non-homologous machines.
- The basal body location is accepted at that granularity deliberately: FliE spans
  the MS ring to rod junction, so neither sub-compartment alone is accurate.
- The entry is minimal — one by-similarity location, protein existence level 3, one
  signature — and nothing on it is disputed. The defect is in the mapping.

## Sharpening after review (PR #9419)

The rotor boundary is now stated as **complex membership** rather than as a judgement
about mechanism. The motor activity belongs to the rotor *as a complex*; FliF, FliG and
the C-ring proteins are subunits of it and can carry the term with `contributes_to`,
which is GO's device for exactly this; FliE is not a subunit — it is the adaptor joining
the MS ring to the rod, downstream of the rotor. The verdicts are unchanged, but the
question becomes "is this subunit part of the rotor", which is checkable, instead of
"does this subunit generate torque", which invites argument.

That also resizes the corpus disagreement recorded above. On the membership criterion the
two `fliJ` removals are plainly right (the export-ATPase stalk is not in the rotor) and
the three refinements are right, so the reviews this reading actually contradicts are
`BACSU/fliM` and `BACSU/fliY` — C-ring subunits that should have refined rather than
removed. **Two rows, not four**, which is small enough to be worth a sweep rather than
indefinite deferral.
