# PLABA OMG1 notes

## Summary

OMG1 / PBANKA_0508300 is the *Plasmodium berghei* ANKA ookinete maturation
protein `A0A509AIR7` / `OMG1_PLABA`. Nishi et al. named `omg1` while testing
unique AP2-Z target genes: the transcript was higher at 6 h after starting
ookinete culture than in gametocytes, endogenous OMG1::mNG first appeared after
fertilization, and CRISPR/Cas9 disruption of `omg1` delayed maturation into
banana-shaped ookinetes and reduced *Anopheles stephensi* midgut oocyst counts
[PMID:35947628].

Deep research using Perplexity-lite was not generated; this review relies on the
cached Swiss-Prot record and the full text of PMID:35947628.

## Annotation Review

- `GO:0044114` development of symbiont in host: accept. The term is broad, but
  the knockout phenotype directly supports a role for OMG1 in the parasite's
  ookinete maturation inside the mosquito-vector host after a blood meal.

## Localization And Function

The OMG1::mNG signal appears after fertilization, intensifies in retort-form
ookinetes, and remains visible in mature ookinetes. The peripheral signal led
Nishi et al. to compare OMG1 with IMC proteins, but the paper did not co-localize
OMG1 with an inner-membrane-complex marker or identify a binding partner, so this
review records IMC membership as a knowledge gap rather than a `NEW`
`GO:0070258` inner membrane pellicle complex row.

## PANTHER And PAINT

The cached Swiss-Prot record has no `DR   PANTHER` cross-reference, and
`just fetch-gene PLABA OMG1` reported no PANTHER family. There is therefore no
current PANTHER family that could propagate the experimental `GO:0044114` row
once the *P. berghei* PAINT terminal-export gap is repaired. A future PAINT
request would need a new OMG1 family or subfamily if recognizable OMG1 orthologs
are present outside *P. berghei*.
