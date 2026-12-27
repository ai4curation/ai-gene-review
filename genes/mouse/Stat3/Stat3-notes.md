# Stat3 (mouse, UniProt P42227) — review notes

Curation journal for `Stat3-ai-review.yaml`. Status DRAFT. All 323 GOA rows reviewed, grouped into
144 distinct GO terms; every row carries its own review block.

## What the gene is

Signal transducer and activator of transcription 3: a latent cytoplasmic transcription factor recruited
through its coiled-coil and SH2 domains to the phosphorylated tails of cytokine and growth factor
receptors (gp130/IL6ST family, IL-10 family, gamma-chain cytokines, the leptin receptor, the growth
hormone receptor), phosphorylated on Tyr-705 by receptor-associated Janus kinases, dimerised through
reciprocal SH2-phosphotyrosine contacts, and then active in the nucleus on polymerase II promoters.
Mouse conditional mutants place it in hypothalamic leptin signalling, the vagal anti-inflammatory
pathway in macrophages, Th17 differentiation, Reg3 antimicrobial induction in lung and skin epithelium,
astrocyte and radial glia differentiation, and LIF-dependent embryonic stem cell self-renewal. A
smaller, non-transcriptional pool matters too: unphosphorylated STAT3 binds NF-kappaB and holds FoxO
proteins in the cytoplasm, and a GRIM-19-imported pool sits in the mitochondrial inner membrane.

## Sources read

- `Stat3-uniprot.txt` (P42227): FUNCTION, SUBUNIT, INTERACTION, SUBCELLULAR LOCATION, ALTERNATIVE
  PRODUCTS, TISSUE SPECIFICITY, INDUCTION, four PTM blocks, DISRUPTION PHENOTYPE, SIMILARITY, and the
  SH2 domain and nuclear-import motif features.
- `publications/PMID_*.md` for all 72 PMIDs cited by GOA rows, plus 30 ortholog-source papers this
  review adds (see below), restored from git for validation. Full text is cached for 24 of them
  (10954736, 15004007, 15070774, 18356286, 19538478, 19796622, 19911006, 20530874, 20546595, 20706987,
  20720539, 21874018, 22761423, 22891351, 23401489, 23948297, 23972987, 24129709, 27724964, 27830702,
  28811323, 28925396, 30224457, 33574034); the rest are abstract-only, which each `reference_review`
  states. Where a curator read a full text we could not, the row is deferred to rather than overruled.
- QuickGO REST (reachable) for GO term ancestors and for the full annotation sets of human STAT3
  (UniProtKB:P40763, 485 rows) and rat Stat3 (UniProtKB:P52631, 335 rows).
- UniProt REST for the names of the 47 interaction partners named in WITH/FROM fields.
- Cached `reactome/R-*.md` entries for 13 of the 22 Reactome events cited.

### QuickGO queries run

- `ontology/go/terms/<ids>/ancestors?relations=is_a,part_of` for 91 terms, in five batches. These
  settled every generality call; the TOO_GENERAL rows are only terms confirmed to be strict ancestors
  of a term kept elsewhere in this review. Three results changed planned calls:
  - `GO:0045944` is **not** under `GO:0010628` positive regulation of gene expression in the current
    ontology, so that row's TOO_GENERAL reason cites `GO:1900017`, `GO:0010575` and `GO:2000635`
    instead, which are under it.
  - `GO:0008284` is **not** a descendant of `GO:0008283` cell population proliferation, so the
    GO:0008283 rows are a *lateral* MODIFY to the regulation branch, not a refinement.
  - `GO:0035257`/`GO:0035258` both resolve to `GO:0016922` nuclear receptor binding (merged), which is
    the live replacement used for the obsolete `GO:0035259` row.
- `annotation/search?geneProductId=UniProtKB:P40763` (3 pages) and `...=UniProtKB:P52631` (2 pages), to
  find what each ISO/ISS row actually rests on. Every ISO/ISS row now names its traced ortholog source
  in `reason`; 7 rows say plainly that no experimental ortholog annotation to the term could be found.
- `MGI:MGI:nnnnn` gene ids are rejected by QuickGO ("invalid values") and MGI itself is blocked, so the
  five WITH/FROM entries given only as MGI ids (96628, 96787, 1933533, 1926816, 1918021, 95789, 88190)
  were **not** resolved to gene symbols; the rows describe them as unresolved rather than guessing.

