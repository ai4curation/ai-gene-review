# Curation Notes for *Arabidopsis thaliana* `GPAT4` (`UniProtKB:Q9LMM0`)

## Summary & Phylogenetic Context (`PANTHER:PTHR15486`)
- **Gene / Accession**: *Arabidopsis thaliana* `GPAT4` (`AT1G01610`; `UniProtKB:Q9LMM0`, 503 aa, sequence version 1). Note: verified primary PubMed IDs are **`PMID:17991776`** (Li et al. 2007 *PNAS*), **`PMID:20551224`** (Yang et al. 2010 *PNAS*), and **`PMID:22864585`** (Yang et al. 2012 *Plant Physiol*).
- **PANTHER Subfamily & Clade**: Archetypal member of `PANTHER:PTHR15486:SF61` (*GLYCEROL-3-PHOSPHATE 2-O-ACYLTRANSFERASE 4*; 3 leaves), nested inside the angiosperm cutin-biosynthetic `GPAT4`/`GPAT6`/`GPAT8` clade (`PANTHER:PTN002496089` / `PANTHER:PTN000772355`) within Tracheophyta Branch B (`PANTHER:PTN007649113`).
- **Bifunctional Active-Site Architecture**:
  1. **N-terminal HAD-like 2-LPA phosphatase domain**: Conserves the complete catalytic tetrad `27-DLDGT-31` (`D27` nucleophile, `D29` general acid/base in Motif I), `K178` (`first Lys in Motif III`, oxyanion stabilizer), and `D197` (`first Asp in Motif III`, Mg²⁺ ligand; `PANTHER:PTHR15486#had_phosphatase_active_site`).
  2. **C-terminal PlsC *sn*-2 acyltransferase domain**: Conserves the Block I `311-HRTALD-316` catalytic dyad (`H311`, `R312`, `D316`) and Block III `373-CPEGTTCR-380` G3P-binding pocket (`E375`, `G376`, `T377`, `R380`; `PANTHER:PTHR15486#plsc_acyltransferase_active_site`).
  3. **Coupled enzymatic reaction & physiological role**: `GPAT4` preferentially transfers C16:0 and C18:1 ω-hydroxy and α,ω-dicarboxylic acyl groups from acyl-CoA to the *sn*-2 hydroxyl of *sn*-glycerol-3-phosphate (`EC 2.3.1.198`, `GO:0090447`) and immediately dephosphorylates the nascent 2-acyl-LPA intermediate via its N-terminal HAD-like phosphatase domain (`GO:0016791`) to yield ***sn*-2 monoacylglycerol (`2-MAG`)** as its primary product ([PMID:20551224], [PMID:22864585]). Expressed specifically in stem and leaf epidermis redundantly with `GPAT8` (`AT4G00400`), `GPAT4` is essential for C16/C18 cutin monomer biosynthesis, stomatal cuticular ledge formation, desiccation tolerance, and resistance to *Alternaria brassicicola* ([PMID:17991776]).

## Review Decisions on Existing GOA Annotations (13 rows) & Upstream Source Defects
- **`ACCEPT` (8 rows)**:
  - `GO:0090447` (*glycerol-3-phosphate 2-O-acyltransferase activity*; IBA, IDA [PMID:22864585], IEA): Core *sn*-2 acyltransferase activity ([PMID:20551224], [PMID:22864585]).
  - `GO:0010143` (*cutin biosynthetic process*; IBA, IEA, IMP [PMID:17991776]): Core biological process in stem and leaf epidermal cutin assembly ([PMID:17991776], [PMID:20551224]).
  - `GO:0016020` (*membrane*; IBA, IEA): Multi-pass integral microsomal membrane enzyme (`PMID:12897259`, `PMID:20551224`; direct fluorescent ER imaging in planta was performed on paralog `GPAT8`, so `GO:0016020` is as specific as direct evidence on `GPAT4` warrants).
- **`MODIFY` (3 rows)**:
  - `GO:0016791` (*phosphatase activity*; IBA, IDA [PMID:22864585], IEA) -> `NTR` (*2-acylglycerol-3-phosphate phosphatase activity*, `BRENDA:3.1.3.B13`): Refines broad phosphatase activity to the *sn*-2-specific 2-LPA phosphatase half-reaction (`GO:0052642` / `EC:3.1.3.106` is restricted to the *sn*-1 regioisomer `1-acyl-sn-glycerol 3-phosphate`).
- **`TOO_GENERAL` (1 row)**:
  - `GO:0016746` (*acyltransferase activity*; IEA `InterPro:IPR002123`): Broad superfamily term subsumed by `ACCEPT`ed `GO:0090447`.
- **`REMOVE` (1 row)**:
  - `GO:0009507` (*chloroplast*; ISM `GO_REF:0000122`): False-positive AtSubP computational subcellular prediction (`TAIR` `source_defects` recorded). Unlike soluble plastidial `ATS1`/`ACT1` (`AT1G32200`), `GPAT4` lacks a chloroplast transit peptide, is an extraplastidic multi-pass membrane protein with predicted transmembrane helices at `42–62`, `64–84`, and `244–264`, has been detected in plasma-membrane/endomembrane proteomes, and acts with ER-localized CYP86A P450 ω-oxidases in epidermal cutin synthesis ([PMID:17991776], [PMID:20551224], [PMID:22864585]).
- **Upstream UniProt `CC:FUNCTION` defect**:
  - `GPAT4-uniprot.txt` (`UniProtKB:Q9LMM0`) writes `"Esterifies acyl-group from acyl-ACP to the sn-2 position of glycerol-3-phosphate, a step in cutin biosynthesis."` — recorded as `WRONG_STATEMENT` (`acyl-CoA`, not plastidial `acyl-ACP`, plus omission of the intrinsic 2-LPA phosphatase step).
