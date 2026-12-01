# Curation Notes for Human `GDNF` (`UniProtKB:P39905`)

## Protein Identity, Isoforms, and Structural Architecture (`PANTHER:PTHR12173:SF1`)

- **UniProtKB**: `P39905` (`GDNF_HUMAN`, canonical isoform 1 `P39905-1` = 211 aa, sequence version 1; HGNC symbol `GDNF`, `HGNC:4232`).
- **Processing & Disulfides (`P39905`, `sv: 1`)**:
  - Signal peptide: residues 1-19; propeptide: residues 20-75 (binds `SORL1`/SorLA in acidic trans-Golgi/secretory compartments to mediate regulated secretion, `PMID:21994944`); mature secreted monomer: residues 78-211 (134 aa), N-glycosylated at `Asn126` (confirmed in `PDB:4UX8`, `PMID:19478429`, `PMID:25242331`) and predicted at `Asn162`.
  - Five named splice isoforms (`P39905-1` through `P39905-5`, including `alpha-pro-GDNF` = isoform 1 and `beta-pro-GDNF` = isoform 2 lacking prodomain residues 25-51, `PMID:7867768`, `PMID:21994944`, `PMID:22081608`).
  - Intramolecular cystine-knot disulfides (`gfl_cystine_knot`): `Cys118-Cys179`, `Cys145-Cys208`, `Cys149-Cys210` (corresponding to mature-chain numbering `Cys41-Cys102`, `Cys68-Cys131`, `Cys72-Cys133` in Haniu et al. 1996, `PMID:8988018`, and crystal/cryo-EM structures `PMID:9187648`, `PMID:25242331`, `PMID:31535977`).
  - Interchain homodimer disulfide (`gfl_interchain_dimer_disulfide`): `Cys178-Cys178'` (mature `Cys101`, `PMID:8988018`, `PDB:4UX8`, `PDB:6Q2N`).

## Receptor Signaling vs Canonical TGF-beta Superfamily Fold

- Despite sharing a distant cystine-knot scaffold (`IPR001839`) with TGF-beta2 (`PMID:8493557`, `PMID:8988018`, `PMID:9187648`), `GDNF` signals canonically by binding GPI-anchored co-receptor **`GFRA1`** (and with lower potency `GFRA2`, `PMID:10829012`) to assemble a symmetric **2:2:2 `GDNF`/`GFRA1`/`RET` ternary complex** (`PDB:4UX8`, `PMID:25242331`; `PDB:6Q2N`, `PMID:31535977`; `gomodel:65c57c3400001994`), bringing two `RET` receptor tyrosine kinase protomers into membrane-proximal apposition for trans-autophosphorylation and downstream `RAS`/`MAPK` and `PI3K`/`AKT` activation (`PMID:8657309`).
- `GDNF` also engages `RET`-independent cell-surface pathways via **`GFRA1`-`NCAM1`** (e.g., floor-plate sensitization of spinal commissural axons to `Semaphorin-3B` via suppression of calpain-mediated `Plexin-A1` cleavage, `PMID:22998873`), via **`SORL1` (SorLA)** for regulated secretion in the Golgi (`GO:0005794`, `PMID:21994944`) and endolysosomal clearance (`PMID:23333276`), and via high-affinity binding of its basic region to heparan sulfate glycosaminoglycan chains of **syndecan-3 (`SDC3`)** (`PMID:21200028`).
- In unliganded cells, `RET` acts as a caspase-cleaved dependence receptor whose pro-apoptotic activity is suppressed upon `GDNF` binding (`GO:2001240`, `PMID:10921886`).

## Core Developmental & Trophic Roles vs Over-Annotations in GOA

1. **Core Mammalian `SF1` Roles**:
   - **Neurotrophic survival & axon/neurite growth**: Purified as a midbrain dopaminergic survival/differentiation factor (`PMID:8493557`, `PMID:8637574`) and potent motor neuron survival factor (`PMID:7830769`), and drives enteric neural crest colonization and neurite outgrowth (`PMID:15242795`, `PMID:8657306`, `PMID:8657307`, `PMID:8657308`; human Hirschsprung disease susceptibility `HSCR3`).
   - **Metanephric kidney / ureteric bud morphogenesis (unique to amniote `SF1` within `PTHR12173`)**: Mesenchymal `GDNF` induces ureteric bud outgrowth from the Wolffian duct and sustains dichotomous ureteric bud tip branching (`GO:0001656`, `GO:0001658`, `GO:0060676`, `GO:0072107`, `GO:0090190`; `PMID:8657306`, `PMID:8657307`, `PMID:8657308`, `PMID:17229286`).

