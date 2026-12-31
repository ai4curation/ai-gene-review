# KMP-11 - Leishmania donovani - manual deep research

Automated deep research was attempted with Falcon on 2026-12-07, using
Perplexity Lite as fallback, but this runtime exposed only the `claude_code`
provider. This file records the manual fallback used for the KMP-11 review.

## Synthesis

KMP-11/Q36736 is a reviewed 92-amino-acid Leishmania donovani member of the
conserved kinetoplastid KMP11 family. The protein was originally discovered as a
lipophosphoglycan-associated protein and purified from promastigote membranes;
immunoblotting of subcellular fractions plus surface radioiodination placed the
protein at the promastigote cell surface membrane, with copy number similar to
that of lipophosphoglycan [source: PMID:7826346 "showed this molecule to be associated with the promastigote cell surface membrane"].

The cloned KMP-11 sequence encodes a small, strongly amphipathic, alpha-helical
membrane-associated protein. Purified KMP-11 could release carboxyfluorescein
from liposomes, supporting a direct interaction with lipid bilayers and raising
the early model that KMP-11 helps regulate the parasite pellicular membrane
[source: PMID:7826347 "Evidence in support of KMP-11 association with lipid bilayers"].

KMP-11 is also a prominent antigen. A 1994 study showed that purified L.
donovani KMP-11 strongly stimulates lymph-node cells from primed mice, and that
primed purified T cells require macrophage antigen presentation before they
respond to KMP-11 [source: PMID:7927770 "Primed purified T cells required antigen presentation"]. This supports host immune recognition of KMP-11, but not a GO
annotation in which the parasite protein itself executes a defense response or
directly regulates cell-population proliferation.

Recent direct L. donovani work identified a core infection role. Sannigrahi et
al. found KMP-11 at the Leishmania surface, showed that the protein forms
oligomers bridging L. donovani and host macrophage membranes, and generated
KMP-11 knockout parasites with severe macrophage attachment and invasion
defects [source: PMID:39482488 "forms oligomers that bridge LD and host macrophage"].
The paper connects this entry defect to cholesterol quenching from the host
macrophage plasma membrane and to KMP-11-mediated membrane fluidity changes.

The two ISS annotations in the current GOA are transferred from Trypanosoma
cruzi KMP-11/Q9U6Z1. T. cruzi KMP-11 is directly localized to the cytoskeleton
by the abstract of PMID:10668791, but that abstract is not enough to show direct
cytoskeleton organization. For L. donovani, UniProt curates a cytoskeletal
location, but the direct L. donovani surface and entry data are better supported
than a cytoskeletal role.

Q36736 has Pfam PF03037, InterPro IPR004132, and Gene3D Apolipoprotein
cross-references, but no UniProt PANTHER cross-reference. KMP-11 is therefore
not an example where a PANTHER family exists but L. donovani receives no PAINT
IBA because of the zero-IBA TriTrypDB taxon issue.
