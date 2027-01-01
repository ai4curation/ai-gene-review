# Human SHQ1

## Assembly and release

Grozdanov and colleagues used purified human SHQ1 and MBP–NAP57, tethered LacI–SHQ1, an inducible U2OS E3 snoRNA reporter and HeLa telomerase RNA measurements. The recruitment assay distinguishes dyskerin capture from membership in a mature particle. Endogenous SHQ1 is nucleoplasmic and excluded from nucleoli and Cajal bodies in their microscopy. The yeast crystal structure resolves how the Shq1-specific domain occupies an RNA-binding surface of Cbf5. Human SHQ1 also restores growth in a conditional yeast strain. Together these findings support a transient protein-sequestering activity. Neither refolding of unfolded dyskerin nor catalysis by SHQ1 was measured. [PMID:19383767; PMID:22085966; PMID:22117216; PMID:22923768; PMID:37818102]

The original purified-protein experiment found that NAF1 or the core trimer excluded SHQ1. Subsequent tagged HEK293 purifications recovered SHQ1 with GFP–NAF1. These results constrain different stages or experimental conditions. Co-recovery does not resolve direct SHQ1–NAF1 binding or the simultaneous occupancy of all recovered proteins on one particle. Swiss-Prot's SUBUNIT comment warrants a check. [PMID:19383767; PMID:36869663]

## Localization and propagation

The HPA042792 antibody shows nucleoplasmic staining across three expressing human cell lines and additional cytosolic staining in U2OS. This agrees with the independently generated antibodies and GFP observations of Grozdanov et al. The location of the first endogenous SHQ1–dyskerin encounter remains open. The cytosolic S-100 reconstitution supplies functional evidence in extract, but does not locate that event in intact cells. [PMID:19383767; PMID:36869663; Human Protein Atlas, Q6PI26]

The GO:0005737 IDA asserts located_in, which is entailed by the retained located_in cytosol row. The IBA asserts is_active_in, which is not entailed by residence. The different actions follow projects/CYTOPLASM.md. The generic consistency warning groups the two qualifiers by GO ID, so the gene status is DRAFT. Among the PAINT seeds, the yeast oxygen-response study lists SHQ1 in Tables 1 and 2 and the trypanosome microscopy detects a nuclear and cytoplasmic pool across the other daughter branch. Neither assay localizes assembly activity there. [PMID:22932476; PMID:36804636; TrypTag Tb927.11.16370]

The HMP assay scored TERC foci in engineered HeLa S3 cells. The depletion phenotype can follow from loss of TERC abundance. The QuickGO record has two alternative input groups. The flat extensions field represents their shared predicates, and the source record preserves each input together with its process context. The 451-nt RNA sequence of URS00004A7003_9606 is the 5′ portion of the 541-nt URS00004416C5_9606 record. The assay did not compare these RNA species. [PMID:25467444; PMID:19383767]

## Context-dependent observations

HepG2 knockdown and endogenous GRP78 co-immunoprecipitation support a positive effect on ER stress signaling, with modest effects on GRP78–IRE1α association and PERK phosphorylation. A bulk membrane fraction does not identify a specific ER subcompartment. Splicing and MYC expression phenotypes in T-ALL cells are downstream of impaired H/ACA particle assembly. [PMID:32522979; PMID:30323192]

QuickGO on 2026-12-31 defines GO:1900103 by increased frequency, rate or extent of the ER unfolded protein response. SHISA5 and PIK3R1 carry this term experimentally, as does ERN1. PIK3R1 acts as a protein-binding regulator of the response, whereas ERN1 is a sensor. The SHQ1 study directly tested association with a sensor regulator, GRP78, and the effect of SHQ1 loss on sensor readouts. The regulated process therefore adds a role outside RNP biogenesis. [PMID:32522979; PMID:20348923; QuickGO, GO:1900103]

The local GO-CAM index contains no activity for Q6PI26. GO:1900103 includes several branch-specific descendants. The measurements implicate more than one ER stress sensor in the same experiment, supporting the overarching term.

The retracted study of GRIM-1 is excluded. A separate study reports GRIM-1 isoforms in mammalian expression assays, but does not map differential endogenous activity to the two UniProt splice products. The experiments on dyskerin binding and H/ACA RNA production concern pathogenic variants rather than splice isoforms. [PMID:20663920; PMID:34817589; PMID:21931644; PMID:29178645; PMID:34542157]

## Two assays of the assembly intermediate

PMID:19383767 — “In summary, SHQ1 in vitro directly interacted with NAP57 alone but not in the context of the core trimer or NAF1 ( Fig. 1G ).”

PMID:36869663 — “Moreover, we observed that GFP-NAF1 was associated with the 4 H/ACA core proteins and SHQ1 (Figure 1C).”

## Cajal body screen and the dyskerin handoff

The HeLa S3 screen identified SHQ1, pontin (RUVBL1) and reptin (RUVBL2) among factors required for TERC foci. Independent HeLa measurements showed that SHQ1 depletion lowers total hTR. Loss of the assembly substrate can explain the screen phenotype. The GO:0090671 row therefore over-assigns the Cajal body targeting step to SHQ1, as in the RUVBL1 and RUVBL2 reviews of this screen. [PMID:25467444; PMID:19383767]

The budding-yeast SHQ1 review uses GO:0140597 (protein carrier activity) for a chaperone model that includes a productive handoff of Cbf5. The yeast biochemical study establishes direct Cbf5 binding, and the yeast structure shows occupation of its RNA-binding surface. In human cells a tethered SHQ1 construct recruits dyskerin free of H/ACA RNAs. The release study identifies pontin and reptin as factors required to separate the two proteins. Delivery by SHQ1 to a particular acceptor or assembly site remains inferred. GO:0140311 (protein sequestering activity) captures the step directly demonstrated in the human experiments. The evidence supports a common assembly mechanism across these two organisms. [PMID:19426738; PMID:22085966; PMID:19383767; PMID:22923768]
