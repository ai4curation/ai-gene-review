# Curation Notes for *Dictyostelium discoideum* `bzpL` (`UniProtKB:Q54Q90`)

## 1. Gene & Protein Identity
- **Locus**: `dictyBase:DDB_G0284023`, symbol `bzpL`, chromosome 4 (`UP000002195`), 530 aa, reviewed Swiss-Prot entry `Q54Q90` (`SV=1`, `PE=3`).
- **PANTHER 19.0 Placement**: Assigned to root-named `PANTHER:PTHR46164:SF3` (`ATF6, ISOFORM C`), leaf `PTN002342999`, descending from root `PTN005284906` -> Dictyostelia duplication `PTN005284914` -> *Dictyostelium* speciation `PTN005284913` (3 leaves: *D. discoideum* `Q54Q90` and *D. purpureum* `F0ZD08`, `F0ZD29`).

## 2. Sequence & Domain Architecture (`PTHR46164-bioinformatics/RESULTS.md`)
- **Conserved bZIP DNA-binding and leucine-zipper domain (`FT DOMAIN 55..118`)**:
  - Retains 5/5 canonical DNA-contacting basic-region residues (`N65/R66/A69/S72/R73` in `RLLKNRQSAALSRSRKKEY`, aligned to human `P18850` `N316/R317/A320/S323/R324` at PANTHER 19.0 MSA columns 293/294/297/300/301) and leucine-zipper heptads (`L83/L97/L118`, including invariant `L118` at MSA col 332).
- **Complete absence of metazoan ER-transmembrane / S1P / luminal disulfide sensor architecture**:
  - `bzpL-uniprot.txt` has **zero** `FT TRANSMEM` features, and extensive low-complexity/poly-asparagine disordered stretches span `142..177`, `216..258`, and `389..481`.
  - Non-circular Kyte-Doolittle 19-aa window scanning C-terminal to the bZIP domain yields a maximum score of **0.532** (`369..387:TINAGHHMIIPTESLILSS`), confirming `Q54Q90` is a soluble protein with no transmembrane helix.
  - At the aligned Eumetazoan juxtamembrane S1P P4 basic site (`P18850` `R416`, MSA col 401), `Q54Q90` carries `S189` (`SPLL`), and at the two Eumetazoan luminal ER-stress disulfide cysteines (`P18850` `C467`/`C618`, MSA cols 455/607), `Q54Q90` carries `S204` and `S339`.

## 3. Literature Evidence
- **[PMID:15875012](https://pubmed.ncbi.nlm.nih.gov/15875012/) (Eichinger et al. 2005, *Nature*)**: Genome sequence of *D. discoideum* AX4 encoding `DDB_G0284023` (`bzpL`).
- **[PMID:16410410](https://pubmed.ncbi.nlm.nih.gov/16410410/) (Huang et al. 2006, *Development*)**: Identifies the 19-member *D. discoideum* bZIP transcription factor family ("The Dictyostelium genome contains 18 additional putative bZIP transcription factor encoding genes (Fig. 1A)"), establishing `bzpL` as one of the 19 encoded bZIP transcription factors.
- **[PMID:29704004](https://pubmed.ncbi.nlm.nih.gov/29704004/) (Yamada et al. 2018, *Sci Rep*)**: ChIP-seq of the prespore/sporulation master regulator SpaA-YFP in culminants identifies `bzpL` among the ten transcription factor promoters directly bound by SpaA (Table 1, "Ten SpaA target genes are transcription factors"), suggesting developmental transcriptional regulation during multicellular culmination/sporulation, although `bzpL` knockout phenotypes and downstream target genes have not yet been experimentally assayed.
- **[PMID:29890774](https://pubmed.ncbi.nlm.nih.gov/29890774/) (Domínguez-Martín et al. 2018, *Cells*)**: Comprehensive review of *D. discoideum* ER stress and UPR signaling showing that `IreA` is the only UPR signaling branch identified in *D. discoideum* ("As in other organisms, the transcriptional response to ERS in Dictyostelium is mediated by the IRE1 pathway, which is, until now, the only UPR signaling branch identified in this amoeba." and "Identification of ATF6 and PERK orthologs in Dictyostelium was unsuccessful; nevertheless, the existence of homolog components of these pathways cannot be ruled out.").

## 4. GOA Curation Decisions
- **ACCEPT** `GO:0000978`, `GO:0000981`, `GO:0003700`, `GO:0005634` (IBA & IEA), `GO:0006355`, `GO:0006357`: Supported by 100% conservation of the canonical ATF6-class bZIP DNA-binding and leucine-zipper domain (`55..118`) and PROSITE `PS50217`/`PRU00978` nuclear bZIP profile.
- **REMOVE** `GO:0030968` (*endoplasmic reticulum unfolded protein response*, IBA from `PANTHER:PTN005284906`, seeds `WB:WBGene00000222|ZFIN:ZDB-GENE-041014-328`): Over-propagated across root node `PTN005284906` from bilaterian seeds (`seed_mrca: PTN002920180`) into Dictyostelia (`PTN005284914`). `bzpL` lacks any transmembrane helix, S1P/S2P proteolysis motifs, or luminal sensor cysteines, and *D. discoideum* lacks an identified ATF6 UPR branch. Recorded with `source_defects` (`GO_CENTRAL`, `OVER_PROPAGATION`, `CONFIRMED`).
- **Knowledge Gap**: Record `[BIOLOGY]` `BP_DARK` knowledge gap because the physiological target genes, dimerization partner(s), and developmental loss-of-function phenotype of BzpL downstream of SpaA promoter binding remain experimentally undetermined.
