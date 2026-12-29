# O00874 / DPOLA notes

## 2026-12-07

- `just fetch-gene LEIDO O00874` seeded 14 GOA rows under
  `genes/LEIDO/O00874/`. The Swiss-Prot record has no `GN` gene-name line, so
  this review uses the UniProt accession as its repo gene symbol and describes
  the named protein as the L. donovani DNA polymerase alpha catalytic subunit.
- `just deep-research-falcon LEIDO O00874 --fallback perplexity-lite` failed in
  this checkout: the local deep-research wrapper reported only `claude_code` as
  an available provider, the Falcon provider was unavailable, and the
  perplexity-lite fallback also exited unavailable. I recorded a fallback
  synthesis in `O00874-deep-research-manual.md`.
- `just fetch-gene-pmids LEIDO O00874` found no PMIDs in the seed review.
  PMID:9168968 from the UniProt record was fetched separately and cached as an
  abstract-only record.
- The only L. donovani-specific publication found so far is Luton and Johnson
  1997 (PMID:9168968), which cloned the gene, reported a 4,020-bp coding region
  encoding a 1,339-aa DNA polymerase alpha catalytic subunit, and found
  conserved substrate-binding residues by sequence comparison with human and
  yeast enzymes. The paper does not directly assay the recombinant L. donovani
  polymerase or the native alpha-primase complex, so the GOA rows are kept by
  conserved family inference rather than direct L. donovani biochemistry.
- Candidate IBA scope query, not an asserted PAINT/GOA defect: O00874 receives
  PANTHER/TreeGrafter-derived `GO_REF:0000118` rows from PTN000035405 for
  chromatin binding, DNA replication origin binding, single-stranded DNA
  binding, alpha DNA polymerase:primase complex, leading strand elongation,
  lagging strand elongation and mitotic DNA replication initiation, and
  combined `GO_REF:0000120` also emits DNA-directed DNA polymerase activity and
  DNA biosynthetic process. Because L. donovani is a zero-IBA taxon, the O00874
  GOA seed has no GO-Central IBA rows. Check whether this UniProt accession and
  taxon are in scope for GO-Central IBA export before filing any upstream PAINT
  or GOA request.
- `just fetch-panther-paint PTHR45861 --extra-uniprot O00874` was terminated
  after several minutes of shared PAINT GAF cache warming without producing a
  local `PTHR45861-paint.tsv`. The review therefore cites O00874's own
  Swiss-Prot PANTHER cross-reference and the seeded TreeGrafter node, but does
  not name a PAINT IBD node.

## 2026-12-08

- Followed up on the first AI review by replacing the manual zero-IBA quote on
  `GO:0003682` with the row-local UniProt PANTHER subfamily cross-reference;
  adding the same family support to the origin-binding, alpha-primase-complex
  and mitotic-initiation TreeGrafter rows; demoting single-stranded DNA binding
  to non-core because it is subordinate to DNA-directed DNA polymerase activity;
  and demoting leading- and lagging-strand elongation to non-core because
  alpha-primase contributes short primer-extension tracts rather than the
  processive elongation later carried out by downstream polymerases.
- Tightened the description and nucleotide/nucleic-acid-binding rationales,
  added a reference review for the abstract-only O00874 sequence paper, added a
  biology knowledge gap for direct L. donovani DPOLA enzymology, complex
  assembly and localization, and recorded GO:0006269 DNA replication, synthesis
  of primer as a candidate curation question rather than a de novo row.
