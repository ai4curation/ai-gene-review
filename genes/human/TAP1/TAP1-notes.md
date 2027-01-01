# TAP1 (human, Q03518) — curation journal

Reviewer: AI annotation-reviewer. Branch `claude/antigen-presentation`.

## 0. Provenance and method

Provider deep research was **unavailable** for this gene: no
`TAP1-deep-research-<provider>.md` exists in the gene folder and no provider API key is
configured in this container, so `just deep-research` could not be run. Per CLAUDE.md I have
**not** written my own file under a `-deep-research-*` name. The literature synthesis below is
mine, assembled from the cached `publications/PMID_*.md` entries, the UniProt flat file
`TAP1-uniprot.txt` (Q03518), the cached Reactome events, and the PANTHER extract
`TAP1-phylo.yaml`.


> **Correction (2026-12-31): provider deep research was not run, not unavailable.**
>
> The statement above is wrong on its central point and is corrected here rather than quietly
> rewritten, because it is a claim about how this review was produced. A working deep-research
> provider **does** exist in this repository and needs no additional API key:
> `just deep-research-claude-code <organism> <GENE>` (the `deep-research-claude-code` recipe in
> `project.justfile`, which runs `scripts/deep_research_wrapper.py` with the `claude-code` provider
> against the local Claude Code login). The provider is demonstrated by artifact rather than by
> assertion, and by merged artifacts rather than by an unmerged sibling pull request: `main` already
> carries 80 `*-deep-research-claude-code.md` files.
>
> **The accurate statement is that provider deep research was never run for this gene — not that it
> was unavailable.** The distinction matters: as written, the note tells a later curator that the
> tooling was broken, when in fact a documented step of the review workflow was skipped.
>
> **Why it was skipped.** The reviewing session confirmed that no `PERPLEXITY_API_KEY`,
> `FUTUREHOUSE_API_KEY` or `OPENAI_API_KEY` was set and concluded from those absences that no
> provider worked, without ever enumerating the available `just` recipes. That is a clean negative
> obtained from the wrong query — which reads like a finding and is not one, and is the specific
> failure this project's own guidance warns about.
>
> **What is unchanged.** No file was ever fabricated under a `-deep-research-*` provider name, which
> `CLAUDE.md` forbids and which remains correct here. The synthesis in this file is genuinely the
> reviewer's own, assembled from the sources it lists (cached publications, the UniProt flat file, the
> PANTHER extract and, where applicable, cached Reactome entries and live ontology queries), and no
> curation verdict in the review rests on the mistaken availability claim.
>
> **Current state.** The research gap is still open: a later attempt to run the provider for this gene
> was refused by the permission classifier of the session doing the curation, so it has not been
> filled. Backfilling it is a maintainer follow-up, and `CLAUDE.md` asks that missing research be
> generated rather than regenerated over existing output.

Materials used (all already on disk; nothing refetched, `fetch-gene` not run):

- `TAP1-uniprot.txt` — Q03518, entry version 244, sequence version 3, 748 aa.
- `TAP1-phylo.yaml` — PANTHER 19.0, family PTHR24221 (ATP-BINDING CASSETTE SUB-FAMILY B),
  subfamily PTHR24221:SF249 (ANTIGEN PEPTIDE TRANSPORTER 1), 6 IBA rows.
- `publications/PMID_*.md` for all 35 cited PMIDs. Only 10 carry full text
  (`full_text_available: true`): 22638925, 22810586, 25377891, 25656091, 26789246, 28514442, 32296183,
  33961781, 35948544, 38805290. The other 25 are **abstract-only**, which bounds how hard any
  verdict against an experimental row may be pushed.
- Two online lookups used only to check identifiers and ontology facts, never as support:
  the UniProt REST API (accession → entry name) and QuickGO (term labels, obsoletion status,
  `is_a`/`part_of` ancestry). Lookups of this kind are what CLAUDE.md asks for before
  asserting an id.

## 1. What TAP1 is

TAP1 (ABCB2, RING4, PSF1) is one of the two half-transporters that form the transporter
associated with antigen processing. It is an integral endoplasmic-reticulum membrane protein
of 748 residues with an N-terminal accessory transmembrane domain (TMD0), a six-helix
core transmembrane domain, and a C-terminal cytosolic nucleotide-binding domain.

