# TRAF5 review notes

## Complex Portal rows whose references do not name TRAF5

Five NAS rows come from Complex Portal. Four of their references contain no mention of TRAF5 at all in the
cached text (PMID:33495441, PMID:33495445, PMID:33800290, PMID:36380021 — all cached in full; PMID:21458669
is abstract-only). That is expected for complex-level curation propagated to subunits, so it is recorded in
the reference reviews rather than filed as a defect, per CLAUDE.md's rule that a resource's deliberate
practice is not a slip. The rows were judged on the claim:

- `GO:0033209` TNF-mediated signalling — ACCEPT (independently established).
- `GO:0002947` TNFR superfamily complex — ACCEPT; its reference (PMID:36179048) *does* name TRAF5 and
  measures its receptor-bound abundance.
- `GO:0006954` inflammatory response and `GO:0008625` extrinsic apoptotic signalling — KEEP_AS_NON_CORE.
- `GO:0008630` intrinsic apoptotic signalling in response to DNA damage — **UNDECIDED**, with a `SUSPECTED`
  `WRONG_REFERENCE` query. Nothing connects TRAF5 to the DNA-damage arm; its apoptotic associations are with
  death-receptor complexes.

## Mixed actions on cytoplasm (expected warning)

`GO:0005737` carries KEEP_AS_NON_CORE on the two `is_active_in` rows (IBA, IDA) and TOO_GENERAL on the
`located_in` row (IEA). This follows the cytoplasm policy exactly: the review asserts cytosol with
`located_in`, which entails the `located_in` cytoplasm row but, by the policy's own wording, does not make an
`is_active_in` cytoplasm row redundant. Validation emits one consistency warning for the split; both reasons
state the qualifier argument.

## Protein binding

All 60 `GO:0005515` rows are removed under the protein-binding policy, grouped by partner. Noted in the
reasons rather than acted on: the HVEM papers found binding to TRAF5 but **not** TRAF6, so the screen-derived
TRAF6 rows should not be read as interchangeability. `GO:0042802` identical protein binding is **accepted**
instead — for a TRAF protein, self-association is the functional (homotrimeric) state, and that term names
the partner class, so the policy (which is scoped to bare `GO:0005515`) does not apply.

## Ortholog-transfer rows accepted on human evidence

`GO:0048255` mRNA stabilization and `GO:0097400` IL-17-mediated signalling arrive as Compara transfers from
mouse Traf5 but are accepted because PMID:21822258 establishes both in human cells (TRAF5 required for IL-17
to stabilise CXCL1 mRNA; IL-17-induced TRAF5-TRAF2-ACT1-SF2(ASF) complexes).

## Not checked

PANTHER data is unreachable here (`just phylo` fails), so no node placement was checked for the five IBA
rows; none is overruled.
