# MSH2 (*Saccharomyces cerevisiae*, P25847, YOL090W) — curation notes

Curated for `projects/YEAST_DNA_REPAIR_CHROMATIN.md`, the mismatch-repair arm of
issue #3963. 964 aa, UniProt PE 1 (evidence at protein level).

## Provider research available

- `MSH2-deep-research-sgd.md` — SGD's hand-written gene description, fetched with
  `just mod-description-deep-research yeast MSH2`. Uncited and undated, as always
  for this source; every claim in it was checked against the primary literature
  below and all of them hold (see `reference_review` on `file:yeast/MSH2/MSH2-deep-research-sgd.md`).
- **No perplexity/OpenAI/Falcon file.** `just deep-research yeast MSH2 --provider perplexity`
  failed in this environment: `ERROR - Provider 'perplexity' not available. Available: claude_code`.
  Per `CLAUDE.md` I did not write my own text under a `-deep-research-<provider>.md`
  name; this notes file holds my own reading instead. Re-running deep research when a
  provider key is available would be a useful follow-up, not a blocker.
- **No `MSH2-phylo.yaml`.** `just phylo yeast MSH2` needs
  `.cache/panther_release/PANTHER19.0.sqlite`, which is not present here. No IBA row in
  this review is removed or marked over-annotated, so the tree-evidence requirement in
  `CLAUDE.md` is not triggered; all six IBA rows are kept.

## What the protein is

MSH2 is the obligate common subunit of both eukaryotic MutS heterodimers. It pairs
with MSH6 to make **MutSα** and with MSH3 to make **MutSβ**; the partner supplies
the mismatch-binding specificity and MSH2 supplies the shared scaffold, the second
ATPase site and the composite clamp.

> "MSH2 seems to act as a scaffold for the other MutS homologs that provide
> substrate-binding and substrate specificity."
> — UniProt P25847 `CC FUNCTION`

The two-pathway logic was established genetically by Marsischky et al.:

