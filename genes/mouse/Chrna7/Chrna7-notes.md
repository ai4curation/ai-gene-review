# Chrna7 (mouse, UniProt P49582) — review notes

Curation journal for `Chrna7-ai-review.yaml`. Status DRAFT. 207 GOA rows reviewed.

## What the gene is

Alpha-7 subunit of neuronal nicotinic acetylcholine receptors. Five subunits form a homopentameric,
fast-desensitising, calcium-permeable acetylcholine-gated cation channel (heteropentamers with CHRNB2 occur in
basal forebrain). It is the high-affinity alpha-bungarotoxin site of rodent brain. Besides the ionotropic
activity, the receptor signals metabotropically in macrophages (Jak2/STAT3, NF-kappaB) as the receptor of the
cholinergic anti-inflammatory pathway.

Two curated mouse GO-CAM models cover the second role and were used as a cross-check (from `gocams/index.tsv`,
not refetched): `671ae02600002812` (negative regulation of cytokine production via STAT3, enabled_by
GO:0004888 at GO:0005886) and `671ae02600003150` (negative regulation of cytokine production via calcium influx
and PKC, enabled_by GO:0022848 at GO:0005886). The review's three core functions line up with these.

## Sources read

- `Chrna7-uniprot.txt` (P49582): FUNCTION, ACTIVITY REGULATION, SUBUNIT, SUBCELLULAR LOCATION, TISSUE
  SPECIFICITY, PTM, CATALYTIC ACTIVITY (Rhea Na+/K+/Ca2+/choline), SIMILARITY, FT TOPO_DOM/TRANSMEM/BINDING.
- `publications/PMID_*.md` for all 39 cited PMIDs, restored from git for validation. Full text cached for
  PMID:9364063, 11404397, 16785311, 17470777, 18458158, 20164328, 20706987, 20943921, 23270857; the rest are
  abstract-only, which is stated in each `reference_review`.
- QuickGO REST (reachable) for: GO term ancestors (is_a + part_of) of the terms where a generality call was
  made, and the rat Chrna7 (UniProtKB:Q05941) annotation set, to find what the mouse-rat ISO rows rest on.
- `gocams/index.tsv` for the two mouse models above.

### QuickGO queries run

- `ontology/go/terms/<id>/ancestors?relations=is_a,part_of` for GO:0022848, GO:0005886, GO:0005892,
  GO:0034220, GO:0006816, GO:0095500, GO:0070374, GO:0050728, GO:0043124, GO:0007271, GO:0015464, GO:0005216,
  GO:0034703, GO:0098878, GO:1904315, GO:0098793, GO:0042734, GO:0045211. Two results changed planned calls:
  - GO:0022848 is **not** under GO:0015464 acetylcholine receptor activity or GO:0004888, so those rows are
    independent claims and are ACCEPTed rather than called too general.
  - GO:0005892 is **not** under GO:0034703 cation channel complex or GO:0098878 neurotransmitter receptor
    complex; all three are separate true statements, so all are ACCEPTed.
  - GO:0005216, GO:0016020, GO:0006811, GO:0006812, GO:0007165, GO:0007268, GO:0043410, GO:0050727 and
    GO:1902532 *are* ancestors of terms asserted elsewhere in the review, which is the basis for the 14
    TOO_GENERAL calls.
- `annotation/search?geneProductId=UniProtKB:Q05941` (3 pages, 217 hits) to trace the rat sources of the
  GO_REF:0000096 rows. Found: adenylate cyclase binding = rat IPI PMID:12748066; protein kinase binding = rat
  IPI PMID:12244045; ATPase binding and scaffold protein binding = rat IDA PMID:22593058; negative regulation
  of ERK1/2 = rat IMP PMID:20505147; glycinergic synapse = SynGO IDA PMID:21762741; spine apparatus membrane =
  SynGO IDA PMID:11588172. ~~None of these six papers is in `publications/`, so none is quoted and none is
  claimed to have been read.~~ [Correction, PR review: all six are cached. PMID:20505147 and PMID:11588172 are
  full text, the other four abstract-only; they were read and the rows updated, see below.]
