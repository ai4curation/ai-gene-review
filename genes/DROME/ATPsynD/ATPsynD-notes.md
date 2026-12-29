# Curation Notes for *Drosophila melanogaster* `ATPsynD` (`UniProtKB:Q24251`)

## Gene Identity & Evolutionary Context
- **Gene symbol**: `ATPsynD` (synonyms `ATPsyn-d`, `CG6030`; `FB:FBgn0016120`; chromosome 3R).
- **Protein**: `UniProtKB:Q24251` (`sequence_version: 2`, 178 aa, 20.2 kDa; ubiquitously expressed somatic and germline mitochondrial Complex V peripheral-stalk subunit d; `PMID:10071211`, `PMID:15693940`, `PMID:18315839`).
- **Paralog relationship in *Drosophila***: Joined at Diptera-level duplication node `PTN000294707` (`file:DROME/ATPsynD/ATPsynD-phylo.yaml`) to its giant 734-aa testis-specific spermatid Nebenkern paralog `knon` (`CG7813`, `UniProtKB:A1ZAH1`, 38% identity over 148 aligned N-terminal stator-core columns). Canonical `ATPsynD` retains the ancestral nuclear respiratory gene (`NRG`) cis-regulatory motif and soma-wide housekeeping expression (`PMID:18315839`) and is essential for pre-pupal viability (`PMID:25220459`) and spermatocyte maturation (`PMID:30628672`).
- **Conserved structural clamp sites & hydropathy**:
  - Max 18-residue Kyte-Doolittle hydropathy `KD18 = 0.467` (`file:interpro/panther/PTHR12700/PTHR12700-bioinformatics/RESULTS.md`): hydrophilic matrix-facing stator clamp with zero transmembrane helices.
  - Conserves both family anchor sites: `Trp54` (`PANTHER:PTHR12700#dh2_stator_clamp_trp54`, `RETAINED`) and `Pro141` (`PANTHER:PTHR12700#cterm_stator_foot_pro141`, `RETAINED`).

## Key Experimental & Curation Decisions
1. **Core Complex V stator function & localization**:
   - Directly detected in purified *Drosophila* third-instar larval mitochondria (`PMID:16212416`) and embryonic organelle LOPIT fractions (`PMID:19317464`).
   - Flight-muscle RNAi knockdown of `ATPsynD` (`Act88F-GAL4 > UAS-ATPsynD-RNAi`, `PMID:28335714` Fig. 4a) causes accumulation of free F1 subcomplex and low-MW degradation smears on blue-native PAGE without shifting the dimer:monomer ratio, confirming its structural stator-clamp role (`NEW` `enables` `GO:0005198` supported by `PMID:28335714` and `PMID:32900941`).
   - On `GO:0015986` (`proton motive force-driven ATP synthesis`), all four rows (`IBA` `PTN000294648`, `IEA` `InterPro:IPR008689`/`IPR036228`, `ISS` `SGD:S000001499`, and `NAS` `PMID:15693940`) derive from strictly eukaryotic mitochondrial Complex V subunit d evidence and are refined uniformly via `MODIFY` to `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`), while broad parent `GO:0046034` (`ATP metabolic process`, `IMP PMID:25220459`) is marked `TOO_GENERAL`.
2. **Adult RNAi longevity & signaling phenotypes (`PMID:25220459`)**:
   - Ubiquitous constitutive `da-Gal4 > UAS-ATPsyn-d-RNAi` is lethal prior to pupation, whereas adult RU486-inducible partial (>25%) knockdown extends female lifespan on low carbohydrate:protein (`SY1:9`, `SY1:1`) diets (`GO:0008340` `determination of adult lifespan` -> `KEEP_AS_NON_CORE`, matching conserved Complex V knockdown longevity in *C. elegans* `atp-5`). Note that `ATPsyn-d` overexpression did not alter lifespan.
   - Downstream phenotypes of partial adult Complex V knockdown in `PMID:25220459` — paraquat resistance (`GO:0006979`), compensatory `Ucp5` mRNA reduction with higher JC-1 retention (`GO:0051881`), and reduced S6K and ERK1/2 phosphorylation (`GO:0032007`, `GO:0070373`) — are indirect organismal/signaling consequences of mitochondrial respiratory perturbation (and for `GO:0032007` / `GO:0070373`, knockdown *reduced* pS6K and pERK, so annotating wild-type `ATPsynD` to `negative regulation` also inverts perturbation polarity); all four are marked `MARK_AS_OVER_ANNOTATED`.
3. **Database `source_defects`**:
   - `UniProtKB:Q24251` `CC:SUBUNIT` states `"F-type ATPases have 2 components, CF(1) - the catalytic core - and CF(0) - the membrane proton channel."`, misapplying plastid/chloroplast `CF(1)`/`CF(0)` nomenclature to *Drosophila* mitochondrial Complex V (`CONFIRMED` `WRONG_STATEMENT`).
   - `InterPro:IPR008689` propagates `enables GO:0015078` (`proton transmembrane transporter activity`, `REMOVE`), and `GO_REF:0000110` propagates `GO:1902600` (`proton transmembrane transport`, `MARK_AS_OVER_ANNOTATED`).
