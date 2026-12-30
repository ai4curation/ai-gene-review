# CNTN6 (Q9UQ52) — research notes

Human contactin-6 / neural recognition molecule NB-3. Reviewed 2026-12 for the
"human reviewed proteins with no positive experimental GO evidence" campaign.

## 1. What the entry itself says

Read from `CNTN6-uniprot.txt` (UniProt 2026_04, entry version 177):

- 1028 aa precursor, 113956 MW (SQ line), signal peptide 1..19, mature chain
  20..999 (`PRO_0000014727`), propeptide 1000..1028 removed in the mature form,
  and `FT LIPID 999 /note="GPI-anchor amidated serine"` with evidence
  `ECO:0000255`. Six Ig-like C2-type domains (26..117, 122..208, 227..308,
  318..402, 408..495, 499..587) and four fibronectin type-III repeats (600..698,
  703..800, 805..901, 902..996). **No transmembrane feature anywhere in the
  table.** Thirteen predicted N-glycosylation sites and six intradomain
  disulfides, all `ECO:0000255`.
- `CC SUBCELLULAR LOCATION: Cell membrane {ECO:0000250}; Lipid-anchor, GPI-anchor
  {ECO:0000250}` — by similarity, not measured on the human protein.
- `CC FUNCTION` is entirely `ECO:0000250`: contactins mediate cell-surface
  interactions; "Participates in oligodendrocytes generation by acting as a
  ligand of NOTCH1"; involved in motor coordination.
- `CC SUBUNIT: Interacts with PTPRG. {ECO:0000269|PubMed:20133774}` — the **only
  experimental statement on the human entry**, and it is a binding statement.
- `PE 1: Evidence at protein level` rests on the phosphoproteomics hit
  (`MOD_RES 882 Phosphotyrosine`, `ECO:0007744|PubMed:19690332`), not on any
  functional assay.
- `DR Reactome; R-HSA-447041; CHL1 interactions.` There is **no Reactome row in
  `CNTN6-goa.tsv`**, so no Reactome annotation is under review here, and
  `reactome/R-HSA-447041.md` is not present in this checkout, so nothing from it
  is quoted.
- PANTHER placement: `PTHR44170` (family) / `PTHR44170:SF38` (CONTACTIN 6).
  `interpro/panther/PTHR44170-metadata.yaml` names the family "Nervous system
  cell adhesion and signaling protein" and its description is LLM-generated
  (`is_llm: true`, `is_reviewed_llm: false`), so it is treated as a lead only.

The GPI anchor matters for four rows. GO retired the anchored-component terms:
QuickGO (2026-12-24) returns `GO:0046658` as "obsolete anchored component of
plasma membrane" and `GO:0031225` as "obsolete anchored component of membrane",
so neither is available as a MODIFY target or a NEW row. The line in
`projects/SURFACEOME.md` that "Outer-leaflet GPI-anchored proteins: now plain PM,
since the anchored-component terms are obsolete" sits in that page's **"Why
plasma membrane is ambiguous"** list, which states the problem rather than
prescribing the fix; the fix is in the page's policy section, and it runs the
other way. Under the settled **ACCEPT-at-own-resolution** convention there
(signed off by cmungall, 2026-11-07, status READY, applied to GUCY2C, MUC16 and
CA9), a plasma-membrane term carried by several rows whose sources resolve to
different levels is accepted on each row at that source's own level, and the
topological side is added as a **separate `NEW` row** carrying the evidence that
fixes it. CNTN6 is that multi-source case, so both `GO:0005886` rows stay
`ACCEPT` and `GO:0009897` external side of plasma membrane is added as a `NEW`
`ISS` row (§4). `GO:0009897` is live and is now the only live term that records
this protein's topology.

## 2. The GOA file, counted

