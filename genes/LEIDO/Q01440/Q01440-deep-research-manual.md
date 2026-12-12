# Manual literature synthesis for Leishmania donovani Q01440/D1/MIT

Automated Falcon and Perplexity-lite deep research were unavailable in this
runtime, so this file records manual synthesis of the primary literature cached
for Q01440.

## Identity and family

- Langford et al. cloned two Leishmania donovani transporter-family genes by
  PCR. The D1 transporter corresponds to UniProtKB:Q01440 and was distinct from
  the D2 and Pro-1 transporters: "In contrast, the second novel transporter,
  D1, is structurally quite different from either D2 or Pro-1, and its
  expression is not regulated during the parasite life cycle."
  [PMID:1435876]
- The Q01440 Swiss-Prot record curates D1 as a cell-membrane, multipass major
  facilitator superfamily protein in PANTHER PTHR48020:SF12. It has no formal
  gene name in the record, although the entry name is `GTR1_LEIDO`.

## Direct molecular activity

- Drew et al. functionally expressed the D1/MIT transporter in Xenopus laevis
  oocytes and directly characterized it as a sodium-independent,
  proton-gradient-driven myo-inositol symporter: "Two-electrode voltage clamp
  experiments demonstrate that this protein is a sodium-independent
  electrogenic symporter that appears to utilize a proton gradient to
  concentrate myo-inositol within the cell." [PMID:7565702]
- The same abstract reports direct parasite plasma-membrane localization:
  "Immunolocalization experiments with a transporter-specific polyclonal
  antibody reveal the presence of this protein in the parasite plasma
  membrane." [PMID:7565702]
- Seyfang et al. used oocyte expression plus Leishmania transfectants to show
  that D1/MIT transmembrane residues Asp19 and Glu121 are functionally
  important: "Two of these residues, Asp19 (TM1) and Glu121 (TM4), appeared to
  be critical for transport function of MIT, with a reduction of inositol
  transport to about 2% of wild-type activity when mutated to the uncharged
  amides D19N or E121Q and 20% (D19E) or 4% (E121D) of wild-type activity for
  the conservative mutations that retained the charge." [PMID:9305873]

## Annotation implications

- The seeded `GO:0022857` transmembrane transporter activity row is correct but
  too broad once the directly assayed `GO:0005366` myo-inositol:proton
  symporter activity is added.
- `GO:0055085` transmembrane transport is correct but broad; the Drew and
  Seyfang studies support the narrower `GO:1904679` myo-inositol import across
  plasma membrane for D1/MIT.
- `GO:0016020` membrane is correct but too broad because the same cached
  primary work and Swiss-Prot curation support `GO:0005886` plasma membrane.
- The Q01440 Swiss-Prot record is stale for the experimentally characterized
  D1/MIT transporter: it lacks a `CC:FUNCTION`, uses the generic RecName
  "Membrane transporter D1", keeps `PE   3: Inferred from homology;`, cites
  only the 1992 cloning paper, and supports cell-membrane localization with a
  non-experimental Langford citation even though Drew et al. directly localized
  the protein by immunostaining.
- Candidate IBA scope query, not an asserted PAINT defect: Q01440 receives
  PANTHER-backed GO_REF:0000120 rows through PTN000628367 in PTHR48020, but
  Leishmania donovani has no GO-Central IBA rows because LEIDO is absent from
  the PAINT reference-taxon set.
