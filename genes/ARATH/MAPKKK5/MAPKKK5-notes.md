# MAPKKK5 (At5g66850, Q9C5H5) notes

Sources: UniProt Q9C5H5; Falcon deep research (MAPKKK5-deep-research-falcon.md, used as retrieval aid only);
cached papers PMID:27679653 (full text), PMID:35652263 (full text), PMID:29871986, PMID:29440595, PMID:21477822 (abstracts).

## Activity
- MAP3K of the MEKK subfamily. Kinase domain directly phosphorylates MKK4/MKK5 activation loops
  [source: PMID:27679653 "The kinase domain of MAPKKK5 directly phosphorylated MKK4K108R and MKK5K99R (Fig 8B)"];
  [source: PMID:27679653 "MAPKKK5 interacts with MKK4 and MKK5 in vivo and phosphorylates their activation loops"].
- Autophosphorylation weak [source: PMID:27679653 "has a low autophosphorylation activity compared with the transphosphorylation of MKK4 and MKK5"].

## Upstream inputs (MAPKKK5 is the substrate)
- PBL27 (CERK1-dependent) [source: PMID:27679653 "PBL27 phosphorylates MAPKKK5 in a CERK1"].
- RLCK VII kinases at Ser-599; MPK6 feedback at Ser-682/692 [source: PMID:29871986 "directly phosphorylate MAPKKK5 Ser-599, which is required for pattern-triggered MPK3/6 activation, defense gene expression, and disease resistance"].
- BSK1 at Ser-289 (PMID:29440595).

## Genetics
- Redundant with MAPKKK3 downstream of >=4 PRRs [source: PMID:29871986 "two highly related MAPKKKs, MAPKKK3 and MAPKKK5, mediate MPK3/6 activation by at least four PRRs"];
  [source: PMID:35652263 "In plant immunity, MAPKKK3 and MAPKKK5 function redundantly upstream of the same MKK4/MKK5-MPK3/MPK6 module."]
- Yamada single mutants: reduced chitin MAPK activation and callose, larger A. brassicicola lesions, no ROS defect
  [source: PMID:27679653 "The mapkkk5 mutation did not influence ROS production"]. Yamada also saw enhanced flg22 MAPK activation
  [source: PMID:27679653 "suggesting that MAPKKK5 may negatively regulate flg22"] - conflicts with Bi 2018 (positive role in double mutant).
- With YDA in embryogenesis/gamete transmission (PMID:35652263) - not in GOA; not proposed as NEW (redundant genetic necessity only).

## Localization
- Cytosol and PM (N. benthamiana transient; Arabidopsis protoplast BiFC)
  [source: PMID:27679653 "the plasmolysis experiment indicated the GFP fluorescence of MAPKKK5 was detected at cytosol and plasma membrane (PM) in Nb leaves"].
  Chloroplast ISM prediction contradicted -> REMOVE.

## Curation decisions
- Core: GO:0004709 MAP3K activity; GO:0000165 MAPK cascade; GO:0002752 cell surface PRR signaling pathway. Agrees with modules/chitin_perception.yaml annoton (GO:0004709).
- Protein binding (5 rows) removed (consistent with MPK3 review).
- PRR signaling (GO:0002221) -> MODIFY to GO:0002752.
- Defense/callose/immune-regulation rows kept non-core (necessity via MAPK relay, not participation in effector steps).
- No NEW annotations.


## 2026-12-23 — PAMP module audit follow-up

Refined broad Ser/Thr kinase activity to the established MAPKKK activity. Cytoplasm is non-informative beside supported specific locations. Changed the unverified chloroplast prediction from rejection to UNDECIDED; other locations and absence of a transit-peptide annotation do not disprove an additional pool.

An independent annotation-reviewer consultation screened the panel judgments. This is a source-bounded follow-up, not a claim that every cited full text was accessible. Unresolved source-level claims are explicitly retained as UNDECIDED. Original annotation payloads were compared with the branch baseline; only reviewer judgments changed, apart from the explicitly withdrawn authored RBOHD proposal.


## 2026-12-24 — localization prediction provenance

Official AtSubP archive: https://www.zhaolab.org/AtSubP/Data/All-TAIR9-Predictions (linked from https://www.zhaolab.org/AtSubP/index.php?dowhat=Datasets), inspected 2026-12-24. Target AT5G66850.1, length 716; final call **Cell membrane**, score 0.045371579; chloroplast score -0.18936761. SVM scores are not probabilities; the method uses >1.0 for its high-confidence set (PMID:20647376, DOI:10.1104/pp.110.156851). The archived model/version may differ from the historical GOA import. This supports MARK_AS_OVER_ANNOTATED for the unsupported compartment specificity, not REMOVE for biological impossibility. The fetched GOA row remains unchanged.


## 2026-12-24 — PR #9551 review follow-up

Rechecked source-specific evidence and localization qualifiers. Preserve all original machine annotation payloads. Refinements use independent target evidence and explicitly distinguish it from generic mapping evidence, following the supplied claim-level review instructions. Source access gaps remain explicit rather than being inferred from absence in an abstract. See revised annotation reasons for the per-row decisions.

Final localization check: matched each cytoplasm qualifier against all retained specific compartments, including peripheral cortex, stress-granule and chloroplast-stroma claims. Current QuickGO is_a/part_of ancestry was checked. A located_in observation is not an is_active_in assertion; inactive-mutant BiFC locates the complex but does not locate catalysis.
