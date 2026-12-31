# trpA (PA0035, P07344) review notes

No deep-research provider was available; notes compiled from the UniProt entry and the cached publication.

- Tryptophan synthase alpha chain; HAMAP MF_00131, TIGR00262. UniProt function (HAMAP): "The alpha subunit is responsible for the aldol cleavage of indoleglycerol phosphate to indole and glyceraldehyde 3-phosphate."
- trpBA gene order with 4-bp overlap [source: PMID:3127651 "The gene order is trpBA as predicted from earlier genetic studies, and the two cistrons overlap by 4 bp"].
- In vivo complementation: [source: PMID:3127651 "We also report the construction of a recombinant plasmid that overproduces a slightly modified alpha subunit from P. aeruginosa that can form a functionally effective multimer with normal E. coli beta 2 subunit in vivo"]. Abstract only in cache; PMC full text not available (no PMCID).

## PseudoCAP IBA-seed assessment

| PTN node | node term | n_seeds | leaf IBAs | seed annotation (term, evidence, PMID) | other seeds | IBD stands without this seed? | verdict | rationale |
|---|---|---|---|---|---|---|---|---|
| PTN000034360 | GO:0000162 L-tryptophan biosynthetic process | 3 | 151 (80 taxa) | GO:0000162, IDA, PMID:3127651 (PseudoCAP) | E. coli TrpA P0A877; Arabidopsis TSA1 AT3G54640 | Yes (E. coli TrpA is the reference enzyme) | SOUND | Heterologous in vivo complementation shows the alpha subunit works in Trp synthesis; evidence is complementation rather than a direct assay, but the term is right. Node term suits a TrpA clade. |

No source defects. Actions: 7 ACCEPT.


## 2026-12-14 PANTHER 19.0 IBA phylogenetic audit

- Generated `trpA-phylo.yaml` (`PTHR43406:SF1`, leaf `PTN002459213`, 268 aa).
- Audited all 3 GOA `IBA` rows at LUCA speciation root `PTN000034360` (4 steps, 0 duplications, path length 1.727) and aligned `propagation_review` with `interpro/panther/PTHR43406/PTHR43406-review.yaml` (all 3 rows assessed `SOUND`):
  - `GO:0000162` (`L-tryptophan biosynthetic process`, `ACCEPT`, `NO_FAILURE_CORE`): self-seeded by *P. aeruginosa* `TrpA` (`UniProtKB:P07344`, `SUPPORTS_TRANSFER`, `PMID:3127651`) alongside 1:1 Gammaproteobacteria ortholog *E. coli* `TrpA` (`UniProtKB:P0A877`, joining at `PTN001618137`, 33.3% identity over 258 columns) and *Arabidopsis* `TSA1` (`AGI_LocusCode:AT3G54640`, 39.0% identity over 259 columns).
  - `GO:0004834` (`tryptophan synthase activity`, `ACCEPT`, `NO_FAILURE_CORE`): seeded by *Arabidopsis* `TSA1` (`AGI_LocusCode:AT3G54640`, `SUPPORTS_TRANSFER`, 39.0% identity) and `SF6` `TRPA1` (`AGI_LocusCode:AT4G02610`, marked `UNRESOLVED` per `PTHR43406-review.yaml`).
  - `GO:0005829` (`cytosol`, `ACCEPT`, `NO_FAILURE_CORE`): sole seed 1:1 ortholog *E. coli* `TrpA` (`UniProtKB:P0A877`, 33.3% identity).
- Dropped uncited `file:PSEAE/trpA/trpA-notes.md` from `references`.
