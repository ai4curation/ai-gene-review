# Manual literature synthesis for Leishmania donovani Q01441/D2

Automated Perplexity-lite deep research was unavailable in the frozen runtime:
the wrapper reported `Provider 'perplexity' not available. Available:
claude_code`. This file records manual synthesis of the cached primary
publication and local family evidence for Q01441.

## Identity and family

- Langford et al. cloned two Leishmania donovani transporter-family genes by
  PCR. One was D2, corresponding to UniProtKB:Q01441: "One of these
  transporters, designated D2, is similar in sequence and overall structural
  features to a previously cloned Leishmania transporter Pro-1." [PMID:1435876]
- The same abstract reports that "Both D2 and Pro-1 are developmentally
  regulated genes which are expressed primarily in the insect stage of the
  parasite life cycle." [PMID:1435876]
- The reviewed Q01441 record curates D2 as a cell-membrane, multipass major
  facilitator superfamily sugar-family transporter in PANTHER PTHR23503:SF8.
  It has no formal gene name in the record, although the entry name is
  `GTR2_LEIDO`.

## Annotation implications

- The seeded `GO:0015149` hexose transmembrane transporter activity and
  `GO:0008645` hexose transmembrane transport rows are plausible for the core
  function because Q01441 is a plasma-membrane MFS sugar porter in the
  GLUT-like PTHR23503 family.
- The seeded `GO:0022857` transmembrane transporter activity and `GO:0055085`
  transmembrane transport rows are correct but too broad beside the accepted
  hexose-transporter rows.
- The seeded `GO:0015749` monosaccharide transmembrane transport row is correct
  but too broad because the same PANTHER prediction supports hexose
  transmembrane transport.
- The seeded `GO:0016020` membrane row is correct but too broad because the
  reviewed Swiss-Prot record supports `GO:0005886` plasma membrane.
- No candidate PAINT request is recorded for this review. PTHR23503 has no
  cached PAINT TSV, and `just paint-losses LEIDO Q01441` reported that Q01441
  is not a leaf of the local PTHR23503 tree and found no IRD or IKR loss on the
  gene's lineage.

## Targeted literature search

- Local repository searches with `git grep` for `Q01441`, `GTR2_LEIDO`,
  `Membrane transporter D2`, and `LmGT4` found no paper in `publications/`
  with direct L. donovani D2/Q01441 substrate-uptake data beyond the cached
  1992 cloning abstract.
- Public searches for `Leishmania donovani D2 glucose transporter`,
  `Leishmania Pro-1 D2 glucose transporter`, and `Leishmania functional
  expression glucose transporter isoforms` found related Leishmania
  transporter literature, but no paper assaying L. donovani D2/Q01441 itself
  and no paper establishing a one-to-one experimentally assayed ortholog for
  Q01441.
