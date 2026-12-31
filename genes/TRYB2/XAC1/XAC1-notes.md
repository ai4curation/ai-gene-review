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

## Published localization and reporter evidence

- Procyclic TrypTag studied endogenous fusions [source: PMID:36804636 "We generated cell lines and microscopy data in the procyclic life cycle stage by endogenous N- or C-terminal tagging, using the workflow outlined in the project announcement12."] [source: PMID:36804636 "We used the SmOxP9 line, which expresses T7 polymerase and Tet repressor74."]. In TableS3, A2392 identifies Tb927.7.2780, N2392 reads `cytoplasm[patchy]`, Q2392 reads `tagging attempted`, and Y2392 is blank. Directed microscopy reports the same compartment [source: PMID:32532821 "Tagged XAC1 and MKT1L are in the cytoplasm."] (Fig. 6) [source: PMID:32532821 "A, in situ tagged YFP-XAC1 detected by fluorescence microscopy using the YFP filter."] [source: PMID:32532821 "B, in situ tagged V5-XAC1 detected by anti-V5 antibody."].
- Tb927.7.2780 appears in the BLA reporter screen [PMID:26784394, Table 1; quoted from the paper, not in our copy: Proteins that increase BLA resistance.] [PMID:26784394, Row; quoted from the paper, not in our copy: Tb927.7.2780 hypothetical protein Unknown]. The independent reporter study names the protein [source: PMID:32532821 "Tethered XAC1 and MKT1L increase expression from a reporter mRNA."] (Fig. 7). The two predominant complexes overlap [source: PMID:32532821 "All five proteins are present predominantly in the complexes, and we found evidence for a minor subset of complexes containing both MKT1 and MKT1L."]. The merged PBP1 module represents XAC1 in both mkt1_assembly and mkt1l_assembly.
- The compiled RNA-capture data separate tethered activity from evidence of direct RNA contact (Clayton Table S1, DOI:10.6084/m9.figshare.8143070.v1, 2. RNA degradation_stability: A49 Tb927.7.2780, B49 XAC1, C49 na, D49 0; legend A6 mRNP proteome FDR, C6 10.1111/mmi.13328, which is PMID:26784394). C49 supplies no numerical FDR. This dataset leaves direct RNA binding open.
