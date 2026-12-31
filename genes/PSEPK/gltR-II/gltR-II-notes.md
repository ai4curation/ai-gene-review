# GltR-II evidence notes

## Scope and primary sources — 2026-12-23 UTC

Q88P41 / PP_1012 (GltR-2) is an OmpR/PhoB-family response regulator. It has a receiver domain (7–123) with phosphoacceptor Asp56 and an OmpR/PhoB DNA-binding domain (135–235). It sits in the KT2440 glucose cluster beside edd and glk (PP_1010–1011), the PP_1013 histidine kinase, and gtsABCD/oprB-I (PP_1015–1019).

**KT2440 evidence** (abstract only; PMC2293218 returned no full text):

- [source: PMID:18245293 "we generated mutants in each of the regulators and carried out transcriptional assays using microarrays and transcriptional fusions"]
- [source: PMID:18245293 "and by a positive transcriptional regulator, GltR-2"]
- [source: PMID:18245293 "GltR-2 is the transcriptional regulator that controls specific porins for the entry of glucose into the periplasmic space, as well as the gtsABCD operon for glucose transport through the inner membrane"]

No binding assay exists for KT2440 GltR-2.

**P. aeruginosa ortholog** (full text cached):

- [source: PMID:24920832 "These effectors accelerate GtrS autophosphorylation, with concomitant transphosphorylation of GltR"]
- [source: PMID:24920832 "We show that GltR is a transcriptional repressor that is released from DNA upon phosphorylation"]
- The authors contrast the two species: [source: PMID:24920832 "Del Castillo et al. (16) showed that the homologous GltR-2 in P. putida KT2440 is a transcriptional activator involved in the induction of the glucose transport system and is not a repressor of the glucose metabolism"]
- They explain the difference as [source: PMID:24920832 "the GtrS/GltR systems in P. aeruginosa and P. putida operate on different regulons"]

## Review decisions

- **Sign of regulation:** the review records the KT2440 sign only, as a NEW IMP positive-regulation row. The ortholog's repressor mechanism is not transferred.
- **MF:** a NEW IC generic DNA-binding TF activity. The signed activator MF is withheld because directness is unknown.
- **Domain IEA rows:** response regulator, phosphorelay and cis-regulatory binding are ACCEPTed. Generic DNA binding and unsigned regulation are TOO_GENERAL.
- **Location:** the cytoplasm and cytosol rows are KEEP_AS_NON_CORE.
- **Protein-DNA complex (TreeGrafter):** KEEP_AS_NON_CORE, because no KT2440 binding assay exists.
- **Evidence file:** records only the gtsABCD relationship. The porins are not named in the abstract.

## Research availability

On 2026-12-23 UTC, `just deep-research PSEPK gltR-II --provider perplexity` failed: the provider is not available in this environment. No provider report was created or substituted.
