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

## Direct hexose-transport evidence

- PubMed exact-title search for `Functional expression and subcellular
  localization of a high-Km hexose transporter from Leishmania donovani`
  returned PMID:7547915, the Langford et al. 1995 Biochemistry paper flagged
  by the AI re-review. Its abstract reports Xenopus oocyte functional
  expression of an L. donovani hexose transporter that uses glucose, fructose
  and mannose, high-Km 2-deoxy-D-glucose uptake, and plasma-membrane
  immunolocalization in parasites.
- The broad PubMed query `Landfear[au] AND Leishmania AND (hexose OR glucose)
  AND transport* AND 1993:2000[pdat]` returned PMID:7547915 among nine hits.
  It also returned PMID:7565702, which is the L. donovani D1/MIT
  myo-inositol/H+ symporter paper and does not describe Q01441.
- Feng et al. later reviewed that the candidate L. donovani D2 permease was
  renamed LdGT4 and that it functions as a low-affinity hexose transporter in
  Xenopus oocytes, tying the 1995 high-Km L. donovani assay paper to the D2
  transporter cloned in 1992.
- Local repository searches with `git grep` for `Q01441`, `GTR2_LEIDO`,
  `LdGT4`, `LdBPK_330310.1`, `LdCL_330008000`, and `LDHU3_33.0380` found no
  additional species-specific D2/LdGT4 uptake paper in `publications/` beyond
  PMID:7547915 and the cached 1992 cloning abstract.

## Annotation implications

- The seeded `GO:0015149` hexose transmembrane transporter activity and
  `GO:0008645` hexose transmembrane transport rows match the L. donovani D2
  high-Km glucose, fructose and mannose uptake activity assayed in Xenopus
  oocytes.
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
