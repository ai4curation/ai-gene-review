# BTF3L4 curation notes

Date: 2026-07-18

## Scope and retrieval record

- Reviewed human BTF3L4, UniProtKB Q96K17, against the fetched UniProt and GOA records, cached primary literature, the existing human BTF3 review, QuickGO term records, and manually inspected BioGRID interaction details.
- Ran `just fetch-gene human BTF3L4` and `just fetch-gene-pmids human BTF3L4` to create the review stub and cache the GOA-supported publications.
- The requested Falcon deep-research run failed with HTTP 402. Its automatic Perplexity-lite fallback also failed with HTTP 401 because no quota was available. No provider-labelled deep-research file was created; the evidence synthesis is recorded in BTF3L4-deep-research-manual.md.

## Protein identity, family, and isoforms

BTF3L4 is a reviewed 158-residue human protein. UniProt names it transcription factor BTF3 homolog 4, places residues 33-98 in a NAC-A/B domain, predicts residues 122-158 to be disordered, and assigns it to the NAC-beta family [source: file:human/BTF3L4/BTF3L4-uniprot.txt "Belongs to the NAC-beta family."] [source: file:human/BTF3L4/BTF3L4-uniprot.txt "NAC-A/B"]. UniProt does not provide a direct function statement or a curated subcellular-location statement for BTF3L4. PAN-GO reports zero evolutionary-model annotations, and Pharos classifies the protein as Tdark [source: file:human/BTF3L4/BTF3L4-uniprot.txt "PAN-GO; Q96K17; 0 GO annotations based on evolutionary models."] [source: file:human/BTF3L4/BTF3L4-uniprot.txt "Pharos; Q96K17; Tdark."].

Three UniProt isoforms are recorded:

- Q96K17-1 is the displayed 158-residue sequence.
- Q96K17-2 lacks residues 1-58, removing the amino terminus and the first 26 residues of the annotated NAC-A/B domain [source: file:human/BTF3L4/BTF3L4-uniprot.txt "Missing (in isoform 2)"].
- Q96K17-3 substitutes residues 57-78 and lacks residues 79-158, disrupting the NAC-A/B domain and deleting the disordered acidic carboxyl terminus [source: file:human/BTF3L4/BTF3L4-uniprot.txt "Missing (in isoform 3)"].

No publication found here establishes isoform-specific function. The structural differences instead motivate direct isoform-resolved interaction tests.

## Direct and convergent interaction evidence

The strongest gene-specific molecular evidence is association with NACA:

- Targeted NACA affinity purification followed by mass spectrometry in HEK293T cells explicitly identified BTF3L4 among proteins recruited to dephosphorylated NACA [source: PMID:30948508 "NACA dephosphorylation was associated with specific recruitment of novel NACA interactants, such as basic transcription factor 3 (BTF3) and its homolog BTF3L4."]
- BioGRID interaction detail for NACA-BTF3L4 was manually inspected on 2026-07-18. It records independent support from BioPlex AP-MS in PMID:33961781, cross-species co-fractionation in PMID:26344197, and tissue XL-MS in PMID:38334954, in addition to PMID:30948508. The methods in the cached papers are consistent with those records [source: PMID:33961781 "Through affinity-purification mass spectrometry, we have created two proteome-scale, cell-line-specific interaction networks."]; [source: PMID:38334954 "cross-linking mass spectrometry (XL-MS) has emerged as a powerful tool for defining endogenous PPIs of cellular networks."]
- The conserved NAC-A/B domain and NAC-beta family assignment provide independent structural-family support for an alpha-beta NAC pairing [source: file:human/BTF3L4/BTF3L4-uniprot.txt "Belongs to the NAC-beta family."].

Taken together, these data support BTF3L4 membership in a NACA-containing nascent polypeptide-associated complex. The evidence is strongest for physical association and complex membership. It does not by itself establish that BTF3L4-containing NAC binds ribosomes or performs the same cotranslational targeting function as canonical BTF3.

## Existing GOA annotations

The fetched GOA contains five rows, grouped into three review records. Every row is GO:0005515 protein binding with IPI evidence:

