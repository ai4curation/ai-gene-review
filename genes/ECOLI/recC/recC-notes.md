# recC (P07648, E. coli K-12) curation notes

Author: Claude (AI-assisted), 2026-11-09.

Deep research was not run for this gene (no provider API keys were available in
this session). The summary below is drawn from the cached publications under
`publications/`, the UniProt record (`recC-uniprot.txt`) and a small sequence
motif scan (`analysis/module_audits/bacterial_recbcd_end_resection/WALKER_A_RESULTS.md`). Almost all cached papers are
abstract-only (`full_text_available: false`); only PMID:21219465 has full text.

## Identity and complex

- RecC (exonuclease V gamma chain) is one of the three subunits of the RecBCD
  helicase-nuclease, which processes double-strand DNA ends [source: file:ECOLI/recC/recC-uniprot.txt "Heterotrimer of RecB, RecC and RecD. All subunits contribute to DNA-binding"].
- The purified subunits reassemble into a holoenzyme indistinguishable from
  native RecBCD, but RecC alone has no detectable holoenzyme activity
  [source: PMID:1618858 "The RecB, RecC, and RecD subunits can associate in vitro to give nuclease, helicase, ATPase, and Chi-specific endonuclease activities which are indistinguishable from those of the RecBCD holoenzyme"] [source: PMID:1618858 "none of the individual RecB, RecC, or RecD subunits have readily detectable activities of the holoenzyme, except RecB protein"].

## Role of RecC within RecBCD

- In the crystal structure the DNA duplex is split across RecC, and the 3' tail
  passes through a RecC tunnel, which provides the mechanism of Chi recognition
  [source: PMID:15538360 "the DNA duplex has been split across the RecC subunit to create a fork with the separated strands each heading towards different helicase motor subunits"] [source: PMID:15538360 "Passage of the 3' tail through one of these tunnels provides a mechanism for the recognition of a Chi sequence by RecC within the context of double-stranded DNA"].
- RecBC and RecBCD bind duplex DNA ends and melt out about six base pairs in the
  absence of ATP [source: PMID:16126227 "both RecBC and RecBCD helicases can destabilize or melt out six base-pairs upon binding to a blunt DNA duplex end in the absence of ATP"].
- RecC is not a motor: RecB carries the slow 3'-5' helicase and nuclease, RecD the
  fast 5'-3' helicase, and RecC stimulates RecB and contributes to Chi recognition
  [source: file:ECOLI/recC/recC-uniprot.txt "RecC stimulates the ATPase and processivity of the RecB helicase and contributes to recognition of the Chi site"].
- Mutations in RecC change or abolish Chi recognition (UniProt MUTAGEN/VARIANT
  lines from PMID:22603794 and PMID:10884344, e.g. "Q->A: Acts at variant Chi
  sequences", "L->A: Does not act at Chi").
- Sequence scan: RecC has no Walker A motif, whereas RecB and RecD do
  (`analysis/module_audits/bacterial_recbcd_end_resection/WALKER_A_RESULTS.md`). The helicase-like P-loop folds of RecC are
  therefore degenerate; there is no sequence basis for ATP binding by RecC.

## Biological processes

- RecBCD initiates DSB repair by homologous recombination and degrades linear
  foreign DNA; Chi switches it to recombination mode and RecA loading
  [source: PMID:19052323 "The RecBCD enzyme of Escherichia coli is a helicase-nuclease that initiates the repair of double-stranded DNA breaks by homologous recombination. It also degrades linear double-stranded DNA, protecting the bacteria from phages and extraneous chromosomal DNA."].
- recBC deletion mutants are viable but defective in repair and recombination
  [source: PMID:6389498 "exonuclease V, is not essential for the growth of E. coli but is important for DNA repair and recombination"].
- RecBCD unwinding feeds RecA/SSB homologous pairing in vitro [source: PMID:2014257 "RecBCD enzyme initiates the process by unwinding the linear double-stranded DNA to produce single-stranded DNA, which is trapped by SSB and RecA"].
- In vivo recBC nuclease limits transfection by linear phage DNA [source: PMID:123277 "the recBC nuclease can limit transfection at several stages during the production of an infective center"].
- Cas1 (YgbT) co-purifies with RecB and RecC [source: PMID:21219465 "Among the proteins co-purifying with YgbT (Suppl. Table 3) were RecB and RecC"].

## Curation decisions (summary)

- Molecular function: RecC's own activity is DNA (end) binding within RecBCD; it
  contributes to, but does not by itself enable, exodeoxyribonuclease V activity.
  The electronic and EcoCyc rows use `enables`; recorded as qualifier defects.
- `DNA helicase activity`: MODIFY to the same term with contributes_to, because RecC has no motor but
  splits the duplex and raises RecB processivity. `catalytic activity, acting on DNA`: TOO_GENERAL.
- `ATP binding`: removed (no Walker A, no binding site in the record; the ATPase
  is RecB's/RecD's).
- `DNA recombination` and `recombinational repair` are refined to
  `double-strand break repair via homologous recombination` (and, for the
  recombination rows, `homologous recombination`).
- Chi recognition is E. coli/enteric-specific; Pseudomonas RecBCD does not act at
  E. coli Chi (see genes/PSEPK/recC).

## 2026-12-31 audit of rejected rows

GO:0003678 DNA helicase activity (IEA): The term is right and only the GOA relation is wrong, so the action is now MODIFY to the same
term with a `WRONG_QUALIFIER` defect (enables -> contributes_to), as for the complex I and RecBCD
subunits. The earlier action, over-annotated, disagreed with the contribution this review
records in `core_functions`.
The kept exodeoxyribonuclease V row does not state the helicase contribution, because GO does not
place GO:0008854 under helicase activity.

GO:0140097 catalytic activity, acting on DNA (IEA): over-annotated -> TOO_GENERAL. It is an
ancestor of GO:0008854, which this review keeps as a contribution.
