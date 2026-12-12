# A0A3Q8IFX2 manual deep research

Automated deep research could not run in this sparse worktree because the Falcon template was absent and the Perplexity provider was unavailable. I therefore reviewed the fetched UniProt record, GOA rows, cached publications, and the existing PTHR11627 family review directly.

## Core aldolase activity

A0A3Q8IFX2 is the L. donovani class I fructose-bisphosphate aldolase. Its UniProt record annotates the Rhea/EC 4.1.2.13 reaction that cleaves beta-D-fructose 1,6-bisphosphate to D-glyceraldehyde 3-phosphate and dihydroxyacetone phosphate, places the protein in InterPro IPR000741 and PANTHER PTHR11627, and assigns the glycolytic pathway.

PMID:24475071 cloned and expressed L. donovani aldolase as rLdAld. The authors measured aldolase activity with D-Fru-1,6-P2 and hydrazine as the detection reagent, reported a 2.06 mM Km for FBP, and stated in the discussion that the natively purified recombinant aldolase and enolase were enzymatically active based on their kinetic parameters. This supports the IDA fructose-bisphosphate aldolase row and confirms the IEA FBP-aldolase and glycolysis rows.

The reviewed PTHR11627 family record treats GO:0004332 and GO:0006096 as family-wide across catalytically intact class I aldolases. The Drosophila Ald2 exception has lost the Schiff-base lysine/glutamate and is already cut off by PAINT. L. donovani lacks GO-Central IBA because this species is outside the PAINT reference-taxon set, so A0A3Q8IFX2 is a candidate PAINT/GO-Central request for the PTHR11627 root IBDs for GO:0004332 and GO:0006096. The PTHR11627 cytosol IBD is not a good candidate for this protein: the family review already recommends pruning it around plant chloroplastic branches, and the Leishmania enzyme has direct glycosome-like punctate and flagellar localization.

## Cellular locations

PMID:24475071 raised an anti-LdAld antibody and used immunofluorescence on L. donovani promastigotes. Figure S5 reports discrete granular LdAld compartments, interpreted by the authors as glycosomes, plus labeling along the flagellar length. This supports the direct glycosome and motile-cilium GOA rows. The glycosome is the informative location for the conserved glycolytic function; the flagellar row should be kept as non-core because the paper does not test whether the flagellar pool catalyzes glycolysis.

The ARBA cytoplasm row is true at high level but uninformative in a eukaryote once a specific glycosome row is accepted. It should be TOO_GENERAL rather than MODIFY because the ARBA evidence does not itself resolve a subcytoplasmic compartment.

## Host SHP-1 side activity

PMID:18028878 is abstract-only in the cache but the abstract directly states that Leishmania aldolase was recovered from a GST-SHP-1 affinity matrix, that purified Leishmania aldolase bound SHP-1 directly, that it activated SHP-1 in vitro, and that it was detected in cytosolic fractions of infected macrophages. Those statements support the existing protein phosphatase binding, host cell cytosol, and symbiont-mediated suppression of host immune response rows.

The broad GO:0052553 host-immune perturbation row cites PMID:24475071. That paper assayed recombinant LdAld as a Th1-stimulating vaccine antigen and did not itself show native parasite-mediated immune perturbation. However, GO:0052553 is true but too broad relative to the GO:0052562 host-immune suppression row supported by PMID:18028878.
