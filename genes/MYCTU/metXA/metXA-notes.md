# metXA notes (Rv3341, P9WJY9; also called metA / HTA in the literature)

No deep-research file; literature found by Europe PMC search ("Rv3341 OR homoserine transacetylase/acetyltransferase AND tuberculosis", 2026-11-13).

- Acetyl-CoA specific: [source: PMID:32976971 "LC-MS confirmed that MetA possessed HAT activity, but no homoserine-succinyltransferase (HST) and serine-acetyltransferase (SAT) activities."]
- Ping-pong with acetyl-enzyme intermediate: [source: PMID:36753622 "Crystallographic and mass spectral observation of the acetylated HTA intermediate and initial velocity studies were consistent with a ping-pong kinetic mechanism."]; proposed substrate inhibition by acetyl-CoA and product inhibition by CoA and O-acetylhomoserine.
- Structures 6PUX (PMID:31889085, full text), 7RYT, 8F2L.
- Deletion abolishes Met/SAM synthesis; rapid killing, cleared in mice [source: PMID:26221021 "Here we show that deletion of the gene encoding homoserine transacetylase (metA) inactivates methionine and S-adenosylmethionine (SAM) biosynthesis in Mtb"].
- Engineering: L322R switches to succinylation; A59G/G62P gives SAT-like activity [PMID:34090964]. Wild-type is acetyl-specific.
- Hydrolase activity on p-nitrophenyl acetate (PMID:32976971) is artificial-substrate chemistry, not annotated.
- Family: PTHR32268:SF11; NCBIfam NF047917 MetX_acetyl_MTB; HAMAP MF_00296. IBA node PTN000791315 (acetyl) applies correctly.
- UniProt entry is rule-based only (ECO:0000255) and does not cite PMID:32976971 / PMID:36753622.

## Curation decisions (2026-11-13)
- 6 GOA rows: 5 ACCEPT, GO:0016747 MODIFY -> GO:0004414. Core: GO:0004414, L-methionine biosynthetic process, cytoplasm.


## PANTHER 19.0 IBA phylogenetic audit (2026-12-14)
- Generated `metXA-phylo.yaml`: `MYCTU/metXA` (`PTN002426730`, `PTHR32268:SF11`, 379 aa) sits 3 steps below `PTN000791315` (`SPECIATION` at `LUCA`, 54 leaves in 36 species across `SF11` and `SF16`) across 0 duplications and 1 horizontal-transfer node (`PTN008645993`, after `Archaea-Eukaryota` before `Eukaryota`/`MYCTU`), path length 1.039.
- `GO:0004414` (`homoserine O-acetyltransferase activity`, `ACCEPT`, `NO_FAILURE_CORE`): 8/8 seeds resolved across 2/2 branches (5 orthologs across horizontal-transfer nodes including nearest `UniProtKB:Q8TME4` `METAC` at 37% identity over 337 aligned cols / 89% target coverage and `UniProtKB:A9WKM8` `CHLAA` at 42% identity, plus 3 Ascomycota xenologs `PomBase:SPBC56F2.11`, `CGD:CAL0000174790`, `SGD:S000005221` at 35–37% identity). Although `PTHR32268-review.yaml` marks `PTN000791315` `NEEDS_PRUNING` (`ADD_IRD` at `PTN002426741` for succinyl-specific *Pseudomonas* `MetXS`), *M. tuberculosis* `metXA` is experimentally confirmed acetyl-CoA-specific (`PMID:32976971`, `PMID:36753622`).
- `GO:0071265` (`L-methionine biosynthetic process`, `ACCEPT`, `NO_FAILURE_CORE`): 3/3 seeds resolved (`PomBase:SPBC56F2.11`, `CGD:CAL0000174790`, `SGD:S000005221`), all Ascomycota xenologs clustering at `PTN000791316` (8 steps below `PTN000791315`, `metXA` outside that clade across `PTN008645993`), 35–37% identity over 336–337 cols (89% target coverage); `PTN000791315` is `SOUND` in `PTHR32268-review.yaml` and `metXA` deletion abolishes methionine/SAM biosynthesis (`PMID:26221021`).
