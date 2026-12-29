# At3g54130 (`Q9M391`, *Arabidopsis thaliana*) Curation Notes

## Sequence & Domain Architecture (`PTHR14159:SF0`, leaf `PTN000366376`)
- **UniProtKB**: `Q9M391` (`ATX3H_ARATH`, 280 aa, sequence version 1).
- **Catalytic core (`survey.tsv`)**: Preserves oxyanion-hole `Q15` (human `Q9`), nucleophile `C20` (`C14`), phosphorylation-equivalent `S35` (`S29`), ubiquitin-binding patch `I84` (`I77`) and `W94` (`W87`), general base `H126` (`H119`), conserved `W127` (`W120`), and conservative hydrogen-bonding triad third residue `D141` (`N134`). Rate-restraint positions correspond to `N18` (`S12`) and `-(-)/D67` (`R59/T60`).
- **C-terminal architecture (`survey.tsv`)**: Compact 280-residue protein with a single canonical UIM (`uim_count=1`, `242..257:EMEDDDLKAAIAASLL`), no metazoan C-terminal basic VCP/CDC48-binding motif (`vbm_motif=absent(aln=----)`), no polyQ tract (`max_polyq=2`, `max_2Q`), and no predicted transmembrane segment (`max_kd19=1.158` at `251..269`).

## Literature & Annotation Audit
- **No direct plant functional/localization characterization**: `At3g54130` has only chromosome-3 sequencing/reannotation (`PMID:11130713`, `PMID:27862469`), distant Josephin-domain homology modeling (`PMID:12486728`), and two binary yeast two-hybrid hits (`DIM`/`DWF1` `Q39085` and `CYP90A1`/`CPD` `Q42569`, plus `AXX17_At1g19640` `A0A178W4W9` in IntAct) from the *Arabidopsis* phytohormone network screen (`PMID:32612234`).
- **Accepted core enzymatic terms**: `GO:0004843` (`IBA`, `IEA`) and `GO:0016579` (`IEA`) are `ACCEPT`ed based on the intact Josephin protease active site, ubiquitin-binding patch, and UIM.
- **Removed bare `GO:0005515` rows**: Both `PMID:32612234` Y2H `IPI` rows (`Q39085`, `Q42569`) are `REMOVE`d under the protein-binding policy.
- **Removed `GO:0005634` (`nucleus`) & over-propagated bilaterian/mammalian `PTN000366325` `IBA`s**:
  - `GO:0005634` (`IBA` `PTN000366325`, `IEA` `UniProtKB-SubCell:SL-0191` `ECO:0000250`, and `ISM` `GO_REF:0000122` `AtSubP`) are all `REMOVE`d uniformly (with a `UNIPROT` `WRONG_TERM` `source_defect` on `UniProtKB:Q9M391`) because no plant localization data exist and `At3g54130` lacks the bilaterian C-terminal basic `RKRR` shuttling/VBM extension.
  - `GO:0006515` (label updated to `protein quality control for misfolded or incompletely synthesized proteins`), `GO:0043161`, `GO:1904262`, and `GO:1904294` `PTN000366325` `IBA`s are all `REMOVE`d consistently with `PTHR14159-review.yaml` clade gating (`Bilateria` `PTN000366326` for `GO:0005634`/`GO:0006515`/`GO:0043161`; `Mammalia` `PTN000366333` for `GO:1904262`/`GO:1904294`).
