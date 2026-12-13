2026-12-08: Seeded ARP-1 with `just fetch-gene LEIDO ARP-1`. GOA contained
six InterPro2GO rows and no GO-Central IBA rows. `just fetch-gene-pmids LEIDO
ARP-1` found no GOA-cited PMIDs, so PMID:8408038 and PMID:16177384 were found
manually and cached as ortholog/direct-species context. `just
deep-research-falcon LEIDO ARP-1 --fallback perplexity-lite` could not run
because the frozen runtime had only the `claude_code` provider, so the review
uses `ARP-1-deep-research-manual.md`.

2026-12-08: Reviewed all six seeded annotations. ARP-1 is a eukaryotic
ribosomal P2 acidic-stalk protein assigned by InterPro to IPR001859,
IPR027534 and the P2-specific IPR044076; the L. infantum LiP ortholog was
cloned in PMID:8408038 and described as a eukaryotic P2-group protein. Kept
structural constituent of ribosome, cytosolic large ribosomal subunit and
cytoplasmic translational elongation as core rows, and refined the generic
ribosome, translation and translational elongation rows to those specific
terms.

2026-12-08: Checked PANTHER family PTHR21141 with `just fetch-panther-paint
PTHR21141`. The current PAINT snapshot resolved 496 nodes but had no
node-level annotations, so there is no PTHR21141 IBD that should have produced
a missing L. donovani IBA row.