### PubMed searches

No new PubMed queries were needed: every PMID cited by a GOA row, and every ortholog source traced
through QuickGO, was already in `publications/` (checked with `git cat-file -e`, since the sparse
checkout hides the directory). The PubMed MCP tools were therefore not used and no publication file was
added. One source could not be read at all: PMID:31888963, behind the human IL-19 pathway annotation,
is not cached; that row says so and is kept as non-core rather than accepted.

## Limits of this review

- **No provider deep research.** There is no `Stat3-deep-research-*.md` and none was generated.
  Everything here comes from the cached publications, the UniProt record and QuickGO.
- **No PANTHER tree.** `data.pantherdb.org` is blocked, so `just phylo mouse Stat3` was not run and no
  `Stat3-phylo.yaml` exists. No IBA row is overruled (all twelve are ACCEPTed or marked too general on
  ontology grounds, never on tree grounds), so no tree evidence was required; but the PAINT node
  placements behind GO_REF:0000033 (PTN000210448, PTN000210452, PTN002623841) were not inspected.
- **reactome.org is blocked.** Thirteen of the 22 cited Reactome events are in the local cache and were
  read; the other nine (R-MMU-2671836, -2671854, -2671877, -2730597, -2730598, -8950442, -9617215,
  -9618581, -9709373) are neither cached nor fetchable, so their titles are left as the stub wrote them
  and their rows were judged on the independent evidence for the same location.
- **MGI is blocked**, so allele and gene identifiers in WITH/FROM could not be resolved.
- **Abstract-only cache for 48 of the 72 cited papers.** Rows whose evidence rests on a full text we could
  not read are kept and deferred to; no row is UNDECIDED, because in every case either the cached text,
  the UniProt record or a traced ortholog source carried enough to judge the claim.
- Mouse Jak2 is being reviewed in parallel by another worker; `genes/mouse/Jak2` was not touched.

## Action summary

| Action | Rows |
|---|---|
| ACCEPT | 119 |
| KEEP_AS_NON_CORE | 101 |
| TOO_GENERAL | 56 |
| REMOVE | 38 |
| MODIFY | 5 |
| MARK_AS_OVER_ANNOTATED | 4 |

### The calls worth explaining

- **REMOVE (38 rows).** Every one is a bare `GO:0005515` protein binding row, removed under the
  sanctioned protein-binding policy. Each reason names the partner and what the interaction is, from
  the cited paper or the UniProt interaction table: upstream kinases (Cdk5/p35, Fer, Syk, ZIPK),
  receptors and receptor-proximal proteins (gp130/IL6ST twice, Met, ferroportin, Pecam1), scaffolds and
  regulators (StIP1/Elp2, BART/Arl2bp, Asrij/OCIAD1, SH2B1, Crif1, PIAS3, SIPAR/FAM220A twice,
  TC45/Ptpn2, MIG-6, ECHS1, Cryab twice, Hax1, Bank1), and partner transcription factors (Isl1, Hes1,
  Hes5, T/Brachyury, Nhlh2, NFATc3+NFATc4, Erbb2, Pgr twice, Klf4, Znf467/EZI, Cdk6). No interaction is
  called into question by the removal.
