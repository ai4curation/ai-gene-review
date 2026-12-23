# At1g14810 annotation review notes

UniProtQ8VYI4 has no official gene-name field, so the ordered locus At1g14810 is used. Its ARBA-only catalytic/pathway/subunit prose is not evidence. Direct primary PMID11812229 reports purified Arabidopsis ASDH, NADPH oxidation (Km92µM), homodimeric36-kDa subunits and cooperative aspartyl-phosphate dependence (K0.5 37µM, not Km). The exact locus attribution is supported by the independently curated NCBI Gene838046 linkage and full Arabidopsis Book PMID22303247, which explicitly links At1g14810 to Paris et al2002. Publisher full text returned403; the accessible primary abstract establishes these measurements but does not expose a NADH comparison. NAD binding therefore remains unresolved, while NADP binding is supported. Protein dimerization is refined to measured homodimerization. Primary18431481 supplementary S1 row73, S2 row299, S3 row41 and S5 row694 directly detect and assign At1g14810.1 to plastid stroma. The review proposes one NEW HDA chloroplast-stroma annotation based on these independently inspected primary protein detections; no new BP is proposed.

## Evidence access and provenance

Applied review and annotation-reviewer skills; reciprocal scientific consultation with the fungal-panel reviewer confirmed shared precursor participation and cofactor distinctions. Normal gene seeding used the exact UniProt accession. Falcon research and publication fetching were launched in parallel; Falcon returned403 and the actual perplexity-lite fallback returned401 (quota). No provider report was fabricated. Manual primary-source reading, normal publication caching, and reproducible supplemental-table extraction supply the evidence. All original annotation payload fields are preserved. The seeded panel contains no negated rows; this was explicitly checked rather than applying a generic negation rule.

Supplementary localization evidence is in ../TS1/TS1-source-analysis/ (same ARATH parent). PMID18431481 exact locus rows support chloroplast/stromal assignment;28887381 labels TS1 plastid. Supplement endpoints for25293756 and20061580 returned no usable ZIP; no absent-row inference is made.


Live QuickGO GO0004073 label is NADP+-specific, whereas the repository term-validator snapshot expects the older generic label. Seeded annotation IDs/labels remain unchanged; authored core/replacement labels follow the pinned validator, with NADPH specificity explicit in the biochemical description.

Final QA: the CLAUDE.md root-organelle exception explicitly excludes plastids, so supported chloroplast-to-stroma refinements follow the general refinement policy. Original negated-row count is zero. PMID22303247 contains an incorrect HSK locus and a homoserine-dehydrogenase wording slip; primary evidence governs the identities and reactions.


## PR #5569 source-specific corrective review (2026-10-26)

Repaired mangled PMID/GO citation strings and spacing in reviewer prose. Source quotations, original annotations, evidence judgments, and target-specific supplemental source analyses remain unchanged.

Annotation actions are unchanged; revisions clarify evidence or narrative.

All 13 original rows and their non-review payloads were compared against the pre-correction snapshot and remain identical. This update supersedes contradictory earlier review prose; it does not overwrite fetched source files. Focused strict schema, term and source checks and HTML rendering are recorded in the PR follow-up report.

## 2026-10-26 — source-specific PR #5569 follow-up

Corrected three authored NCBI Gene:838046 identifier spacings. No source quotations, protein identity, activity inference or annotation actions changed.


## 2026-12-13 — High-Phylogenetic-Distance IBA Audit (Batch N)

- Generated `At1g14810-phylo.yaml` (`PTHR46278`, LUCA root `PTN000019341`, 99 leaves across 3 subfamilies).
- `At1g14810` (`Q8VYI4`, `PTN008198098`, `PTHR46278:SF2`) sits 19 steps below `PTN000019341` across endosymbiotic horizontal-transfer node `PTN008706295` (path length 1.485), outside the bacterial seed branch `PTN008706303`.
- Added `propagation_review` (`NO_FAILURE_CORE`) and verbatim `PMID:22303247` / `At1g14810-phylo.yaml` quotes on all 3 `IBA` rows:
  - `GO:0004073` (`aspartate-semialdehyde dehydrogenase (NADP+) activity`): 5 bacterial seeds across `SF2` (*M. tuberculosis* `P9WNX5` at 44.2% identity, *V. cholerae* `asd2`/`VC_2107` `P23247` at 44.7% identity) and `SF4` (*E. coli* `P0A9Q9` at 26.9% identity), directly confirmed on recombinant `At1g14810` (`PMID:11812229`, `PMID:22303247`).
  - `GO:0009085` (`L-lysine biosynthetic process`): single bacterial seed `UniProtKB:P9WNX5` (*M. tuberculosis* Asd, 44.2% identity); holds because land plants synthesize L-lysine via the plastid diaminopimelate pathway.
  - `GO:0009090` (`L-homoserine biosynthetic process`): single cross-subfamily bacterial seed `UniProtKB:P0A9Q9` (*E. coli* Asd, 26.9% identity); holds because plastid aspartate 4-semialdehyde directly feeds homoserine dehydrogenases `AK-HSDH1`/`AK-HSDH2`.