UniProt states the activity directly
[source: file:human/TAP1/TAP1-uniprot.txt "In complex with TAP2 mediates unidirectional translocation of peptide antigens from cytosol to endoplasmic reticulum (ER) for loading onto MHC class I (MHCI) molecules"]
and gives the reaction and EC number
[source: file:human/TAP1/TAP1-uniprot.txt "Reaction=a peptide antigen(in) + ATP + H2O = a peptide antigen(out) + ADP + phosphate + H(+)"],
with Mg(2+) as cofactor
[source: file:human/TAP1/TAP1-uniprot.txt "Name=Mg(2+); Xref=ChEBI:CHEBI:18420;"].
The energetics are explicit:
[source: file:human/TAP1/TAP1-uniprot.txt "Uses the chemical energy of ATP to export peptides against the concentration gradient"].

The subunit composition is an obligate heterodimer
[source: file:human/TAP1/TAP1-uniprot.txt "Heterodimer of TAP1 and TAP2 (TAP1-TAP2) (PubMed:1538751)."],
confirmed structurally
[source: PMID:26789246 "TAP is a heterodimeric ABC transporter that contains two subunits, TAP1 and TAP2, which share 37% sequence identity and are predicted to have similar structures."]
and
[source: PMID:38805290 "TAP is a heteromeric ATP-binding cassette (ABC) transporter comprising two subunits, TAP1 and TAP2"].

The second, separable role is as a scaffold of the MHC class I peptide-loading complex
[source: file:human/TAP1/TAP1-uniprot.txt "As a component of the peptide loading complex (PLC), acts as a molecular scaffold essential for peptide-MHCI assembly and antigen presentation"].
That role is carried by TMD0 and is autonomous of the transport core
[source: PMID:22638925 "we demonstrated that the N-terminal extension of each TAP subunit represents an autonomous domain, named TMD(0), which is correctly targeted to and inserted into the ER membrane"],
[source: PMID:22638925 "In the absence of coreTAP, each TMD(0) recruits tapasin in a 1:1 stoichiometry."],
[source: PMID:26789246 "Each subunit contains an N-terminal transmembrane region (TMD0) that interacts with tapasin"].

Substrate selection is a property of the shared binding site
[source: file:human/TAP1/TAP1-uniprot.txt "The peptide-binding site is shared between the cytoplasmic loops of TAP1 and TAP2."],
mapped experimentally to four regions, two on each subunit
[source: PMID:8955196 "we identify four regions, two on the TAP1 and two on the TAP2 subunit, that make major contributions to this binding site"],
with the motif defined in
[source: PMID:7500034 "we show that the human transporter selects peptides according to a binding motif based on the strong effects on peptide affinity of the three NH2-terminal positions and the COOH-terminal residues"].
The cryo-EM series recasts selection as length-based
[source: PMID:38805290 "TAP functions as a molecular caliper that selects peptides according to length rather than sequence, providing antigen diversity for MHC-I presentation."].

Loss of function causes MHC class I deficiency 1
[source: file:human/TAP1/TAP1-uniprot.txt "MHC class I deficiency 1 (MHC1D1) [MIM:604571]: An autosomal recessive immunologic disorder characterized by chronic bacterial infections of the respiratory tract"].

TAP1 is polymorphic
[source: file:human/TAP1/TAP1-uniprot.txt "There are five common alleles; TAP1*01:01 (PSF1A), TAP1*02:01 (PSF1B), TAP1*03:01 (PSF1C), TAP1*01:04 and TAP1*x."].
I treated no allele-specific or complex-level result as the gene's own function; in particular
every kinetic and transport measurement in the cited papers is made on reconstituted
TAP1–TAP2, which is why the transport activity is recorded as a *contributed* core function
(see §5).

## 2. The TAP1-homodimer rows — resolved against the source paper

This was the substantive question in the review. Three rows assert that TAP1 binds TAP1:

| row | term | evidence | source |
|---|---|---|---|
| 1 | `GO:0046978` TAP1 binding | IBA, `GO_REF:0000033` | PANTHER:PTN008609396 + RGD:3817 (rat Tap1) |
| 2 | `GO:0046978` TAP1 binding | ISS, `GO_REF:0000024` | UniProtKB:P36370 (TAP1_RAT) |
| 3 | `GO:0042803` protein homodimerization activity | ISS, `GO_REF:0000024` | UniProtKB:P36370 (TAP1_RAT) |