- **MODIFY (5 rows).** Two `GO:0046983` protein dimerization activity rows are repointed by partner:
  the self row to `GO:0042803` homodimerization (the SH2 dimer this review accepts as core), the Stat1
  row to `GO:0046982` heterodimerization (UniProt: "Forms a homodimer or a heterodimer with a related
  family member (at least STAT1)"). Two `GO:0008283` cell population proliferation rows become
  `GO:0008284` positive regulation of cell population proliferation: STAT3 regulates proliferation
  rather than proliferating, and both rows' evidence is of that kind (PMID:15659653, PMID:17344214);
  this is the lateral use of MODIFY, since GO:0008284 is not a descendant of GO:0008283. The obsolete
  `GO:0035259` nuclear glucocorticoid receptor binding row becomes `GO:0016922` nuclear receptor
  binding, keeping the rat-supported interaction on a live term.
- **MARK_AS_OVER_ANNOTATED (4 rows).** Three groups:
  - *Wrong receptor compartment.* `GO:0004879` nuclear receptor activity and `GO:0030522` intracellular
    receptor signaling pathway both transfer from human rows whose source (PMID:17324931) is an IL-6
    experiment. STAT3 is not ligand-regulated and is recruited at the cell surface; the review asserts
    `GO:0000981` and `GO:0097696` instead. Both carry source defects (below).
  - *A product the species does not make.* `GO:0032757` positive regulation of interleukin-8
    production: the human rows rest on CXCL8 measurements, and mouse has no CXCL8/IL-8 gene. The
    signalling claim is not in doubt, so the row is marked rather than removed, and a question is filed
    about filtering cytokine-production transfers by species.
  - *Direction inverted.* `GO:0045747` positive regulation of the Notch signaling pathway: in
    PMID:15156153 the Notch effectors Hes1 and Hes5 bind JAK2 and STAT3 and activate STAT3, so STAT3 is
    downstream of Notch, not a regulator of it. The downstream claims are kept on the astrocyte
    (`GO:0048708`) and radial glia (`GO:0060019`) rows.
- **TOO_GENERAL (56 rows).** Only terms that are imprecise on their own and are QuickGO-confirmed
  strict ancestors of a term kept elsewhere: `GO:0003677` DNA binding (6), `GO:0005737` cytoplasm
  (11 located_in rows), `GO:0045893` positive regulation of DNA-templated transcription (5),
  `GO:0003700`, `GO:0006355`, `GO:0010467`, `GO:0010628`, `GO:0140297` (3 each), and single or paired
  rows on `GO:0001817`, `GO:0006357`, `GO:0006366`, `GO:0006952`, `GO:0007165`, `GO:0010629`,
  `GO:0030154`, `GO:0032870`, `GO:0034097`, `GO:0042127`, `GO:0042802`, `GO:0043122`, `GO:0043434`,
  `GO:0051240`, `GO:0071345`, `GO:1903578`. Per the 2026-11-14 maintainer ruling, respectably specific
  terms were kept instead, among them `GO:0043565` sequence-specific DNA binding, `GO:0000976`
  transcription cis-regulatory region binding, `GO:0019221` cytokine-mediated signaling pathway,
  `GO:0097696` cell surface receptor signaling pathway via STAT and `GO:0005667` transcription regulator
  complex.
- **Cytoplasm (15 rows), split by qualifier.** Following `projects/CYTOPLASM.md`: the eleven
  `located_in` rows are TOO_GENERAL, entailed by the twenty accepted `located_in` cytosol rows; the
  three `is_active_in` rows and the one `part_of` row are not entailed by a weaker qualifier and are
  KEEP_AS_NON_CORE. `just validate` emits one warning for the resulting split action, which the policy
  sanctions; a `consistency_exception` was tried and withdrawn, because the conflict is reported at the
  collection level and the validator then flags the exception itself as stale.
- **ISO and ISS rows (122).** Each names the human or rat annotation it transfers, traced through
  QuickGO, and most quote that source paper where it is cached. The rat-only claims (postsynaptic
  density, glutamatergic synapse, Schaffer collateral synapse, modulation of synaptic transmission,
  mitochondrial inner membrane, mitochondrial permeability and ATP, hydrogen peroxide, ischemia,
  estradiol, CCR5 binding, satellite cell proliferation, IL-6 production) are kept as non-core.

### Source defects filed

1. **`GO:0004879` nuclear receptor activity, ISO GO_REF:0000119, assigned_by GO_Central —
   WRONG_TERM, SUSPECTED, CHECK.** The human annotation behind the transfer rests on PMID:17324931,
   where IL-6 drives STAT3 binding at the prohibitin promoter: cytokine-driven transcription factor
   activity, not a ligand-regulated nuclear receptor. Corrected value given as `GO:0000981`. Only the
   abstract was read, so it is filed as a query, and the row is marked as an over-annotation rather
   than removed.
2. **`GO:0030522` intracellular receptor signaling pathway, ISO GO_REF:0000119, assigned_by GO_Central
   — WRONG_TERM, SUSPECTED, CHECK.** Same human source and the same reading: an IL-6 experiment is a
   cell-surface pathway. Corrected value given as `GO:0097696`.
3. **Two `GO:0005829` cytosol rows, TAS from Reactome:R-MMU-9682158 and R-MMU-9682182 —
   WRONG_REFERENCE, SUSPECTED, CHECK.** Both cached events are Csf1r catalytic steps (Plcg2 hydrolysing
   phosphatidylcholine; PI3K phosphorylating PIP2) whose title and summary never mention Stat3, unlike
   the sibling event R-MMU-9680646 ("Stat1 and Stat3 bind Csf1r"). The cached file carries no
   participant list, so Reactome is asked to confirm that Stat3 participates in these events rather
   than in the pathway around them. The cytosol claim itself is true on other evidence, so both rows
   stay ACCEPT.

## Core functions asserted

1. `GO:0000981` DNA-binding transcription factor activity, RNA polymerase II-specific — in the nucleus
   and on chromatin, part of `GO:0090575`, directly involved in positive regulation of polymerase II
   transcription, the JAK-STAT pathway and cytokine-mediated signalling. Mouse targets quoted: Reg3g
   (direct promoter binding), CryAB (with NFATc3/NFATc4), and reduced DNA binding in Cdk5-null muscle.
2. `GO:0042803` protein homodimerization activity — the SH2-phosphotyrosine activation step, in cytosol
   and nucleus. Supported by Loxl3-mediated deacetylation disrupting dimerisation and abolishing
   transcription (PMID:28065600), S3I-201 (PMID:17463090) and the phosphotyrosyl peptide work
   (PMID:11579100).
3. `GO:0005102` signaling receptor binding — recruitment to phosphorylated receptor tails (gp130/IL6ST,
   the growth hormone receptor) ahead of Tyr-705 phosphorylation, involved in the STAT pathway, the
   growth hormone JAK-STAT pathway and the IL-6 pathway. The plasma membrane was deliberately *not*
   named as a location: the one mouse row for it (PMID:12826573) is a transient receptor-associated
   pool kept as non-core, and naming it would contradict that.

`GO:0140311` protein sequestering activity was deliberately not made a core function: the
unphosphorylated pool genuinely binds NF-kappaB and holds FoxO proteins in the cytoplasm, but it is a
second, context-restricted activity of the latent protein rather than what the gene evolved for.

## Not proposed (and why)

No `NEW` rows were added. Candidates considered and rejected:

- A mitochondrial matrix or complex I row from PMID:23271731: the inner-membrane claim is rat-only, and
  one line of evidence is not enough to add a sub-compartment under `projects/ORGANELLES.md` rule 7.
- `GO:0016922` nuclear receptor binding as a `NEW` row: it is already introduced as the replacement on
  the obsolete `GO:0035259` row, and a second assertion would be redundant.
- A Tyr-705 kinase-substrate process term: the kinases (Jak1, Jak2, Cdk5, NLK, Syk, ZIPK) do the
  phosphorylating; STAT3 is the substrate, which the participation test in CLAUDE.md excludes.
- An interleukin-22 or interleukin-33 pathway row from PMID:28811323 and PMID:27830702: both mouse
  papers show STAT3 downstream of those cytokines, but the Reg3 induction they measure is already
  carried by the accepted transcription rows and the kept inflammation rows.

## Open questions for the next pass

- The PANTHER tree was never consulted; a later pass with `just phylo mouse Stat3` should check the
  twelve GO_REF:0000033 node placements, especially `GO:0006952` defense response and `GO:0042127`
  regulation of cell population proliferation, which this review marks too general on ontology grounds
  alone.
- Nine Reactome events could not be read (listed above); their nucleoplasm and cytosol rows are
  accepted on independent evidence, not on the events themselves.
- Four cytokine-production transfers (IL-1 beta, IL-8, IL-10, TNF) rest on one indirect human IGI
  (PMID:31886314, an miR-98/IL-6 study in lupus PBMCs) in which STAT3's role is inferred rather than
  assayed. Three are kept as non-core and one (IL-8) is marked as an over-annotation; someone with the
  full text should check what the human rows actually rest on.
- PMID:31888963 (human IL-19 pathway) is the one cited source that could not be read in any form.
