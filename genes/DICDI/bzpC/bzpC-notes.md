# Curation Notes for *Dictyostelium discoideum* `bzpC` (`UniProtKB:Q54WU0`)

## 1. Gene & Protein Identity
- **Locus**: `dictyBase:DDB_G0279439`, symbol `bzpC`, chromosome 3 (`UP000002195`), 804 aa, reviewed Swiss-Prot entry `Q54WU0` (`SV=1`, `PE=3`).
- **PANTHER 19.0 Placement**: Assigned to `PANTHER:PTHR46164:SF4` (`BASIC-LEUCINE ZIPPER TRANSCRIPTION FACTOR C-RELATED`), leaf `PTN008192903`, descending from root `PTN005284906` -> Dictyostelia duplication `PTN005284914` -> *Dictyostelium* `bzpC` speciation `PTN008192902` (2 leaves: *D. discoideum* `Q54WU0` and *D. purpureum* `F0Z8V5`).

## 2. Sequence & Domain Architecture (`PTHR46164-bioinformatics/RESULTS.md`)
- **Conserved bZIP DNA-binding and leucine-zipper domain (`FT DOMAIN 415..478`)**:
  - Conserves all five canonical DNA-contacting basic-region residues (`N425/R426/A429/S432/R433` in `RKIKNRESARRSRERKATH`, aligned to human `P18850` `N316/R317/A320/S323/R324` at PANTHER 19.0 MSA columns 293/294/297/300/301; matches PROSITE `PS00036` `BZIP_BASIC` and `PS50217` `BZIP`) plus coiled-coil heptads (`L443/Y457/L464`, including invariant `L464` at MSA col 332).
- **Absence of metazoan S1P/S2P / luminal disulfide ER-stress sensor architecture**:
  - `bzpC-uniprot.txt` has **zero** `FT TRANSMEM` features and extensive poly-Asn/low-complexity disordered regions (`86..148`, `275..371`, `670..693`).
  - Although an unannotated hydrophobic stretch occurs C-terminal to the bZIP domain at `497..515` (`FSKNFGIILFLFLFGSFIL`, 19-aa Kyte-Doolittle mean = 1.879), `Q54WU0` lacks the juxtamembrane S1P `R-x-x-[L/R]` cleavage motif (`N546/V550` at MSA cols 401/404; `fullseq_juxta_s1p=none`) and lacks both conserved Eumetazoan luminal ER-stress sensor cysteines (`S618/-` at MSA cols 455/607).

## 3. Literature Evidence
- **[PMID:15875012](https://pubmed.ncbi.nlm.nih.gov/15875012/) (Eichinger et al. 2005, *Nature*)**: *D. discoideum* AX4 genome sequencing identifying `DDB_G0279439` (`bzpC`).
- **[PMID:16410410](https://pubmed.ncbi.nlm.nih.gov/16410410/) (Huang et al. 2006, *Development*)**: Surveys the 19 putative bZIP transcription factors encoded in *D. discoideum*, establishing `bzpC` within the *Dictyostelium* bZIP repertoire.
- **[PMID:29890774](https://pubmed.ncbi.nlm.nih.gov/29890774/) (Domínguez-Martín et al. 2018, *Cells*)**: Documents that `IreA` is the sole UPR signaling branch identified in *D. discoideum* and that searches for *Dictyostelium* ATF6 and PERK orthologs were unsuccessful, confirming that no experimental or orthologous basis supports assigning `bzpC` to the metazoan ATF6 ER unfolded protein response.

## 4. GOA Curation Decisions
- **ACCEPT** `GO:0000978`, `GO:0000981`, `GO:0003700`, `GO:0005634` (IBA & IEA), `GO:0006355`, `GO:0006357`: Supported by complete conservation of the Pol II bZIP DNA-binding and coiled-coil dimerization domain (`415..478`).
- **REMOVE** `GO:0030968` (*endoplasmic reticulum unfolded protein response*, IBA from `PANTHER:PTN005284906`, seeds `WB:WBGene00000222|ZFIN:ZDB-GENE-041014-328`): Over-propagated across Unikont root `PTN005284906` from bilaterian seeds (`seed_mrca: PTN002920180`) into `PTHR46164:SF4` (`PTN008192902` under `PTN005284914`). `bzpC` lacks S1P cleavage and luminal disulfide-sensor motifs and has only 12% aligned identity to the nearest seed (`ZFIN:ZDB-GENE-041014-328`). Recorded with `source_defects` (`GO_CENTRAL`, `OVER_PROPAGATION`, `CONFIRMED`).
- **Knowledge Gap**: Record `[BIOLOGY]` `BP_DARK` knowledge gap because no mutant phenotype, subcellular trafficking test of the `497..515` hydrophobic segment, dimerization partner, or target regulon has been experimentally determined for `bzpC`.