`CNTN6-goa.tsv` holds 14 rows: 8 IBA (all `GO_REF:0000033`), 4 IEA (3 Ensembl
Compara `GO_REF:0000107`, 1 UniProt combined-methods `GO_REF:0000120`) and 2 TAS
(both PINC, both `PMID:9486763`). By aspect: 7 cellular component, 6 biological
process, 1 molecular function. Counts verified by `grep -c` on the gene's own
file. A QuickGO query on `UniProtKB:Q9UQ52` (2026-12-24) returned the same 14
annotations and no others, and no byte-identical duplicate pair exists, so no
`DUPLICATE_ASSERTION` defect is filed.

The 8 IBA rows come from exactly two PAINT nodes: **6 from `PTN001296633`**
(`GO:0005886`, `GO:0007156`, `GO:0007411`, `GO:0030424`, `GO:0070593`,
`GO:0098632`) and **2 from `PTN002560628`** (`GO:0045202`, `GO:0050808`).
`UniProtKB:Q9JMB8` (mouse Cntn6) appears in the WITH/FROM of 4 of these rows — the three
Ensembl rows and the UniProt combined-methods row.

### PAINT extract vs the GOA rows, compared item by item

`interpro/panther/PTHR44170/PTHR44170-paint.tsv` (fetched 2026-01-01) was
compared seed-by-seed with each IBA row's WITH/FROM column, and the extract's
`date` column with each row's DATE column:

| term | node | extract date | GOA DATE | seeds |
|---|---|---|---|---|
| GO:0005886 | PTN001296633 | 20260528 | 20260528 | identical (22 seeds; GOA adds only `PANTHER:PTN001296633`) |
| GO:0030424 | PTN001296633 | 20221006 | 20221006 | identical (9 seeds + the node) |
| GO:0098632 | PTN001296633 | 20180613 | 20180613 | identical (3 seeds + the node) |
| GO:0007156 | PTN001296633 | 20240918 | 20240918 | identical (5 seeds + the node) |
| GO:0007411 | PTN001296633 | 20221006 | 20221006 | identical (8 seeds + the node) |
| GO:0070593 | PTN001296633 | 20180613 | 20180613 | identical (4 seeds + the node) |
| GO:0045202 | PTN002560628 | 20230926 | 20230926 | identical (3 seeds + the node) |
| GO:0050808 | PTN002560628 | 20230926 | 20230926 | identical (2 seeds + the node) |

Every list matched and every date matched, so for this gene the extract neither
adds nor drops seeds and does not post-date the rows. No PAINT loss (IRD/IKR) is
recorded anywhere in the extract for this family, so no `paint_losses` entry.
`data.pantherdb.org` is blocked in this environment, so `just phylo` could not be
run and `CNTN6-phylo.yaml` does not exist; node placement is argued below from
the extract plus QuickGO, and that limitation is stated on every row that turns
on it.

### Seed identities (resolved, not guessed)

Via EBI dbfetch for UniProt accessions and NCBI eutils (`db=gene`) for MGI and
FlyBase ids, 2026-12-24:

- `UniProtKB:Q02246` = human CNTN2 (contactin-2/TAG-1, 1040 aa);
  `UniProtKB:Q8TD84` = human DSCAML1; `UniProtKB:P35613` = human basigin;
  `UniProtKB:P17790` = chicken basigin; `UniProtKB:Q03696` = chicken
  neuronal-glial cell adhesion molecule (Ng-CAM); `UniProtKB:Q9JMB8` = mouse
  Cntn6 (1028 aa, the same length as the human protein).
