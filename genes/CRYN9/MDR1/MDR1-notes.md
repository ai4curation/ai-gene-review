# MDR1 notes

## Scope

- Current record: UniProt `J9VF33`, FungiDB `CNAG_00796`, Cryptococcus
  neoformans H99.
- MDR1 was reviewed as a Cryptococcus efflux-pump gene tied to azole and
  rhodamine resistance.
- The current GOA record contains no PAINT/IBA rows for CRYN9. The suspicious
  mitochondrial annotations are TreeGrafter IEAs from PTHR43394, not reviewed
  PAINT IBA assertions, and were checked against the local PAINT snapshot
  before being removed.

## Evidence read

- `PMID:25630649` is abstract-only in the local cache. The abstract directly
  states that C. neoformans MDR1 cDNA expression in S. cerevisiae increased
  azole MICs, reduced intracellular tritiated fluconazole, and made
  ATP-dependent fluconazole transport detectable in post-Golgi vesicles.
- UniProt curates `PMID:25630649` as experimental support for Mdr1
  cell-membrane localization; that stable record was used rather than an
  uncached full-text localization detail.
- `PMID:29378705` is also abstract-only locally. Its abstract is enough to show
  that MDR1 deletion alone did not change fluconazole susceptibility under the
  tested H99/R265 conditions, that deleting MDR1 together with AFR1 and AFR2
  further increased susceptibility to fluconazole and itraconazole, and that
  rhodamine 6G accumulation increased only in the H99 mdr1 mutant.

## Deep Research

- The focused primary-literature check is recorded in
  `MDR1-deep-research-manual.md`.

## Review Decisions

- Accept the direct and ARBA `GO:0140394` ABC-type azole transporter activity
  rows as the best existing molecular-function term for Mdr1's assayed
  triazole-export activity.
- Add `GO:0008559` ABC-type xenobiotic transporter activity for the combination
  of direct azole transport and the H99 rhodamine 6G accumulation phenotype;
  the current GO `is_a` ancestors of `GO:0140394` ABC-type azole transporter
  activity do not include `GO:0008559`.
- Add `GO:1990961` xenobiotic detoxification by transmembrane export across the
  plasma membrane for the cell-surface export process, while keeping
  `GO:0045117` azole transmembrane transport from the GO-CAM logical
  inference.
- Accept ATP binding, ATP hydrolysis, and generic ABC-type transporter activity
  as mechanistically informative properties of the ABCB fold.
- Mark `GO:0016020` membrane and `GO:0055085` transmembrane transport as
  correct but too general because GOA already carries plasma membrane and azole
  transmembrane transport.
- Remove the TreeGrafter mitochondrial inner-membrane, ABC-type oligopeptide
  transporter, and mitochondrial oligopeptide-export rows because they follow
  fungal Mdl1/Mdl2 peptide-export biology across a divergent PTHR43394 branch.
