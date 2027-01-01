# MKS1 notes

Deep research: not run (falcon times out; perplexity-lite unavailable). The review uses cached publications.

## Key findings
- Linear MKS1-B9D2-B9D1 complex with interdependent TZ localization: [source: PMID:32726168 "We here demonstrate the interaction mode of these B9D proteins to be MKS1-B9D2-B9D1 and demonstrate their interdependent localization to the TZ"]
- Diffusion barrier: [source: PMID:32726168 "formation of the heterotrimeric B9D complex is essential for the TZ to function as a diffusion barrier for membrane proteins."]
- Ciliogenesis contribution is partial: [source: PMID:32726168 "the B9D proteins are involved in, although not essential for, normal cilia biogenesis"]
- Basal body localization and meckelin interaction: [source: PMID:17185389 "MKS1 localized to basal bodies"]
- Distal TZ/Y-link region: [source: PMID:28401750 "components of the MKS complex (MKS1, MKS1-R1/B9D1, MKS1-R2/B9D2), localize to the distal half of the TZ"]

## Decisions
- 7 protein binding rows REMOVE. No MF asserted in core_functions: the B9 domain has no characterized activity.
- membrane (IEA) kept non-core: MKS1 is soluble but peripheral at the TZ membrane interface.


## 2027-01-01 Batch 98 PTHR12968 Curation & Deep-Research Audit

- **PANTHER 19.0 family context (`PTHR12968:SF4`)**: Human `MKS1` (`UniProtKB:Q9NXB0`, 559 AA, sequence version 2) belongs to the `MKS1` clade (`PTN001770137`, 38 leaves) below pre-LECA duplication root `PTN000311628` (136 leaves across 44 ciliated species; 0 leaves in non-ciliated land plants, Dikarya fungi, or amoebozoans) [source: PMID:20713135 "For instance, all the three types of the B9-C2 domain are independently lost in land plants, amoebozoans and dikaryan fungi (Fig. 3, 5). These losses are correlated with the loss of flagella in these lineages (Avidor-Reiss et al., 2004)."].
- **Initiation of ciliogenesis and TMEM67 anchoring**: Beyond maintaining the transition-zone diffusion barrier, CRISPR knockouts in human RPE1 cells show that B9 proteins act at the mother centriole prior to TZ assembly [source: PMID:41165761 "During ciliogenesis, B9 proteins localize to the mother centriole, facilitate the docking of membrane vesicles to the distal appendages, and promote the removal of CP110 from the mother centriole, thus initiating cilia assembly."] and stabilize TMEM67 at the transition zone [source: PMID:41165761 "In B9D2-KO and MKS1-KO cells, TMEM67 localization to the TZ was largely disrupted, unlike in WT cells (Figure 2F and Supplemental Figure 5, A and B)."].
- **Joubert vs Meckel variant mechanisms**: Non-truncating Joubert variants impair ciliary ARL13B and INPP5E enrichment downstream of transition-zone gating [source: PMID:26490104 "MKS1 functions in the transition zone at the base of the cilium to regulate ciliary INPP5E content, through an ARL13B-dependent mechanism."], while N-terminal `p.Asp19Tyr` fails to rescue 3D spheroid ciliation [source: PMID:26490104 "A potential dominant negative effect on ciliary frequency was observed after transfection with MKS1-p.D19Y (p<0.001; Fig. 3A)."].
- **Audit of external deep-research reports**:
  - `MKS1-deep-research-falcon.md` accurately identifies `Q9NXB0` as a non-enzymatic soluble structural component of the linear `MKS1-B9D2-B9D1` transition-zone complex and avoids symbol collisions.
  - `MKS1-deep-research-affinage.md` (`https://affinage.wi.mit.edu/api/gene/MKS1`) accurately summarizes mammalian ciliary transition-zone papers (`PMID:17185389`, `PMID:26490104`, `PMID:32726168`) but exhibits two confirmed defects recorded in `reference_review.source_defects`: (1) **homonym collision** with unrelated *Saccharomyces cerevisiae* `MKS1` (`UniProtKB:P31373` / `SGD:S000005166`, Mks1p regulator of RTG retrograde signaling and `[URE3]` prion induction in a non-ciliated Dikarya yeast), importing `PMID:11907262`, `PMID:10823922`, and `PMID:8386801`; and (2) **false catalytic grounding** (`GO:0140096` `catalytic activity, acting on a protein`), conflating non-catalytic MKS1 with its interacting E2 ubiquitin-conjugating enzyme UBE2E1 (`PMID:35170427`).
- **Upgraded review decisions (`DRAFT` -> `COMPLETE`)**:
  - `GO:0048754` (`branching morphogenesis of an epithelial tube`, `IEA`): changed from `KEEP_AS_NON_CORE` to `MARK_AS_OVER_ANNOTATED` under the participation test because impaired 3D epithelial branching is a downstream consequence of defective ciliogenesis rather than direct morphogenetic execution by MKS1.
  - `GO:0005737` (`cytoplasm`, `IDA`): changed to `TOO_GENERAL` under eukaryotic cytoplasm policy because `GO:0005829` (`cytosol`, `located_in`) is retained in this review and `PMID:17185389` specifically localizes MKS1 to basal bodies.