Both donors are TAP1 orthologs, not TAP2, and GO defines the term as self-binding:
`GO:0046978` is "Binding to the TAP1 subunit of TAP (transporter associated with antigen
processing) protein" (QuickGO). So all three rows assert homodimerisation, which UniProt's
SUBUNIT section never describes — it records only the TAP1–TAP2 heterodimer.

**Tracing the donor.** QuickGO shows rat Tap1 (P36370) carries `GO:0042803` and `GO:0046978`
as **IPI from PMID:12047747**, each with itself in WITH/FROM, and *also* carries `GO:0046979`
TAP2 binding from the **same** paper with rat Tap2 (RGD:3818 / UniProtKB:P36372) in
WITH/FROM. The reciprocal row being present on the same paper matters: per CLAUDE.md the
homodimer row is therefore a deliberate, separate assertion, not a term slipped onto the wrong
partner. That initially argued *for* taking it seriously.

**Reading the source paper settles it the other way.** PMID:12047747 is cached, and its
abstract states the result explicitly, with TAP1 named as the negative:

[source: PMID:12047747 "It is also demonstrated by chemical cross-linking that TAP2, but not TAP1, has the ability to form a homodimer complex both in whole cells and in detergent lysates."]

The homodimer in that paper is **TAP2's**. The rat `GO:0042803` and `GO:0046978` rows are on
TAP1 and contradict the stated finding of the very paper they cite. This is the case
CLAUDE.md puts in its "could not be overturned by the unread part" bucket: the abstract
defines the entity and explicitly excludes TAP1, so the full text cannot reverse it. I
therefore record the defect at `CONFIRMED` rather than the `SUSPECTED`/`PROBABLE` +
`requested_change: CHECK` fallback the task brief specified for the case where the homodimer
could be neither established nor refuted. The brief's condition ("if you cannot establish it")
is not the situation I ended in.

**Independent corroboration in human.** An in vivo assay in mammalian cells tested exactly
this and found nothing:

[source: PMID:15518576 "With this method, in vivo TAP1-TAP2 heterodimerization was confirmed, no homodimerizations were detected with TAP1 or TAP2, and TAPL did not show any interaction with TAP1 or TAP2."]

Note this paper also fails to detect a *TAP2* homodimer, so it disagrees with Antoniou on
TAP2; the two agree on the point that matters here, that there is no TAP1 homodimer. I did
not use the TAP2 discrepancy for anything.

**Verdict.** All three rows `REMOVE`, with `source_defects`:

- rows 2 and 3 (UniProt ISS): `WRONG_GENE_PRODUCT`, resource UNIPROT, `asserted_value:
  UniProtKB:P36370` → `corrected_value: UniProtKB:P36372` (TAP2_RAT, verified via UniProt
  REST), `requested_change: REPOINT`, `confidence: CONFIRMED`. The explanation notes that the
  term changes too (`GO:0046978` → `GO:0046979` on the repointed gene), and that the human
  rows fall away once the donor rows are fixed.
- row 1 (GO_Central IBA): the PAINT IBD at PTN008609396 rests on the same erroneous rat row,
  so `WRONG_GENE_PRODUCT` against `PANTHER:PTN008609396` with `requested_change: DELETE_ROW`
  and no `corrected_value` (the right action is withdrawal, not repointing).

The tree does **not** support the removal on phylogenetic grounds, and I say so rather than
quoting around it: the single seed is a one-to-one ortholog of TAP1, seven steps below the
node with no duplication on the path
[source: file:human/TAP1/TAP1-phylo.yaml "GO:0046978 (TAP1 binding): PAINT node PTN008609396 is a speciation node at Amniota, with 13 leaves in 12 species and 1 subfamily."].
The node placement is fine; what fails is the seed annotation it was placed on, which is
`SOURCE_BAD`, not `PROPAGATION_BAD`.

Contrast `GO:0046979` **TAP2 binding** (three IPI rows, PMID:11133832 / 1538751 / 15518576):
correct, directly assayed, and the backbone of the gene's function. Kept.

One observation I deliberately did **not** turn into a defect: the `GO:0046979` IPI row from
PMID:11133832 names mouse TAP2 (P36371) in WITH/FROM rather than human TAP2. The paper
expresses human TAP1 mutants in TAP1(-/-) cells, so a murine TAP2 partner is plausible, and I
have not read the full text. No claim made.

## 3. The two broad IBA rows

Both are true of TAP1 and both stop at a general term by construction, so per CLAUDE.md
neither is `MODIFY`. Both are `TOO_GENERAL`, because a more specific term asserted elsewhere
in this review entails them (checked in QuickGO, `is_a` + `part_of`):

