# Curation Notes: Drosophila melanogaster mat1 (UniProtKB:Q9VDC8)

## Identity & MOD Description Check
- **FlyBase Symbol**: `mat1` (aliases: `CG3337`, `Dmel\CG3337`; `FBgn0038871`; TrEMBL `UniProtKB:Q9VDC8`, sequence version 1, 204 aa).
- **MOD Description Check**: `mod_description_deep_research DROME mat1` returned `no_curated: 1` (FlyBase carries only automated GO summary text, no hand-curated prose summary).
- **PANTHER 19.0 Subfamily**: Single-copy `Drosophila` representative of invertebrate `PANTHER:PTHR13610:SF9` (leaf `PTN000341067`), 1:1 Ecdysozoa ortholog of *C. elegans* `Y39A1A.21` (`Q9XX11`, 44.3% identity) and pre-duplication bilaterian co-ortholog of human `ATPSCKMT` (`Q6P4H8`, 48.3% identity).

## Architecture & Annotation Decisions
- **Conserved `ATPSCKMT` Architecture**: Retains N-terminal TM (`26-ILIAATGGVGIGLSIVCAS-44`, KD `2.00`), `Pfam:PF27912` `ATPSCKMT_N` `preMT` cassette (`48-PAFRRICLPYVPAT-61`), Motif I `81-LDIGSGDGRIVV-92` (`Asp82`, `Gly84`), Motif Post-I `104-DGVELNPWL-112` (`Glu107`), `β4` pocket `147-VVIFGVE-153` (`Gly151`), and `β7` cage `Trp197`/`Tyr199`, matching the `C. elegans` `SF9` ortholog `Y39A1A.21` (`PMID:30530489`).
- **UniProt Quote Hygiene**: Because `Q9VDC8` is an unreviewed TrEMBL entry whose `CC` lines carry `ARBA` ECO codes (`ECO:0000256|ARBA:...`), we quote **only** the `FT   DOMAIN` Pfam lines (`Pfam:PF27912` and `Pfam:PF29244`) from `mat1-uniprot.txt`.
- **Row Verdicts**:
  - `GO:0005739` (`IBA`) & `GO:0005743` (`ISS`) -> `ACCEPT`; `GO:0031966` (`IEA`) -> `TOO_GENERAL` (entailed by `GO:0005743`).
  - `GO:0016279` (`IBA`, `IEA`, `ISS`) -> `ACCEPT`.
  - `GO:1905706` (`IBA`, `IEA`) -> `ACCEPT`.
  - `GO:1904058` (`positive regulation of sensory perception of pain`, `IEA` `ARBA:ARBA00087270`) -> `REMOVE` (`PROPAGATION_BAD`, `[LINEAGE_OR_TAXON_MISMATCH, CONTEXT_OR_TISSUE_MISMATCH]`, with `UNIPROT` `ARBA:ARBA00087270` `SCOPE_OVER_REACH` `source_defects`).
