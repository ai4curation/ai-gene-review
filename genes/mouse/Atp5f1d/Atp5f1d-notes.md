# Atp5f1d (Mouse) Curation Notes — Batch 60 (`PANTHER:PTHR13822`)

## Gene & Orthology Summary
- **Symbol / UniProt / MGI**: `Atp5f1d` (synonym `Atp5d`), `UniProtKB:Q9D3D9` (`SV=1`, 168 aa), `MGI:1913293`.
- **PANTHER Family / Subfamily**: `PANTHER:PTHR13822` (*`ATP SYNTHASE DELTA/EPSILON CHAIN`*), `PTHR13822:SF7` (*`ATP SYNTHASE SUBUNIT DELTA, MITOCHONDRIAL`*).
- **Sequence & Structural Conservation**:
  - Shares 88% sequence identity (149 aligned columns) with human `ATP5F1D` (`UniProtKB:P30049`, 168 aa) and 96% identity with rat `Atp5f1d` (`UniProtKB:P35434`, `RGD:621372`).
  - Synthesized as a precursor with a 22-aa mitochondrial transit peptide (`1-22`) cleaved to mature subunit delta (`23-168`).
  - Retains the invariant Fo c-ring coupling beta-hairpin loop (`His73`/`Pro75` in `72-SHVPT-76`) and the beta-sandwich hydrophobic core residues mutated in human Mendelian Complex V deficiency MC5DN5 (`Pro82` and `Val106`) [PMID:29478781; file:interpro/panther/PTHR13822/PTHR13822-bioinformatics/RESULTS.md].
  - Like human `ATP5F1D`, mouse `Atp5f1d` carries `125-LDLGAA-130` (`Ala129` at the `E. coli` `P0A6E6:Arg94` position) and lacks the bacterial epsilon C-terminal regulatory ATP-binding motif; its C-terminal alpha-helical hairpin is clamped in a non-inhibitory compact fold by supernumerary mitochondrial epsilon (`Atp5f1e`).

## Proteomic & Experimental Evidence in Mouse
- **Mitochondrial inner membrane proteomics** (`PMID:12865426`): Da Cruz et al. (2003) identified `Atp5f1d` in purified mouse liver mitochondrial inner membranes (`GO:0005743`).
- **MitoCarta compendium** (`PMID:18614015`): Pagliarini et al. (2008) confirmed mitochondrial residence across 14 mouse tissues (`GO:0005739`).
- **Acylation proteomics** (`PMID:23576753`, `PMID:23806337`): SIRT3-regulated acetylation and SIRT5-regulated succinylation at `Lys136` and `Lys165` in mouse liver mitochondria (`UniProtKB:Q9D3D9`).

## Key Annotation & Source-Defect Decisions
1. **Stale/Orphaned `GO_Central` `ISO` Sperm Structure Annotations (`GO:0005814` centriole, `GO:0097228` sperm principal piece, `GO:0120212` sperm head-tail coupling apparatus)**:
   - All three carry `ISO` (`GO_REF:0000119`) with `WITH=UniProtKB:P30049`, yet human `UniProtKB:P30049` carries none of these terms in current GOA! Furthermore, mammalian spermatozoa segregate mitochondria exclusively to the flagellar midpiece mitochondrial sheath (not the centriole, head-tail coupling apparatus, or fibrous-sheath principal piece), so any sperm tail/neck proteomic co-detection reflects midpiece mitochondrial contamination rather than genuine non-mitochondrial localization. Action: `REMOVE` with `PROBABLE` + `CHECK` `source_defects` on `GO_CENTRAL`.
2. **`MGI` `ISO` `enables GO:0015078` (`proton transmembrane transporter activity`, `WITH=UniProtKB:P05630`)**:
   - In GO, `GO:0015078` is an `is_a` parent of `GO:0046933` (`proton-transporting ATP synthase activity, rotational mechanism`), which `Atp5f1d` already carries via `IBA` and `ISO` (`contributes_to`). Action: `TOO_GENERAL` (subsumed by `GO:0046933`), with a `PROBABLE` + `CHECK` `WRONG_QUALIFIER` `source_defect` (`enables` -> `contributes_to`) on `MGI` because `Atp5f1d` is an extrinsic F1 central-stalk subunit lacking transmembrane helices.
3. **`UniProt` `IEA` `enables GO:0046933` (`GO_REF:0000120`)**:
   - Term `GO:0046933` is core (`ACCEPT`), matching the `IBA` and `ISO` `contributes_to` rows, with a `CONFIRMED` `WRONG_QUALIFIER` `source_defect` (`enables` -> `contributes_to`).
4. **UniProt Text Defect in `Atp5f1d-uniprot.txt` (`UniProtKB:Q9D3D9`)**:
   - `CC:FUNCTION` repeats the same typographical error found in human `P30049`: `"a soluble F(1) head domain - the catalytic core - and a membrane F(1) domain - the membrane proton channel"` instead of `"a membrane F(0) domain - the membrane proton channel"`. Recorded as a `CONFIRMED` `WRONG_STATEMENT` `source_defect` on `file:mouse/Atp5f1d/Atp5f1d-uniprot.txt`.