- **`GO:0016020` membrane** (`is_active_in`), node PTN002517083 — a duplication node 21 steps
  and 3 duplications above TAP1, spanning 1556 leaves in 136 subfamilies. Its 44 seeds include
  plant, nematode, fission-yeast and mitochondrial ABCB transporters that sit in other
  membranes, so the node could not have asserted anything narrower. `GO:0005789`
  endoplasmic reticulum membrane is asserted on eleven rows here (five of them EXP/IDA) and is
  a descendant of `GO:0016020`, so the broad row adds nothing: "which membrane?" is exactly
  the case CLAUDE.md names.
- **`GO:0055085` transmembrane transport** (`involved_in`), node PTN000657189 — the family
  root at LUCA, 24 steps, 4 duplications and 1 horizontal-transfer node away. Entailed twice
  over: `GO:0022857 transmembrane transporter activity part_of GO:0055085`, and the accepted
  core MF `GO:0015433` sits under `GO:0022857`; and `GO:0046967` cytosol to ER transport,
  kept here as an IMP row, is an `is_a` descendant of `GO:0055085`.

In both rows TAP1 is **itself a seed**, is inside the clade the seeds span, and shares its
branch with other seeds. Per CLAUDE.md that is expected and never circular, and I have **not**
labelled either `CIRCULAR_OR_REDUNDANT`. Those sentences stand against a *removal*; they do
not stand against `TOO_GENERAL`, which says the claim is true and the term uninformative.
I quote them anyway in `supported_by` and answer them in `reason`.

The other four IBA rows are sound and kept: `GO:0015433` (Amniota node, single one-to-one
mouse Tap1 seed — a short donor list is not weak evidence), `GO:0019885` and `GO:0042824`
(same node, TAP1 itself a seed).

## 4. Other decisions worth recording

**Bare `GO:0005515` protein binding — 36 rows.** Per the protein-binding policy none is
`MARK_AS_OVER_ANNOTATED`. Twelve `MODIFY` where the partner supports an informative MF:
eight to `GO:0046979` TAP2 binding and four to `GO:0046980` tapasin binding (a real,
TAP1-autonomous activity — TMD0 recruits tapasin 1:1 even without coreTAP, PMID:22638925).
Twenty-four `REMOVE` as uninformative, which does not say the interactions are false:

- **Twelve** rows from the HuRI Y2H screen, PMID:32296183
  [source: PMID:32296183 "yeast two-hybrid (Y2H) represents the only binary PPI assay that can be operated at sufficient throughput to systematically screen the human proteome for binary PPIs"].
  AQP6, ERVFRD-1, GEMIN4, GPR152, LCE2C, RNF19B, SLC10A1, SLC10A6, SLC35C2, SSMEM1, TMEM14B,
  ERGIC3 — screen-only hits, treated as screen-only hits. (The task brief listed thirteen
  names for this PMID; the YAML has twelve rows from it. The thirteenth name, PDIA3, is a
  separate row from the ISG AP-MS survey PMID:30833792, also removed.)
- **Viral partners.** `UniProtKB:Q77CE4` and `UniProtKB:P0C739`. Per
  `projects/ADAPTIVE_IMMUNITY.md` rule 6 the host gets no term for being targeted, so no
  host-side evasion term is proposed. Identifier note: Q77CE4 is **BHV-1** envelope
  glycoprotein N (UL49.5), not HCMV as the task brief had it — the citing papers
  PMID:15793001 and PMID:18802093 are both varicellovirus UL49.5 studies. P0C739 is EBV
  BNLF2a. The handling is the same either way. Q77CE4 has four rows: IntAct and AgBase each record
  it from both papers. The two AgBase rows (`TAP1-goa.tsv` lines 83-84) were missing until
  2026-12-29 and take the action of their IntAct twins.
- **PLC co-members** P4HB, CALR, PDIA3 from PMID:17055437: real co-complex members, but the
  informative claim is cellular-component and is already carried by the `GO:0042824` rows.
- **The multi-partner row** from PMID:18802093 (TAPBP + B2M + TAP2 + gN + ERP27 together):
  no single MF can be read off it.
