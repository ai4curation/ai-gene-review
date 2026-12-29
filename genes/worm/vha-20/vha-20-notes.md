# Curation Notes for *Caenorhabditis elegans* `vha-20` (`UniProtKB:Q9XTY9`, `WBGene00010993`)

## 1. Gene Identity & Phylogenetic Context (`PANTHER:PTHR13351`)
- **Protein**: `UniProtKB:Q9XTY9` (`Q9XTY9_CAEEL`, 324 aa, `sequence_version: 1`, ORF `R03E1.2` on Chromosome X).
- **MOD Description Check**: `python -m ai_gene_review.etl.mod_description_deep_research worm vha-20` returned `no_curated` (Alliance/WormBase has no hand-curated prose gene description for `WBGene00010993`). Note that UniProt TrEMBL carries only the generic EMBL submission header `SubName: Full=Vacuolar H ATPase` (`vha-20-uniprot.txt` line 6).
- **Subfamily & Sequence Features** (`interpro/panther/PTHR13351/PTHR13351-bioinformatics/RESULTS.md`):
  - Canonical *C. elegans* `ATP6AP2` ortholog in `PANTHER:PTHR13351:SF1` (`PTN000331544`), sharing `21.5%` identity over 303 aligned columns (`86.8%` seed coverage) with human `O75787` (and sister to the divergent *Caenorhabditis* `SF7` paralog clade `PTN000331540` containing `T14B4.3` / `Q22482` after rhabditid duplication `PTN000331539`).
  - Conserves the N-terminal signal peptide (`3-FVLLVSALVAAC-14`, `KD12 = 2.82`; SignalP `1..16`), C-terminal V0 transmembrane helix (`280-IFAIFLGLVVILVVALIYIVV-300`, `KD21 = 3.35`; Phobius `277..300`), cytoplasmic V0-d1 interface alpha-helix (`309-KDSIIYRMTT-318`, conserving `Asp310` = human `Asp336`, `Tyr314` = human `Tyr340`, `Arg315` = human `Arg341`), and C-terminal COPI ER-retrieval dibasic motif `320-RMKKD-324` (`Lys322` = human `Arg348`).
  - **Lacks the vertebrate/insect furin cleavage motif**: aligned positions `Ile249`/`Arg252` replace human `Arg275`/`Arg278` (`275-RKTR-278`), indicating that *C. elegans* `VHA-20` functions as an uncleaved V-ATPase accessory/assembly subunit.

## 2. Key Primary Literature in *C. elegans*
- **Intestinal Acidification, Apical Localization & Systemic pH/Water Homeostasis (`PMID:26667573`,Bimboese / Vitavska / Wieczorek / Kostrouchova group, *Folia Biol (Praha)* 2015)**:
  - Demonstrates that `vha-20` (`R03E1.2`) is prominently expressed in the intestine, excretory cell, and amphid neurons — the principal V-ATPase-rich epithelia mediating proton transport and osmoregulation in *C. elegans*.
  - GFP-tagged VHA-20 localizes to the plasma membrane and specifically the **apical plasma membrane** brush border of intestinal epithelial cells (`GO:0005886`, `GO:0016324`).
  - `vha-20(RNAi)` causes larval arrest/lethality, **loss of intestinal lumen acidification** and cellular pH gradients (`GO:0051453`), impaired nutrient uptake, and severe pseudocoelomic fluid distention (`PMID:26667573`, `"VHA-20 is indispensable for normal larval development, acidification of the intestine, and is required for nutrient uptake. Inhibition of vha-20 by RNAi leads to complex deterioration of water and pH gradients at the level of the whole organism including distention of pseudocoelome cavity."`).
- **L1 Larval Osmoregulatory Lethality (`PMID:15579686`, Davies et al. 2004)**:
  - While mapping `sym-4` (`R03E1.1`), dsRNA injection targeting neighboring `R03E1.2` (`vha-20`) caused wild-type progeny to arrest in L1 with swollen, rod-like fluid-filled bodies characteristic of V-ATPase / excretory-canal osmoregulatory failure (`PMID:15579686`, `"For example, injection of wild-type worms with dsRNA from R03E1.2 results in swollen, rod-like progeny that die in the first larval stage."`).

## 3. Annotation Review Decisions (`vha-20-goa.tsv`, 8 GOA rows)
- **Core V-ATPase Accessory / pH-Regulatory Annotations (`ACCEPT`)**:
  - `ACCEPT`: `GO:0051453` (`regulation of intracellular pH`, `IMP` `PMID:26667573`), `GO:0016324` (`apical plasma membrane`, `IDA` `PMID:26667573`), `GO:0005886` (`plasma membrane`, `IDA` `PMID:26667573`).
- **Contextual Organismal & Signaling Annotations (`KEEP_AS_NON_CORE`)**:
  - `KEEP_AS_NON_CORE`: `GO:0002119` (`nematode larval development`, `IMP` `PMID:15579686` — pleiotropic developmental arrest downstream of V-ATPase proton-pumping failure), `GO:0030177` (`positive regulation of Wnt signaling pathway`, `IBA` from Bilateria `PTN000331504` — plausible conserved bilaterian V-ATPase-mediated Wnt endosomal acidification role for canonical `SF1` ortholog `vha-20`, retained as non-core).
- **Imprecise Generic Membrane Term (`TOO_GENERAL`)**:
  - `TOO_GENERAL`: `GO:0016020` (`membrane`, `IEA` `InterPro:IPR012493`), entailed by `GO:0016324` and `GO:0005886`.
- **False Vertebrate Renin-Receptor Transfers (`REMOVE` + `source_defects`)**:
  - `GO:0009897` (`external side of plasma membrane`, `IBA` `is_active_in` from Eukaryota root `PTN001000649` seeded solely by human `O75787`): `REMOVE` — *C. elegans* lacks renin/prorenin and lacks the furin cleavage site (`Ile249` at human `Arg275`); VHA-20 acts as an integral transmembrane V-ATPase V0 accessory/assembly subunit in apical/endomembranes rather than an extracellular plasma-membrane receptor.
  - `GO:0038023` (`signaling receptor activity`, `IEA` `InterPro:IPR012493`): `REMOVE` — over-reach of the vertebrate-named *Renin receptor* InterPro2GO mapping onto a nematode lacking the renin-angiotensin system.