- PMID:25416956: TXLNA and TXLNB from a large binary-interactome screen [source: PMID:25416956 "a systematic map of ?14,000 high-quality human binary protein-protein interactions"].
- PMID:32296183: TXLNA and SMYD2 from HuRI [source: PMID:32296183 "reference interactome map of human binary protein interactions"].
- PMID:40205054: TXLNA from a U2OS multimodal cell map using AP-MS and imaging [source: PMID:40205054 "Proteins are purified from whole-cell biochemical extracts and their biophysical interactions are determined using AP-MS."].

These interactions are not rejected. TXLNA recurs in three independent studies, and UniProt also lists interactions with TXLNA, TXLNB, and SMYD2 [source: file:human/BTF3L4/BTF3L4-uniprot.txt "Q96K17; P40222: TXLNA"]. However, GO:0005515 conveys only generic binding and none of these screens establishes a partner-specific molecular activity. Each existing annotation is therefore marked MARK_AS_OVER_ANNOTATED rather than REMOVE.

## Biological-process evidence outside the molecular core

- In mouse C3H10T1/2 mesenchymal stem cells, Btf3l4 was identified in a BMP-2-induced chondrogenic proteomics experiment, and the paper reports experimental verification of a role in differentiation [source: PMID:20008835 "the biological roles of BTF3l4 and fibulin-5, two novel chondrogenesis-related proteins identified in the present study, were verified in the context of chondrogenic differentiation."]. Inspection of the available article text showed that Btf3l4 knockdown reduced Alcian blue staining and Col2a1, aggrecan, and Col11a1 expression without reducing Sox9. This supports a conservative human orthology-based proposal for GO:0032332 positive regulation of chondrocyte differentiation with ISS evidence. It is contextual and non-core.
- In human glioma cells, BTF3L4 down-regulation reduced migration, invasion, and proliferation [source: PMID:38320629 "the down-regulation of BTF3L4 protein in the glioma cell line had a detrimental effect on cell migration, invasion, and proliferation."]. A gastric-cancer study independently found that BTF3L4 knockdown reversed proliferation and invasion promoted by MIR194-2HG depletion [source: PMID:39425187 "knockdown of BTF3L4 significantly recovered the promotion effect of MIR194-2HG knockdown on GC cell proliferation and invasion"]. These data support a proposed GO:0008284 positive regulation of cell population proliferation annotation with IMP evidence, but only as a cancer-context phenotype rather than an evolved molecular core.
- Mouse and AML-12 acetaminophen-injury models associated BTF3L4 overexpression with apoptosis, inflammatory responses, reactive oxygen species, and mitochondrial disruption [source: PMID:38426192 "Increased BTF3L4 expression increases the degree of apoptosis, reactive oxygen species generation, and oxidative stress, which induces cell death and liver injury."]. This toxic-injury model does not establish a normal human core function, so no GO proposal was made from it.

## Deliberate boundaries

The canonical human BTF3 protein is a well-established NACA partner with ribosome binding and prevention of inappropriate endoplasmic-reticulum targeting. BTF3L4 is homologous and has a compatible NAC-beta domain, but the BTF3L4-specific papers inspected here do not directly demonstrate ribosome binding, nascent-chain association, cotranslational folding, prevention of ER mistargeting, or direct DNA-binding/transcription-factor activity. Those functions were not transferred to BTF3L4.

Likewise, the CD-CODE nucleolar record and the U2OS cell-map syntaxin-binding assembly were not promoted to core locations or functions. The former is a database localization call without a gene-specific mechanistic paper in this evidence set, and the latter is a data-driven assembly whose specific TXLNA interaction is more safely retained as interaction evidence.

## Final annotation decisions

- Existing GO:0005515 records from PMID:25416956, PMID:32296183, and PMID:40205054: MARK_AS_OVER_ANNOTATED.
- New GO:0005854 nascent polypeptide-associated complex: IPI, supported chiefly by PMID:30948508 and convergent NACA-BTF3L4 interaction datasets.
- New GO:0032332 positive regulation of chondrocyte differentiation: ISS from the mouse Btf3l4 study PMID:20008835; non-core.
- New GO:0008284 positive regulation of cell population proliferation: IMP from human glioma cells in PMID:38320629, corroborated in gastric-cancer cells by PMID:39425187; non-core.
- Core function: alternative NAC-beta partner of NACA in a nascent polypeptide-associated complex. Direct ribosome-associated and cotranslational activities remain unresolved.

## Key experimental priorities

