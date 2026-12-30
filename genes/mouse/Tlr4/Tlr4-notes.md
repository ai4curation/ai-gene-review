# Tlr4 (mouse, UniProt Q9QUK6) — review notes

Curation journal for `Tlr4-ai-review.yaml`. Status DRAFT. All 284 GOA rows reviewed, grouped into
127 distinct GO terms; every row carries its own review block, and all rows sharing a term share a
verdict (the one exception is `GO:0031663`, where the NOT row is removed while the positive rows are
accepted).

## What the gene is

Toll-like receptor 4: the receptor for bacterial lipopolysaccharide, an 835-residue single-pass type I
membrane protein with a 19-repeat leucine-rich-repeat ectodomain (26-638), one transmembrane helix
(639-659) and a cytoplasmic TIR domain (670-813). LPS is extracted by LPS-binding protein, handed to
CD14 and loaded into the hydrophobic cavity of the co-receptor Ly96/MD-2 on the concave face of the
ectodomain; the bound lipid A bridges a second TLR4-MD-2 heterodimer, giving the agonistic 2:2:2
complex resolved in the mouse crystal structures. Signalling runs in two phases — TIRAP/MYD88 to
TRAF6, TAK1, IKK and NF-kappaB at the plasma membrane, then TICAM2/TICAM1 to TBK1 and IRF3 from the
endosome after CD14-dependent endocytosis. Beyond LPS the receptor reads Gram-positive lipoteichoic
acid, free fatty acids, and host damage signals (oxidised LDL and amyloid-beta through a CD36-dependent
TLR4-TLR6 heterodimer; HSP60, serum amyloid A3, S100A8-S100A9, heparan sulfate fragments), plus
microbial effectors (Toxoplasma MIC1/MIC4, cryptococcal CPL1). The gene is the classical Lps locus.

## Sources read

- `Tlr4-uniprot.txt` (Q9QUK6): three FUNCTION blocks, SUBUNIT (the CD14-LY96-TLR4 complex plus ~25
  named partners), INTERACTION, SUBCELLULAR LOCATION, TISSUE SPECIFICITY, DOMAIN, the LYN
  phosphorylation and RNF128 ubiquitination PTMs, POLYMORPHISM, DISEASE (Lps locus), DISRUPTION
  PHENOTYPE, SIMILARITY, CAUTION (no NADase activity), and the topology, LRR and TIR features. The DE,
  keyword and `DR GO` lines are not cited as support anywhere.
- `publications/PMID_*.md` for all 51 PMIDs cited by GOA rows, restored from git for validation
  (`git cat-file -e HEAD:publications/PMID_<n>.md`, then `git show`, since the sparse checkout hides the
  directory). Full text is cached for 22 of them (10880523, 16514062, 18509511, 19734906, 20037584,
  21857663, 22042868, 22496641, 22532668, 23023391, 23812099, 24740015, 25187624, 25736436, 26095358,
  26370079, 28096568, 28098138, 29435413, 29990310, 31226171, 35896747); the other 29 are abstract-only,
  which each `reference_review` states. Where a curator read a full text we could not, the row is
  deferred to rather than overruled.
- QuickGO REST (reachable) for GO term ancestors (`is_a`/`part_of`, and a second pass including
  `regulates`) and for the complete annotation sets of human TLR4 (UniProtKB:O00206, 282 rows) and rat
  Tlr4 (UniProtKB:Q9QX05, 199 rows), to see what each ISO/ISS/IEA row actually rests on.
- UniProt REST for the names behind every WITH/FROM accession used in a review (Ly96, Tradd, Elk1,
  Ceacam1, Syk, Myd88, Siglec-E, Wdfy1, Smpdl3b, Scimp, Saa3, Tlr6, CD36, MIC1, MIC4).

### QuickGO queries run

- `ontology/go/terms/<ids>/ancestors?relations=is_a,part_of` for all 127 GOA terms plus twelve related
  terms, in four batches. Every `TOO_GENERAL` call in this review names a term confirmed to be a strict
  `is_a`/`part_of` ancestor of a term asserted here as ACCEPT, KEEP_AS_NON_CORE or a MODIFY
  replacement. Four results changed planned calls:
  - `GO:0034142` toll-like receptor 4 signaling pathway is **not** under `GO:0002224` toll-like receptor
    signaling pathway (it sits under `GO:0002752`/`GO:0002758`/`GO:0140895`), so the `GO:0002224`
    TOO_GENERAL reason cites `GO:0002755` and `GO:0035666`, which are descendants.
  - `GO:0001875` is under `GO:0038023` but **not** under `GO:0004888`, so `GO:0038023` is TOO_GENERAL
    while `GO:0004888` transmembrane signaling receptor activity is accepted on its own terms.
  - `GO:0046330` positive regulation of JNK cascade is **not** under `GO:0032874`, so the
    stress-activated MAPK row is kept as non-core rather than marked general.
  - `GO:0010467` gene expression has no asserted descendant (regulation terms are not `is_a` it), which
    is why its two rows became MODIFY rather than TOO_GENERAL (see below).
