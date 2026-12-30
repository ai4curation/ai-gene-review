# ABCD2 review notes

ABCD2/ALDRP belongs to PANTHER `PTHR11384:SF24`, the peroxisomal ABCD2
subfamily. Human ABCD2 is on the ABCD1-3 branch, not the divergent ABCD4
lysosomal cobalamin branch, so the PAINT acyl-CoA-transport and peroxisomal
beta-oxidation assertions at `PTN004256010` apply to ABCD2 while remaining too
broad for ABCD4. `just paint-losses human ABCD2` reported no IRD or IKR loss on
the human ABCD2 lineage.

The core transport conclusion is that ABCD2 is a peroxisomal ABCD
half-transporter that can function as a homodimer and import fatty-acyl-CoA
derived substrates for peroxisomal beta-oxidation. Human ABCD2 partially
rescues yeast `pxa1/pxa2` delta; its preferred spectrum differs from ABCD1 and
includes C22:0 and polyunsaturated VLCFAs such as C22:6 and C24:6
[source: PMID:21145416 "full rescue of beta-oxidation activity in cells expressing human ABCD2"]. Human ABCD1-4 proteoliposome preparations show ATPase and
acyl-CoA thioesterase activities, supporting the ATPase and ACOT rows but not
settling whether every native transport cycle moves intact acyl-CoA or cleaves
the thioester first [source: PMID:29397936 "ABCD1-4 displayed stable ATPase activity"].

ABCD2 overexpression also complements ABCD1-deficient X-ALD fibroblasts and
prevents VLCFA accumulation in immortalized X-ALD cells, while human ALDRP was
reported to localize exclusively to peroxisomes [source: PMID:10196381 "could restore the impaired peroxisomal beta-oxidation in fibroblasts of X-ALD patients"] [source: PMID:10329405 "the exclusively peroxisomal localization of human ALDRP"].
Mouse Abcd2 evidence was used only for conserved fatty-acid homeostasis and
downstream non-core nervous-system or inflammatory phenotypes; it was not used
to make ABCD2 a cytokine or ROS regulator distinct from the primary
peroxisomal substrate-import step.

PEX19 binding rows are retained as the more specific
`GO:0051087 protein-folding chaperone binding` because the interaction is part
of class-I peroxisomal membrane-protein targeting. Reactome cytosol TAS rows
were marked over-annotated: they model newly synthesized ABCD2 in transient
PEX19 import complexes, not a stable cytosolic pool. The ABCD1 interaction row
from PMID:17609205 remains `UNDECIDED`; the accessible abstract reports live
FRET for ABCD1 and ABCD3 and mentions earlier ALDP/ALDR evidence, so it is not
enough to verify the exact ABCD2 row or to call the row misattributed.
