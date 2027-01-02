# Curation Notes for Zebrafish *as3mt* (`UniProtKB:Q29R95`)

## External Deep-Research Provider Scope
No external provider `-deep-research-<provider>.md` file applies to zebrafish *as3mt* because `mod-description-deep-research` covers only worm, fly, and yeast (`projects/MOD_DESCRIPTIONS.md`) and the Affinage campaign evaluation targets human genes.

## Gene & Protein Identity
- **Organism**: *Danio rerio* (`NCBITaxon:7955`)
- **Gene symbol / ZFIN**: `as3mt` (`ZFIN:ZDB-GENE-060312-15`, chromosome 13)
- **UniProtKB**: `Q29R95` (`sv=1`, `377 aa`, `PE=2`; selected with `--uniprot-id Q29R95` as the PANTHER 19.0 `PTHR43675:SF9` reference proteome entry rather than TrEMBL duplicate `A0A2R8Q0Q8`). Note that zebrafish also carries a diverged neopterygian paralog `zgc:153372` (`UniProtKB:Q08C90`, chromosome 12) in `PTHR43675:SF7` arising at Neopterygii duplication node `PTN002463086`, which substitutes the essential second dithiol cysteine (`Q29R95` `Cys210` / human `Cys206`) with `Gly203`.
- **Conserved catalytic residues (`Q29R95` `sv=1` vs human `Q9HBK9` `sv=3` +4 offset)**:
  - `Cys36` (human `Cys32`) and `Cys65` (human `Cys61`): N-terminal mobile-loop disulfide-relay cysteines.
  - `78-ILDLGSGSG-86` (human `74-ILDLGSGSG-82`): SAM-binding motif I (`Asp80`, `Gly82`, `Gly86`).
  - `Cys160` (human `Cys156`, `155-DIIISNCVVNL-165`) and `Cys210` (human `Cys206`, `207-WGECLGG-213`): active-site As(III)/MAs(III)-coordinating thiolate dithiol.

## Key Experimental Literature
1. **Cloning, recombinant kinetics, & Cys160/Cys210 mutagenesis (`PMID:22575231`)**:
   - Hamdi et al. (`PMID:22575231`) cloned zebrafish *as3mt* cDNA, demonstrated arsenite-inducible hepatic and intestinal expression in adult *Danio rerio*, purified recombinant As3mt, and showed SAM-dependent methylation of `As(III)` to `DMA(V)` via `MMA(III)` and `MMA(V)` intermediates (`Km` ~2.4 uM for `As(III)`, `Vmax` 19.6 pmol/mg/min) supported by GSH and thioredoxin/thioredoxin reductase/NADPH.
   - Site-directed substitution `C160S` or `C210S` completely abolished both `As(III)` substrate binding (intrinsic Trp fluorescence quenching) and arsenite methyltransferase activity (`PMID:22575231`). (Note: in Methods section 2.5 primer labels, `PMID:22575231` printed `C165S` as a typographical label while correctly reporting `Cys160`/`C160S` throughout the Abstract, Introduction, Results, and Figure 6; `Q29R95` position 160 is `Cys160` whereas position 165 is `Leu165`.)
2. **Hepatic arsenic metabolism in vivo (`PMID:29361514`)**:
   - Bambino et al. (`PMID:29361514`) showed that co-exposure of zebrafish to inorganic arsenic and ethanol downregulates hepatic *as3mt* expression and elevates hepatic inorganic arsenic accumulation, exacerbating unfolded-protein-response activation and fatty liver disease.

## Summary of Annotation Decisions (5 Stub Rows + 1 `NEW` Row)
- **`ACCEPT` (3 rows)**:
  - `GO:0030791` `arsenite methyltransferase activity` (`IBA` `PTN001289218`, `IEA` `GO_REF:0000003` `EC:2.1.1.137`) — directly experimentally proven on `Q29R95` in `PMID:22575231` (currently uncurated into GOA as an IDA row!) and supported by `RETAINED` `residue_claims` on `Cys160`, `Cys210`, and `Cys65`.
  - `GO:0005829` `cytosol` (`IBA` `PTN001289218`) — soluble cytoplasmic enzyme lacking signal peptides or transmembrane helices, coupling to cytosolic thioredoxin/GSH systems (`PMID:22575231`).
- **`MODIFY` (1 row -> `GO:0006805` `xenobiotic metabolic process`)**:
  - `GO:0009404` `toxin metabolic process` (`IBA` `PTN001289218`) — lateral BP correction from organism-produced biological toxin metabolism (`GO:0009404`) to foreign xenobiotic biotransformation (`GO:0006805`), with `REPOINT` `source_defect` on `GO_CENTRAL`; `GO:0006805` is preferred over `GO:0071722` (`detoxification of arsenic-containing substance`) at the enzymatic/PAINT level because `MMA(III)` intermediates are more cytotoxic than inorganic `As(III)` (`PMID:29894638`).
- **`REMOVE` (1 row)**:
  - `GO:0018872` `arsonoacetate metabolic process` (`IBA` `PTN001289218`) — zebrafish As3mt produces MMA and DMA from inorganic As(III), never arsonoacetate (`source_defect` on `GO_CENTRAL`).
- **`NEW` (1 row)**:
  - `GO:0032259` `methylation` (`IDA` `PMID:22575231`) — proposed alongside `GO:0006805` (`xenobiotic metabolic process`) as core biological process coverage (`core_functions[0].directly_involved_in: [GO:0006805, GO:0032259]`).