2. **Root Organelle Policy (`GO:0005794` Golgi apparatus)**:
   - Retained as `KEEP_AS_NON_CORE` (`IDA` from `PMID:21994944`) per `projects/ORGANELLES.md`: newly synthesized pro-GDNF transits through the Golgi apparatus / trans-Golgi network where SorLA sorts it into regulated secretory vesicles en route to its active extracellular destination (`GO:0005576`).

3. **Erroneous Nuclear / Post-Transcriptional Annotations from `PMID:12358785` (`REMOVE`)**:
   - Xiao et al. 2002 (`PMID:12358785`) treated human `TGW` neuroblastoma cells with extracellular `GDNF` and observed `RET`-dependent elevation of tyrosine hydroxylase (`TH`) promoter transcription and `TH` mRNA half-life (`"GDNF-induced TH expression was only observed in the cells possessing Ret protein"`). `BHF-UCL` erroneously annotated secreted `GDNF` itself with `GO:0045944` (`positive regulation of transcription by RNA polymerase II`, `IDA`) and `GO:0048255` (`mRNA stabilization`, `IDA`), as well as `TAS` rows on `GO:0008344` (`adult locomotory behavior`) and `GO:0033603` (`positive regulation of dopamine secretion`) that were never assayed in `PMID:12358785`. `GO:0045944` and `GO:0048255` are `REMOVE`d (with upstream `source_defects`), and the unassayed `TAS` extrapolations `GO:0008344` and `GO:0033603` are `MARK_AS_OVER_ANNOTATED` / `REMOVE`d.

## Audit of `GDNF-deep-research-affinage.md`

- **Strengths**: Accurately summarizes `GDNF`-`GFRA1`-`RET` receptor complex formation (`PMID:8657309`, `PMID:8657281`, `PMID:8657282`), `Gdnf-/-` renal and enteric agenesis (`PMID:8657308`), ureteric bud `PI3K`/`PTEN` and `Etv4`/`Etv5` branching circuits (`PMID:17540362`, `PMID:19898483`), `NCAM1`/`Fyn`/`FAK` signaling (`PMID:12953054`), `SorLA` endolysosomal turnover (`PMID:23333276`), and spermatogonial stem cell maintenance (`PMID:26831079`, `PMID:29440301`).
- **Defects recorded in `reference_review` / `source_defects`**:
  1. **Uncritical elevation of single-study `ALK5`/`Smad2/3` claim (`OVERSTATED_EVIDENCE` / `MISSING_CONTEXT`)**: Presents Tao et al. 2019 (`PMID:31171625`, direct `GDNF`-`ALK5`/`TGFBR1` binding in hepatic stellate cells without `GFRalpha1` or `TGFBR2`) as settled canon in `Current model` and `partners` (`ALK5`), without noting that GFLs structurally diverge from canonical TGF-beta receptor-binding surfaces and lack `TGFBR2` recruitment.
  2. **Major literature omissions (`MISSING_STATEMENT`)**: Omits the foundational discovery and cloning of `GDNF` (Lin et al. 1993, `PMID:8493557`), cryo-EM/EM structural determination of the human `GDNF`/`GFRA1`/`RET` ternary complex (`PMID:25242331`, `PMID:31535977`), and syndecan-3 (`SDC3`) heparan sulfate receptor binding (`PMID:21200028`).
  3. **Faulty `goslim_generic` GO grounding (`WRONG_STATEMENT`)**: Assigns `GO:0098631` (`cell adhesion mediator activity` — in `PMID:17310246`, membrane-anchored `GFRalpha1` is the trans-homophilic cell adhesion molecule induced by soluble `GDNF`), `GO:0098772` (`molecular function regulator activity`), and `GO:0005886` (`plasma membrane`) instead of `GO:0008083` (`growth factor activity`) in `GO:0005576` (`extracellular region`). None of Affinage's GO terms are imported.
