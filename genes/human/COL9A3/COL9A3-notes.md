# COL9A3 evidence notes

COL9A3 encodes the 684-residue alpha3(IX) precursor. The official record supplies one displayed sequence and no alternative-product description, and the seeded review has no alternative-products field. Signal/chain features and sequence identity were checked directly. Disease-associated truncations or engineered deletion constructs are not additional natural products.

## Structural and assembly evidence

PMID:8660302 analyzes human fetal articular cartilage. The actual purification, peptide sequencing, Results and Figures 4–5 identify alpha3 COL2 connections to type II N- and C-telopeptides and alpha3 NC1. These same-chain intermolecular links are genuine, while the native material remains a network of heterotrimeric collagen IX rather than a purified autonomous alpha3 dimer. PMID:17880280 independently reports alpha3-only full-length material mainly as monomers/dimers after expression in insect cells. The engineered long deletion constructs behave differently from full chains, and short constructs do not demonstrate the same trimerization competence. These limits favor a non-core homodimerization judgment alongside the main heterotrimeric structural activity.

PMID:27897211 directly resolves three distinct IX assembly-domain chains, attached to engineered type I collagen host–guest sequences. It establishes an alpha3-containing assembly/stagger interface, not the structure of intact collagen IX. The paper calls the domain NC2; its sequence overlaps a differently labelled current UniProt region. Preserve both source descriptions and resolve the nomenclature explicitly before treating labels as equivalent coordinates. PMID:8586434's complete authentic abstract establishes human alpha3 peptide sequencing, cloning and the heterotrimer composition; its original full text remains unavailable after bounded publisher/API recovery attempts.

A single integrated structural core links type IX trimer membership, extracellular matrix residence and matrix organization. Native cross-links and assembly interfaces supply a physical participation premise. Processing by hydroxylases, chaperones or cross-linking enzymes is not assigned as an enzymatic activity of alpha3. Alpha1 NC4 heparin, COMP and complement experiments are not transferred to the short alpha3 N-terminal region. No NEW annotation is proposed from another chain's activity or from the uncurated interaction inventory.

## Locations and inherited assertions

The nine Reactome records were read as distinct events, with complete typed paths to Q14050. Their extracellular assertions cover secretion, type II-fibril association, NCAM1, PDGF and separate integrin ligand contexts. The fibril-cross-link event supports a specific matrix-location replacement; broad extracellular location remains appropriate for other source states. ER-lumen rows describe precursor assembly or secretion input and remain non-core. Participant membership does not establish every isolated-chain ligand interface, and a generic C-terminal-propeptide event narrative does not supersede the original type IX domain experiments.

The basement-membrane IBA remains undecided. Its exact term describes a specialized tissue layer. Both recorded mouse donors have genuine experimental same-term annotations, but the historical PAINT placement and a target-specific alpha3 basement-membrane premise were not reconstructed. Vitreous matrix or proximity to a basement membrane is not enough to resolve that location; neither is it evidence of absence. The target appearing in its own type-IX IBA evidence is expected. Donor count and missing current same-term records are not used as measures of historical placement quality. Current donor identities and literal records are separated from historical PTN uncertainty.

## Human proteomic evidence

PMID:25037231 uses serial extraction of human colorectal tissues and liver material, followed by digestion and LC-MS/MS. The original supplementary workbook identifies COL9A3/Q14050 at row 128 in both the complete-data and matrisome sheets, with 14 total unique peptides. This supports ECM detection. The structural RCA classification is consistent with independent collagen biology, but the study is not a tensile-force test and does not establish a causal tumor phenotype for COL9A3.

## Access and reproducibility

The source-evidence index gives exact publication identifiers, public original-source links, selected paragraph or indexed-line locators, source hashes, literal target-table rows, donor records and Reactome edge paths. The human-cartilage and recombinant-assembly full sources were recovered as indexed author-upload/postprint text; the normal abstract caches remain unchanged. No PDF/pixel read is claimed for these articles. Source access is assessed per reference rather than inferred solely from an abstract-only cache flag.


## PAINT placement and collagen structural scope — 2026-10-12

