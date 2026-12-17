# Curation Notes for Mouse Atg9a (UniProtKB:Q68FE2)

## Identity & Family Placement
- **Gene symbol**: `Atg9a` (`MGI:MGI:2138446`)
- **UniProtKB**: `Q68FE2` (`SV=2`, `839 aa`; canonical isoform `Q68FE2-1`)
- **PANTHER 19.0**: `PANTHER:PTHR13038` (`APG9 AUTOPHAGY 9`), subfamily `PTHR13038:SF13` (`AUTOPHAGY-RELATED PROTEIN 9A`), tree leaf `PTN000315625` (PAINT seed for `GO:0005776`). Mouse `Atg9a` (`839 aa`) shares 98% core sequence identity and identical polypeptide length with human `ATG9A` (`UniProtKB:Q7Z3C6`, `SV=3`, `839 aa`).

## Conserved Architecture & Residue Mapping (`Q68FE2`, `SV=2`)
- **N-terminal AP-4 / AP-2 sorting motif**: `8-YQRLE-12` (`Tyr8`), mediating trans-Golgi network (TGN) export via AP-4 and endosomal sorting via AP-2 (`PMID:27587839`, `PMID:29180427`, `PMID:36709207`).
- **Homotrimeric scramblase core (`ATG9` domain)**: 4 transmembrane helices (`TM1`–`TM4`) plus 2 membrane-reentrant helices (`RMH1`/`H1` and `RMH2`/`H2`) that assemble into a domain-swapped homotrimer with a central vertical pore and three lateral membrane grooves (`PMID:33106659`, `PMID:32610138`).
- **TM4 pore-lining & lateral-groove signature**: `407-VLTTVTLLGVTVTVCRSF-424` (`Thr412`, `Gly415`, `Thr419`, `Arg422`), 100% identical in sequence and 1-based numbering to human `ATG9A` (`Q7Z3C6`).
- **C-terminal platform ER-to-Golgi export motif**: `514-GVGDT-518` (`Gly516`, equivalent to human `ATG9A` `Gly516` in `514-GVGDT-518`, `PMID:27663665`).

## Key Primary Literature Synthesized
- **Autophagosome assembly, TGN/recycling endosome trafficking, and transient phagophore interaction**:
  - `PMID:15755735` (Yamada et al. 2005): mammalian APG9L1 (`ATG9A`) is ubiquitously expressed, localizes to perinuclear TGN/Golgi and cytosolic vesicles partially colocalizing with LC3 under starvation, and is essential for starvation-induced autophagosome formation.
  - `PMID:22456507` (Orsi et al. 2012): mammalian Atg9 (`Atg9a`) is required for formation of DFCP1-positive phagophores and cycles through TGN, late endosomes, and transferrin-receptor-positive recycling endosomes, interacting dynamically with phagophores and autophagosomes without stably integrating into the mature autophagosome membrane (`NOT located_in GO:0000421`).
  - `PMID:27587839` (Imai et al. 2016): mouse `Atg9a` N-terminal sorting motifs bind AP-2; mutation or `TRAPPC8` (TRAPPIII) depletion traps `Atg9a` in recycling endosomes and blocks autophagosome formation.
  - `PMID:23402761` (Chen et al. 2013): in mouse embryonic fibroblasts, CCCP-induced LC3 lipidation during mitochondrial uncoupling critically requires `Atg9a`.
- **Physiological, Innate-Immune, Neuronal, and Developmental Roles in Mouse**:
  - `PMID:19926846` (Saitoh et al. 2009): `Atg9a-/-` mice die within 1 day of birth with impaired autophagy; in `Atg9a-/-` (but not `Atg7-/-`) MEFs, dsDNA-stimulated translocation of STING from the Golgi apparatus to TBK1-positive puncta is dysregulated, causing aberrant activation of innate immune type I IFN signaling (`GO:0032688` negative regulation of interferon-beta production; `PMID:24670807` Mitzel et al. 2014 confirms `Atg9a` knockdown enhances STING-dependent IFN-beta production in aged mouse macrophages infected with *Streptococcus pneumoniae*).
  - `PMID:26370455` (Kojima et al. 2015): `Atg9a-/-` fetuses exhibit severe intrauterine growth retardation and increased fetal lethality under maternal hypertension.
  - `PMID:27811852` (Imagawa et al. 2016): vital propidium-iodide staining in mouse embryos reveals developmental necrosis at the embryonic bone surface that requires `Atg9a` (but is unaffected by `Atg5` knockout), with porous/rough bone-surface defects in `Atg9a-/-` mice (`GO:0097300`, `GO:0060349` retained as `KEEP_AS_NON_CORE` developmental context).
  - `PMID:28513333` (Yamaguchi et al. 2018) & `PMID:36709207` (Park et al. 2023): brain-specific `Atg9a` KO mice develop severe axonal terminal degeneration and corpus callosum dysgenesis; at mouse hippocampal nerve terminals, `Atg9a` resides on ~55 nm endocytic vesicles that phase-separate into a distinct subphase from synaptophysin-positive canonical synaptic vesicles (`GO:0008021` `ISO` from rat `RGD:1310450` is therefore `MARK_AS_OVER_ANNOTATED`, whereas `GO:0097060` synaptic membrane / presynaptic zone is `KEEP_AS_NON_CORE`).

## Key Annotation Decisions
- **`GO:0017128` (`phospholipid scramblase activity`)**: `ACCEPT` across `IBA`, `ISO`, `ISS`, and `IEA` rows, backed by 100% identity across pore-lining TM4 (`R422`, `G415`, `T419`) with human `ATG9A` (`PMID:33106659`, `PMID:32610138`).
- **`GO:0017121` (`plasma membrane phospholipid scrambling`, `IEA` `GO_REF:0000108`)**: `MARK_AS_OVER_ANNOTATED` (inter-ontology link falsely places `GO:0017128` at the plasma membrane rather than phagophore/vesicle bilayers).
- **`GO:0034045` (`obsolete phagophore assembly site membrane`)**: `MODIFY` -> `GO:0061908` (`phagophore`), harmonized with `human/ATG9A` and `human/ATG9B`.
- **`GO:0034727` (`piecemeal microautophagy of the nucleus`, `IBA`)**: `MARK_AS_OVER_ANNOTATED` (`Saccharomycetaceae`-specific nucleus-vacuole junction process `PMID:18701704`; over-propagated at `PTN000315580`).
- **`GO:0005739` (`mitochondrion`) & `GO:0031966` (`mitochondrial membrane`)**: `REMOVE` (transferred from human `Q7Z3C6`, where ATG9A is transiently recruited on separate vesicles near damaged mitochondria rather than being a resident mitochondrial membrane protein).
