# Curation Notes for Mouse `Atg10` (`UniProtKB:Q8R1P4`)

## 1. Gene Product & Family Context
- **Gene / Accession**: *Mus musculus* `Atg10` (`MGI:1914045`, `UniProtKB:Q8R1P4`, `ATG10_MOUSE`, 215 aa, sequence version `1`).
- **PANTHER 19.0 Placement**: Leaf `PTN000383983` (`AN22`) in `PANTHER:PTHR14957` (`UBIQUITIN-LIKE-CONJUGATING ENZYME ATG10`, subfamily `PTHR14957:SF1`), joining human `ATG10` (`Q9H0Y0`, `PTN002495260`) at the `Euarchontoglires` speciation node `PTN000383978` (`80.5%` identity across 210 aligned columns).
- **Conserved Catalytic Machinery**: Retains the family-wide `Autophagy_act_C` (`PF03987` / `IPR007135`) core fold, including the beta-sheet active-site pocket aromatic **`Tyr105`** (`103-CSYQVPV-109`) and the C-terminal catalytic loop **`163-HPC-165`** (**`His163`**, **`Pro164`**, and the active-site glycyl-thioester cysteine **`Cys165`** in `162-LHPCKTN-168`).

## 2. Coordinate Reconciliation (`Cys161` vs Canonical `Cys165`) & Reactome `Cys-133` Defect
1. **Nemoto et al. 2003 (`PMID:12890687`, `C161S`) vs Canonical `Q8R1P4` (`C165A` in `PMID:20723759`)**:
   - Nemoto et al. (`PMID:12890687`) isolated a 211-aa mouse `Apg10` cDNA (`GenBank:BAC77060.1`, merged into `Q8R1P4` as `FT CONFLICT 58..61: Missing in Ref. 2`) lacking the 4-residue `58-EDSF-61` segment present in canonical 215-aa `Q8R1P4`. Consequently, `Cys161` (`Apg10pC161S`) in `PMID:12890687` corresponds to **`Cys165`** in canonical `Q8R1P4` (`SV=1`), which Radoshevich et al. (`PMID:20723759`) mutated directly as `ATG10 (C165A)`.
2. **Reactome `R-MMU-5682660` Species Residue Mix-up (`Cys-133`)**:
   - `Reactome:R-MMU-5682660` (*Atg10 transfers to Atg12 from Atg7 to Atg10*, *Mus musculus*) states: *"ATG12 is transferred to the Cys-133 residue of ATG10 to form a thioester."* Position `133` in mouse `Q8R1P4` is `Ile133`; `Cys-133` is the catalytic cysteine of *Saccharomyces cerevisiae* `Atg10` (`UniProtKB:Q07879`, 167 aa), transferred unedited into the *Mus musculus* reaction summary (`source_defects`: `WRONG_STATEMENT` on `REACTOME`).

## 3. Experimental Literature Synthesis & Annotation Decisions (`28` GOA Rows)
- **Foundational Mammalian Characterization (`PMID:12482611`, `PMID:12890687`, `PMID:20723759`)**:
  - Mizushima, Yoshimori & Ohsumi 2002 (`PMID:12482611`) identified mouse `Apg10` in a yeast two-hybrid screen using mouse `Apg5` (`Q99J83`) as bait and demonstrated via conjugation-mediated two-hybrid and co-expression in mammalian cells that `mApg10` catalyzes covalent conjugation of `mApg12` (`Q9CQY1`) to `mApg5` downstream of `mApg7` (`Q9D906`).
  - Nemoto et al. 2003 (`PMID:12890687`) showed that mouse `Apg10p` forms an `Apg7p`- and C-terminal-glycine-dependent thioester with `Apg12p`, that active-site substitution `Apg10pC161S` (`Cys165Ser` on `Q8R1P4`) traps a stable ester adduct with `Apg12p` that blocks `Apg12p-Apg5p` conjugation, and that `Apg10pC161S` forms no intermediate with `MAP-LC3`, proving `MAP-LC3` is not an `Atg10` substrate even though `Atg10` co-expression promotes downstream `MAP-LC3` lipidation via `Atg12-Atg5` production.
  - Radoshevich et al. 2010 (`PMID:20723759`) demonstrated that unconventional `ATG12-ATG3` conjugation is autocatalyzed in *cis* by `ATG3` and is unaffected by wild-type or catalytically inactive `Atg10 (C165A)`.
