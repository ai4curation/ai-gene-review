# Penthalaris notes

## 2026-12-06 de novo review

- Fetched the reviewed I. scapularis UniProtKB entry `Q8MVC4` as
  `Penthalaris` with `just fetch-gene IXOSC Q8MVC4 --alias Penthalaris`. The
  current GOA seed has two IEA rows: `GO:0004867` serine-type endopeptidase
  inhibitor activity from a combined InterPro/PANTHER mapping and `GO:0005576`
  extracellular region from UniProtKB-SubCell.

- `fetch-gene` detected PANTHER family `PTHR10083`, the Kunitz-type serine
  protease inhibitor family, but the Q8MVC4 GOA file has no IBA rows. The
  broad InterPro/PANTHER IEA is correct for Penthalaris, and a future PAINT
  check could ask whether a constrained PTHR10083 node should propagate
  `GO:0004867` to this tick anticoagulant branch.

- Perplexity-lite deep research failed in this runtime because the wrapper
  reported `Provider 'perplexity' not available. Available: claude_code`. This
  review therefore used the Q8MVC4 Swiss-Prot entry and the cached
  Francischetti et al. abstract manually.

- Francischetti et al. expressed recombinant Penthalaris in insect cells and
  showed potent inhibition of host tissue factor/FVIIa-driven factor X
  activation, dependence on factor X or factor Xa as a scaffold, and blockade
  of cell-surface factor Xa generation in one tissue-factor setting. This
  directly supports anti-hemostatic activity. Because sibling reviews recorded
  Vertebrata constraints on platelet-aggregation terms, while this review did
  not check whether the blood-coagulation regulation terms carry the same
  constraint, this review uses the broader taxon-compatible `GO:1900047`
  negative regulation of hemostasis term used by GOA and local VectorBase
  reviews for arthropod salivary anti-hemostatics.

- I did not also add `GO:0035821` modulation of process of another organism:
  `GO:1900047` already captures the direct host hemostasis process, and the
  inter-organism fallback can wait for GO consensus on how to handle vector
  salivary anticoagulants.

- I kept `GO:0004867` serine-type endopeptidase inhibitor activity rather than
  proposing a more specific existing molecular-function term. Penthalaris binds
  the factor X/factor Xa exosite and indirectly inhibits the FVIIa/tissue factor
  serine protease complex; it does not inhibit the amidolytic activity of
  factor Xa, thrombin, trypsin or elastase.

## 2026-12-15 — Tick and host process attribution

The proposed IDA row and the core function now use GO:0035821, modulation
of process of another organism. Penthalaris comes from the tick's salivary
gland and suppresses factor X activation in the host coagulation pathway.
The paper measured factor Xa generation and describes a role in successful
blood feeding as a hypothesis. [Francischetti et al., 2004](https://pubmed.ncbi.nlm.nih.gov/15116248/)

GO:1900047 describes the reduction in hemostasis. GO:0035821 places the
regulated process in another organism, in this case the vertebrate host.
The Penthalaris connection in the Ixodes module records the specific host
reaction and the direction of regulation. On 2026-12-15, QuickGO listed a
Vertebrata-only constraint for GO:2000264,
negative regulation of blood coagulation, extrinsic pathway.
[Ixodes module](../../../modules/ixodes_salivary_tissue_factor_pathway_inhibition.yaml)
and [QuickGO constraint record](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:2000264/constraints).
