# Atp5pb (Mus musculus, UniProtKB:Q9CQQ7) — Curator Notes

## 1. Identity, Orthology, and Sequence Architecture (`PANTHER:PTHR12733:SF3`)
- **Gene / Protein**: Mouse `Atp5pb` (`MGI:1100495`, legacy synonym `Atp5f1`; `UniProtKB:Q9CQQ7`, sequence version 1, 256 aa; PANTHER 19.0 leaf `PTN000296515` in `PANTHER:PTHR12733:SF3`).
- **Conservation with human `ATP5PB` (`P24539`)**: Shares identical 256-aa length (cleavable transit peptide `1..42`, mature chain `43..256`) and 82.8% full-length sequence identity with human `ATP5PB`, conserving 100% of functionally critical peripheral-stalk modules (`PTHR12733-bioinformatics/RESULTS.md`):
  - Dual-transmembrane Fo hairpin: `bH2` (`74-89`, `KD = 1.669`), conserved `KEIYVITPE` IMS dimer-stabilizing loop (`Glu91`, `Tyr93`), and `bH3` (`98-116`, `KD = 2.093`, N-capped by `Glu98` and carrying hydrophobic packing residue `Tyr111` aligned to yeast `Atp4p` `Leu103`).
  - Matrix peripheral-stalk stator rod (`117-230`): preserves `F6`-packing hydrophobic residues `His201`/`Val219` (`Tyr199` -> `His199` / `Val219` retained at position `219`) and documented SIRT5-regulated `Lys131` succinylation (`PMID:23806337`) plus SIRT3-regulated `Lys139`/`Lys154`/`Lys162`/`Lys221`/`Lys225`/`Lys233`/`Lys244` acetylation sites (`PMID:23576753`).
  - C-terminal OSCP-binding hook `bH4` (`231-256`): conserves hydrophobic triad `Ile240`/`Leu243`/`Leu246`.

## 2. Direct Mouse Experimental Evidence and Source Audit
- **Subcellular proteomics (`PMID:12865426`, `PMID:14651853`, `PMID:18614015`)**: Directly identified in purified mouse liver mitochondrial inner membranes (`PMID:12865426`) and multi-tissue mouse mitochondrial proteomes including MitoCarta (`PMID:14651853`, `PMID:18614015`).
- **Mouse cardiac Fo–cardiolipin interaction (`PMID:23872101`)**: In male FVB mouse cardiac interfibrillar mitochondria (IFM), `Atp5pb` (`ATP5F1`) and `Atp5pd` (`ATP5H`) directly interact with inner-membrane cardiolipin, and streptozotocin-induced type 1 diabetes significantly decreases cardiolipin synthase content, `Atp5pb`–cardiolipin interaction, and Complex V activity (*"We identified two novel direct interactions between two subunits of the ATP synthase F0 complex (ATP5F1 and ATP5H), both of which were significantly decreased in diabetic IFM"*).
- **CNS myelin fractionation artifact (`PMID:17634366`)**: Identified among >160 proteins in purified adult mouse CNS myelin membranes; represents classic axonal/oligodendroglial mitochondrial inner-membrane co-purification rather than genuine myelin-sheath residence (`REMOVE` `GO:0043209`).
- **UniProt `CC:FUNCTION` typo (`Atp5pb-uniprot.txt`)**: Propagates the human `P24539` typographical slip (`WRONG_STATEMENT`) on lines 98-99 reading *"ATP synthase complex consist of a soluble F(1) head domain - the catalytic core - and a membrane F(1) domain - the membrane proton channel"* (`membrane F(1) domain` instead of `membrane F(0) domain`).

## 3. GOA Annotation Review Summary (22 existing rows)
- **`ACCEPT` (Core)**:
  - `GO:0045259` (`proton-transporting ATP synthase complex`, `part_of`: `IBA`, `IEA`, `ISO RGD:620041`, `ISO UniProtKB:P24539`, `ISS UniProtKB:P13619`)
  - `GO:0046933` (`proton-transporting ATP synthase activity, rotational mechanism`, `contributes_to`: `IBA`, `ISO UniProtKB:P24539`)
  - `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`, `involved_in`: `ISO UniProtKB:P24539`)
  - `GO:0005743` (`mitochondrial inner membrane`, `is_active_in`/`located_in`: `IBA`, `IEA`, `HDA PMID:12865426`)
  - `GO:0005739` (`mitochondrion`, `located_in`: `IEA`, `ISO UniProtKB:P24539`, `HDA PMID:14651853`, `HDA PMID:18614015`)
- **`TOO_GENERAL`**:
  - `GO:0015986` (`proton motive force-driven ATP synthesis`, `involved_in`: `IBA`, `IEA`) — true compartment-neutral parent term subsumed by mitochondrial descendant `GO:0042776`.
- **`KEEP_AS_NON_CORE` (Secondary holoenzyme / assembly interaction terms)**:
  - `GO:0016887` (`ATP hydrolysis activity`, `contributes_to`, `ISO RGD:620041`) — isolated or membrane-depolarized mammalian F1Fo holoenzymes catalyze oligomycin-sensitive reverse ATP hydrolysis requiring peripheral-stalk coupling (`contributes_to`), while forward ATP synthesis is the physiological core role.
  - `GO:0044877` (`protein-containing complex binding`, `enables`, `ISO RGD:620041`) — reflects subunit `b` bridging the F1-OSCP catalytic subcomplex and Fo membrane subcomplex, peripheral to its core structural stator activity.
- **`MARK_AS_OVER_ANNOTATED`**:
  - `GO:0015078` (`proton transmembrane transporter activity`, `enables`, `IEA`) and `GO:1902600` (`proton transmembrane transport`, `involved_in`, `IEA`) — non-channel peripheral-stalk stator subunit.
- **`REMOVE`**:
  - `GO:0043209` (`myelin sheath`, `located_in`, `HDA PMID:17634366`) — mitochondrial contamination in isolated CNS myelin membranes.