The actual current PANTHER19 PTHR24023 tree places PTN001166351 at Metazoa-Choanoflagellida, above COL9A3, type-IV chains and other collagen branches. The sequence at the COL9A3 leaf PTN002552596 exactly matches the official 684-residue sequence after removing alignment gaps. The repository IBD slice supplies the dated GO:0030020 assertion and its two extant seeds; it is not itself a topology. WBGene00002280 is let-2/P17140 in the recovered identity record, not emb-9. Donor class does not restrict the ancestral node to collagen IV. The current [GO:0030020 definition and comment](https://www.ebi.ac.uk/QuickGO/term/GO:0030020) permit extracellular-matrix collagen proteins; native alpha3 matrix links and assembly interfaces support retaining the integrated structural core without claiming isolated-chain mechanical testing.

The same target path confirms the current type-IX and matrix-organization source nodes. Current node placement is now inspected, superseding the earlier generic statement that it was uninspected. This does not recreate the historical curator session. In particular, the basement-membrane node is on the target path but its target-specific location premise remains unresolved. Raw-response URLs, hashes, exact IBD rows and a compact topology projection are in the source-evidence index; API GO-slim strings are not substituted for original GOA assertions.

## Public primary anchors — 2026-10-12

[PMID:8660302, original Figure4 caption, indexed lines662–664](https://www.researchgate.net/publication/14540876): “α 3(IX)COL2 was linked to an α 1(II) N-telopeptide, α 3(IX)NC1 or an α 1(II) C-telopeptide”. The caption concerns sequenced native human-cartilage cross-links, not a purified alpha3-only dimer. Results and Figure5 independently provide the chain and network context.

[PMID:17880280, accepted postprint Results, indexed lines625–626](https://www.researchgate.net/publication/5963382): “both full length and NC4-NC2 chains were found mainly as monomeric and dimeric molecules”. The surrounding Results592–641 describe individual chains expressed with prolyl 4-hydroxylase in insect cells, distinguish alpha3 from the small full-length alpha1 homotrimer fraction, and distinguish the coexpressed heterotrimer from deletion constructs. The published self-association interpretation does not imply a native autonomous alpha3 complex.

These anchors preserve the original indexed text with only whitespace normalization. They are external full-text excerpts, not additions to the unchanged abstract caches or fabricated cache-verifiable supporting_text. The abstract-only PMID8586434 remains an access-limited composition source; that separate limitation does not erase the verified external sections above.

## GO:0042803 literature_support left deliberately open — 2026-11-27

The PR review round found that the two `supporting_text` quotes attached to the `GO:0042803`
protein homodimerization row did not support same-chain association, and it was right on both:

- `PMID:8660302` abstract says type IX collagen "is covalently cross-linked to type II collagen
  and to other molecules of type IX collagen" — IX–IX, with no chain identity. The
  alpha3(IX)COL2 → alpha3(IX)NC1 link the annotation's `reason` relies on is a Figure 4 result,
  and the cache is `full_text_available: false`.
- `PMID:17880280` abstract says chains "can associate in the absence of COL1 and NC1 domains to
  form a triple helix, but the COL2-NC2 region alone is not sufficient for trimerization" — that
  is heterotrimer assembly, close to the opposite of a dimer. The monomeric/dimeric observation
  is a Results sentence, likewise outside the abstract cache.

Both quotes were therefore removed and the two `supported_by` entries reduced to bare
`reference_id`s, leaving the row's `literature_support` gap **open on purpose**. The real
evidence for same-chain association is the external postprint text recorded under "Public primary
anchors — 2026-10-12" above; it is not cache-verifiable, and inventing a cache-verifiable quote
to close a compliance metric would assert something the cached sources do not say. The annotation
action (`KEEP_AS_NON_CORE`), the term and the `reason` are unchanged: only the two quotes the
compliance pass added, and the `summary` that restated them, were touched.

## All seven GO:0005576 rows settled on TOO_GENERAL — 2026-12-11

The review round of 2026-11-28 left one determinate item, and this is how it was closed.

The seven `GO:0005576` extracellular region rows are all Reactome `TAS` and all true: the
secretion event (`R-HSA-2089971`) ends with collagen IX outside the cell, the cross-linking event
(`R-HSA-2213210`) puts it on type II fibril surfaces, and the five ligand events place it in the
extracellular compartment as an integrin, NCAM1 or PDGF partner. None of that is in dispute, and
`TOO_GENERAL` does not dispute it — it judges the term.

What makes the term uninformative here is that `GO:0031012` extracellular matrix is `ACCEPT`ed on
its own `HDA` row (`PMID:25037231`, ECM-enriched fractions of human tissue) and is a strict
descendant of `GO:0005576` (`GO:0031012` → `GO:0030312` → … → `GO:0005576`, checked against the GO
sqlite snapshot). The specific term is therefore already asserted on evidence that establishes it
directly, and it entails every one of the seven general rows.

Two things that look like alternatives are not:

- **`MODIFY` on all seven fails the maintainer ruling.** `MODIFY` needs this row's own evidence to
  support the deeper term. Six of the seven rest on Reactome ligand or secretion events that place
  the protein in the extracellular compartment without placing it in the matrix, so their evidence
  stops at the general term.
- **`review.consistency_exception` would not have allowed a mixed set.** The warning comes from the
  legacy same-term check in `validator.py`, which never reads that field; `consistency_exception` is
  handled only by the rules-table checker in `action_consistency.py`. Because the legacy check fires
  on any action mix across rows sharing a term, six `TOO_GENERAL` plus one `MODIFY` still warned.
  All seven `TOO_GENERAL` is the only coherent clean state.

The `R-HSA-2213210` row's earlier `reason` argued that a Reactome event's scope could narrow the
location, and its `proposed_replacement_terms` entry has been dropped with that argument: a
`located_in` row asserts where the gene product is, not what one event modelled.
