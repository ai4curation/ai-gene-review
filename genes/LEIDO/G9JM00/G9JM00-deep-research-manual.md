# Manual deep-research fallback for LEIDO G9JM00

Falcon and the Perplexity fallback both failed for G9JM00 on 2026-12-10, so this review used the seeded GOA rows, the cached PubMed abstract, the UniProt entry, the InterPro/PANTHER family records fetched by `just fetch-gene`, and a local PTHR43732 PAINT slice for manual review.

## Primary paper

PMID:22483752 is the only publication in the seeded GOA snapshot. The cached record is abstract-only, but the abstract directly reports cloning of the 519 bp *L. donovani* `RpiB` gene, heterologous expression of the 19 kDa LdRpiB enzyme, detection of the recombinant and native promastigote proteins with anti-*T. cruzi* RpiB antibody, tetrameric assembly, and classical Michaelis-Menten kinetics with ribose 5-phosphate as substrate.

The same abstract frames ribose-5-phosphate isomerase as an enzyme of the pentose phosphate pathway that catalyzes reversible interconversion of ribose 5-phosphate and ribulose 5-phosphate. It also reports that an *L. infantum* genome survey found an `RpiB` gene but no `RpiA` homolog, consistent with this type-B enzyme providing the Leishmania Rpi step.

## Family and PAINT scope

UniProt places G9JM00 in InterPro IPR004785, IPR003500, IPR036569, and IPR051812, in NCBIfam TIGR00689, and in PANTHER PTHR43732:SF1 under the parent PTHR43732 family. The combination of the DerI-like IPR051812 assignment, the broad rpiB_lacA_lacB NCBIfam assignment, and the parent PTHR43732 placement flagged that the generic IPR003500/IPR036569 mappings support broad carbohydrate/isomerase rows but do not by themselves resolve the exact RpiB reaction.

Candidate PAINT/GOA scope query, not an asserted PAINT defect: G9JM00 is assigned to PTHR43732:SF1 in UniProt but has no GO-Central IBA rows in the seeded L. donovani GOA snapshot. The local PTHR43732 PAINT slice carries bacterial-scope IBD rows at PTN000768713 for GO:0004751 ribose-5-phosphate isomerase activity and GO:0009052 pentose-phosphate shunt, non-oxidative branch, and `just paint-losses LEIDO G9JM00` reported that G9JM00 is not a leaf of this tree.