- `MGI:MGI:1858223` = mouse Cntn6 (the gene's own orthologue);
  `MGI:MGI:3042287` = mouse Cntn5; `MGI:MGI:104750` = mouse Nrcam;
  `MGI:MGI:1196281` = mouse Dscam; `MGI:MGI:2150309` = mouse Dscaml1;
  `MGI:MGI:108077` = mouse Nptn; `MGI:MGI:2444710` = mouse Prtg;
  `MGI:MGI:88208` = mouse Bsg.
- `FB:FBgn0000635` = Fas2; `FB:FBgn0004839` = otk; `FB:FBgn0010473` = tutl
  (turtle); `FB:FBgn0028482` = bdl (borderless); `FB:FBgn0033159` = Dscam1;
  `FB:FBgn0037240` = Cont (Drosophila Contactin); `FB:FBgn0265296` = Dscam2.
- `RGD:620296` = rat Nptn (single eutils hit). **`RGD:2220` and `RGD:3209` could
  not be resolved confidently**: rgd.mcw.edu and alliancegenome.org are blocked
  here and eutils free-text search returned several unrelated rat genes for each.
  They are carried verbatim in `supporting_entities` and are not named in prose.

So `PTN001296633` is a deep node spanning the basigin/neuroplastin/embigin
three-Ig group, the L1/NrCAM group, the DSCAM/turtle group, the contactins and
several insect Ig-CAMs, while `PTN002560628` is a narrow contactin node seeded by
mouse Cntn6 itself, mouse Cntn5 and human CNTN2. That difference drives most of
the verdicts below.

## 3. Literature

All papers cited in the review were fetched with `just fetch-pmid` and the
`full_text_available:` flag was checked in each cached file before any claim was
made about what could be read. Full text is cached for PMID:21622556,
PMID:28018171, PMID:26257835, PMID:27192985 and PMID:42100732; the rest are
abstract-only (PMID:9486763, PMID:12884264, PMID:15082708, PMID:18046458,
PMID:19672956, PMID:20133774, PMID:20176085, PMID:21817151, PMID:21935948,
PMID:25074942, PMID:29327201, PMID:30156464, PMID:30836150, PMID:35584741,
PMID:38183624, PMID:42287514, PMID:10717476, PMID:26939565).

**Almost every functional result on this protein is rodent.** The exceptions are
listed in §3.6.

### 3.1 Cloning and expression (human)

[PMID:9486763] cloned human NB-3: "The cDNA clone, hNB-3, consists of 3,530
nucleotides with an open reading frame of 3,084 nucleotides encoding 1,028 amino
acids", and "The cerebellum showed the highest expression of hNB-3 mRNA among
various regions of the nervous system". It is a sequence and Northern-blot
paper with no functional assay; its only functional statement is the family-level
opener, "Neural adhesion molecules in the immunoglobulin superfamily play
essential roles in axonal guidance during development, plasticity, and
maintenance of synaptic connections in the adult brain". This is the paper behind
both PINC TAS rows. [PMID:10717476] describes the mouse gene (23 exons, >130 kb)
and a splice isoform lacking residues 62–78.

### 3.2 Synapses (mouse)

[PMID:19672956] is the source of all three Ensembl-projected synaptic rows:
"NB-3-positive puncta overlapped with vesicular glutamate transporter 1, a
presynaptic marker and were apposed close to metabotropic glutamate receptor 1A,
a postsynaptic marker, indicating that NB-3 is localized presynaptically at
glutamatergic synapses between parallel fibers and Purkinje cells", and "the
density of parallel fiber synaptic terminals was reduced in NB-3 knockout mice
relative to wild-type mice at P5 to P10". [PMID:20176085] extends this to the
hippocampal formation and gives the selectivity: VGLUT1/VGLUT2 puncta down
20–30% in Cntn6-null mice, VGAT puncta unaffected.

SynGO, not MGI, is the assigner of the donor rows. QuickGO on
`UniProtKB:Q9JMB8` (2026-12-24) shows `GO:0042734`, `GO:0098688` and
`GO:0098793` each carried by three IDA rows plus one IEP row, all
`PMID:19672956`, all `assignedBy: SynGO`. That matters because
`just export-source-defects` routes by `resource`.

### 3.3 Cis-complexes, not trans-adhesion (mouse/rat, one human cell line)

This is the most consequential thing in the literature for the adhesion rows.

- [PMID:18046458] CHL1 "directly associates with NB-3 ... and enhances its cell
  surface expression"; both "interact with protein tyrosine phosphatase alpha
  (PTPalpha) and regulate its activity". Mouse; the complex is on one membrane.
- [PMID:21622556] (full text) PTPα facilitates NB-3 Golgi exit and stabilises it
  at the surface; "We detected a significant reduction of cell surface NB-3 in
  the Ptp α −/− cortical neurons (43.3 ± 3.3% of wild type)". Constructs were
  "Full-length mouse NB-3 cDNA" plus human PTPα in COS1 cells. Its Results also
  carry the three experiments that fix the **topology**, and they are what the
  `NEW GO:0009897` row cites: surface biotinylation of endogenous NB-3 in live
  cortical neurons ("Biotin-labeled cell surface proteins were precipitated using
  a NeutrAvidin TM gel. Probing of precipitates with a rabbit anti-NB-3 antibody
  revealed the amount of cell surface NB-3 protein."), live-cell anti-Myc staining
  of the GPI-anchored construct in COS1 cells ("To visualize only the cell surface
  NB-3-Myc protein in the transfected cells, live cells were incubated with a
  rabbit polyclonal anti-Myc antibody in normal growth medium, followed by
  fixation and incubation with fluorescent secondary antibody."), and release of
  the protein from the surface by phospholipase cleavage of the anchor ("NB-3
  protein lacks a transmembrane domain and is anchored at the cell surface via a
  GPI link. The GPI link can be cleaved by extracellular phospholipase activity
  and leads to subsequent release of NB-3 protein from the cell membrane."). The
  paper also records, in Results, that "secreted NB-3 protein can function as a
  ligand for other receptors, such as Notch1" — but that sentence ends in a
  citation to **its own reference 36**, so it is background imported into this
  paper rather than one of its findings, and the `GO:0048018` row rests on
  PMID:38183624 plus that cross-reference rather than on two independent papers.
- [PMID:28018171] (full text) identified latrophilin-1 (Lphn1/ADGRL1) as a
  Cntn6 partner by proteomics in HEK293 cells, and then showed the geometry:
  "the soluble, tagged ectodomain Lphn1-Fc bound to membrane-bound HA-Cntn6",
  but "No cell-aggregation was found when Cntn6-expressing cells were mixed with
  Lphn1-expressing cells" — i.e. a **cis** heterodimer. Neuroligin-1 was the
  positive trans control in the same assay. **No homophilic Cntn6/Cntn6
  aggregation test was performed**, so this is not evidence against homophilic
  binding, only against Cntn6–Lphn1 trans adhesion.
- [PMID:25074942] adropin (ENHO) is a plasma-membrane partner of NB-3 and its
  knockout phenocopies the NB-3 knockout (mouse).

Against this, the only candidate trans interactions are (i) PTPRG, from
[PMID:20133774]: "PTPRZ binds only to CNTN1, whereas PTPRG interacts with CNTN3,
4, 5, and 6" — the crystal structures in that paper are of **mouse** CNTN4 and
**mouse** PTPRG, and the abstract does not state the species of the proteins in
the CNTN3–6 binding panel; UniProt nevertheless curates the interaction onto the
human entry with `ECO:0000269`, which is deferred to here rather than
second-guessed; and (ii) homophilic binding, from [PMID:21817151]: "Substrate
with NB-3 promoted neuronal survival and neurite outgrowth in vitro, whereas
neurite outgrowth and neuronal survival were significantly reduced in
NB-3-deficient neurons", with the abstract's garbled closing clause "NB-3 as
substrate could partially through homophilic mechanisms" (mouse).

Net: adhesion is the weakest-evidenced part of this protein's annotation, and
its best-characterised partnerships are cis.

### 3.4 Notch (mouse/rat, and human cells)

[PMID:15082708] "NB-3 triggers nuclear translocation of the Notch intracellular
domain and promotes oligodendrogliogenesis from progenitor cells and
differentiation of oligodendrocyte precursor cells via Deltex1" — species not
stated in the abstract, and the full text is not cached.

[PMID:38183624] is the one place where **human CNTN6 protein was assayed in human
cells**. Three CNTN6 variants from two congenital-hypothyroidism patients were
tested: "The functions of the identified variants were confirmed using HEK293T
and FTC-133 cell lines in vitro and in a mouse model organism in vivo", and "All
three CNTN6 variants resulted in the blocking of the release of the Notch
intracellular domain, which could not translocate into the nucleus, impaired
NOTCH1 transcriptional activity, and decreased expression of SLC5A5, TPO, and
DUOX2". DTX1 was required. [PMID:35584741] adds Notch-dependent regulation of
endothelial tight junctions in mouse brain microvascular endothelium.

This is the basis for the two Notch-related NEW rows. The comparator check was
run properly
rather than assumed:

- Positive control that the query can return hits: `GO:0045747` has 7,132
  annotations to the exact term and 7,132 descendant-inclusive (it has no
  annotated descendants), QuickGO 2026-12-24.
- Canonical ligands carry both terms: human DLL1 (`UniProtKB:O00548`) carries
  `GO:0048018` by IDA and `GO:0045747` by ISS, and JAG1 (`UniProtKB:P78504`)
  carries `GO:0045747` by ISS/IEA; both also carry `GO:0007219` by IDA/IMP.
- Against the proposal: **human CNTN1 (`UniProtKB:Q12860`) and mouse Cntn1
  (`UniProtKB:P12960`) carry no `GO:0007219` descendant at all**, although
  F3/contactin is the founding non-canonical Notch ligand. Within the family only
  mouse Cntn6 carries a Notch term, `GO:0045747` by IEP from `PMID:25074942`.
  That absence is read here as under-curation of a thinly annotated family rather
  than a convention: GO's own definition of `GO:0048018` names Notch ligands
  explicitly, and nothing structural stops a membrane ligand from carrying the
  term, which is the test CLAUDE.md sets. The counter-argument is recorded on the
  rows themselves so a reviewer can disagree with it.
- `GO:0045747`, `GO:0048018`, `GO:0005112` and `GO:0007219` and their
  descendants are all absent from `UniProtKB:Q9UQ52` under every evidence code
  (QuickGO, descendant-inclusive, 2026-12-24: zero rows), so `NEW` is available
  for the two that are proposed. None of the four appears in
  `projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/target_terms.tsv`, the
  only `target_terms.tsv` in `projects/`, nor anywhere in `projects/` as a term
  this repository has asked GO to retire.

Why `GO:0045747` and not `GO:0007219`: CNTN6 is a non-canonical ligand acting
with DTX1 on a receptor already present, the mouse orthologue carries exactly
`GO:0045747`, and regulation is the more conservative claim. The two are not in
an is_a/part_of relation either way (QuickGO ancestors of `GO:0045747`,
2026-12-24, are all regulation classes and do not include `GO:0007219`), so only
one of them was proposed rather than both.

### 3.5 Axons and guidance (mouse)

[PMID:21935948] "Clear NB-3 immunoreactivity in the CST trajectory strongly
suggested that NB-3 was expressed specifically in projecting CST axons", and the
loss-of-function result is a **delay** rather than a mis-targeting: axons "were
capable of projecting and forming a normal trajectory", with projection and
terminal branching delayed but normal by P21 and P45. [PMID:42287514] (2026)
shows the mechanism that is closest to guidance: "the first three Ig domains of
the extracellular region of CNTN6 compete with Robo2 for binding to the
leucine-rich repeat (LRR) domain of Slit2 and inhibit Slit-Robo signaling,
thereby regulating neurite outgrowth in cortical neurons". That is CNTN6 acting
**on the guidance signal** (sequestering Slit2) rather than performing guidance,
which is why `GO:0007411` is kept non-core. [PMID:30156464] and [PMID:27192985]
show induced NB-3 inhibiting serotonergic axon regrowth past the glial scar.

### 3.6 Human genetics is association, not mechanism

3p26.3 CNVs involving CNTN6 are reported in autism, intellectual disability,
Tourette syndrome, schizophrenia and more [source: PMID:26257835 "Fourteen of the 3724 patients had 3p26.3 copy number variations involving the CNTN6 gene"] (PMID:26257835:) (PMID:42100732). The counter-evidence is explicit: [PMID:30836150] "We conclude
that CNVs involving CNTN6 alone seem to be most likely a neutral variant or a
possible modifier rather than a disease-causing variant", and [PMID:42100732]
"the question of the relationship between CNTN6 and ASD remains open". Carrier
parents are often unaffected. **No GO annotation in this review rests on the CNV
association**: a copy-number association with a phenotype says nothing about
which process the protein performs, and the only human-protein functional data
used here are the coding variants assayed in human cells in [PMID:38183624] and
the PTPRG binding in [PMID:20133774]. Human iPSC work exists
([PMID:29327201], allele-specific expression in neurons from a 3p26.3
duplication carrier) but reports expression, not function.

## 4. Verdicts, with the reasoning compressed

| # | term | code | action | one-line reason |
|---|---|---|---|---|
| 1 | GO:0005886 plasma membrane (is_active_in) | IBA | ACCEPT | core location, at this row's own resolution; surface biotinylation and live-cell staining of the endogenous mouse protein; the external-side topology sits on row 15 |
| 2 | GO:0007156 homophilic cell-cell adhesion | IBA | KEEP_AS_NON_CORE | only the mouse substrate assay, "partially through homophilic mechanisms" |
| 3 | GO:0045202 synapse (is_active_in) | IBA | TOO_GENERAL | presynapse, presynaptic membrane and the PF–PC synapse are all asserted with the same qualifier |
| 4 | GO:0050808 synapse organization | IBA | ACCEPT | contactin-specific node; mouse KO loses excitatory synapses in cerebellum and hippocampus |
| 5 | GO:0007411 axon guidance | IBA | KEEP_AS_NON_CORE | CNTN6 acts on the Slit2 signal; its own KO delays rather than misroutes |
| 6 | GO:0030424 axon (is_active_in) | IBA | ACCEPT | parallel fibres and CST axons |
| 7 | GO:0070593 dendrite self-avoidance | IBA | MARK_AS_OVER_ANNOTATED | node too deep; see §5 |
| 8 | GO:0098632 cell-cell adhesion mediator activity | IBA | KEEP_AS_NON_CORE | trans partner unestablished; characterised partners are cis |
| 9 | GO:0005886 plasma membrane (located_in) | IEA | ACCEPT | same claim as row 1, same own-resolution ACCEPT |
| 10 | GO:0042734 presynaptic membrane | IEA | ACCEPT | SynGO IDA on mouse Cntn6; GPI anchor settles leaflet vs lumen |
| 11 | GO:0098688 PF-to-Purkinje synapse | IEA | ACCEPT | SynGO IDA; human CNTN6 is cerebellum-enriched |
| 12 | GO:0098793 presynapse | IEA | ACCEPT | names the side of the synapse; not imprecise on its own |
| 13 | GO:0007155 cell adhesion | TAS | TOO_GENERAL | GO:0007156, a descendant, is kept |
| 14 | GO:0007417 central nervous system development | TAS | KEEP_AS_NON_CORE | true, no descendant asserted, so not TOO_GENERAL |
| 15 | GO:0009897 external side of plasma membrane | ISS | NEW | GPI anchor + live-cell surface staining, biotinylation and PI-PLC release on the mouse orthologue; the subdomain row the SURFACEOME convention calls for |
| 16 | GO:0045747 positive regulation of Notch signaling pathway | IMP | NEW | human variants in human cells block NICD release |
| 17 | GO:0048018 receptor ligand activity | IMP | NEW | same evidence; the gene's only MF row is a family-level IBA |

`GO:0009897` external side of plasma membrane is now **row 15**, not a rejected
term. The earlier draft of these notes declined it on CLAUDE.md's bar against a
`NEW` term that is an ancestor or descendant of one the gene already carries,
QuickGO putting `GO:0005886` among the is_a/part_of ancestors of `GO:0009897` and
the gene carrying `GO:0005886` twice. That bar is scoped to `NEW` **process**
terms — it is the last bullet under "before proposing a NEW process term" — while
CLAUDE.md's cellular-component guidance says to be bold about the sub-compartment
and to **add** it beside the root term rather than substitute it, and
`projects/SURFACEOME.md` carries a maintainer-signed-off convention for exactly
this multi-source case (§1). The evidential objection also falls: the human
entry's anchor is `ECO:0000255`, which is why the row is `ISS` from mouse Cntn6
and cites the three PMID:21622556 Results experiments rather than the feature
table alone. Mouse Cntn6 carries no `GO:0009897` row of its own (QuickGO,
descendant-inclusive, 2026-12-24: zero rows on `UniProtKB:Q9JMB8`), which is why
the code is `ISS` and not `ISO`. What is left open is GO's coverage gap, and that
is what `suggested_questions` now records.

Terms considered and **rejected**:

- `GO:0046658` / `GO:0031225` anchored component terms — obsolete (§1).
- `GO:0098978` glutamatergic synapse and `GO:0097060` synaptic membrane — not
  proposed, but not on the ancestor/descendant bar, which is scoped to `NEW`
  process terms. Neither has evidence of its own to carry: the synaptic
  localisation on this gene is already annotated at the resolution the
  experiments reach, `GO:0098793` presynapse, `GO:0042734` presynaptic membrane
  and `GO:0098688` parallel fibre to Purkinje cell synapse, all projected from
  the same SynGO IDA rows, and nothing separate establishes a
  glutamatergic-synapse or synaptic-membrane claim that those three do not
  already make.
- `GO:0005112` Notch binding — the binding itself is only `ECO:0000250` on the
  human entry and no cached paper reports a direct CNTN6–NOTCH1 binding assay;
  left to `suggested_questions`.
- `GO:0007219` Notch signaling pathway — see §3.4.
- `GO:0005515` protein binding for the PTPRG interaction — excluded by the
  repository's protein-binding policy.

## 5. The dendrite self-avoidance row

This is the one row the review overrules, and the argument is a QuickGO count
rather than an intuition.

`GO:0070593` has **17 annotations on human gene products** (QuickGO, exact term,
taxon 9606, 2026-12-24). **14 of the 17 are IBA rows from this one node,
`PTN001296633`**, and they are BSG (basigin), CNTN2, CNTN4, CNTN6, DSCAM,
DSCAML1, EMB (embigin), IGSF9, MYPN (myopalladin), NEXN (nexilin), NPTN
(neuroplastin), PALLD (palladin), ROBO3 and ROBO4. Nexilin, myopalladin and
palladin are sarcomeric Z-disc proteins. The remaining three rows are two more on
DSCAM (ISS from `GO_REF:0000024` and IEA from `GO_REF:0000107`) and one on
tenascin-N by ISA, so no contactin has support for the term from outside this
node. A node that emits "dendrite self-avoidance" to the Z-disc is a node placed
above the clade whose evidence it rests on.

The seeds themselves are sound and that was checked, not assumed:
`FB:FBgn0033159` Dscam1 carries `GO:0070593` by IDA (`PMID:17482551`) and IMP
(`PMID:17851526`, `PMID:19794492`); `FB:FBgn0010473` tutl by IMP
(`PMID:19783736`); mouse Dscam (`UniProtKB:Q9ERC8`) and Dscaml1
(`UniProtKB:Q4VA61`) each by IMP from `PMID:19945391`. All four sit in the
DSCAM/turtle group. `GO:0070593` has no descendants (QuickGO), so a
descendant-inclusive check adds nothing, and **no contactin in any species carries
the term under an experimental code** — the contactin rows are all IBA from this
node.

Verdict `MARK_AS_OVER_ANNOTATED` rather than `REMOVE`: the gene does have a
dendrite phenotype (abnormal apical dendrite orientation in Cntn6-null mouse
visual cortex, PMID:18046458), so the row is not wholly disconnected from the
biology, and the fix belongs at the node rather than on this leaf. Filed as a
`WRONG_TERM` / `OVER_PROPAGATION` / `PROBABLE` defect against GO_CENTRAL with
`requested_change: CHECK`, `record: PANTHER:PTN001296633` and `slot:
paint_annotation` (the spelling the corpus already uses — `genes/human/CPLX3`,
`genes/human/PTPRU`, `genes/human/ADAM2`). `source_entities` names only ids that
appear in this row's own WITH/FROM column, as `projects/IBA_REVIEW.md` requires,
and the PANTHER node is recorded `UNRESOLVED` because `data.pantherdb.org` is
blocked here.

## 6. Source defects filed

1. **GO_CENTRAL** — `GO:0070593` at `PTN001296633`, over-propagation (§5).
2. **AFFINAGE** — `localization: GO:0005634 nucleus`. CNTN6 has no
   transmembrane or intracellular segment and is GPI-anchored at residue 999;
   the nuclear step in the mechanism the record itself describes is the Notch
   intracellular domain's, not CNTN6's. `DELETE_VALUE`, `CONFIRMED`.
3. **AFFINAGE** — `molecular_activity: GO:0060089 molecular transducer activity`.
   A GPI-anchored ectodomain cannot itself transduce across the membrane; the
   record's own narrative has PTPα and Notch1 doing the transducing.
   `DELETE_VALUE`, `PROBABLE`. (`GO:0098631` and `GO:0048018` in the same field
   are defensible and are not disputed.)
4. **AFFINAGE** — `citations: PMID:bio_10.1101_2025.10.09.681391` is a bioRxiv
   DOI dressed as a PMID. The record resolves: Europe PMC `PPR1100193`,
   `DOI:10.1101/2025.10.09.681391`. `REPOINT`, `CONFIRMED`.
5. **AFFINAGE** — `partners` omits latrophilin-1/ADGRL1 (PMID:28018171) and
   PTPRG (PMID:20133774, the only experimental interaction UniProt curates on
   the human entry). `ADD`, `CONFIRMED`.
6. **UNIPROT** — `CC SUBUNIT` on `UniProtKB:Q9UQ52` lists only PTPRG, and
   `CC FUNCTION`'s Notch1 statement is still `ECO:0000250` although human CNTN6
   variants were assayed in human cells in `PMID:38183624`. `ADD`, `PROBABLE`.

## 7. Curation gaps recorded here rather than as knowledge gaps

- Mouse Cntn6's `GO:0045747` row is IEP (`PMID:25074942`), while the
  functional Notch work (`PMID:15082708`, `PMID:38183624`) is not annotated to
  it in either species. A stronger experimental row on the mouse orthologue, and
  a human row, are curation work for MGI and GOA respectively.
- No contactin carries the CHL1, PTPα, latrophilin-1 or adropin interaction as a
  GO annotation in any species, although four papers establish them.
- `cache/go/terms.csv` in this checkout is stale (it was flagged in batch 3 for
  listing an obsolete term as live), so every obsoletion check here went to
  QuickGO instead.
- `reactome/R-HSA-447041.md` is absent, so the "CHL1 interactions" pathway the
  UniProt entry cross-references could not be read; it produces no GOA row on
  this gene, so nothing in the review depends on it.

## 8. Environment and limitations

`rest.uniprot.org`, `current.geneontology.org`, `data.pantherdb.org`,
`reactome.org`, `alliancegenome.org`, `informatics.jax.org`, `rest.genenames.org`
and `rest.ensembl.org` are blocked. QuickGO, Europe PMC, NCBI eutils, EBI dbfetch
and the EBI proteins API (flaky; dbfetch used instead) were reachable. Ancestry
was taken from QuickGO throughout, per the batch-9 finding that OLS and QuickGO
can return different ancestor sets; where a verdict turns on ancestry the query
and its date are named in the row's `reason`.