- `annotation/search?geneProductId=UniProtKB:O00206` (2 pages) and `...=UniProtKB:Q9QX05` (1 page).
  Every ISO/ISS/IEA row's reason names the traced donor evidence. Six terms transferred by MGI
  orthology (GO_REF:0000119) have **no** annotation in the current human set — `GO:0034143`,
  `GO:1900016`, `GO:0051132`, `GO:0070371`, `GO:0023019`, `GO:0007249` — and each of those rows says so
  and carries a `propagation_review` with `source_status: SOURCE_STALE_OR_MISSING`.
- `MGI:MGI:nnnnn` ids are rejected by QuickGO and MGI itself is blocked here, but the six **gene** ids
  in WITH/FROM were resolved through UniProt's MGI cross-reference index
  (`rest.uniprot.org/uniprotkb/search?query=(xref:mgi-<n>) AND (organism_id:10090)`): MGI:1194924 =
  Cd180/RP105, MGI:1321404 = Ly86/MD-1, MGI:1341909 = Ly96/MD-2, MGI:1270861 = Il12rb2, MGI:95872 =
  Gusb, MGI:1346877 = Map3k7/TAK1. The three **allele** ids (MGI:1857718, MGI:1860755, MGI:1860885) have
  no UniProt cross-reference and are left unresolved; rows cite them as mutant identifiers rather than
  guessing which allele they name.

### PubMed searches

No new PubMed queries were needed: every PMID cited by a GOA row was already in `publications/`
(checked with `git cat-file -e`). The PubMed MCP tools were therefore not used and no publication file
was added. No reference title read `TODO: Fetch title`, so no titles needed filling.

## Limits of this review

- **No provider deep research.** There is no `Tlr4-deep-research-*.md` and none was generated.
  Everything here comes from the cached publications, the UniProt record and QuickGO.
- **No PANTHER tree.** `data.pantherdb.org` is blocked, so `just phylo mouse Tlr4` was not run and no
  `Tlr4-phylo.yaml` exists. No IBA row is overruled (all nine are ACCEPTed), so no tree
  evidence was required; but the PAINT node placements behind GO_REF:0000033
  (PTN002808115, PTN002808045) were not inspected. `just paint-losses` was likewise not run.
- **reactome.org and MGI are blocked.** No Reactome event is cited by this gene's GOA rows, so nothing
  was lost there; MGI allele pages could not be read (see above).
- **Abstract-only cache for 29 of the 51 cited papers.** Rows whose evidence rests on a full text we
  could not read are kept and deferred to; no row is UNDECIDED, because in every case the cached text,
  the UniProt record or a traced ortholog source carried enough to judge the claim.
- Mouse Prkca is being reviewed in parallel by another worker; `genes/mouse/Prkca` was not touched.

## Action summary

| Action | Rows | Terms |
|---|---|---|
| ACCEPT | 128 | 35 |
| KEEP_AS_NON_CORE | 75 | 57 |
| TOO_GENERAL | 54 | 27 |
| REMOVE | 17 | 17 rows: 16 protein-binding + 1 NOT row |
| MARK_AS_OVER_ANNOTATED | 6 | 5 |
| MODIFY | 4 | 2 |

### The calls worth explaining

- **REMOVE (17 rows).** Sixteen are bare `GO:0005515` protein binding, removed under the sanctioned
  protein-binding policy, each naming its partner and what the interaction is: the co-receptor Ly96/MD-2
  (three rows, from the two mouse TLR4-MD-2 structures and the RP105-MD-1 structure), the adaptors Myd88
  (twice), Tradd, Wdfy1 and Scimp, the inhibitory modules Ceacam1, Syk, Siglec-E and Smpdl3b, the
  endogenous agonist Saa3, the transcription factor Elk1, and the Toxoplasma lectins MIC1 and MIC4. No
  interaction is called into question by the removal.
  The seventeenth is the **NOT** row on `GO:0031663` lipopolysaccharide-mediated signaling pathway, an
  MGI ISO transfer of a human NOT IDA from PMID:10880523. The full text of that paper shows the negative
  result is species-specific — "the Ba/F3 cells that express human TLR4 alone do not respond to lipid A",
  while "Ba/F3 cells expressing mouse TLR4 alone respond to LPS" — so the NOT contradicts its own source
  when applied to mouse, where Tlr4 is the Lps locus. Removed with a `source_defects` entry (MGI,
  `WRONG_QUALIFIER`, `DELETE_ROW`, CONFIRMED).
