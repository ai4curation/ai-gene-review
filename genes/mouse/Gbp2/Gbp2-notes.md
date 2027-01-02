# Mouse Gbp2 (Q9Z0E6) review notes

Reviewed 2026-12-23 in the inflammasome/pyroptosis batch, alongside mouse Gbp5 and Gm12250/Irgb10, which appear with
it in the GO-CAM model `63a86a8600001865` ("Irgb10/Gm12250 mediates disruption of the pathogen membrane, liberating
ligands that are detected by inflammasomes"). No provider deep-research file existed. PANTHER is unreachable: no
`Gbp2-phylo.yaml`, no node placement asserted, and no IBA row overruled (all six IBA rows are ACCEPTed or kept).
The completed human reviews `genes/human/GBP1` and `genes/human/GBP5` at HEAD were read, because they are the donors
behind half of this gene's rows.

## Mechanism (what the verdicts are built on)

1. **Vacuole lysis.** [source: PMID:24739961 "guanylate-binding proteins are recruited to intracellular bacterial pathogens and are necessary to induce the lysis of the pathogen-containing vacuole"]; for Toxoplasma this was seen directly
   [source: PMID:31964735 "mGBP2 mediates disruption of the parasitophorous vacuole membrane (PVM) and directly assaults the plasma membrane of the parasite"].
2. **Coating cytosolic bacteria and recruiting Irgb10.** [source: PMID:27693356 "IRGB10 directly targeted Gram-negative bacteria decorated by GBPs"]; UniProt names Gm12250/Irgb10 explicitly.
3. **Ligand liberation -> sensors.** [source: PMID:25774716 "GBPs promote bacteriolysis in the cytosol and the exposure of bacterial DNA to cytosolic innate immune sensors"]; caspase-11 side: [PMID:24715728]. Gene-specific AIM2 evidence:
   [source: PMID:25774715 "GBP2 and GBP5 play a non-redundant role in the activation of the AIM2 inflammasome"].
4. **Pseudomonas:** Gbp2-/- BMDMs show reduced caspase-1 cleavage and IL-1beta/IL-18 release [PMID:30062052].

## The orthology-transfer problem (half the rows)

48 of the 97 rows are MGI automated transfers (GO_REF:0000119) from human **GBP1** (P32455), GBP2 (P32456) or GBP3
(Q9H0R5). Two systematic issues, recorded in the row reasons and in a `propagation_review` on the five rows that
needed one, rather than as source defects (MGI is unreachable here, so donor rows could not be inspected directly):

- The mouse GBPs are a **lineage-specific expansion**: human GBP1 is a paralog of this gene, not a 1:1 ortholog.
- Six GBP1-derived rows (enzyme binding, cytokine binding, Hsp90 binding, spectrin binding, actin binding, actin
  cytoskeleton) all come from **one affinity-purification interactome study of GBP1 in T lymphocytes**. The human
  GBP1 review marks three of them over-annotated and keeps three non-core; this review mirrors that.

**GO:0004382 GDP phosphatase activity** is the clearest case: transferred from human GBP1, but hGBP2 - the closer
relative - makes GDP, not GMP [source: PMID:8706832 "although GDP rather than GMP was the major reaction product"], and
"Both hGBP1 and hGBP2 failed to hydrolyze GDP"; the mouse record itself says "the major reaction product is GDP".
MARK_AS_OVER_ANNOTATED, not REMOVE - the donor biochemistry is real.

**GO:0003925 G protein activity** -> MODIFY to GO:0003924, the same correction the human GBP1 review makes: GBPs are
dynamin-superfamily mechanochemical GTPases with their own arginine finger, not GAP-regulated signalling G proteins.

## Other calls

- **UNDECIDED (1):** GO:0044406 adhesion of symbiont to host (IDA, PMID:18025219). The cached entry is abstract-only
  and reports induction and association with intracellular Toxoplasma, not an adhesion assay; adhesion also precedes
  the steps this protein acts on. Not judged - the curator read the full text.
- **TOO_GENERAL (9):** cytoplasm (x5 - cytosol, cytoplasmic vesicle membrane, symbiont-containing vacuole membrane
  and symbiont cell surface are all asserted with entailing qualifiers, and every cytoplasm row is a propagation so
  none is a MODIFY), vesicle membrane, molecular function inhibitor activity, regulation of defense response.
- **Golgi rows stay KEEP_AS_NON_CORE**, not TOO_GENERAL or MODIFY: `GO:0005794` is a root organelle term under the
  organelle policy, and the claim is by similarity to human GBP2 (the GBP2-GBP5 dimer pool).
- **Furin/antiviral rows** (GO:0004866, GO:0140374) are kept non-core: specific and real in the human donor, no mouse
  assay, and not what this gene is characterised for.

## Validation

`just validate mouse Gbp2` passes; `quote_check`: 409 quotes verified, 0 not found.
