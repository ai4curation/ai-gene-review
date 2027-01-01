# fliP (P35528, BSU16340) — curation notes

CACAO batch 4. Two CACAO rows, both IMP from PMID:25313396 (strain DS7119). Both sound.
Nine rows, all kept; one demoted, one refined. No source defects.

With FliQ and FliR, one of the three small polytopic membrane proteins forming the core
of the export gate: five copies of FliP, four of FliQ and one of FliR assemble into the
helical channel seated in the membrane patch enclosed by the MS ring, through which
every flagellar subunit beyond the basal body is threaded unfolded. One of the nine
strictly required for FlgM secretion.

## The two locations are both kept, and that is the point

`GO:0005886` plasma membrane (two lines) and `GO:0009425` basal body (SubCell) are both
accepted. They are not redundant: one says which membrane the protein spans, the other
says which structure it belongs to. The basal body is the more informative of the two
and is what `core_functions.locations` names. Accepted at that granularity because GO
has no component term for the flagellum's type III export apparatus — there is nothing
finer to assert, which is the same reasoning that kept the organelle-wide term on flhO
and fliJ.

The bare `GO:0016020` membrane row is too general against those.

## A swarming row propagated by PAINT

Unusually, this gene has an **IBA** swarming row (`GO:0071978`) as well as the IMP one.
Swarming is a more specialised claim to propagate than assembly, since not every
organism in a family swarms, so the node deserved a look. It is defensible: the seed is
this protein itself, meaning the node rests on experimental evidence from the target,
which is the expected marker of grounding rather than circularity. Accepted
consistently with the IMP row.

`GO:0009306` protein secretion is refined to `GO:0030254` as on the other
export-apparatus genes; one of its two signatures, IPR005838, is named "Type III
secretion system inner membrane P protein" and says so itself.
