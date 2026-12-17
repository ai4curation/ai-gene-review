# Curation Notes: Arabidopsis thaliana `ATG3` (`UniProtKB:Q0WWQ1`)

## Summary of Molecular Function & Architecture
- `ATG3` (`At5g61500`, `Q0WWQ1`, SV 2, 313 aa) is the single canonical *Arabidopsis thaliana* ortholog in `PANTHER:PTHR12866:SF2` (`PTN002656711`, within Viridiplantae clade `PTN000305372`).
- Sequence verification (`PTHR12866-bioinformatics/RESULTS.md`) confirms retention of the active-site cysteine **`Cys258`** (`255-VHPCRHG-261`), the E3-activated allosteric threonine **`Thr239`** (`236-ARKTVTI-242`), and the ~85-residue flexible region (`FR`) whose ATG12-binding peptide was co-crystallized with *Arabidopsis* `ATG12b` and yeast `Atg5` (`PDB:3VX8`, `PMID:23238393`; also `PDB:7EU4`).
- Forward-genetic `lon2` suppressor screens (`atg3-1`, `atg3-2` in `PMID:30734619`) establish that loss of `ATG3` abolishes ATG8-PE lipidation and blocks macroautophagic/pexophagic turnover.

## Key Curation Decisions
1. **Overruled PAINT IBA `GO:0061723` (`glycophagy`) -> `REMOVE`**: Seeded solely from *Drosophila* `Atg3` (`FB:FBgn0036813`, `PMID:24265594`) at the pre-eukaryotic root `PTN000305307`. Although `FBgn0036813` is a 1:1 ortholog of *Arabidopsis* `ATG3`, green plants (`Viridiplantae`) synthesize plastidial starch rather than cytosolic glycogen and lack a glycophagy pathway (`LINEAGE_OR_TAXON_MISMATCH`), matching the explicit `member_exceptions` entry in `PTHR12866-review.yaml`.
2. **Swiss-Prot `CC:FUNCTION` defect (`WRONG_STATEMENT`)**: `ATG3_ARATH` (`Q0WWQ1`) copies yeast prose stating that `ATG8-PE` formation is essential `"for the cytoplasm to vacuole transport (Cvt)"`, a fungal-specific constitutive biosynthetic pathway absent in plants.
3. **Added `NEW` `GO:0006501` (`C-terminal protein lipidation`, `IMP | PMID:30734619`)**: Directly captures the lipid conjugation process missing from `ATG3_ARATH` GOA.
