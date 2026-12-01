# Art2a (Mouse; UniProtKB:P17981) — Curation Notes

## Identity, Paralog & Strain Distinctions
- **Gene / Protein**: Mouse `Art2a` (`UniProtKB:P17981`, `sv=2`, 287 aa; `MGI:107546`; protein names `ART2.1`, `Rt6-1`, `Rt6.1`, `T-cell ecto-ADP-ribosyltransferase 1`).
- **PANTHER Family**: `PTHR10339` / subfamily `PTHR10339:SF24` (*T-CELL ECTO-ADP-RIBOSYLTRANSFERASE 1-RELATED*).
- **Tandem Paralog `Art2a` (`ART2.1`) vs `Art2b` (`ART2.2`, `UniProtKB:O35975`)**:
  - Mice carry two tandemly duplicated `Art2` genes on Chr 7 (`Art2a` encoding `ART2.1`/`Rt6-1` and `Art2b` encoding `ART2.2`/`Rt6-2`, ~80% amino acid identity), whereas humans have an inactivated pseudogene (`ART2P`).
  - **Crucial biochemical distinction (`Cys80`–`Cys201` redox switch, `PMID:11011142`, `PMID:17947697`)**: Unlike `ART2.2` (`Art2b`), which has `Ser80` and `Phe201` and is constitutively active in the absence of thiol reductants, `ART2.1` (`Art2a`) possesses an extra pair of cysteines (`Cys80` and `Cys201`) that form an allosteric intramolecular disulfide bond under non-reducing conditions. Consequently, both the arginine mono-ADP-ribosyltransferase (`EC 2.4.2.31`) and NAD+ glycohydrolase (`EC 3.2.2.5`) activities of `ART2.1` are **strictly thiol-dependent** (activated by extracellular DTT, cysteine, glutathione, or macrophage-derived thiols in inflammatory microenvironments).
  - **Crucial strain polymorphism (`BALB/c` vs `C57BL/6`, `PMID:9300695`, `PMID:17947697`)**:
    - `BALB/c` (and `NZW`/`DBA/2`) mice express full-length, enzymatically active GPI-anchored `ART2.1` (287 aa precursor; mature chain `21..258` GPI-anchored at `Ser258`) on T cells and IFN/LPS-activated macrophages.
    - `C57BL/6` mice harbor a natural premature nonsense polymorphism at codon 161 (`161..287` missing), producing a truncated ~21 kDa protein lacking the `R-S-EXE` catalytic core (`Ser167`, `Glu207`, `Glu209`) and C-terminal GPI anchor — making `C57BL/6` a natural `Art2a` knockout! (Because the C57BL/6 reference genome carries this stop codon, MGI historically labeled `Art2a` as a "polymorphic pseudogene" `Art2a-ps`, even though `P17981` in BALB/c and wild-derived strains is a fully functional enzyme!)
- **Catalytic Triad (`R-S-EXE`) in `P17981` (`sv=2`)**: Complete (`Arg146`, `Ser167` in `165-SSS-167`, anterior `Glu207` and invariant catalytic `Glu209` in `207-EEE-209`).

## Key Experimental Literature
1. **Koch, Haag & Thiele 1990 (`PMID:2362814`)**: Initial cloning of mouse `Rt6` homolog cDNA from BALB/c spleen.
2. **Kanaitsuka et al. 1997 (`PMID:9300695`)**: Cloned `Rt6-1` (`Art2a`) and `Rt6-2` (`Art2b`) from `BALB/c` and `C57BL/6` mice; proved recombinant `BALB/c` `Rt6-1` expressed in COS1 cells is a GPI-anchored cell-surface NAD+:arginine ADP-ribosyltransferase, whereas `C57BL/6` `Rt6-1` has an in-frame premature stop codon yielding a non-GPI-linked, enzymatically inactive ~21 kDa polypeptide.
3. **Hara et al. 2000 (`PMID:11011142`)**: Demonstrated that recombinant and native BALB/c splenocyte `Rt6.1` (`Art2a`) exhibits thiol-dependent NAD+ glycohydrolase (`EC 3.2.2.5`) and thiol-stimulated arginine ADP-ribosyltransferase (`EC 2.4.2.31`) activities; site-directed mutagenesis of `Cys80->Ser` and `Cys201->Phe` abolished thiol dependence and conferred constitutive activity like `Rt6.2` (`Art2b`).
4. **Ohlrogge et al. 2002 (`PMID:12370300`)** & **Seman et al. 2003 (`PMID:14563321`)**: Generated `Art2a/Art2b` double-knockout mice; showed T-cell surface `ART2.1`/`ART2.2` account for T-cell ecto-ART activity and drive `P2rx7` ADP-ribosylation and NAD+-induced T-cell death (`NICD`), with `ART2.1` synergizing in thiol-rich inflammatory milieus.
5. **Zheng et al. 2006 (`PMID:16453289`)**: Showed GPI-membrane anchoring vs PI-PLC release/soluble form alters `ART2.1` substrate specificity; soluble `ART2.1` modifies serum albumin and transferrin in a thiol-dependent manner.
6. **Hong et al. 2007 (`PMID:17947697`)**: Showed BALB/c bone-marrow-derived macrophages selectively upregulate `ART2.1` (and NOT `ART2.2`) as a GPI-anchored cell-surface ectoenzyme upon LPS, IFN-beta, or IFN-gamma stimulation, with catalytic activity strictly gated by extracellular thiols (absent in `C57BL/6` macrophages due to the `Art2a` nonsense allele).

## Annotation Review Summary
- `GO:0003950` (`IBA`, `GO_REF:0000033`) -> `MODIFY` to `GO:0106274` (`Art2a` is a mono-ART, not a PARP; include 4 `RETAINED` `residue_claims` on `146:R, 167:S, 207:E, 209:E` and `GO_CENTRAL` `source_defects`).
- `GO:0016763` (`IEA`, `ARBA:ARBA00026327`) -> `MODIFY` to `GO:0106274`.
- `GO:0016798` (`hydrolase activity, acting on glycosyl bonds`, `IDA`, `PMID:11011142`, `assigned_by: UniProt`) -> `MODIFY` to `GO:0003953` (`NAD+ nucleosidase activity`), since `PMID:11011142` directly demonstrated thiol-dependent NAD+ glycohydrolase (`EC 3.2.2.5`) activity (`UNIPROT` `WRONG_TERM` `source_defects`).
- `GO:0003953` (`NAD+ nucleosidase activity`, `IEA`), `GO:0106274` (`IDA` `PMID:11011142`, `IDA` `PMID:9300695`, `IEA`), `GO:0019677` (`NAD+ catabolic process`, `IDA` `PMID:11011142`), `GO:0009897` (`external side of plasma membrane`, `IDA` `PMID:11011142`, `IDA` `PMID:9300695`), `GO:0005886` (`plasma membrane`, `IEA`) -> `ACCEPT`.
- Note: `GO:0006471` (`protein ADP-ribosylation`) is obsolete in GO as a molecular-function restatement of `GO:0106274`, so no redundant BP catalysis term is added.
