# SPC25 curation notes

## Scope

- Reviewed `Q9NFA0` / `PF3D7_0320700`, UniProt mnemonic `SPCS2_PLAF7`.
- `just fetch-gene PLAF7 SPC25` seeded 10 GOA rows and cached
  `PMID:18054093`.
- `PMID:30127496` was not already cached and was fetched once with
  `just fetch-pmid 30127496`.
- `just paint-losses PLAF7 SPC25` reported no PANTHER family in
  `SPC25-uniprot.txt`, so there are no current PAINT nodes or IBA losses to
  review for Q9NFA0. PANTHER already has a SPCS2-family entry, `PTHR13085`
  "MICROSOMAL SIGNAL PEPTIDASE 25 KDA SUBUNIT", which contains human SPCS2; the
  PAINT follow-up is to classify this apicomplexan SPCS2-family protein in that
  existing PANTHER family rather than to create a new family.
- `just mod-description-deep-research PLAF7 SPC25` skipped because `PLAF7` has
  no configured MOD provider.
- `just deep-research-falcon PLAF7 SPC25 --fallback perplexity-lite` failed:
  Falcon was not available in the local deep-research wrapper and the
  Perplexity fallback provider was also unavailable. I therefore used the
  cached primary publication abstracts and the UniProtKB record directly.

## Evidence synthesis

The 2008 GeneDB rows on SPC25 cite Tuteja et al. `PMID:18054093`, but the
abstract identifies the assayed protein as the catalytic signal-peptidase
subunit PfSP21: "Here we report characterization of the catalytic subunit of
signal peptidase complex (SPC) from P. falciparum." The same abstract says
PfSP21 cleaved a peptide substrate and localized to the ER, so it explains the
old endopeptidase, ER, SPC, protein-transport and protein-maturation rows, but
not as direct evidence on PF3D7_0320700 / PfSPC25.

A QuickGO reference-level query for `PMID:18054093` and taxon `36329` returned
eight current rows: the five old 20090724 GeneDB rows on Q9NFA0/SPC25, plus
three rows on Q8IE14/SEC11, including GeneDB's ER location and UniProt's signal
peptidase activity and ER membrane annotations. The likely correct locus for
the catalytic PfSP21 claim is current `PF3D7_1331300` / Q8IE14
SEC11/SPC21. The `GO:0004175` endopeptidase claim is therefore recorded as a
probable wrong-gene-product query, while the four non-catalytic component,
location and process claims on SPC25 are retained and recorded as
wrong-reference queries.

Marapana et al. `PMID:30127496` is abstract-only in the cache but directly
names PfSPC25 as a component of the PfSec61/PfSPC25/PMV/PfSec62 interactome
for PEXEL effector import into the ER. UniProt's curated Q9NFA0 comments then
summarize the full paper's findings: PfSPC25 is an ER membrane subunit of the
classical SPC, interacts with PMV, partially colocalizes with PMV and
SEC11/SPC21 in the ER, and is needed for efficient PEXEL protein export.

The UniProt EXP GOA row for `GO:0005789` cites Hall et al. `PMID:12368867`.
That record is also abstract-only here and the abstract is a chromosome
sequence and annotation summary, so the ER membrane location is kept on the
combined evidence but queried as a UniProt citation to check.
