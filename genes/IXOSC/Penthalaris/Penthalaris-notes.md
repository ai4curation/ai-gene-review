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
  directly supports `GO:0030195` negative regulation of blood coagulation.

- I kept `GO:0004867` serine-type endopeptidase inhibitor activity rather than
  proposing a more specific existing molecular-function term. Penthalaris binds
  the factor X/factor Xa exosite and indirectly inhibits the FVIIa/tissue factor
  serine protease complex; it does not inhibit the amidolytic activity of
  factor Xa, thrombin, trypsin or elastase.
