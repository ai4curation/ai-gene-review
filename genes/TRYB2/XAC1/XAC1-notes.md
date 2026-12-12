# XAC1 - Trypanosoma brucei TREU927 - curation notes

## Scope

- UniProt Q57Y88 is reviewed as XAC1_TRYB2. The current TREU927 locus is Tb927.7.2780, with older alias Tb07.13M20.666 in TrypTag.
- `just deep-research-falcon TRYB2 Q57Y88 --alias XAC1 --fallback perplexity-lite` could not run in this environment on 2026-12-05. Falcon first failed because the sparse checkout lacked `templates/`, and the fallback then failed because the deep-research client exposed only `claude_code`; `perplexity` was unavailable. The manual fallback is in `XAC1-deep-research-manual.md`.

## Evidence

- PMID:26784394 cached only an abstract locally, so I inspected the publisher PDF manually. Table 1 lists Tb927.7.2780 as a hypothetical protein among the tethering-screen proteins that increased BLA resistance.
- PMID:32532821 cached only an abstract locally, so I read the PMC/JBC full text manually. Bloodstream-form XAC1 RNAi reduced V5-XAC1 protein by about 75% within 16 hours and prevented subsequent growth.
- PMID:32532821 full text: XAC1-TAP tandem affinity purification from bloodstream forms most strongly enriched MKT1, LSM12, PBP1, PABP2, and the MKT1-related protein MKT1L, and a separate assay confirmed myc-LSM12 pull-down of YFP-XAC1.
- PMID:32532821 full text: V5-tagged MKT1 and MKT1L purifications from procyclic forms both recovered XAC1, LSM12, and PBP1, confirming that XAC1 participates in alternative MKT1- and MKT1L-containing PBP1/LSM12 complexes.
- TrypTag live JSON for Tb927.7.2780 lists Q57Y88, product XAC1, N-terminal tagging with one unsuccessful growth attempt, and C-terminal tagging with five cytoplasm, patchy fields.

## Annotation decisions

- Keep the `GO:0005737` cytoplasm rows as non-core under the eukaryotic cytoplasm policy. Both the directed 2020 localization and the TrypTag 2023 localization agree that XAC1 is cytoplasmic, but neither resolves cytosol versus a more specific cytoplasmic body or compartment.
- Accept `GO:0010608` post-transcriptional regulation of gene expression. XAC1 was identified as a tethered post-transcriptional activator in the 2016 screen, and the 2020 biochemical follow-up placed it in MKT1- and MKT1L-containing complexes that act in mRNA stabilization and translational control.

## PANTHER

- Q57Y88 has a Pfam PF28133 XAC1 family entry, but its UniProt record has no DR PANTHER line and `just fetch-gene` reported no PANTHER family. No candidate PAINT propagation request is recorded because there is no current PANTHER family or PTN node to correct.
