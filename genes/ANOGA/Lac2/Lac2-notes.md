# Lac2 manual literature notes

Perplexity deep research failed before producing a provider file in this
checkout, so this note records the manual literature synthesis for the Lac2
review.

## Reviewed sources

- PMID:18675911 cloned and profiled the Anopheles gambiae multicopper oxidase
  gene family. It identifies Lac2 as the MCO2 gene with two splice isoforms:
  "Two alternatively spliced isoforms of MCO2 mRNA were identified." The paper
  places the A and B products in the insect MCO2/Lac2 branch, reports broad
  developmental expression, records Lac2A and Lac2B transcript in larval
  abdominal carcasses, and finds that "MCO2B transcript abundance in ovaries
  increased considerably following a blood meal."
- PMID:22198355 purified recombinant AgMCO2A and AgMCO2B and compared them with
  Tribolium castaneum Lac2A and Lac2B. The main result for GO is direct
  laccase/diphenol oxidoreductase activity: "These results support the
  hypothesis that dopamine, NADA and NBAD are endogenous substrates for both
  isoforms of laccase-2." Catechol and hydroquinone were in vitro probe
  diphenols, and the authors specifically argue against L-DOPA as a major Lac2
  substrate: "Taken together, the results suggest that dopa is not a significant
  natural substrate of laccase-2."

## Annotation interpretation

- The two direct FlyBase rows were seeded as `GO:0004097 catechol oxidase
  activity` and `GO:0004503 tyrosinase activity`, but the paper supports a
  laccase reaction, not EC 1.10.3.1 catechol oxidase or tyrosinase conversion of
  tyrosine to dopaquinone. Both rows are best generalized to `GO:0016682
  oxidoreductase activity, acting on diphenols and related substances as donors,
  oxygen as acceptor`.
- `GO:0005507 copper ion binding` is appropriate for a three-domain
  multicopper oxidase with the InterPro copper-oxidase signatures.
- The PTHR11709 family review explains why `GO:0016491 oxidoreductase activity`
  is the safe family-wide mapping for a mixed multicopper-oxidase family that
  also contains ferroxidases, but Anopheles Lac2 has direct evidence for the
  more specific laccase/diphenol oxidoreductase activity.

## UniProt localization check

UniProt currently predicts `CC:SUBCELLULAR LOCATION` as `Membrane;
Single-pass membrane protein` from the FT `TRANSMEM` 707..727 feature. That
segment sits wholly inside the 580..729 plastocyanin-like 3 domain and
overlaps copper-binding residues 712, 713, 714, and 718, which UniProt itself
labels as type-1 and type-3 copper-site ligands. A transmembrane helix there
would embed the Lac2 catalytic copper centre in the bilayer, so the feature is
probably a hydrophobic-region false positive. The 1..24 signal peptide and the
PMID:18675911 sequence analysis, which called the non-MCO4 Anopheles MCOs
likely secreted proteins, better fit the enzyme.

## PAINT gap

The VectorBase candidate list reports Q58IU3 as a reviewed Anopheles entry with
a PANTHER family but no IBA. PTHR11709 has root PAINT for `GO:0016491
oxidoreductase activity`, while the existing family review notes that PAINT does
not propagate the laccase MF term anywhere in the local snapshot. A candidate
PAINT request should ask why Q58IU3 gets no terminal root oxidoreductase IBA and
whether the insect Lac2 branch should get a `GO:0016682` laccase/diphenol
oxidoreductase node.
