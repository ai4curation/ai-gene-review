# flhA (P35620, BSU35300) — curation notes

CACAO batch 4. Two CACAO rows, both IMP from PMID:25313396 (strain DS5913): flagellum
assembly and swarming motility. Both sound. Ten rows: eight kept, one removed, one
proposed.

Fetched by accession (`just fetch-gene BACSU P35620 --alias flhA`) after the
gene-name query to UniProt failed twice.

## The one gene in the batch with a real molecular function to give it

Every other gene here is a structural part whose best molecular function is
"structural molecule activity" or nothing at all. This one has a mechanism, from a
paper that is not a genetic screen: PMID:20534509, a 2.3 Å crystal structure of the
cytoplasmic domain plus binding experiments, in *B. subtilis* rather than transferred
from the Gram-negative paradigm.

The finding is that the domain is an **adaptor for late export substrates**: flagellin
and the filament-cap protein FliD bind it *only* in complex with their cognate
chaperones FliS and FliT, and a disordered region of the domain is essential for that
function. FliJ binds the linker region and shifts which complex the adaptor prefers,
enhancing FliD/FliT while leaving flagellin/FliS unaffected — the proposed basis for
the switch from stoichiometric export of the cap to high-throughput export of the
filament.

## Replacing the bare binding row rather than just deleting it

The entry carries an IntAct `GO:0005515` row for the FliJ interaction. Bare protein
binding is removed under the project's protein-binding policy, but the policy's point
is to get an informative term in its place, so:

- `GO:0005515` protein binding → **REMOVE** (policy; the interaction is not doubted)
- `GO:0030674` **protein-macromolecule adaptor activity** → **NEW**, IDA, same paper

The term's definition — "an adaptor activity that brings together two or more
macromolecules in contact, permitting those molecules to function in a coordinated
way" — fits without strain, and the *coordination* clause is the point here, since
which complex gets delivered is exactly what the FliJ interaction tunes. The paper's
title states the claim in those words.

IDA rather than IPI because the activity was assayed, not merely the interaction:
binding was measured as a function of chaperone occupancy and of the disordered
region's presence. Partners are described in the row summary rather than listed as
`supporting_entities`, because this review has not established their *B. subtilis*
accessions and the project rule is not to guess identifiers.

The reciprocal row on fliJ (P20487) is removed the same way but **without** a
replacement — see those notes for why.

## Granularity, as everywhere in this batch

`GO:0009306` protein secretion from IPR001712, whose name is "Type III secretion system
FHIPEP", is refined to `GO:0030254` protein secretion by the type III secretion system:
the row's own evidence names the system, and the replacement is a descendant. The bare
membrane row is too general against two independent plasma-membrane lines. Both moves
are made identically on flhB, fliP, fliQ and fliR.
