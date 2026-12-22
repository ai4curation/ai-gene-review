# Curation Notes for Human ATP5PD (UniProtKB:O75947)

## Identity, Nomenclature, and Genomic Locus
- **HGNC symbol**: `ATP5PD` (HGNC:845); legacy symbol `ATP5H` (ORF alias `My032`).
- **Protein**: Mitochondrial F1Fo-ATP synthase (Complex V) peripheral-stalk subunit d (`UniProtKB:O75947`, 161 aa; initiator Met1 cleaved, mature N-acetyl-Ala2 chain spanning residues 2–161).
- **PANTHER 19.0 placement**: `PANTHER:PTHR12700:SF17` (leaf `PTN002489442` under Homininae clade `PTN002652913`).
- **Nomenclature disambiguation**:
  - `ATP5PD` (`ATP5H`, peripheral-stalk subunit d) must not be confused with `ATP5F1D` (legacy `ATP5D`, central-stalk rotor subunit delta) or `ATP5MD` (`ATP5MK` / `DAPIT`, Fo membrane subunit k).
  - On human chromosome 17q25.1, the entire `ATP5PD` (`ATP5H`) transcriptional unit is nested within intron 3 of `KCTD2` (`PMID:23857120`, Boada et al. 2014, `"In humans, ATP5H is embedded in intron 3 of the KCTD2 gene"`), explaining why GWAS signals at 17q25.1 in late-onset Alzheimer's disease (`PMID:23857120`, `PMID:28242297`) are reported jointly as the `ATP5H/KCTD2` locus.

## Structural Architecture & Alternative Isoforms
- Near-atomic cryo-EM reconstructions of native human Complex V across rotational states (`PMID:37244256`, Lai et al. 2023, PDB `8H9F`–`8H9V`, chain P, residues 2–161) and dimeric bovine Complex V (`PMID:32900941`, Spikes et al. 2020) show that `ATP5PD` is an entirely hydrophilic, matrix-exposed alpha-helical bundle (`KD18` max `0.689`, `0` transmembrane helices in `PTHR12700-bioinformatics/RESULTS.md`).
- Mature `ATP5PD` wraps around the parallel alpha-helical rod of subunit b (`ATP5PB`) and coupling factor F6 (`ATP5PF`) via helices `dH1`–`dH5` (including the conserved `dH2` aromatic core `Trp54`, site `PANTHER:PTHR12700#dh2_stator_clamp_trp54`) and uses its C-terminal ~50-residue foot (`Thr132`/`Pro141`/`Trp153`, site `PANTHER:PTHR12700#cterm_stator_foot_pro141`) to clamp subunit b and `MT-ATP8` (`A6L`) as they exit the mitochondrial inner membrane (`PMID:29074581`, `PMID:32900941`).
- Knockdown of human subunit d (`ATP5PD`) blocks joining of the stator stalk to the rotor module, arresting Complex V biogenesis as separate `F1-c-ring` and `b-e-g` subcomplexes (`PMID:26297831`).
- **Alternative products**:
  - `O75947-1`: Canonical 161-aa peripheral-stalk clamp (mature 2–161), resolved in full in human Complex V cryo-EM structures (PDB `8H9F`–`8H9V`).
  - `O75947-2` (`VSP_000436`): 137-aa splice variant deleting residues 74–97 (`ANLAAFPELDTLKPFEKNLKVDDD`), which removes the conserved `Pro80` hinge and the N-terminal segment of central stator-rod helix `dH4` (`85–123`) that packs against subunit b; uncharacterized functionally and unlikely to form a stable peripheral-stalk clamp.

## Provider Deep-Research Audit (`ATP5PD-deep-research-affinage.md`)
- Affinage (`https://affinage.wi.mit.edu/api/gene/ATP5PD`) accurately summarizes the holocomplex assembly arrest upon `ATP5PD` knockdown (`PMID:26297831`) and tumor metabolic reprogramming upon epigenetic `ATP5H` silencing (`PMID:30124467`), and selects `GO:0005198` (`structural molecule activity`) in its `goslim_generic` profile (not imported from Affinage; grounded directly on primary structural/biochemical literature).
- However, Affinage introduces **four confirmed errors** recorded in `source_defects`:
  1. Falsely claims `"No structural model of how subunit d bridges the stator and rotor modules has been characterized in the available corpus"`, missing both the 2023 cryo-EM structures of native human ATP synthase (`PMID:37244256`, PDB `8H9F`–`8H9V`) and mammalian Complex V structures (`PMID:32900941`, `PMID:16754973`), and misstating subunit d's topology (it clamps the stationary stator rod/base rather than bridging the rotor shaft).
  2. Misreads the abstract of Croston et al. 2013 (`PMID:23872101`) to assert that `ATP5H` directly contacts `ATP5F1` and that this PPI decreases in diabetic heart mitochondria, whereas `PMID:23872101` Figure 5A–B actually assayed binding of mouse `ATP5F1` and `ATP5H` individually to cardiolipin-coated beads (`"direct association of cardiolipin with ATP synthase subunit b (ATP5F1) and ATP synthase subunit d (ATP5H)"`).
  3. Inverts the sign of the *C. elegans* `atp-5` RNAi phenotype in Mukherjee et al. 2017 (`PMID:28242297`), claiming knockdown leads to `"enhanced amyloid-β proteotoxicity"` / `"increased amyloid-β toxicity"`, whereas `PMID:28242297` explicitly reports that `atp-5` RNAi `"significantly delayed paralysis because of Aβ3–42 toxicity"`.
  4. Uncritically treats crude MCF7 nuclear-fraction detection (`PMID:23051583`, where 40% of detected proteins including mtDNA-encoded `MT-CO2` co-fractionated with nuclei) as genuine dual mitochondrial/nuclear localization.

## Annotation Decisions Summary
- **Core accepted terms**: `GO:0045259` (`proton-transporting ATP synthase complex`), `GO:0005743` (`mitochondrial inner membrane`), `GO:0005739` (`mitochondrion`, retained per root-organelle policy), `GO:0046933` (`contributes_to` `proton-transporting ATP synthase activity, rotational mechanism`), and `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`).
- **Proposed `NEW`**: `enables` `GO:0005198` (`structural molecule activity`, `IDA`, `PMID:37244256`), capturing the direct non-catalytic stator-clamp molecular function of `ATP5PD`.
- **`TOO_GENERAL`**: All three `GO:0015986` (`proton motive force-driven ATP synthesis`, `IBA`, `IEA`, `NAS`) rows, subsumed by accepted mitochondrial-specific `GO:0042776` (`IDA PMID:12110673`).
- **`REMOVE`**: All 10 bare `GO:0005515` (`protein binding`) IPI rows per protein-binding policy, plus `GO:0015078` (`proton transmembrane transporter activity`, `IEA GO_REF:0000002` from `InterPro:IPR008689`/`IPR036228` — hydrophilic `ATP5PD` has zero transmembrane segments and forms no proton pore).
- **`MARK_AS_OVER_ANNOTATED`**: `GO:1902600` (`proton transmembrane transport`, `IEA GO_REF:0000108` inferred from `GO:0015078`).