1. Test endogenous reciprocal NACA-BTF3L4 association and co-migration with ribosomes, with BTF3 as a quantitative comparator.
2. Resolve whether isoforms 2 and 3 bind NACA despite disruption of the NAC-A/B domain.
3. Use BTF3 and BTF3L4 single and combined perturbations with nascent-chain and ER-mistargeting reporters to distinguish redundancy from specialization.
4. Determine whether the developmental, cancer, and toxic-injury phenotypes converge on cotranslational proteostasis or reflect a separate NACA-dependent nuclear mechanism.


## Re-review, 2026-12-25

Second pass as part of the PANTHER PTHR10351 family re-review.

### Protein-binding rows: MARK_AS_OVER_ANNOTATED to REMOVE

All three `GO:0005515` rows were `MARK_AS_OVER_ANNOTATED`. The protein-binding policy
excludes that action for this term by name: the problem is absence of functional
information, not a claim exceeding the evidence. Changed to `REMOVE`, with each reason
stating that the TXLNA, TXLNB and SMYD2 interactions are not disputed and remain in
IntAct and in the UniProt interaction block.

### The PAINT IRD that explains BTF3L4's empty GOA

This is the main finding of the re-review and it was not in the first pass.
`just phylo-family PTHR10351` writes `interpro/panther/PTHR10351/PTHR10351-tree-nodes.yaml`,
which shows two PAINT nodes:

- `PTN000039173`, the family root (Eukaryota, 263 leaves), carries IBD assertions of
  `GO:0005854` (five seeds: human BTF3, S. pombe, Drosophila, yeast EGD1 and BTT1) and
  `GO:0005829` (one seed, human BTF3).
- `PTN002570413`, a Euteleostomi speciation node with 34 leaves, 28 of them in subfamily
  `PTHR10351:SF29` "TRANSCRIPTION FACTOR BTF3 HOMOLOG 4", carries **IRD** rows negating
  both terms and blocking the root assertions.