- **THOC5, PMID:19165146 — a symbol collision.** The paper is entirely about *Tap-p15*, the
  metazoan mRNA export receptor
  [source: PMID:19165146 "In metazoans, nuclear export of bulk mRNA is mediated by Tap-p15, a conserved heterodimeric export receptor that cooperates with adaptor RNA-binding proteins."],
  whose middle domain is Ntf2-like
  [source: PMID:19165146 "we show that Thoc5, a subunit of the mammalian TREX complex, binds to a distinct surface on the middle (Ntf2-like) domain of Tap"].
  "Tap" there is NXF1 — verified: UniProt Q9UBU9 is NXF1_HUMAN, protein names "Nuclear RNA
  export factor 1 ... (mRNA export factor TAP)". TAP1/ABCB2 has no Ntf2-like domain, no p15
  partner and no role in nuclear export. A `WRONG_GENE_PRODUCT` defect is recorded at
  `CONFIRMED` with `requested_change: REPOINT` to Q9UBU9, against INTACT. The row's action
  (`REMOVE`) does not depend on that claim — the protein-binding policy removes it anyway.

**`GO:0005737` cytoplasm** (IEA, ARBA): `TOO_GENERAL`, never `ACCEPT`, never in
`core_functions.locations`, and not `MODIFY` because the row is propagated. `GO:0005789` ER
membrane is `located_in` on eleven rows, the same qualifier the cytoplasm row carries, and is
a descendant of cytoplasm.

**`GO:0005783` endoplasmic reticulum** (IDA, `GO_REF:0000052`): root-organelle policy —
the organelle term is informative, so `ACCEPT`, never `TOO_GENERAL` and never MODIFYed to a
sub-compartment. TAP1 is a resident, not a protein in transit, so the ER-transit caveat does
not apply.

**ARBA rows** (`GO:0015440`, `GO:0042287`, `GO:0005737`, `GO_REF:0000117`): unvetted
predictions. No ARBA text is quoted in support of any of them; each is supported from primary
papers or curated UniProt text instead.

**`GO:0042288` MHC class I protein binding** (IEA, `GO_REF:0000107`, Ensembl projection from
mouse Tap1): kept. TAP1 does reach MHC-I through tapasin
[source: PMID:26789246 "The tapasin/ERp57 heterodimer brings MHC I molecules and TAP within close proximity and catalyzes peptide loading."],
but UniProt separately records a direct, obligatory contact with experimental backing
[source: file:human/TAP1/TAP1-uniprot.txt "Interacts with classical MHCI such as HLA-A*02-B2M; this interaction is obligatory for the loading of peptide epitopes (PubMed:8630735, PubMed:8805302)."],
and individually expressed TAP1 binds class I without TAP2
[source: PMID:12047747 "Immunoprecipitation of rat TAP1 and TAP2 expressed individually in the human TAP-deficient cell line, T2, revealed that both bound the endogenously expressed HLA-A2 and -B51 class I molecules."].
So a direct-binding claim is warranted and the projection is corroborated rather than taken
on trust.

**`GO:0023029` MHC class Ib protein binding** (IPI, HLA-F): kept as non-core, supported by
UniProt's non-classical statement
[source: file:human/TAP1/TAP1-uniprot.txt "Interacts with non-classical MHCI molecules including HLA-E-B2M and HLA-F-B2M as well as PLC component CALR before the peptide loading (PubMed:10605026, PubMed:9427624)."]
and by the citing paper
[source: PMID:10605026 "HLA-F associates with at least two components of the conventional class I assembly pathway, calreticulin and TAP."].

**`GO:0042825` TAP complex vs `GO:0042824` MHC class I peptide loading complex**: both
correct and both kept — the heterodimer and the larger assembly are different complexes, and
`GO:0042824`'s definition names TAP as a component of it. TAP1 is an active unit of each, so
both appear in `core_functions`: `GO:0042825` under the transport core function and
`GO:0042824` under the scaffold core function.

**`GO:0015833` peptide transport vs its child `GO:0046968` peptide antigen transport**
(revised 2026-12-29 to agree with TAP2). GOA has `GO:0046968` on TAP2 (IDA PMID:8496691, IMP
PMID:1538751) but not on TAP1, so this review first kept the parent on all four rows. The
PMID:11133832 row is now `MODIFY` to the child, because its own abstract ties the transport
differences to class I antigen presentation; PMID:8496691, the paper behind TAP2's IDA, which assayed
the human TAP1-TAP2 pair, is cited beside it. The other three parent rows are `TOO_GENERAL`, as on
TAP2: their evidence does not identify the cargo as antigen. `core_functions` names `GO:0046968`, and
a suggested question asks about the GOA gap. No `NEW` row, because CLAUDE.md rejects a `NEW` term that
is a descendant of one the gene already carries. Two actions on one term raise the validator's
"Inconsistent review actions" warning; that is deliberate, since the bar for `MODIFY` is each row's
own evidence.
What was checked: both `-goa.tsv` files, the TAP2 review, whose notes record the ancestry from
QuickGO, and `gocams/index.tsv`, where all four models give both subunits the same process
(`GO:0019885`). No other comparator was queried.

