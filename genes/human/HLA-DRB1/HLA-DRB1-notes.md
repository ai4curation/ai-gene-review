# HLA-DRB1 (P01911) — curation notes

Working journal for the review of the 147 GOA rows on P01911, the predominant beta chain of the
classical MHC class II molecule HLA-DR. Reviewed together with `genes/human/HLA-DRA/`, because the
two are the chains of one heterodimer and share most of their annotation rows; the two reviews are
kept consistent row for row, and every place where they differ is a place where the two genes
genuinely differ.

## Provider deep research was not available

No deep-research provider could be run for this gene in this environment: there is no API key for
any configured provider and the attempts timed out. Per `CLAUDE.md` ("NEVER write your own content
and name it `-deep-research-{provider}.md`") no `-deep-research-*.md` file has been created. The
synthesis below is my own, drawn from the cached publications in `publications/`, the cached
Reactome entries in `reactome/`, the UniProt flat file
`genes/human/HLA-DRB1/HLA-DRB1-uniprot.txt`, the PANTHER extract
`genes/human/HLA-DRB1/HLA-DRB1-phylo.yaml`, the family review
`interpro/panther/PTHR19944/PTHR19944-review.yaml`, and live QuickGO queries where a term's status,
ancestry or annotation set had to be checked.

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

---

## THE BIGGEST FINDING: four rows derived from keratin-17 papers

Four rows on this entry trace back to two papers about keratin 17. All four are removed, at
**CONFIRMED** confidence, with `WRONG_GENE_PRODUCT` source defects naming **KRT17,
UniProtKB:Q04695** as a *candidate* intended gene product.

| row | evidence | reference | what the reference is |
|---|---|---|---|
| `GO:0005200` structural constituent of cytoskeleton | TAS | PMID:1281771 | cytokeratin 17 gene characterisation |
| `GO:0005882` intermediate filament | TAS | PMID:1281771 | same |
| `GO:0008544` epidermis development | TAS | PMID:7539673 | keratin 16/17 mutations in pachyonychia congenita |
| `GO:0007010` cytoskeleton organization | IEA `GO_REF:0000108` | WITH/FROM `GO:0005200` | automatic MF→BP inference from the first row |

### What the papers say, read directly

PMID:1281771 opens: "Among the members of the cytokeratin (CK) subfamily of intermediate filament
(IF) proteins, CK 17 is remarkable as it is normally expressed in the basal cells of complex
epithelia but not in stratified or simple epithelia." It characterises a gene in the type I keratin
cluster, about 5 kbp upstream of the CK 16 gene: "The 5 kbp CK 17 gene with 8 exons and 7 introns
encodes a polypeptide of 432 amino acids with a calculated molecular weight of 48,000."

PMID:7539673: "Pachyonychia congenita (PC) is a group of autosomal dominant disorders characterized
by dystrophic nails and other ectodermal aberrations." … "Here, we show that a heterozygous missense
mutation in the helix initiation motif of K17 (Asn92Asp) co-segregates with the disease in this
kindred."

Neither abstract mentions HLA, MHC, or chromosome 6.

### Why HLA-DRB1 cannot be the subject

P01911 is a 266-residue single-pass type I membrane immunoglobulin-superfamily glycoprotein encoded
in the MHC on 6p21: signal peptide 1–29, extracellular beta-1 and C1-set Ig-like beta-2 domains
30–227, transmembrane helix 228–248, short cytoplasmic tail 249–266
[source: file:human/HLA-DRB1/HLA-DRB1-uniprot.txt "TRANSMEM 228..248"]. It has no coiled-coil
rod, no helix initiation or termination motif, and cannot polymerise into a 10 nm filament. Keratin
17 is a 432-residue cytosolic, non-membrane type I intermediate-filament protein on 17q. Unrelated in
sequence, fold, topology, compartment and chromosome.

### Confidence: why CONFIRMED despite abstract-only text

`full_text_available: false` for both papers. CLAUDE.md's licensed-confidence case is explicit: a
confident wrong-gene-product claim is defensible from a title, abstract or record when the unread
part of the paper could not overturn it — "a PMID whose title is on an unrelated subject" and "an
abstract that defines the entity as another protein". Both bullets apply in the strongest available
form. These abstracts do not merely *fail to mention* HLA-DRB1; they state that their subject is a
cytokeratin. No unread figure, table or supplement of a cytokeratin-17 gene characterisation could
make an MHC class II beta chain a structural constituent of the cytoskeleton.

### The resource-level check (CLAUDE.md: "an annotation pattern is a lead, never the proof")

Three checks, all against QuickGO on 2026-12-26.

**1. Reference-level view.** Querying GOA by reference, `UniProtKB:P01911` is the **only** gene
product in the whole of GOA citing PMID:1281771 (two rows: `GO:0005200`, `GO:0005882`) or
PMID:7539673 (one row: `GO:0008544`). KRT17 cites neither. So this is *not* a deliberate family-wide
practice, *not* a same-day batch across a family, and *not* a case where the same row sits correctly
on the right gene as well. It is confined to one protein.

**2. Are the same rows already on KRT17?** No, and this is the informative part. Queried by exact
term, `UniProtKB:Q04695` carries **none** of `GO:0005200`, `GO:0005882`, `GO:0008544` or
`GO:0007010`. It carries the *more specific descendants*, from better evidence:

- `GO:0045095` keratin filament — IBA, `GO_REF:0000033`, node PTN002757528
- `GO:0045109` intermediate filament organization — IBA, `GO_REF:0000033`, node PTN008383948
- `GO:0031069` hair follicle morphogenesis — ISS (`GO_REF:0000024`) and IEA, from mouse Q9QWL7

**A clean negative across four terms is exactly the failure mode CLAUDE.md warns about** (the GZMB
case), so I confirmed the query shape can return positives before trusting it: the identical query
against P01911 for `GO:0005882` returns the row under review, and against Q04695 for `GO:0045095` and
`GO:0045109` returns KRT17's own rows. The negative is real.

This settles the requested change. Because KRT17 already holds the deeper terms from independent
evidence, **repointing** these rows to KRT17 would only add redundant ancestor terms. So the request
is `DELETE_ROW` on P01911, not `REPOINT`, and KRT17 is named as the **candidate** intended gene —
inferred from the papers' stated subject, with neither paper read in full, exactly as CLAUDE.md
requires.

**3. The batch, as a lead.** From the GOA tsv (consulted for dates and `assigned_by` only — never
cited as evidence), all three primary rows were made by **UniProt on 2019-12-20**. The same window
holds five rows from **PMID:15795121, "HLA DR B1*04, *07-restricted epitopes on *Keratin 17* for
autoreactive T cells in psoriasis"** (four on 2019-12-19, one on 2019-12-20). *That* paper is a
genuine HLA-DRB1 study: DRB1*04/*07 presenting keratin-17 peptides to autoreactive T cells. It is
the plausible bridge by which keratin 17's own references entered this entry's reference list. I
record this as the likely mechanism and nothing more — per CLAUDE.md the pattern is a lead, and the
proof is the content of the two abstracts.

### The HLA-DRA asymmetry, and what it implies

HLA-DRA carries **no** counterpart row — not `GO:0005200`, `GO:0005882`, `GO:0008544` or
`GO:0007010` — and neither keratin paper appears anywhere in its reference list. That is itself
evidence about the nature of the error. If the mis-assignment reflected anything about MHC class II
biology, or about how the DR heterodimer is annotated as a complex, it would have reached **both
chains of the same molecule**: every other claim in these two reviews that is really about the
heterodimer appears on both. It reached one chain's reference list only. That is the shape of a
per-paper mis-keying into one entry, not of a biological claim about the molecule — and it rules out
the one alternative reading on which these rows could have been defensible.

### `GO:0007010` falls with its parent

The cytoskeleton-organization row is `IEA` under `GO_REF:0000108` with `WITH/FROM: GO:0005200` —
the logical inter-ontology inference that turns a molecular function into the process it implies.
It contributes no independent evidence and inherits the defect exactly. Once `GO:0005200` is
withdrawn the pipeline has nothing to infer from and will not regenerate it, so the defect is filed
against GOC with `requested_change: DELETE_ROW` and no separate request against the pipeline, which
is working correctly on a wrong input.

---

## The standing trap: polymorphism

HLA-DRB1 is among the most polymorphic loci in the human genome, and UniProt is explicit about where
the variation sits: "Highly polymorphic. Polymorphic residues encode for the beta-1 domain of the
peptide-binding cleft, where they contribute to variations in peptide binding and TCR recognition
among different alleles. The sequence shown is that of DRB1*15:01."
[file:human/HLA-DRB1/HLA-DRB1-uniprot.txt]

The record carries **thirteen separate allele-specific FUNCTION blocks** (DRB1*01:01, *03:01,
*04:01, *04:02, *04:04, *04:05, *05:01, *07:01, *11:01, *13:01, *15:01, *15:02, plus a
microbial-infection block). These are the best guide available to which literature results are
allele-specific, and I used them row by row. Where allele-specificity changed a grade or a caveat:

| row | allele | effect on the grade |
|---|---|---|
| `GO:0032831` Treg differentiation (PMID:28467828) | DRB1*01:01 | the paper's point is a *protective allele acting dominantly*; as allele-specific as results in this gene get → KEEP_AS_NON_CORE with that said plainly |
| `GO:0002842` anti-tumour T cell response (PMID:30282837) | DRB1*07:01 | allele-resolved KRAS G12V neoantigen → KEEP_AS_NON_CORE |
| `GO:2000516`, `GO:0019886` IDA (PMID:15265931) | DRB1*04 (UniProt: *04:01) | restriction mapped; `GO:0019886` still ACCEPT because the allele sets *which* peptide, not *whether* presentation happens, and a second IDA on a different allele panel carries the same term |
| `GO:0002437`, `GO:0042088`, `GO:0032689`, `GO:0042130`, `GO:0007165` (PMID:15795121) | DRB1*04, *07 | disease-associated haplotype in psoriasis, not the gene's normal function |
| `GO:0030247`, `GO:0042605` IDA, `GO:0009897`, `GO:0006955` IDA, `GO:0032653`, `GO:0032673`, `GO:0051262` (PMID:20543955, PMID:21502329) | DRB1*15:01 | this is the allotype UniProt *displays* for P01911, so these are on the reference sequence — worth saying, because it means the allele caveat is weakest here |
| `GO:0042608`, `GO:0001772`, `GO:0001916`, `GO:0002469` (PMID:29884618) | DRB1*01:01, *11:01, *15:01 | **three** allotypes, and the paper's conclusion is that recognition was driven by epitope contacts rather than allele-specific surface — this *removes* the allele concern and is why `GO:0042608` is a confident core function |

Equally important is the complex-level reading. Peptide binding, TCR binding and polysaccharide
binding are all measured on the assembled **αβ heterodimer**, because a single chain has no groove.
None of these rows carries `contributes_to` in GOA — they are all `enables` — so I kept the GOA
qualifier and said in each `reason` that the activity belongs to the dimer and this chain supplies
half of it, recording it in `core_functions` alongside `in_complex: GO:0042613`.

Where a genotype–phenotype association was dressed as an experimental code, the row went. Six of the
nine REMOVEs are of that kind.

---

## Groups the 147 rows fall into

| group | rows | action |
|---|---|---|
| plasma membrane (`GO:0005886`) | 26 | ACCEPT |
| lysosomal membrane (`GO:0005765`) | 12 | ACCEPT |
| MHC class II protein complex (`GO:0042613`) | 8 | ACCEPT |
| peptide antigen binding (`GO:0042605`) | 7 | ACCEPT |
| trans-Golgi network membrane (`GO:0032588`) | 6 | KEEP_AS_NON_CORE |
| immune response (`GO:0006955`) | 6 | KEEP_AS_NON_CORE |
| lumenal side of ER membrane (`GO:0098553`) | 5 | KEEP_AS_NON_CORE |
| late endosome membrane (`GO:0031902`) | 4 | ACCEPT |
| peptide assembly with MHC II (`GO:0002503`) | 4 | ACCEPT |
| membrane (`GO:0016020`) | 4 | TOO_GENERAL |
| the keratin-17 set | 4 | REMOVE |
| other itinerary membranes, vesicle terms, exosome | 17 | KEEP_AS_NON_CORE |
| T cell / immune process terms | 14 | mostly KEEP_AS_NON_CORE |
| the rest (MF, BP, single rows) | 30 | mixed |

56 rows carry `TAS`, 49 of them Reactome events and 7 from publications; 26 rows assert plasma membrane.
The repetition is Reactome's MHC class II antigen-presentation pathway enumerated reaction by
reaction, plus the T cell receptor signalling events in which the finished complex is a participant.
I graded the location rows as one group.

### The one trafficking itinerary

ER assembly with CD74 → COPII vesicle → Golgi → trans-Golgi network → (directly, or via the plasma
membrane and clathrin-mediated re-internalisation) → late endosome/lysosome (MIIC) → surface. This
is exactly what UniProt's curated SUBUNIT text says: "The complex of MHCII and CD74/Ii is transported
in vesicles from ER to Golgi to lysosomes, where it encounters antigenic peptides generated via
proteolysis of endocytosed antigens." [file:human/HLA-DRB1/HLA-DRB1-uniprot.txt], and the
SUBCELLULAR LOCATION note repeats it.

Core locations (ACCEPT): plasma membrane, external side of plasma membrane, cell surface, lysosomal
membrane, late endosome membrane, immunological synapse. Everything else on the route is
KEEP_AS_NON_CORE: Golgi membrane, TGN membrane, lumenal side of ER membrane, ER membrane, ER-to-Golgi
transport vesicle membrane, transport vesicle membrane, endocytic vesicle membrane, clathrin-coated
endocytic vesicle membrane, autolysosome membrane, extracellular exosome.

**Fourteen of the 26 plasma-membrane rows are Reactome T cell receptor signalling events** (ITAM
phosphorylation, ZAP-70, Lck, LAT, SLP-76, PLC-gamma1, PKC theta, PD-1, PTPN22). Their chemistry is
done by T-cell kinases and phosphatases; MHC class II appears only as the peptide-MHC participant on
the opposing APC membrane. Useless as process evidence, perfectly good as location evidence.

**`GO:0016020` membrane → TOO_GENERAL (4 rows).** Not a root organelle term, so ordinary rules apply.
Ancestry checked live: `GO:0005886`, `GO:0005765`, `GO:0031902`, `GO:0005789` and `GO:0001772` are all
`is_a` descendants of `GO:0016020` (QuickGO, 2026-12-26). Every specific membrane is asserted and
kept, so the generic term is entailed and says nothing.

**`GO:0005576` extracellular region → TOO_GENERAL (1 row).** `GO:0070062` extracellular exosome is
asserted on three kept rows and is a descendant of `GO:0005576` (checked live). A type I membrane
protein in a colostrum aqueous fraction is almost certainly in vesicles, which the exosome rows
already say.

**`GO:0007165` signal transduction → TOO_GENERAL (2 rows).** `GO:0050852` T cell receptor signaling
pathway is asserted and kept, and is a descendant of `GO:0007165` (checked live). HLA-DRA has no
`GO:0007165` row, so no cross-gene inconsistency arises.

**`GO:0006955` immune response → KEEP_AS_NON_CORE (6 rows), not TOO_GENERAL.** I checked whether the
specific presentation terms entail it: `GO:0019886`'s ancestors are GO:0002478, GO:0002504,
GO:0048002, GO:0019882, GO:0019884, GO:0002495, GO:0002376 — **`GO:0006955` is not among them**
(QuickGO, 2026-12-26). So the general term is not entailed, TOO_GENERAL does not apply, and CLAUDE.md's
rule governs instead: a general term that is as precise as its own evidence allows is kept. These
references are haplotype-sequencing papers, HLA-typing association studies and a domain-signature
mapping. Graded identically on HLA-DRA's three rows.

**HLA-DRB1 has no `GO:0005764` lysosome row** (HLA-DRA does, and keeps it under the root-organelle
policy), and **no `GO:0031901` early endosome membrane row** (HLA-DRA has two). Both asymmetries are
just which evidence happened to be curated on which chain.

---

## The polysaccharide row — read in full

`GO:0030247` polysaccharide binding, IDA, PMID:21502329, full text cached and read.

The paper titrated biotinylated low-molecular-weight polysaccharide A (PSA) from *Bacteroides
fragilis* against purified recombinant HLA-DR2 and a conventional peptide control (MBPp) in the same
quantitative assay. "Both native N-glycans and the HLA-DR2 protein backbone are required for PSA
binding." [PMID:21502329] Bacterially expressed, non-glycosylated DR2 bound peptide **better** and
polysaccharide much worse: "We found that PSA binding to Bac-DR2 was significantly reduced compared
with the fully glycosylated UNT-DR2, whereas the binding of MBPp increased with the Bac-DR2"
[PMID:21502329]. Glycan-trimming inhibitors cost about 75% of polysaccharide binding with no change
in peptide binding, and PSA bound none of 320 glycans on a Consortium for Functional Glycomics array:
"Furthermore, it is clear that neither the MHCII protein backbone nor the N-glycans are independently
sufficient for GlyAg binding." [PMID:21502329] In vivo, kifunensine-treated mice failed to expand
GlyAg-specific T cells, and transfer of normally glycosylated APCs rescued them.

So **yes, the gene product binds the polysaccharide**, and HLA-DRB1 contributes both half the groove
and its own N-glycan at Asn-48 [source: file:human/HLA-DRB1/HLA-DRB1-uniprot.txt "CARBOHYD 48"].
Two qualifications shape the grade:

- complex-level: the ligand is read by the assembled dimer *plus* its glycans, not by either chain;
- allele: the molecule was DR2 = DRA*01:01 + **DRB1*15:01**. That is the allotype UniProt displays for
  P01911, so this is on the reference sequence rather than a divergent allele — but nothing here shows
  that other DRB1 allotypes bind zwitterionic polysaccharides, and since the polymorphic residues line
  the cleft they may well not.

→ **KEEP_AS_NON_CORE**, identically to HLA-DRA, with the allele caveat recorded here only (the alpha
chain is effectively invariant). **HLA-DRB1 carries no `GO:0002504` row**, so the MODIFY to
`GO:0002505` discussed in the HLA-DRA notes applies to the alpha chain only.

---

## The IBA rows — sound, and deliberately the opposite verdict from HLA-DM

Nine IBA rows, all from PANTHER node **PTN000460629**, the PTHR19944 ("MHC CLASS II-RELATED") family
root: `GO:0002503`, `GO:0005765`, `GO:0019886`, `GO:0023026`, `GO:0031902`, `GO:0042605`,
`GO:0042613`, `GO:0050778`, `GO:0050870`.

From `file:human/HLA-DRB1/HLA-DRB1-phylo.yaml`: HLA-DRB1 is leaf PTN002500567 in subfamily
PTHR19944:SF99 — the largest subfamily in the family, 53 leaves — 14 steps below the node across 3
duplications; no PAINT losses lie on its lineage; **HLA-DRB1 is itself a seed of eight of the nine
IBDs** and is inside the clade the seeds span in every case. Per CLAUDE.md that self-seeding is a
marker of experimental grounding on the target, never circularity.

No IBA row is overruled, so no tree argument against a placement is needed anywhere in this review.

The family review `interpro/panther/PTHR19944/PTHR19944-review.yaml` **positively supports** these
rows: PTN000460629 is recorded as a SOUND placement for both `GO:0042613` and `GO:0042605`, and
`GO:0042605` is scoped `SUBFAMILY_ONLY` to six classical subfamilies including **PTHR19944:SF99**
(DRB1 beta) and PTHR19944:SF86 (DR alpha) — "Classical MHC class II alpha and beta chains
(PTN000460629) jointly form the open-ended alpha1-beta1 peptide-binding groove that binds 10-30
residue antigenic peptides" [file:interpro/panther/PTHR19944/PTHR19944-review.yaml].

This is the **opposite verdict** from the one the same term earns on HLA-DMA and HLA-DMB in this same
PR, and that is correct rather than inconsistent: the classical chains are the subfamilies the node
was seeded from, whereas DM and DO are non-classical chaperones the family-root placement reaches by
over-propagation.

One IBA row is graded down for a different reason. `GO:0023026` MHC class II protein complex binding
is seeded only by HLA-DOA, HLA-DOB, HLA-DMA and HLA-DMB — the four non-classical chaperone chains,
whose ligand *is* the assembled classical molecule. Propagated to the classical chains it conflates
catalyst with substrate. But the term is **true** of HLA-DRB1 for an independent, curated reason:
HLA-DR binds the HLA-DM heterodimer directly ("Interacts with HLA-DM heterodimer; this interaction is
direct" [file:human/HLA-DRB1/HLA-DRB1-uniprot.txt]), and HLA-DM is itself an MHC class II protein
complex. So KEEP_AS_NON_CORE with a `ROLE_CONFLATION` propagation review, not REMOVE — which also
means no family/gene disagreement arises.

---

## T cell and immune process rows

The question for each is which entity performs the step. A peptide–MHC class II complex is the
**ligand** the TCR reads; the differentiation, proliferation, cytokine output and killing are
executed by the T cell. The DR molecule does perform a step — it binds and displays the peptide — so
these are not false, but they sit downstream of the gene's own activity.

- **KEEP_AS_NON_CORE**: `GO:0001916`, `GO:0002437`, `GO:0002842`, `GO:0006955` (×6), `GO:0006959`,
  `GO:0032831`, `GO:0042088`, `GO:0043382`, `GO:0045622`, `GO:0045657`, `GO:0050778`, `GO:0050852`,
  `GO:0050870`, `GO:2000516`, `GO:0002491`.
- **ACCEPT**: `GO:0002469` myeloid dendritic cell antigen processing and presentation (×2) — unlike
  the rest, this term names the *presenting* step itself, and both rows are direct demonstrations of
  it in dendritic cells (PMID:29884618 across three allotypes; PMID:30282837 with neoantigens).
- **MARK_AS_OVER_ANNOTATED**: `GO:0032653` and `GO:0032673` (IL-10 and IL-4 production — the cytokine
  shift is a property of the immunotherapy regimen and of the T cells, read out *through* a *15:01
  tetramer rather than caused by the HLA molecule); `GO:0032689` and `GO:0042130` (see the sign
  problem below).
- **MODIFY**: `GO:0030225` macrophage differentiation → `GO:0045651` positive regulation of macrophage
  differentiation. The experiment is good — CD4 ligation by MHC class II was the manipulated variable,
  MAPK and Src inhibition blocked the outcome, MHC class II on activated endothelial cells sufficed —
  but the cell that differentiates is the monocyte, so the relation is regulation. The sibling row
  `GO:0045657` from the same reference already takes the regulation form and is kept.

### A sign problem in PMID:15795121

Two rows from the psoriasis study assert *negative* regulation: `GO:0032689` negative regulation of
type II interferon production and `GO:0042130` negative regulation of T cell proliferation. The
paper's Results state the opposite: "Four epitopes--S1 (118-132), S2 (169-183), S4 (323-337) and S4
(348-362) can stimulate the proliferation and interferon-gamma production of psoriatic T cells more
effectively than other epitopes (p<0.01)" [PMID:15795121]. Both readouts go **up**.

I did not use this to assert replacement terms. The abstract gives the Results in full and states the
direction explicitly, but the full text was not read, so each row carries a `WRONG_TERM` source
defect at **PROBABLE** confidence with `requested_change: CHECK`, naming `GO:0032729` and
`GO:0042102` as the sign-corrected terms *if* a regulation term is to be kept from this reference at
all — and saying plainly that in my view neither sign is a good annotation, because the IFN-gamma and
the proliferation are the T cell's. The review action is MARK_AS_OVER_ANNOTATED rather than MODIFY,
because I would not ACCEPT either replacement.

---

## `GO:0005515` bare protein binding (3 rows): 2 MODIFY, 1 REMOVE

The policy forbids `MARK_AS_OVER_ANNOTATED` here and prefers MODIFY where the cited paper supports a
more informative function.

- IPI with UniProtKB:P01730 (CD4), PMID:27114505 → **MODIFY → `GO:0042609` CD4 receptor binding**.
  UniProt: "Interacts (via beta-2 domain) with CD4 coreceptor (via Ig-like V-type domain); this
  interaction is of exceptionally low affinity yet necessary for optimal recognition of antigenic
  peptides." The gene already carries `GO:0042609` on its own IPI row, and HLA-DRA's equivalent row is
  modified to the same term.
- IPI with P01903 (the alpha chain) and P02458 (COL2A1), PMID:9354468 → **MODIFY → `GO:0042605`
  peptide antigen binding**. The structure resolves a COL2A1-derived self peptide in the
  DRA*01:01/DRB1*04:01 groove.
- IPI with P0A0M0 (staphylococcal enterotoxin H), PMID:21081917 → **REMOVE**. The interaction is real
  and curated in detail, but **GO has no molecular function for superantigen binding**. I searched
  (2026-12-26): the only related term is the process `GO:0042722` alpha-beta T cell activation by
  superantigen, which names the outcome rather than the binding, and `GO:0001948` glycoprotein binding
  has been **merged into `GO:0005515` itself** — so it is not an option either. The protein-binding
  policy's default therefore applies: remove as uninformative, which does not say the interaction is
  false. Raised as an ontology gap in `suggested_questions`.

---

## Checks run

- **Reactome**: all 39 `Reactome:R-HSA-*` ids cited by this review were confirmed present under
  `reactome/` before being quoted. None is missing, so nothing had to fall back to `UNDECIDED`.
- **Term status and ancestry** (QuickGO, 2026-12-26): `GO:0045651` and `GO:0042609` live;
  `GO:0032729` and `GO:0042102` live (named only in `CHECK` defects, not asserted);
  `GO:0005886`/`GO:0005765`/`GO:0031902`/`GO:0005789`/`GO:0001772` confirmed descendants of
  `GO:0016020`; `GO:0070062` confirmed a descendant of `GO:0005576`; `GO:0050852` confirmed a
  descendant of `GO:0007165`; `GO:0019886` confirmed **not** a descendant of `GO:0006955`;
  `GO:0001948` confirmed merged into `GO:0005515`.
- **KRT17 comparator** (QuickGO, 2026-12-26): Q04695 carries none of the four faulted terms but does
  carry `GO:0045095`, `GO:0045109` and `GO:0031069`; the query shape was verified able to return
  positives before the negative was trusted.
- **No `-goa.tsv` is cited anywhere in `supported_by`.** The tsv was consulted only for annotation
  dates and `assigned_by`, which is reasoning material, not evidence.

## Open for a maintainer

1. **The four keratin-17 rows** are the headline: filed against UNIPROT (three) and GOC (one) at
   CONFIRMED confidence with `DELETE_ROW`. KRT17/Q04695 is named as a *candidate* intended gene, not a
   determination. Someone with the full texts should confirm before the request is sent.
2. **GO has no molecular function term for superantigen binding by MHC class II.** Three well
   characterised interaction classes (staphylococcal enterotoxins, EBV gp42) currently have nowhere
   to go. `suggested_questions` records it.
3. **Allele-specific function has no machine-readable home.** UniProt carries thirteen allele-specific
   FUNCTION blocks for this gene, and a large share of its experimental annotations rest on one
   allotype. The `isoform:` mechanism does not apply, since these are alleles of one gene rather than
   splice variants of one sequence. Raised in `suggested_questions`.
4. **Six evidence-code problems are filed as `CHECK` queries rather than corrections**
   (`GO:0006955` IMP and IDA, `GO:0006959` IMP, `GO:0042609` WITH/FROM, and the two sign queries on
   `GO:0032689`/`GO:0042130`), because the claims themselves are true or the full text was not read.
   A curator may reasonably take some of those further than I did.