- `annotation/search?geneProductId=RGD:2348` returns HTTP 400 (QuickGO does not accept RGD gene ids); the
  UniProt accession query above was used instead.

### PubMed searches

No new PubMed queries were needed: every PMID cited by a GOA row was already cached in `publications/`, and the
abstracts answered the questions the rows raised. The PubMed MCP tools were therefore not used, and no
publication file was added.

## Limits of this review

- **No provider deep research.** There is no `Chrna7-deep-research-*.md`; none was generated. Everything here
  comes from the cached publications, the UniProt record and QuickGO.
- **No PANTHER tree.** `data.pantherdb.org` is blocked in this environment, so `just phylo mouse Chrna7` was
  not run and no `Chrna7-phylo.yaml` exists. No IBA row is overruled (all eleven are ACCEPTed on independent
  mouse evidence), so no tree evidence was required; but the PAINT node placements behind GO_REF:0000033 were
  not inspected.
- **reactome.org is blocked**; this gene has no Reactome rows, so nothing was lost. (Reactome references, where
  they occur, are titled "Reactome entry R-<id>".)
- **No other hosts probed.** UniProt, QuickGO/EBI, PubMed eutils and semanticsql.berkeleybop.io are the only
  reachable services; only QuickGO was actually queried.
- **Abstract-only cache for most papers.** Where a curator read a full text we could not, the row is deferred
  to rather than overruled (CLAUDE.md "Do not overrule curators from incomplete evidence"). One row
  (`GO:1990051`) is UNDECIDED; four rat-sourced rows first left UNDECIDED as "not cached" were re-read from the
  cache and are now KEEP_AS_NON_CORE.
- Rat Chrna7 is being reviewed in parallel by another worker; `genes/rat/` was not touched.

## Action summary

| Action | Rows |
|---|---|
| ACCEPT | 118 |
| KEEP_AS_NON_CORE | 60 |
| TOO_GENERAL | 14 |
| MARK_AS_OVER_ANNOTATED | 11 |
| UNDECIDED | 1 |
| MODIFY | 2 |
| REMOVE | 1 |

### The calls worth explaining

- **REMOVE (1 row).** `GO:0005515` protein binding, IPI with PR:Q8BLC3 (LYNX2) from PMID:19246390. Sanctioned
  protein-binding policy. The interaction is real — LYNX2 binds and modulates neuronal nicotinic receptors —
  it is the term that is uninformative.
- **MODIFY (2 rows).** `GO:0042803` protein homodimerization activity → `GO:0042802` identical protein binding.
  Alpha-7 assembles as a homopentamer (UniProt SUBUNIT; PMID:32783947), so the dimer stoichiometry in the term
  is wrong; generalising to the parent keeps a true claim, and the pentamer itself is recorded by the four
  ACCEPTed `GO:0005892` rows.
- **TOO_GENERAL (14 rows).** Only for terms that are imprecise on their own and are strict ancestors
  (QuickGO-checked) of terms asserted elsewhere in this review: GO:0016020 membrane (3), GO:0006811 monoatomic
  ion transport (3), GO:0005216 monoatomic ion channel activity (2), GO:0006812 cation transport,
  GO:0007165 signal transduction, GO:0007268 chemical synaptic transmission, GO:0043410 positive regulation of
  MAPK cascade, GO:0050727 regulation of inflammatory response, GO:1902532 negative regulation of intracellular
  signal transduction. Per the 2026-11-14 maintainer ruling, respectably specific terms were kept instead:
  GO:0005230 extracellular ligand-gated channel activity, GO:0015464 acetylcholine receptor activity,
  GO:0034703, GO:0098878, GO:0098793 presynapse.
