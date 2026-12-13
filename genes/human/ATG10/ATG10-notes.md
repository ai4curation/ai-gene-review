# Research & Curation Notes: Human `ATG10` (`UniProtKB:Q9H0Y0`)

## 1. Gene & Protein Summary
- **Gene symbol / HGNC**: `ATG10` (`HGNC:20315`, synonyms `APG10L`, `PP12616`), human chromosome 5q14.1 (`ENSG00000152348`).
- **Canonical polypeptide (`Q9H0Y0-1`, `SV=1`, 220 aa)**: Non-canonical E2-like ubiquitin-fold conjugating enzyme (`PF03987` `Autophagy_act_C` / `IPR007135` `Atg3/Atg10` / `PANTHER:PTHR14957:SF1`, leaf `PTN002495260` at `AN17`).
- **Active-site coordinates (`Q9H0Y0-1`, 220 aa)**:
  - **`Cys166`** (`163-LHPCKTN-169`, `FT ACT_SITE 166`): Catalytic thiol nucleophile forming the glycyl-thioester intermediate with the C-terminal glycine of `ATG12` donated by the E1 enzyme `ATG7` (`PMID:16963840`, `PMID:12890687`).
  - **`His164-Pro165`** (`164-HPC-166`) and **`Tyr106`** (`104-CSYQVPV-110`): Conserved catalytic-loop and $\beta 3$-strand pocket residues structurally orthologous to *Kluyveromyces marxianus* `Asn114`, `Asn115`, and `Tyr56` (`PMID:22682742`, PDB `3VX7`), which position the acceptor side chain of human `ATG5` (`Lys130`) so that `ATG10` catalyzes `ATG12`–`ATG5` isopeptide bond formation directly without a dedicated E3 enzyme (`Reactome:R-HSA-5682010`, `Reactome:R-HSA-5683588`).
- **Alternative splice isoforms**:
  - `Q9H0Y0-1` (220 aa, MANE Select `ENST00000282185.8` / `NP_113670.1`): Canonical full-length enzyme.
  - `Q9H0Y0-2` (125 aa in UniProt `VSP_013272` + `VSP_013273`, substituting `73..125` and lacking `126..220`): Truncated cDNA isoform missing the entire C-terminal catalytic segment including `Cys166`.
  - RefSeq `NP_001124500.1` (`NM_001131028.2`, 184 aa, termed `ATG10S` in Zhao et al. 2017 [`PMID:28900156`] and `PMID:29670865`): In-frame exon-skipping isoform lacking 36 internal residues (`116..151` of `Q9H0Y0-1`?) while retaining the C-terminal `HPC` motif; currently cross-referenced onto `[Q9H0Y0-1]` in `ATG10-uniprot.txt` rather than represented as a distinct UniProt isoform (`MISSING_ISOFORM`). Note that claims in `PMID:28900156` that `IL28A` (`IFNL2`) "directly conjugates" `ATG10S` lack independent biochemical validation and should be treated cautiously.

## 2. Key Experimental Evidence in Human & Mammalian Systems
- **De novo reconstitution of mammalian `ATG12`–`ATG5` conjugation (`PMID:16963840`)**: Shao et al. 2007 reconstituted mammalian `ATG12`–`ATG5` conjugation in vitro from purified recombinant `ATG7`, `ATG10`, `ATG12`, `ATG5`, and ATP, demonstrating that `ATG7`, `ATG10`, ATP, and the acceptor lysine of `ATG5` are necessary and sufficient for covalent `ATG12`–`ATG5` conjugation without an E3 enzyme.
- **Human motoneuron phagophore elongation (`PMID:30939964`)**: Catanese et al. 2019 showed that `TBK1`-mutant human iPSC-derived motoneurons exhibit reduced `ATG10` protein levels and accumulate immature phagophores by transmission electron microscopy; restoring `ATG10` expression rescues phagophore elongation and clears `SQSTM1` aggregates.
- **Autophagy knockdown studies in human cells (`PMID:15657430`, `PMID:17256008`, `PMID:21367888`, `PMID:26151773`)**:
  - Boya et al. 2005 (`PMID:15657430`): siRNA knockdown of `ATG10` in nutrient-starved HeLa cells blocks macroautophagic vacuole formation and triggers mitochondrial apoptosis.
  - Criollo et al. 2007 (`PMID:17256008`): siRNA knockdown of `ATG10` blocks autophagy induced by IP3-receptor inhibition or ER stress; `BHF-UCL` erroneously annotated this paper to `GO:0006983` (*ER overload response*, defined as ER protein-accumulation signaling to NF-kappaB), which was never assayed (`REMOVE` + `WRONG_TERM` source defect).
  - Jiang et al. 2011 (`PMID:21367888`): Knockdown of `ATG10` or `ATG5` impairs human adenovirus type 5-induced autophagic cell lysis.
