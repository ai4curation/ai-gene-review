# Curation Notes for Zebrafish `gdnf` (`gdnfa`, `UniProtKB:Q98TU0`)

## Nomenclature and Orthology (`PANTHER:PTHR12173:SF1`)

- **UniProtKB**: `Q98TU0` (`GDNF_DANRE`, 235 aa, sequence version 1)
- **Standard symbol note**: UniProt (`GN   Name=gdnf`), QuickGO (`SYMBOL=gdnf`), and PANTHER (`PTHR12173-entries.csv`) record `gdnf`, whereas ZFIN (`ZFIN:ZDB-GENE-010226-1`) designates this teleost ohnolog `gdnfa` alongside the duplicate paralog `gdnfb` (`UniProtKB:A0A8M3ARX4`, `ZFIN:ZDB-GENE-121214-200`). We preserve the `genes/DANRE/gdnf/` directory and `gene_symbol: gdnf` matching UniProt/GOA and list `gdnfa` and `zGDNF` in `aliases`.
- **Architecture & Disulfides (`Q98TU0`, `sv: 1`)**:
  - Signal peptide: residues 1-21; propeptide: residues 22-100; mature secreted monomer: residues 101-235.
  - Intramolecular cystine-knot disulfides (`gfl_cystine_knot`): `Cys142-Cys203`, `Cys169-Cys232`, `Cys173-Cys234` (`PDB:7AB8`, `PDB:7AML`, `PDB:8OS6`).
  - Interchain homodimer disulfide (`gfl_interchain_dimer_disulfide`): `Cys202-Cys202'`.

## Primary Zebrafish Literature Synthesis

1. **Enteric Nervous System Requirement vs Pronephric Kidney Dispensability (`PMID:11237470`)**:
   - Shepherd et al. 2001 (*Dev. Biol.* 231:420-438) cloned zebrafish `gdnf` and showed expression in the developing gut, pronephric duct, and central nervous system:
     > "We also depleted GDNF protein in zebrafish embryos using morpholino antisense oligos and found that GDNF protein is critical for the development of the zebrafish ENS but appears dispensable for the development of the kidney and PMN." [PMID:11237470]
   - Furthermore, teleost fishes are anamniotes whose definitive adult kidney is a mesonephros preceded by an embryonic pronephros; zebrafish anatomically lack an amniote metanephros and ureteric bud. Thus all five UniProt `ISS` transfers of amniote metanephric/ureteric-bud morphogenesis terms from mouse `P48540` and human `P39905` (`GO:0001656`, `GO:0001658`, `GO:0060688`, `GO:0072107`, `GO:0090190`) are clade-boundary over-propagations (`REMOVE`, `CLADE_BOUNDARY_MISSED`).

2. **Receptor Activation, Midbrain Dopaminergic Survival, and False `MAP3K` Curation (`PMID:28467503`)**:
   - Saarenpaa et al. 2017 (*PLoS One* 12:e0176166) expressed and purified secreted recombinant zebrafish `GDNF` (`zGDNF`, `Q98TU0`), `zGFRalpha1`, and `zRET` in insect cells and showed that `zGDNF` binds `zGFRalpha1a` (`ZFIN:ZDB-GENE-010226-2`), activates human `RET` signaling via `zGFRalpha1` or mammalian `GFRalpha1` in `MG87RET` SRE-luciferase reporter cells, and promotes survival of cultured mouse embryonic midbrain dopaminergic neurons with potency comparable to human `GDNF`:
     > "Using a luciferase reporter gene assay to monitor Mitogen-Activated Protein Kinase (MAPK) activity we show here that zGDNF signals robustly through human RET in the presence of either human GFRα1 or zGFRα1, whereas hGDNF activates zRET poorly with any of the co-receptors." [PMID:28467503]
     > "Signaling of zGDNF promoted survival of cultured mouse dopaminergic neurons with comparable efficiency to mammalian GDNF, an observation of pertinence given the biomedical relevance of these neurons to Parkinson’s disease." [PMID:28467503]
   - **ZFIN Curation Defect (`GO:0004709` -> `GO:0000165`)**: ZFIN curated the SRE-luciferase MAPK pathway reporter assay in `PMID:28467503` as `GO:0004709` (`MAP kinase kinase kinase activity`, `IDA`), and GOC automatically inferred `GO:0000165` (`MAPK cascade`, `IEA:GO_REF:0000108` `WITH/FROM: GO:0004709`). `zGDNF` is a secreted extracellular cystine-knot growth factor ligand with zero protein kinase domain or MAP3K catalytic activity; both `GO:0004709` and its derived `GO_REF:0000108` row on `GO:0000165` are `REMOVE`d.

3. **In Vitro Ternary Complex Reconstitution (`PMID:29889908`)**:
   - Bonanomi/Hjorth et al. 2018 (`PMID:29889908`) reconstituted the `zGDNF`-`zGFRalpha1a`-`zRET` extracellular complex in vitro by size-exclusion chromatography and native MS while characterizing `EphrinA5`-`RET` interactions. ZFIN recorded two `IPI` rows on `GO:0065003` (`protein-containing complex assembly`); because `zGDNF` is a stoichiometric ligand component of the receptor complex rather than a dedicated assembly chaperone, `GO:0065003` is `MARK_AS_OVER_ANNOTATED`.

4. **Ventral Diencephalic Dopaminergic Cluster Differentiation (`PMID:32583440`)**:
   - Wong et al. 2020 (`PMID:32583440`) generated CRISPR/Cas9 loss-of-function alleles/crispants of `gdnfa` and `gdnfb`, showing selective ~20% reductions in ventral diencephalic dopaminergic neuron clusters 8 and 13 (`GO:0021536` `diencephalon development` and `GO:1904338` `regulation of dopaminergic neuron differentiation`, 6 `IMP` rows each -> `KEEP_AS_NON_CORE`).

5. **Propagated `PMID:12358785` Downstream Indirect Transcription/mRNA Artifacts**:
   - UniProt `ISS` transferred `GO:0045944` (`positive regulation of transcription by RNA polymerase II`) and `GO:0048255` (`mRNA stabilization`) from human `P39905`, where both annotations stem from indirect `RET`-dependent upregulation of `TH` transcription and mRNA stability in neuroblastoma cells (`PMID:12358785`). Both are `REMOVE`d (`BAD_EXPERIMENTAL_SOURCE_ANNOTATION`).
