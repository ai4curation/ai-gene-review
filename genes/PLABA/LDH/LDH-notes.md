# PLABA LDH notes

## Evidence summary

- PMID:12967707 is the direct P. berghei LDH biochemical and structural paper
  cited by UniProt and the experimental GOA rows. The local cache is
  abstract-only, so this review quotes the abstract and the curated UniProt
  catalytic-activity, kinetic and pathway comments rather than uncached
  full-text methods or results.
- Winter et al. reported "the expression, kinetic characterisation and crystal
  structure determination of the LDH from Plasmodium berghei" and state that
  "This enzyme is seen to have a similar kinetic profile to its P. falciparum
  counterpart, exhibiting the characteristic lack of substrate inhibition that
  distinguishes plasmodial from human LDHs."
- UniProt records the direct catalytic reaction as
  "Reaction=(S)-lactate + NAD(+) = pyruvate + NADH + H(+);" and traces that
  reaction, the NAD-binding features, the 2.30 A crystal structure 1OC4 and the
  homotetrameric subunit state to PMID:12967707.
- The parasite uses LDH in the pyruvate-to-lactate fermentation direction.
  UniProt's curated pathway is "Fermentation; pyruvate fermentation to lactate;
  (S)-lactate from pyruvate: step 1/1.", which is more specific and more
  directional than the existing TAS glycolysis row.

## Annotation decisions

- Accept L-lactate dehydrogenase (NAD+) activity and NAD binding.
- Treat catalytic activity, oxidoreductase activity and the NAD/NADP
  CH-OH-donor oxidoreductase parent as true but too general once the LDH
  activity is asserted.
- Treat the TreeGrafter lactate metabolic process row as true but too general
  for the pyruvate fermentation step.
- Modify glycolytic process to pyruvate fermentation to lactate: LDH is the
  fermentation enzyme that consumes pyruvate and regenerates NAD+, not an
  upstream glycolytic enzyme that produces pyruvate from glucose.
- Mark pyruvate biosynthetic process over-annotated. The LDH reaction is
  reversible, but the curated Plasmodium pathway and PMID:12967707 abstract
  support homolactic fermentation as the parasite role.

## PANTHER / PAINT follow-up

The LDH GOA rows include TreeGrafter/UniProt PANTHER node PTN002454946 for
GO:0004459 L-lactate dehydrogenase (NAD+) activity and GO:0006089 lactate
metabolic process, and the locally fetched PTHR43128 reviewed-entry list places
Q7SI97 in PTHR43128:SF16. PLABA has no exported IBA rows in QuickGO, so this
gene should be checked when GO/PANTHER re-enables or repairs P. berghei IBA
export.

Candidate PAINT request: after the PLABA terminal-export gap is fixed, inspect
whether the PTHR43128:SF16 / PTN002454946 L-lactate dehydrogenase clade should
propagate GO:0004459 and the appropriate lactate-fermentation process by IBA to
P. berghei, P. falciparum and P. vivax LDH proteins.