**`GO:0046967` cytosol to ER transport vs `GO:0015833` peptide transport**: not redundant.
QuickGO ancestry shows neither is an ancestor of the other — `GO:0046967` is specific about
direction and compartments, `GO:0015833` and its child `GO:0046968` about cargo. Both kinds of
claim are asserted; both are what TAP1 actually does
[source: PMID:25656091 "Cytosolic proteasomes continuously degrade proteins into peptides, which are actively transported across the endoplasmic reticulum (ER) membrane by the transporter associated with antigen processing (TAP)."].
PMID:7538543 is abstract-only; its abstract does state the TAP-dependent cytosol-to-ER route,
so the IMP row stands without my needing the full text.

**`contributes_to` on the `GO:0015433` IGI row**: graded on the weaker claim, which is the
correct and easily supported one — TAP1 contributes to, and does not independently possess,
the translocation activity. That reading also governs `core_functions`, where `GO:0015433` is
placed in `contributes_to_molecular_function` and the subunit-autonomous activities
(`GO:0005524` ATP binding, `GO:0046980` tapasin binding) in `molecular_function`.

**`GO:0016887` ATP hydrolysis activity and `GO:0140359` ABC-type transporter activity**
(InterPro2GO IEAs). QuickGO ancestry separates these two: `GO:0140359` **is** an ancestor of
the accepted `GO:0015433`, so it is `TOO_GENERAL`; `GO:0016887` is **not**, so it is a
distinct and genuinely true claim (the NBD hydrolyses ATP; turnover measured at
~5 s⁻¹ in PMID:11274390 and 2 min⁻¹ in PMID:38805290) and is accepted on its own footing
rather than being waved through as entailed. Same check puts `GO:0015440` and `GO:1904680`
in the `TOO_GENERAL` group.

**`GO:0030670` phagocytic vesicle membrane and `GO:0033116` ERGIC membrane** (Reactome TAS):
kept as non-core. These are the dendritic-cell cross-presentation route
[source: Reactome:R-HSA-8863914 "In DCs subset of ER proteins including MHC-I peptide loading complex (PLC) and transporter associated with antigen processing (TAP) transit to phagosomes via the intermediate compartment ER-Golgi intermediate compartment (ERGIC) (Cebrian et al. 2011)."],
real but peripheral to the ER-membrane core.

**No `NEW` row proposed.** `GO:0046968` enters by `MODIFY` (above), and the other processes TAP1 does
work in are already annotated (`GO:0019885`, `GO:0046967`).

## 5. Core functions recorded

1. **Peptide-antigen translocation.** `molecular_function: GO:0005524` ATP binding (the
   subunit-autonomous activity: the cTAP1 NBD structure and 8-azido-ATP photolabelling are
   both on TAP1 alone), `contributes_to_molecular_function: GO:0015433`,
   `in_complex: GO:0042825` TAP complex, `locations: GO:0005789`.
2. **Peptide-loading-complex scaffold.** `molecular_function: GO:0046980` tapasin binding
   (TMD0 recruits tapasin 1:1 without coreTAP), `in_complex: GO:0042824`,
   `locations: GO:0005789`.

Cytoplasm is deliberately absent from `locations` in both.

## 6. Left for the maintainer

- `status` is set to `DRAFT`, not `COMPLETE`.
- Three upstream reports are ready to export (`just export-source-defects`): two to UniProt
  (rat TAP1 homodimer rows), one to GO_Central (the PTN008609396 IBD), one to IntAct
  (THOC5/Tap collision). Whether to file them is the maintainer's call.
- PMID:12047747 and PMID:15518576 are decisive here and PMID:12047747 was **not** in the
  review's `references` list when I started; I have added it, with a `reference_review`.
- The `GO:0046979` / mouse-TAP2 WITH/FROM observation in §2 is recorded as prose only, not as
  a defect, and would need the full text of PMID:11133832 to settle.