- **Substrate specificity vs `ATG3` (`PMID:20723759`)**: Radoshevich et al. 2010 showed that covalent `ATG12`–`ATG3` conjugation is autocatalyzed by `ATG3` independently of `ATG10` (neither wild-type `ATG10` nor catalytically inactive `ATG10` `C165A` affects `ATG12`–`ATG3`), establishing `ATG5` as the dedicated physiological target of `ATG10`.

## 3. Audit of External Synthesis & Pathway Sources
1. **Affinage synthesis (`ATG10-deep-research-affinage.md`, `https://affinage.wi.mit.edu/api/gene/ATG10`)**:
   - **Ortholog residue mix-up (`WRONG_STATEMENT`)**: Narrative states *"with Tyr56 and Asn114 orienting the Atg5 Lys145 side chain"* for human `ATG10` without organism qualification; those coordinates belong to *Kluyveromyces marxianus* `KmAtg10` (`W0TH64` `Tyr56`, `Asn114`) and `KmAtg5` (`Lys145`) from `PMID:22682742`, whereas human `ATG10` (`Q9H0Y0`) carries `Met56` and `Arg114` (the structurally homologous human residues are `Tyr106` and `His164`, and human `ATG5`'s acceptor is `Lys130`).
   - **Superseded *S. pombe* claim (`OUTDATED_STATEMENT`)**: Repeats Flanagan et al. 2013 (`PMID:23255127`) claiming *S. pombe* `SpAtg10` is not required for autophagy while omitting Sun et al. 2013 (`PMID:23950735`), which deleted `SPAC227.04`/`atg10` independently and proved it is essential for `Atg12`–`Atg5` conjugation and autophagy in *S. pombe*.
   - **Omitted localization & overly coarse MF grounding (`MISSING_STATEMENT`)**: Leaves `localization: *(none)*` (omitting `GO:0005829` *cytosol*) and grounds `molecular_activity` only to generic `GO:0140096` / `GO:0016740` rather than `GO:0061651` (*Atg12 conjugating enzyme activity*), while omitting foundational biochemical characterization (`PMID:12482611`, `PMID:12890687`, `PMID:16963840`, `PMID:20723759`) and promoting `IL28A` into `partners` from `PMID:28900156`.
2. **Reactome `R-HSA-5682690` (`ATG10 dissociates from ATG12:ATG5`)**:
   - **`WRONG_STATEMENT`**: Although `R-HSA-5682010` and `R-HSA-5683588` correctly name human `ATG5` `Lys-130`, the human reaction summary of `R-HSA-5682690` states `ATG5` is conjugated *"at Lys-149"* (*S. cerevisiae* `Atg5`) in the first sentence and *"ATG5 Lys-145"* (*K. marxianus* `Atg5`) in the third sentence.

## 4. GOA Row Accounting
- `ATG10-goa.tsv` contains 32 data rows, of which rows 24 (`GO_Central`) and 25 (`BHF-UCL`) are identical `GO:0006914` (*autophagy*, `IMP`, `PMID:17256008`, `involved_in`) assertions that collapse to a single `existing_annotations` entry (31 reviewed entries covering 100% of distinct GOA assertions).