Human BTF3L4 is leaf `PTN002470207`, subfamily `PTHR10351:SF29`, and sits below
`PTN002570413` (verified by walking the PANTHER 19.0 newick in
`.cache/panther_release/PANTHER19.0.sqlite`: Q96K17 is AN116, the node is AN94, and AN116
lies inside AN94's subtree, while P20290/AN40, P40314/AN197 and Q02642/AN198 do not).
That is why BTF3L4 has no IBA row at all and why UniProt records "PAN-GO; Q96K17; 0 GO
annotations based on evolutionary models". The IRD for `GO:0005854` is dated 20230109,
the same day as the root IBD it blocks, so it was a deliberate decision taken when the
NAC assertion was revised.

### Testing the IRD's premise

An IRD says the clade diverged too far for the ancestral function to be inferred by
descent. It does not say the function is absent and it says nothing about direct
experimental evidence. `genes/human/BTF3L4/BTF3L4-bioinformatics/` tests the sequence
premise from the repository's own UniProt flat files:

- BTF3L4 vs human BTF3: **81.5%** identity over 157 aligned columns, **81.8%** over the
  NAC-A/B domain.
- EGD1 vs BTF3: 37.7% overall, 36.4% over the domain. BTT1 vs BTF3: 33.8% and 33.3%.
- BTF3's basic cluster window 68-78 `GTARRKKKVVH` aligns to an identical `GTARRKKKVVH`
  in BTF3L4 (`RRKKK` at 22-26). The yeast proteins carry the `RRK(X)nKK` variant
  (`RRKLNKK`, `RRKINKK`) at R24-K26 instead.

So the pruned clade is the *least* diverged part of the family, less diverged than two of
the five seeds that justify the assertion being blocked, and it retains the motif through
which beta-NAC attaches to the ribosome. The sequence premise of the IRD does not hold.

The `NEW GO:0005854` row is therefore kept, with the IRD now named and answered in its
`reason`, and a matching `LOSS_CONTRADICTED` / `REMOVE_LOSS` node assessment is recorded
in `interpro/panther/PTHR10351/PTHR10351-review.yaml`. The companion `GO:0005829` IRD is
left as `UNRESOLVED` in the family review: its premise fails identically, but no
BTF3L4-specific localisation experiment was found, so no change is requested.

### The two proposed process annotations are withdrawn

The first pass proposed `GO:0032332` positive regulation of chondrocyte differentiation
(ISS from mouse Btf3l4 knockdown in C3H10T1/2 cells) and `GO:0008284` positive regulation
of cell population proliferation (IMP from glioma-cell knockdown, corroborated in gastric
cancer cells). Both are withdrawn, against the `NEW` bar in CLAUDE.md:

1. **Participation test.** Each rests on a knockdown reducing an outcome. That
   establishes that BTF3L4 is *necessary* for normal differentiation or proliferation,
   which is exactly what a substrate or a general biogenesis factor looks like. Neither
   paper names a step in the control of chondrocyte differentiation or of proliferation
   that BTF3L4 itself performs. For a NAC-beta-family paralog the parsimonious reading is
   that impaired cotranslational proteostasis degrades growth and differentiation
   readouts generally — which is precisely the "indirect or pleiotropic effect" the enum
   says not to use `NEW` for.
2. **Comparator check.** NACA, the alpha partner, does carry developmental terms
   (`GO:0003231`, `GO:0048633`, `GO:0048742`, `GO:0061384` and the transcription terms
   `GO:0045944`/`GO:0000122`), all ISS from `GO_REF:0000024`, i.e. transferred from mouse
   skNAC. Queried via the QuickGO annotation search for `UniProtKB:Q13765`, aspect
   `biological_process`, which returned 12 annotations — a non-empty result, so the query
   shape can return positives and the comparator reading is not a false absence. So a
   convention permitting such terms on NAC-family genes does exist. Per CLAUDE.md a
   positive comparator result does not compel the annotation: it shows a convention
   exists, not that this gene does the work. The participation test still governs and
   still fails here.

Nothing is lost: both phenotypes stay in `references[].findings` with their verbatim
quotes and in the `reference_review` notes, and the question of whether they should
become annotations is now the first `suggested_questions` entry.

### Other changes

- `alternative_products` for isoform 2 now records that residues 1-58 remove the RRKKK
  cluster at 22-26, not just part of the NAC-A/B domain; this is the sharper reason the
  isoform's NACA and ribosome association need testing.
- A `BIOLOGY` knowledge gap is added on the core function: whether a BTF3L4-containing
  NAC engages translating ribosomes at all. It is a wet-lab gap, pairs with the first
  suggested experiment, and its boundary states what is established.
- The `description` now mentions the retained ribosome-binding cluster, which is a
  statement about the protein rather than about this review.

### Review response, 2026-12-26

The automated reviewer on PR #9817 made a sharp observation about the proteomic evidence:
all four datasets supporting the NACA-BTF3L4 association are mass spectrometry, and the
same 81.5% identity used to refute the IRD is the condition under which protein inference
cannot cleanly assign shared tryptic peptides between a paralog and an abundant canonical
partner. The two arguments interact, and the first pass had not noticed.

Rather than concede it as a caveat, the bioinformatics script was extended to measure it.
Fully-cleaved tryptic digestion (cleave after K or R except before P, peptides of six
residues or more) gives:

| Protein | Peptides | Shared with BTF3 | Unique |
|---|---|---|---|
| BTF3L4 | 9 | 2 (`LQAQVR`, `TATADDK`) | **7** |
| EGD1 | 10 | 0 | 10 |
| BTT1 | 8 | 0 | 8 |

BTF3 itself yields 13. So seven of BTF3L4's nine peptides are absent from BTF3, including
one of 41 residues: the 81.5% identity is spread across the sequence rather than
concentrated into whole shared peptides, and the two paralogs are distinguishable in
principle. That is the answer to the objection, and it is a stronger result than a caveat
would have been — had the identity produced mostly shared peptides, it would have
undermined the proteomic evidence at the same time as it refuted the IRD.

What remains true, and is now recorded in the `knowledge_gaps` boundary, in the
`NEW GO:0005854` reason and in `RESULTS.md`, is that discrimination being *possible* is not
discrimination having been *done*: none of PMID:30948508, PMID:33961781, PMID:26344197 or
PMID:38334954 states in its cached text whether the BTF3L4 call rested on paralog-unique
peptides, and a run observing only `LQAQVR` or `TATADDK` would be ambiguous. Checking the
deposited peptide-level evidence rather than the protein lists would close this.

### Editorial follow-up, 2026-12-26

The re-review approved the PR and left four minor items. The coordinating session called
for items 1-3 to be pushed anyway, on the grounds that item 2 is a defect in reusable code
rather than a wording slip, and that was right.

The uniqueness test in `analyze_nacbeta_divergence.py` was a set difference over fully
cleaved peptide *lists*. What mass-spectrometry protein inference turns on is whether a
peptide sequence occurs **anywhere** in the other protein, which is not the same thing: a
peptide of one protein can sit inside a longer missed-cleavage peptide of the other, and the
list test would then report it as unique. The two tests agree for this pair — the reviewer
confirmed by hand that the 41-mer is not a substring of BTF3 — so every published figure
stands unchanged at 7 of 9 unique and 2 shared. But they agreed by coincidence.

The script now computes the substring test and **asserts** the agreement, raising with the
offending peptide rather than reporting a number if any peptide absent from the reference
peptide list is nevertheless present in the reference sequence. `results.json` carries both
counts (`unique_to_query` and `absent_from_reference_sequence`) so the agreement is visible.
The guard was checked against a constructed pair where it should fire — reference
`AAAAAAKPSEQUENCEPEPTIDEKBBBBBB`, query `SEQUENCEPEPTIDEK`, where the `AK|P` non-cleavage
puts the query peptide inside a longer reference peptide — and it does fire, so it is not a
guard that can only ever pass.

Also: the limits section of `RESULTS.md` gained the missing paragraph break, and the family
review's notes field was renumbered (the holdase paragraph had landed before the GO-CAM one,
so it read "Three further points ... First ... Second ... A fourth ... Third"); it now reads
First/Second/Third/Fourth with the holdase point last. The PR body table had already been
corrected in place without a commit.