- **MARK_AS_OVER_ANNOTATED (11 rows).** Four groups:
  - *Direction or process wrong.* `GO:1902004` positive regulation of amyloid-beta formation and
    `GO:1902430` negative regulation of amyloid-beta formation: amyloid-beta formation is the secretase
    cleavage of APP, which the receptor performs no step of; PMID:20164328 shows alpha-7 loss followed by
    *more* oligomer. `GO:0051247` positive regulation of protein metabolic process from the same paper is both
    mis-signed and uninformative. `GO:0010628` positive regulation of gene expression (rat ISO) is unsigned and
    covered by the specific signalling rows.
  - *Experimental manipulation read as biology.* `GO:0009409` response to cold — the hypothermia model in
    PMID:19230830 is how tau hyperphosphorylation was induced, not a stimulus the receptor responds to.
    `GO:0032094` response to food — the sucrose in PMID:15922075 is the reward in an appetitive learning task.
  - *Required for, not performing.* `GO:0006897` endocytosis (PMID:16025111: alpha-7 is required for
    amyloid-beta-driven NMDA receptor internalisation). `GO:0050808` synapse organization (PMID:19587288:
    deleting alpha-7 *protected* APP mice, so the receptor mediates damage rather than building synapses).
  - *Ortholog transfer against the biology.* `GO:0017081` chloride channel regulator activity (2 rows) for a
    cation-selective channel; `GO:0008284` positive regulation of cell population proliferation with no mouse
    evidence. Not removed, because the human source could not be read.
- **UNDECIDED (1 row).** `GO:1990051` activation of protein kinase C activity, where the claim is curated in a
  mouse GO-CAM but the cited reference does not support it (below).
