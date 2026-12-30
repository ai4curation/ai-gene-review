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

## Outstanding ask to Reactome: repoint R-HSA-2213210's location row — 2026-11-30

The weekly compliance pass unified all seven `GO:0005576` extracellular region rows as
`TOO_GENERAL`, because `GO:0031012` extracellular matrix is already annotated to COL9A3 on HDA
evidence, is accepted in this review, and entails extracellular region. Six of those rows stop at
secretion or at membership in a multi-collagen ligand set, so they could not honestly be `MODIFY`.

One row loses something by the unification, and the ask is recorded here so it survives the action
change. `Reactome:R-HSA-2213210` ("Collagen IX is cross-linked to the surface of collagen type II
fibrils") *does* resolve the compartment on its own evidence — the cached event states that
"Collagen IX cross-linked to the surface of collagen type II fibrils is thought to both regulate
fibril diameter and stabilize interfibrillar connections", and the human cross-link paper
[source: PMID:8660302 "in human cartilage, type IX collagen is covalently cross-linked to type II collagen and to other molecules of type IX collagen"] independently places alpha3(IX)-containing molecules
in the fibrillar matrix. That is the condition the 2026-11-14 maintainer ruling sets for `MODIFY`.

**Request to Reactome / GOA:** the `located_in GO:0005576` row derived from R-HSA-2213210 should be
repointed to `GO:0031012` extracellular matrix. This is specific to that event; the secretion,
NCAM1, PDGF and integrin-ligand events are correctly scoped at extracellular region and need no
change.