- **MODIFY (4 rows).** Two `GO:0042802` identical protein binding rows (ISO and IEA from human
  TLR4-TLR4 interactions) become `GO:0042803` protein homodimerization activity: LPS binding drives
  homodimerisation of the TLR4/MD-2 complex (PMID:20133493) and the mouse crystal structures resolve the
  2:2:2 assembly (PMID:22532668). The two `GO:0010467` gene expression rows are refined by their own
  evidence — the MPS VII genetic interaction with Gusb normalised serum TNF-alpha, so that row becomes
  `GO:0032760`, and the MPSIIIB row's three-fold rise in MIP1alpha mRNA, absent in Tlr4-deleted mice,
  makes it `GO:0032722`.
- **MARK_AS_OVER_ANNOTATED (6 rows, 5 terms).**
  - *A product the species does not make.* `GO:0032757` positive regulation of interleukin-8 production
    (ISO and IEA): the human rows rest on CXCL8 measurements and mouse encodes no CXCL8. UniProt names
    the mouse counterparts the receptor actually induces (CXCL1, CXCL2, CCL9, CCL5). Both rows carry a
    `propagation_review` with `LINEAGE_OR_TAXON_MISMATCH`.
  - *Role conflation.* `GO:0034143` regulation of toll-like receptor 4 signaling pathway: the receptor
    executes its own pathway; regulation of it is what CD180, SCIMP, SMPDL3B, NOC4L and MAP3K21 do. The
    donor human row is also gone.
  - *Upstream of the chemistry.* `GO:0006691` leukotriene metabolic process (rat transfer): inducing the
    5-lipoxygenase enzymes is not participating in the metabolic process.
  - *The wrong kinase.* `GO:0007250` activation of NF-kappaB-inducing kinase activity (NAS): the paper
    reports NF-kappaB activation and explicitly no JNK activation; NIK is the non-canonical route, which
    nothing here assays. The canonical arm is annotated on `GO:0043123` and `GO:0007252`.
  - *Expression is not participation.* `GO:0071260` cellular response to mechanical stimulus: the donor
    human row (and the rat row on the same term) are expression-pattern (IEP) annotations.
- **Source defects filed (2).** The MGI NOT row above (CONFIRMED, `DELETE_ROW`), and a query on the
  `GO:0005515` row for Elk1 (MGI, `WRONG_TERM`, `CHECK`, SUSPECTED): the only Elk-1 result in
  PMID:22042868 is a pull-down in the *Tlr4 promoter* region during a ChIP of biliverdin reductase, which
  reads as promoter occupancy rather than a TLR4 protein interaction. Stated as a query, not a confirmed
  error, per the wrong-gene/wrong-reference depth rule.
- **Cytoplasm.** The two `GO:0005737` rows (ISO, IEA; both `located_in`) are TOO_GENERAL: the review
  asserts `located_in` early endosome, perinuclear region and endosome membrane, all under cytoplasm,
  and a propagated row stops at cytoplasm by construction so it is never MODIFYed.
- **Endosome rows accepted, not merely kept.** `GO:0005769` and `GO:0010008` are where the
  TRIF/TICAM1 arm is executed after CD14-dependent endocytosis (PMID:23023391, UniProt), so they are
  core locations rather than transit.
- **Both signs of cytokine regulation are kept.** TLR4 positively regulates IL-6, TNF, IL-12, IL-1beta
  and IFN-beta in engaged myeloid cells (accepted), and restrains IL-6, IL-17, IL-23, TNF and IFN-gamma
  in EAE priming and in effector CD4+ T cells (kept as non-core, PMID:18203139, PMID:20051628). The
  positive and negative terms are siblings, not an ancestor/descendant pair, and each row's reason names
  its cell type and condition.

## Core functions

Three, all three locating the activity at the plasma membrane and/or endosome:

1. `GO:0001530` lipopolysaccharide binding — ligand recognition in the MD-2 cavity, `in_complex`
   `GO:0046696`, `located_in` the external side of the plasma membrane.
2. `GO:0001875` lipopolysaccharide immune receptor activity — the core function, feeding `GO:0034142`,
   `GO:0002755`, `GO:0035666`, `GO:0043123`, `GO:1900017` and `GO:0050829` from the plasma membrane and
   the endosome membrane.
3. `GO:0004888` transmembrane signaling receptor activity — the CD36-dependent TLR4-TLR6 arm for host
   damage signals, feeding `GO:0140052`, `GO:1904646` and `GO:0050729`.

## Validation

`just validate mouse Tlr4` passes (`✓ Valid`, the only two warnings being the environment's
`UV_NATIVE_TLS` deprecation notices from the two sub-validators), and
`python -m ai_gene_review.validation.quote_check genes/mouse/Tlr4/Tlr4-ai-review.yaml` reports
**646 quotes verified, 0 not found**. `just backfill-record-sections genes/mouse/Tlr4` added
`record_section` to all 158 UniProt quote items (0 mismatched, 0 unplaceable).