- **Rat ISO rows read from the cache (PR review).** These were first left UNDECIDED as "not cached", which was
  wrong: the papers are cached. Each source supports its row, and each is kept as non-core (a partner or
  downstream signal, not the receptor's own activity, and untested in mouse). `GO:0008179` adenylate cyclase
  binding: AC6 co-immunoprecipitates with alpha7 in PC-12 cells (PMID:12748066). `GO:0051117` ATPase binding
  and `GO:0097110` scaffold protein binding: alpha7-nAChRs associate with PMCA2 and with PSD-95 in rat brain
  (PMID:22593058). `GO:0070373` negative regulation of ERK1/2: in rat RBL mast cells alpha7/alpha9 antagonists,
  and knockdown of alpha7, alpha9 or alpha10, abolish nicotine's inhibition of ERK1/2 phosphorylation
  (PMID:20505147, full text). That is the opposite sign to the neuronal potentiation in PMID:17898229, a
  cell-type difference rather than a conflict, so both ERK rows stand. The SynGO glycinergic synapse
  (PMID:21762741) and spine apparatus membrane (PMID:11588172, full text) rows keep KEEP_AS_NON_CORE; their
  reasons now quote the cached papers. The rat protein kinase binding source (PMID:12244045, abstract) shows
  JAK2 activation downstream of alpha7, which does not change that row's mouse-supported KEEP_AS_NON_CORE.

### Source defects filed

1. **Row 118, `GO:0042698` ovulation cycle, IMP PMID:1400473, assigned_by MGI — WRONG_REFERENCE, PROBABLE,
   REPOINT.** PMID:1400473 is "Expression of human apolipoprotein A-II and its effect on high density
   lipoproteins in transgenic mice" (J Biol Chem 1992): no nicotinic receptor content, and it predates the
   Chrna7 null allele. The phenotype is in PMID:15364017, which MGI already cites on this gene for
   `GO:0060112` with the same allele (MGI:MGI:1888407). The candidate correction was inferred from the
   abstracts and the annotation set, not from either full text, so it is filed as PROBABLE (a query), and the
   row is kept (KEEP_AS_NON_CORE) rather than removed — the claim is sound, the reference is not.
2. **Row 203, `GO:1990051` activation of protein kinase C activity, IDA PMID:16785311, assigned_by UniProt —
   WRONG_REFERENCE, SUSPECTED, CHECK.** The cached full text of PMID:16785311 (Huston et al., J Exp Med 2006)
   contains no occurrence of "kinase" at all; it reports that vagus nerve stimulation fails to inhibit splenic
   TNF in alpha-7 knockout mice. The PKC step is curated in mouse GO-CAM `671ae02600003150`, so the reference
   looks mis-keyed rather than the claim being wrong. Only the cached text was read, hence SUSPECTED/CHECK, and
   the row is UNDECIDED rather than removed.

## Core functions asserted

1. `GO:0022848` acetylcholine-gated monoatomic cation-selective channel activity — presynaptic membrane,
   postsynaptic membrane, axolemma; part_of `GO:0005892`; involved in cholinergic transmission, calcium
   transport, regulation of membrane potential, presynaptic modulation of transmission. (`GO:0034220` ion
   transmembrane transport was dropped from the core function in PR review: the channel activity is part_of
   it in GO, and `GO:0006816` carries the calcium point; its rows stay ACCEPT.)
2. `GO:0042166` acetylcholine binding — the ligand-recognition step, at the plasma membrane, in the
   acetylcholine receptor signaling pathway.
3. `GO:0004888` transmembrane signaling receptor activity — the macrophage cholinergic anti-inflammatory
   pathway (cytokine production, NF-kappaB, TNF, inflammatory response), at the plasma membrane. This matches
   the two curated mouse GO-CAM models.

Toxin binding (`GO:0015643`) was deliberately *not* made a core function: alpha-bungarotoxin binding is the
best-characterised property of the protein in mouse (PMID:9364063, PMID:9037516) but it is a pharmacological
hallmark, not a function the receptor evolved for, so it is KEEP_AS_NON_CORE.

## Not proposed (and why)

No `NEW` rows were added. Candidates considered and rejected:

- `GO:0098978` glutamatergic synapse / presynaptic modulation of glutamate release: alpha-7 modulation of
  glutamate release is well established in rat, but the mouse papers cached here address dopaminergic firing
  (PMID:16772172) and mossy-fibre release (PMID:20943921); the existing `GO:0099171` and `GO:0050804` rows
  already carry the claim at the right level.
- An ER or chaperone-related row from PMID:32783947: NACHO and calnexin act *on* alpha-7; the subunit does not
  perform the assembly, and residence in the ER is transit, not a location (CLAUDE.md "ER: transit is not
  residence").
- A sub-compartment row for the `GO:0005886` plasma membrane set: the specific membranes (presynaptic,
  postsynaptic, postsynaptic specialization, apical, axolemma, external side) are already annotated and
  accepted, so nothing is missing.

## Open questions for the next pass

- The PANTHER tree was never consulted; a later pass with `just phylo mouse Chrna7` should check the eleven
  GO_REF:0000033 node placements, particularly `GO:0030424` axon and `GO:0043025` neuronal cell body, which
  rest on a small seed set (PANTHER:PTN008566983).
- PMID:19587288 (alpha-7 deletion protects APP mice) and PMID:20164328 (alpha-7 deletion worsens them) are in
  direct conflict about whether alpha-7 is protective or permissive in amyloid pathology. Both are recorded in
  `reference_review`; the amyloid rows are kept non-core or marked over-annotated rather than resolved here.
- ~~The six rat-sourced rows listed above need someone with access to PMID:12748066, PMID:22593058,
  PMID:20505147, PMID:21762741 and PMID:11588172.~~ [Correction, PR review: these papers, and PMID:12244045,
  are cached and were read; see the section on rat ISO rows read from the cache, above. The four abstract-only
  sources (PMID:12748066, PMID:22593058, PMID:21762741, PMID:12244045) could still be read in full.]