### Correction, 2026-12-27

PR #9817 merged on 27 Dec with three editorial defects in
`BTF3L4-bioinformatics/RESULTS.md` and, more seriously, with a history record asserting a
change to that file which was never written. This entry records the fix; the 2026-12-27 history
record carries the full account. The earlier record's false sentence is corrected in place, not
appended to: docs/history.md scopes append-only to target.slug and target.path, and directs
that a statement which was never true be fixed where it stands, with the reason kept in the
corrected text. An earlier version of this work treated the whole record as append-only and
built the fix around that; it was a misreading of a document CLAUDE.md names and points to.

The claim, from `history/genes/human/BTF3L4/2026-12-26T014020Z-claude-code-9937d7.yaml`:
"RESULTS.md gained a note on the two tests and the missing paragraph break in its limits
section." Only the paragraph break was true. The methods section described just the
shared-peptide count, and the distinction between the peptide-list test and the
sequence-substring test lived solely in the script's docstring.

Why: an ad-hoc patch script applied the methods-note replacement to the file contents in
memory, then failed the occurrence check on the second replacement because the file wrapped
differently than assumed, and the `raise SystemExit` handling that failure fired before the
write. A successful edit was discarded by an unrelated failure. The script was re-run with a
pattern matching the file's actual wrapping and with only the second replacement -- that the
pattern was corrected is derived, not recalled, since a replacement that has failed its
occurrence check cannot succeed unchanged against the same file -- and the commit message and
the history record were written from what the edits were meant to do rather than from the file.
The reviewer found it by reading the file; every validator passed, because nothing checks
whether a record's `details` are true.

Fixed here: the methods note is added, so the tree now contains what the record claimed; the
lead-in that read "Two observations follow." above three numbered observations now reads
"Three"; and the sentence whose "It" lost its antecedent when the peptide paragraph was
inserted before it now names its subject. None of the reported figures changed — 7 of 9
fully-cleaved tryptic peptides unique to BTF3L4, 2 shared, the 41-residue peptide — and the
reviewer re-derived them by hand from the two UniProt sequences.

The structural lesson, which is the reusable part: a check sitting between mutation and
persistence can only throw work away, whereas a check that gates the write can only stop
damage. PR #9814 hit the mirror image of this on the same day — its guard validated the
result before writing, so its abort prevented a bad write instead of discarding a good edit.
The corrections in this PR were applied by a script that validates every replacement target
before applying any, checks the whole result, and writes once. That script's own first dry
run earned its keep by refusing to write when an over-strict column check would have
condemned two legitimately long markdown table rows.