- **Key Row Adjudications**:
  - `ACCEPT`: `GO:0061651` (*Atg12 conjugating enzyme activity*, `IBA`, `IDA`, `IEA`, `ISO`), `GO:0000045` (*autophagosome assembly*, `IBA`, 2 `ISO`), `GO:0032446` (*protein modification by small protein conjugation*, `IBA`, `ISO`), `GO:0005829` (*cytosol*, `IEA`, 3 `TAS`).
  - `KEEP_AS_NON_CORE`: `GO:0019777` (*Atg12 transferase activity*, `IMP`, `TAS`), `GO:0019787` (*ubiquitin-like protein transferase activity*, `IEA`), and `GO:0031401` (*positive regulation of protein modification process*, 2 `IDA` rows with qualifier `acts_upstream_of_or_within`, reflecting upstream facilitation of `ATG8`/`LC3` conjugation via `Atg12-Atg5` E3-complex assembly).
  - `MARK_AS_OVER_ANNOTATED`: `GO:0000423` (*mitophagy*, `IBA` from `PTN001029551` seeded solely by `PomBase:SPAC227.04`) and `GO:0006497` (*protein lipidation*, `IDA` `PMID:12890687` `acts_upstream_of_or_within`, because `Atg10` is a protein-to-protein UBL E2 rather than a lipidating enzyme — `Atg3` catalyzes `LC3-PE` lipidation, and `PMID:12890687` explicitly ruled out `MAP-LC3` as an `Atg10` substrate).
  - `TOO_GENERAL`: `GO:0005737` (*cytoplasm*, `IEA`) and `GO:0006914` (*autophagy*, `ISO`), subsumed by `GO:0005829` and `GO:0000045`.
  - `REMOVE`: 5 `IPI` rows on bare `GO:0005515` (*protein binding* with `Atg5`, `Atg12`, `Atg7`) per GO protein-binding policy, plus `GO:0006983` (*ER overload response*, `ISO` from human `Q9H0Y0`, inheriting BHF-UCL's miscitation of `PMID:17256008`; `root_cause: SOURCE_BAD`, `failure_modes: [SOURCE_MISCITATION]`).

## 4. Mitophagy re-check, 2026-12-27

`GO:0000423` (*mitophagy*, `IBA`) changed from `MARK_AS_OVER_ANNOTATED` to `KEEP_AS_NON_CORE`. Section 3 above shows the earlier decision.

- **The earlier reasons do not hold.** They read the breakdown of mitochondria in fission yeast as bulk turnover, but it is selective [source: PMID:33138913 "These findings suggest that Atg43 is specific to mitochondrial degradation, indicating that mitochondria are selectively degraded Atg43-dependently."]. They also cited `PMID:20723759`, which shows how the ATG12-ATG3 conjugate forms and never tests whether mitophagy needs Atg10.
- **New evidence.** A genome-wide CRISPR screen in mouse C2C12 cells had seven mitophagy assays. Atg10 was a hit in three and had the strongest score of all genes in one (`PMID:31618756`). The authors mark it as a gene whose loss slows mitophagy in their Extended Data Fig. 2i. Scores and limits are in `genes/human/ATG10/ATG10-bioinformatics/RESULTS.md`.
- **How far the role reaches.** Some mouse mitophagy goes ahead without the conjugate that Atg10 makes [source: PMID:25831013 "In addition, mitophagy was efficiently induced in Atg5 knockout mouse embryonic fibroblasts."].
- The searches and a note for GO curators are in section 5 of `genes/human/ATG10/ATG10-notes.md`.

## 5. Review follow-up, 2026-12-29

- **`GO:0006983` (*ER overload response*, `ISO` from human `ATG10`) changed from `REMOVE` to `UNDECIDED`.** Section 3 above calls the human row a miscitation of `PMID:17256008`. Only the abstract of that paper has been read, so that claim went too far. The row now waits for the human one. Details and the search for the full text are in section 6 of `genes/human/ATG10/ATG10-notes.md`.
- **The mouse screen alone is weak evidence.** Atg5, the protein that Atg10 joins to Atg12, was a hit in none of the seven assays (`PMID:31618756`). The human screen carries more weight (`PMID:31723608`).
