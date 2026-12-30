# bio2 (biotin synthase, UniProt O59778, SPCC1235.02) - notes

## Identity
- PomBase bio2 = SPCC1235.02 = UniProt O59778; ortholog of S. cerevisiae BIO2 (P32451) and E. coli BioB.

## Function
- Radical-SAM biotin synthase EC 2.8.1.6, conversion of dethiobiotin to biotin, final step of biotin synthesis [source: file:SCHPO/bio2/bio2-uniprot.txt "FUNCTION: Catalyzes the last step of biotin biosynthesis, the"].
- Experimental: S. pombe bio2 complements a S. cerevisiae bio2 mutant [source: PMID:10525840 "Heterologous complementation experiment allowed the cloning and the characterization of a novel bio gene: bio2, encoding biotin synthase from Schizosaccharomyces pombe."]. This underlies PomBase IGI rows (with SGD BIO2).
- Cofactors by similarity: [4Fe-4S] (radical SAM) and [2Fe-2S] (sulfur donor) clusters [UniProt:O59778].

## Localization
- Mitochondrion HDA [PMID:16823372]; consistent with S. cerevisiae BIO2 mitochondrial localisation.

## GO-CAM
- gomodel:67c10cc400002026: SPCC1235.02 enables GO:0004076 part_of GO:0009102 (IGI PMID:10525840 + IBA); no occurs_in given.


## PANTHER 19.0 IBA Phylogenetic Context Audit (2026-12-23)

- Generated `bio2-phylo.yaml` (`PTHR22976:SF2`, leaf `PTN001492081`, 363 aa, `0` duplications and 1 HGT node `PTN009057711` below LUCA root `PTN000540961`; family review `interpro/panther/PTHR22976/PTHR22976-review.yaml` assessed `MOSTLY_COHERENT`, noting divergent archaeal `HcgA` on the separate archaeal branch).
- Added structured `propagation_review` and verbatim `bio2-phylo.yaml` + `PTHR22976-review.yaml` quotes across all 3 GOA `IBA` rows:
  - `GO:0004076` (`ACCEPT`, `NO_FAILURE_CORE`, 4/4 seeds in `PTN000540981`, `self_seed: true`, `target_in_seed_clade: true`) and `GO:0009102` (`ACCEPT`, `NO_FAILURE_CORE`, 4/4 seeds in `PTN009057711`, `self_seed: true`, `target_in_seed_clade: true`).
  - `GO:0051537` (`ACCEPT`, `NO_FAILURE_CORE`, single bacterial seed *E. coli* `BioB` `P12996`, `target_in_seed_clade: false`, 52% identity over 318 aligned columns spanning 92% of `P12996`; sacrificial `[2Fe-2S]` sulfur-donor cluster is conserved across BioB/BIO2 biotin synthases and assessed `SOUND` in `PTHR22976-review.yaml`).
