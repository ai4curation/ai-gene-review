# fliG (P23448, BSU16310) — curation notes

CACAO batch 4. Two CACAO rows, both IMP from PMID:25313396 (strain DS7357). Both
sound. Nine rows: eight kept, one refined.

## The one protein in this batch that actually generates torque

FliG assembles on the cytoplasmic face of the MS ring and its C-terminal domain
carries the charged ridge the stator units push against as they conduct protons.
The paper's own wording separates it from its switch-complex partners: it names FliG
"the flagellar rotor" and puts FliM and FliY in "the C-ring", and only FliG is in the
strict set of nine required for FlgM secretion [PMID:25313396, Discussion — full
text, not cacheable]. That distinction is what makes this the strongest case in the
family for keeping a motor-activity term and the clearest case for refining it.

Refined to `GO:0140605` *proton motive force-driven motor activity*, with the same
two caveats as fliF: the qualifier should be `contributes_to`, and the term's
definition — not its name — is what licenses the move. Full argument in
`genes/BACSU/fliE/fliE-notes.md`. Agrees with the existing PSEPK/fliG review.

## Two rows kept as non-core, both deliberately

- **plasma membrane.** The entry itself qualifies this: "Peripheral membrane protein;
  Cytoplasmic side". FliG is a cytoplasmic protein held at the membrane by binding
  FliF. True, but the flat `located_in` row cannot carry that qualification and the
  protein's functional address is the basal body. Non-core rather than accepted or
  disputed.
- **chemotaxis.** This passes the participation test rather than the necessity test:
  the switch complex *performs* the output step of chemotaxis — it binds CheY-P and
  reverses rotation — it is not merely required for it. So the row is kept, not
  marked over-annotated. Non-core because the protein's defining contribution is
  torque generation and rotor assembly, which happen whether or not the cell is
  responding to a gradient, and because within the complex CheY-P is bound mainly by
  FliM and FliY.

## The inferred motility row

Unusually for this batch, the seeds are genuine orthologs rather than a mixed family:
FliG of *Helicobacter pylori*, *Salmonella* and *E. coli*, plus this protein itself.
So the node says the motility role is inherited across bacterial FliG, which agrees
with the direct deletion evidence. Accepted, consistently with the InterPro row
asserting the same term.

## Sharpening after review (PR #9419)

The core function's receipt was the "minimal set of proteins strictly required to secrete
FlgM" quote, which is about secretion and does not carry a motor-activity claim.
Repointed to UniProt's own FUNCTION text — "contacting components of the motor that
determine the direction of flagellar rotation" — plus `PTHR30534; FLAGELLAR MOTOR SWITCH
PROTEIN FLIG`. Both carry the claim directly, and the first is curated free text rather
than a family label.

The rotor boundary is now argued from complex membership; see
`genes/BACSU/fliE/fliE-notes.md`.