> "S. cerevisiae has two pathways of MSH2-dependent mismatch repair: one that
> recognized single-base mispairs and requires MSH2 and MSH6, and a second that
> recognizes insertion/deletion mispairs and requires a combination of either MSH2
> and MSH6 or MSH2 and MSH3"
> — [PMID:8600025](https://pubmed.ncbi.nlm.nih.gov/8600025/)

and biochemically by the two purified heterodimers:

- MutSα binds a G/T mismatch and a +1 insertion: "Purified Msh2p-Msh6p selectively
  bound to duplex oligonucleotide substrates containing a G/T mismatch and a +1
  insertion mismatch but did not show specific binding to +2 and +4 insertion
  mismatches" [PMID:8816473].
- MutSβ is the loop reader: "MSH2-MSH3 has low affinity for a G/T mismatch but binds
  to insertion/deletion mismatches with high specificity, unlike MSH2-MSH6"
  [PMID:8805366].

Downstream, ATP binding licenses hand-off to MutLα:

> "MSH2-MSH6 forms a ternary complex with MLH1-PMS1 on a mismatch containing DNA
> substrate. The formation of this ternary complex requires ATP"
> — [PMID:9545323]

and both subunits' ATPase sites are genetically required:

> "Mutations in either subunit resulted in a mismatch repair defect" — [PMID:9819445]

MSH2's own ATPase is the slower of the two — UniProt: "MSH6 binds and hydrolyzes ATP
rapidly, whereas MSH2 catalyzes ATP at a substantially slower rate." That is a
division of labour inside a functional heterodimer, not a dead site, so the
`GO:0016887` IDA row stands as a core activity rather than a promiscuous one.

## The recombination arm

MSH2 is not only a replication-error proofreader. MutSβ recognises **branched**
recombination intermediates and is required for 3' non-homologous tail removal (NHTR):

> "MSH2-MSH3 specifically binds at the double-strand/single-strand junction of
> branched substrates, alters its conformation and opens up the junction"
> — [PMID:16781730]

> "removal of nonhomologous ends depends not only on the nucleotide excision repair
> endonuclease Rad1/Rad10 but also on Msh2 and Msh3" — [PMID:9256462]

ChIP places Msh2 physically on those intermediates in vivo:

> "During DSBR involving nonhomologous ends, Msh2p localized strongly to recipient and
> donor sequences. Localization required Msh3p" — [PMID:10882115]

and separation-of-function alleles prove the two jobs are genetically distinct:

> "Approximately half of the these MMR-defective mutations retained wild-type or
> nearly wild-type activity for the removal of nonhomologous DNA tails during genetic
> recombination." — [PMID:10523644]

So NHTR is a second core function, not a side effect of MMR. The mitotic-recombination
row rests on the same pathway: "Epistasis analyses indicate that MSH2 and MSH3 function
in the RAD1-RAD10 recombination pathway" [PMID:8849883].

Holliday-junction binding is a weaker claim than the branched-intermediate work. MSH2
alone binds HJs with higher affinity than duplex [PMID:9018043], and MSH2/6 binds them
with Kd 0.5 nM and stimulates their cleavage by phage resolvases [PMID:10066781] — but
both papers phrase the in vivo meaning as a hypothesis ("suggests that MSH2 protein
could directly coordinate...", "consistent with the view that..."), and no yeast
resolvase was used. Kept, non-core.

## Meiosis

msh2 null tetrads show massive post-meiotic segregation, i.e. unrepaired heteroduplex:
"many of the events in the msh2 background were post-meiotic segregation (PMS) events
(46.4%) while none (< 0.25%) of the aberrant segregations in wild type were PMS events"
[PMID:1334021]; "msh2 mutants displayed a severe defect in the repair of all base pair
mismatches as well as 1-, 2- and 4-bp insertion/deletion mispairs" [PMID:8056309]; and
the mismatch/loop division of labour carries into meiosis — base-base repair needs
Msh2p+Msh6p, four-base loops need Msh2p+Msh3p [PMID:16702432].

The 2025 whole-genome crossover maps [PMID:41242522] are the newest row
(`GO:0010777`, IMP, 2026-02-04) and the only cached full text among the primary papers:

> "Loss of the MMR protein Msh2 increases the uniformity of crossover
> distributions—an effect that is independent of changes in crossover frequency."

> "our results indicate a dual influence of Msh2 on recombination: suppression of class
> I crossovers in regions of higher polymorphism density, whilst unexpectedly promoting
> class II crossover formation"

## Anti-recombination / heteroduplex rejection — considered, not proposed

The textbook MSH2 function that GOA does **not** record is heteroduplex rejection:
Msh2 recognising mismatches in a nascent heteroduplex and, with Sgs1, aborting
recombination between divergent sequences. PMID:41242522 states it plainly
("In mitotic cells, inhibition of homologous recombination by means of heteroduplex
rejection, relies upon Msh2 and the RecQ-family helicase, Sgs1") and shows a
polymorphism-density-dependent suppression of class I crossovers that needs Msh2.

I ran the comparator check from `CLAUDE.md` before deciding, by term id rather than by
term name, and confirmed the query returns positives:

```
QuickGO goId=GO:0045910 goUsage=descendants taxonId=559292 -> 25 hits
  SRS2 GO:0045910 IMP PMID:23770697        <- same-role anti-recombinase: carries it
  SGS1                                      <- absent
  MSH2                                      <- absent
```

SGS1, the other half of the rejection machinery, has 40 BP annotations and **none** of
them is a negative-regulation-of-recombination term (it carries `GO:0010520` regulation
of reciprocal meiotic recombination instead). The signal is therefore mixed: one
same-role comparator (SRS2) carries `GO:0045910`, the closest partner does not. A mixed
comparator result is not the licence `CLAUDE.md` asks for, and PMID:41242522 reports
Msh2 *suppressing* class I crossovers while *promoting* class II ones with no net
frequency change — which a bare "negative regulation of DNA recombination" would
misstate. So **no `NEW` row**; raised as a `suggested_questions` entry instead, which
is where a curation gap belongs.

## Peripheral roles, kept non-core

- **Interstrand cross-link repair** (`GO:0036297`, IGI with PSO2). The full text is
  cached and is explicit: "Msh2, Mph1 and Mgm101 act in a common pathway during ICL
  repair, which is redundant with the pathway controlled by Pso2" [PMID:22912599].
  Redundant with Pso2, so non-core.
- **Replication fork arrest** (`GO:0043111`, IMP). At CAG/CTG tracts, MMR binding to the
  repeat structure is what stalls the fork: "replication fork stalling was dependent on
  the integrity of the mismatch-repair system, especially the Msh2p-Msh6p complex" and
  "Msh2p is enriched at trinucleotide repeat tracts" [PMID:27045900]. Real and
  Msh2-dependent, but a consequence of structure recognition at an expanded repeat
  rather than something MSH2 evolved to do. Non-core.
- **Silencing** (`GO:0030466`, IGI with POL30). msh2 came out of a screen for enhancers
  of a PCNA-mutant silencing defect — "The predicted gene products that are affected in
  three other mutants (nam7, msh2, and rtt106) have not been implicated previously in
  silencing" [PMID:16157874] — and the paper then characterised *rtt106*, not *msh2*.
  The IGI partner SGD:S000000292 is POL30, which is the right partner for that screen,
  and MutS heterodimers bind PCNA directly (UniProt `CC SUBUNIT`), so an indirect route
  is available. Kept, clearly non-core; not removed, because the curator read a full
  text I have not.

## On PMID:23267104 — a wrong-reference accusation I checked and dropped

IntAct's `GO:0005515` row for MSH2–MSH6 cites PMID:23267104, "Proteome-wide protein
interaction measurements of bacterial proteins of unknown function", a *Streptococcus
pneumoniae* TIGR4 microfluidics paper. That reads like a mis-keyed PMID.

Following the `CLAUDE.md` rule that an annotation pattern is a lead and not proof, I
pulled every GO annotation citing that reference (QuickGO `reference=PMID:23267104`,
239 hits, all IntAct) and found a whole panel of classic yeast proteins annotated from
it — CDC28, PAB1, PRT1, CMD1, CDC4, CDC6, CDC16, SSC1, TAF13, alongside MSH2. That is
the signature of a benchmark/positive-control set in a methods paper, not of a
transposed identifier. **No source defect recorded.** The row is removed anyway, under
the generic-protein-binding policy, and that removal does not rest on the reference
question.

## Identifier resolutions used in this review

| WITH/FROM | Gene | Checked against |
|---|---|---|
| SGD:S000005943 | RAD1 | IGI partner, `GO:0000735`, matches PMID:9256462 |
| SGD:S000004745 | PSO2 | IGI partner, `GO:0036297`, matches PMID:22912599 |
| SGD:S000000292 | POL30 | IGI partner, `GO:0030466`, matches PMID:16157874 |
| SGD:S000000688 | MSH3 | MutSβ partner |
| SGD:S000002504 | MSH6 | MutSα partner |

Resolved through the Alliance gene API; all five are the partner the cited paper
actually used.

## Ontology checks made while reviewing

Ancestry confirmed via QuickGO (`/ontology/go/terms/<id>/ancestors`), used to justify
the two `TOO_GENERAL` calls and the one `MODIFY`:

- `GO:0030983` mismatched DNA binding **is a descendant of** `GO:0003690` dsDNA binding,
  which is in turn under `GO:0003677` DNA binding → both generic binding rows are
  entailed by a specific term kept in this review.
- `GO:0006312` mitotic recombination **is a descendant of** `GO:0006310` DNA
  recombination → the Langston & Symington row refines to the term the gene already
  carries.
- `GO:0043111` replication fork arrest **is a descendant of** `GO:0051053` negative
  regulation of DNA metabolic process → the vague ARBA regulatory row is entailed by a
  kept, specific row.
- `GO:0000710` meiotic mismatch repair **is a descendant of** `GO:0006298` mismatch
  repair. This does *not* make `GO:0006298` too general: post-replicative nuclear MMR is
  MSH2's defining function and the meiotic child does not cover it.
