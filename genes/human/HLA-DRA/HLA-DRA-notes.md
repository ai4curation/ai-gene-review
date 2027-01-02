# HLA-DRA (P01903) — curation notes

Working journal for the review of the 124 GOA rows on P01903, the alpha chain of the classical
MHC class II molecule HLA-DR. Reviewed together with `genes/human/HLA-DRB1/`, because the two are
the chains of one heterodimer and share most of their annotation rows; the two reviews are kept
consistent row for row.

## Provider deep research was not available

No deep-research provider could be run for this gene in this environment: there is no API key for
any configured provider and the attempts timed out. Per `CLAUDE.md` ("NEVER write your own content
and name it `-deep-research-{provider}.md`") no `-deep-research-*.md` file has been created. The
synthesis below is my own, drawn from the cached publications in `publications/`, the cached
Reactome entries in `reactome/`, the UniProt flat file
`genes/human/HLA-DRA/HLA-DRA-uniprot.txt`, the PANTHER extract
`genes/human/HLA-DRA/HLA-DRA-phylo.yaml`, the family review
`interpro/panther/PTHR19944/PTHR19944-review.yaml`, and live QuickGO queries where a term's
status, ancestry or annotation set had to be checked.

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

## What the gene product is

The DR alpha chain is a 254-residue precursor with a 25-residue signal peptide, an extracellular
region of 191 residues organised into an alpha-1 domain and a C1-set Ig-like alpha-2 domain, a
single transmembrane helix and a 15-residue cytoplasmic tail
[source: file:human/HLA-DRA/HLA-DRA-uniprot.txt "TOPO_DOM 26..216"], a topology first deduced
from the cDNA and gene sequences [source: PMID:6812963 "The extracellular portion, with carbohydrate moieties linked to Asn78 and Asn118, seems to be organized into two domains."] [source: PMID:6304715 "Fifteen amino acids (residues 215-229) reside on the cytoplasmic side of the plasma membrane."].

It functions only as half of a heterodimer: UniProt states "Heterotrimer that consists of an alpha
chain HLA-DRA, a beta chain HLA-DRB and a peptide (peptide-MHCII)"
[file:human/HLA-DRA/HLA-DRA-uniprot.txt], and "The alpha-1 domain is a structural part of the
peptide-binding cleft. It contains one alpha helix and 4 beta sheets, respectively forming part of
the wall and the floor of the peptide-binding cleft."

**The decisive asymmetry with HLA-DRB1 is polymorphism.** UniProt records for the alpha chain: "The
following alleles of DRA are known: DRA*01:01 and DRA*01:02. The sequence shown is that of
DRA*01:02." Two alleles, differing outside the groove. For the beta chain the same field reads
"Highly polymorphic. Polymorphic residues encode for the beta-1 domain of the peptide-binding
cleft". This matters throughout the review: an allele-specific result (DR2, DRB1*04, DRB1*15:01 …)
qualifies a claim about **HLA-DRB1**, but not a claim about HLA-DRA, because every HLA-DR allotype
carries the same alpha chain. Where a row's evidence came from one allotype I say so, and I say
which chain the caveat lands on.

## Groups the 124 rows fall into

| group | rows | action |
|---|---|---|
| plasma membrane (`GO:0005886`) | 27 | ACCEPT |
| lysosomal membrane (`GO:0005765`) | 12 | ACCEPT |
| MHC class II protein complex (`GO:0042613`) | 8 | ACCEPT |
| peptide antigen binding (`GO:0042605`) | 8 | ACCEPT |
| trans-Golgi network membrane (`GO:0032588`) | 6 | KEEP_AS_NON_CORE |
| lumenal side of ER membrane (`GO:0098553`) | 5 | KEEP_AS_NON_CORE |
| late endosome membrane (`GO:0031902`) | 5 | ACCEPT |
| extracellular exosome (`GO:0070062`) | 5 | KEEP_AS_NON_CORE |
| peptide assembly with MHC II (`GO:0002503`) | 4 | ACCEPT |
| other itinerary membranes, vesicle terms | 12 | KEEP_AS_NON_CORE |
| T cell process terms | 7 | KEEP_AS_NON_CORE |
| the rest (MF, BP, single rows) | 25 | mixed |

49 rows carry `TAS` and all of them are Reactome events; 27 rows assert plasma membrane. The
repetition is Reactome's MHC class II antigen presentation pathway enumerated event by event: the
39 distinct `R-HSA-*` ids cited here are the individual reactions of one itinerary, from
`Formation of MHC II alpha beta heterodimer` to `Transport of antigen loaded MHC II molecules to
surface`, plus the T cell receptor signalling events in which the finished complex is a
participant. I graded the location rows as one group: the itinerary is real, and the rows differ only in which
step of it names the compartment.

### The one trafficking itinerary

ER assembly with CD74 → COPII vesicle → Golgi → trans-Golgi network → (directly, or via the plasma
membrane and clathrin-mediated re-internalisation) → late endosome/lysosome (MIIC) → surface. This
is exactly what UniProt's curated SUBUNIT text says: "The complex of MHCII and CD74/Ii is
transported in vesicles from ER to Golgi to lysosomes, where it encounters antigenic peptides
generated via proteolysis of endocytosed antigens."
[file:human/HLA-DRA/HLA-DRA-uniprot.txt], and the SUBCELLULAR LOCATION note repeats it: "The MHCII
complex transits through a number of intracellular compartments in the endocytic pathway until it
reaches the cell membrane for antigen presentation".

Core locations (ACCEPT): plasma membrane, lysosomal membrane, late endosome membrane, lysosome,
immunological synapse, cell surface. Everything else on the route is KEEP_AS_NON_CORE: Golgi
membrane, TGN membrane, lumenal side of ER membrane, ER membrane, early endosome membrane, ER-to-
Golgi transport vesicle membrane, transport vesicle membrane, endocytic vesicle membrane,
clathrin-coated endocytic vesicle membrane, autolysosome membrane, extracellular exosome.

**`GO:0016020` membrane is the only `TOO_GENERAL`.** It is not a root organelle term, so ordinary
rules apply, and ancestry was checked live: `GO:0005886`, `GO:0005765`, `GO:0031902`, `GO:0005789`
and `GO:0001772` are all `is_a` descendants of `GO:0016020` (QuickGO ancestors, 2026-12-26). Every
specific membrane is asserted and kept, so the generic term is entailed and says nothing.

**`GO:0005764` lysosome is NOT `TOO_GENERAL`.** It is one of the five root organelle terms covered
by `projects/ORGANELLES.md`: the organelle claim is informative in its own right, is never reduced
to a sub-compartment, and the IDA here comes from a co-localisation assay that cannot resolve
membrane from lumen — exactly the case the policy addresses. ACCEPT.

**Fourteen of the 27 plasma-membrane rows are Reactome T cell receptor signalling events** (ITAM
phosphorylation, ZAP-70, Lck, LAT, SLP-76, PLC-gamma1, PKC theta, PD-1, PTPN22). Their chemistry is
done by T-cell kinases and phosphatases; MHC class II appears only as the peptide-MHC participant on
the opposing APC membrane. That makes them useless as process evidence and perfectly good as
location evidence, and I graded them on that basis.

## The polysaccharide pair — read in full

`GO:0030247` polysaccharide binding and `GO:0002504` antigen processing and presentation of peptide
or polysaccharide antigen via MHC class II, both IDA on PMID:21502329, whose full text is cached.

What the paper actually did: biotinylated low-molecular-weight polysaccharide A (PSA) from
*Bacteroides fragilis* was titrated against purified recombinant HLA-DR2 and against a conventional
peptide control (MBPp) in the same quantitative binding assay. "Both native N-glycans and the
HLA-DR2 protein backbone are required for PSA binding." [PMID:21502329] Bacterially expressed,
non-glycosylated DR2 bound peptide **better** and polysaccharide much worse: "We found that PSA
binding to Bac-DR2 was significantly reduced compared with the fully glycosylated UNT-DR2, whereas
the binding of MBPp increased with the Bac-DR2" [PMID:21502329]. Glycan-trimming inhibitors cost
about 75% of polysaccharide binding with no change in peptide binding. And PSA bound none of 320
glycans on a Consortium for Functional Glycomics array: "Furthermore, it is clear that neither the
MHCII protein backbone nor the N-glycans are independently sufficient for GlyAg binding."
[PMID:21502329] In vivo, kifunensine-treated mice failed to expand GlyAg-specific T cells and
transfer of normally glycosylated APCs rescued them.

So **yes, the gene product binds the polysaccharide**, and the binding needs its own N-glycans
(HLA-DRA carries CARBOHYD sites at Asn-103 and Asn-143). Two things shape the grade rather than the
truth:

- the assay is on the assembled alpha-beta dimer plus glycans, so this is complex-level evidence;
- the molecule assayed was DR2 = DRA*01:01 + DRB1*15:01, one allotype. On the DRA side that is not
  an allele caveat at all (the chain is invariant); on the DRB1 side it is, and I say so there.

`GO:0030247` → **KEEP_AS_NON_CORE**: a real, directly measured second ligand class of the groove,
but not the activity the molecule evolved for.

`GO:0002504` → **MODIFY → `GO:0002505`** antigen processing and presentation of polysaccharide
antigen via MHC class II (checked live: live, not obsolete, `is_a` child of `GO:0002504`; QuickGO
2026-12-26). The precomposed term is a disjunction — peptide *or* polysaccharide — and this row's
own evidence is wholly the polysaccharide arm. The peptide arm is separately asserted and kept on
`GO:0019886` (exogenous) and `GO:0002491` (endogenous), so nothing is lost;
`review.decomposed_into` records that with `in_core_functions: true`. I considered CLAUDE.md's rule
that a decomposed precomposed term with a non-core replacement should be kept rather than modified,
and judged it inapplicable: that rule governs "X involved in Y" classes reduced to their genus X,
whereas this is an ordinary `is_a` specialisation, and the action has to match the reason — which
is that the disjunction is imprecise for this row's evidence.

HLA-DRB1 has no `GO:0002504` row, so the refinement is recorded on the alpha chain only; the
polysaccharide **binding** row exists on both and is graded identically.

## `GO:0050890` cognition — REMOVE

IMP, PMID:23227193, assigned by UniProt 2014-05-13. Full text cached (PMC3515604) and read.

The study is a copy-number-variation case/control analysis of neuropathologically verified
Alzheimer's brains. Its entire statement about this gene: "The HLA-DRA gene was overlapped by
deletions in nine cases (uncorrected P = 0.0140; one-sided). This gene was also found to be
overlapped by deletions in two controls in the ADNI study." [PMID:23227193] An uncorrected,
one-sided p-value, and the same deletions present in controls of the authors' own companion cohort.

No cognitive phenotype was measured as a function of the gene product; no mutant allele was
characterised; no mechanism was proposed. The IMP code does not describe this evidence — there is
no mutant phenotype, only a CNV burden analysis — but recoding would not save the row, because the
participation test fails independently: cognition is performed by neurons and circuits, and even a
genuine immune contribution to Alzheimer's pathology would place the gene upstream of a disease
process rather than inside cognition. Association is not participation.

Action **REMOVE**, with a `WRONG_EVIDENCE_CODE` source defect against UNIPROT at **CONFIRMED**
confidence and `requested_change: DELETE_ROW`. The confidence is justified by having read the full
text: nothing unread could convert a CNV association into an assay of the product.
`reference_review` for PMID:23227193 is `relevance: NONE`, `correctness: MISCITED`.

## The IBA rows — sound, and deliberately the opposite verdict from HLA-DM

Nine IBA rows, all from PANTHER node **PTN000460629**, the PTHR19944 ("MHC CLASS II-RELATED")
family root: `GO:0002503`, `GO:0005765`, `GO:0019886`, `GO:0023026`, `GO:0031902`, `GO:0042605`,
`GO:0042613`, `GO:0050778`, `GO:0050870`.

From `file:human/HLA-DRA/HLA-DRA-phylo.yaml`: HLA-DRA is leaf PTN002500596 in subfamily
PTHR19944:SF86, 13 steps below the node across 2 duplications; no PAINT losses lie on its lineage;
**HLA-DRA is itself a seed of eight of the nine IBDs** and is inside the clade the seeds span in
every case. Per CLAUDE.md that self-seeding is a marker of experimental grounding on the target, not
circularity, and must never be called `CIRCULAR_OR_REDUNDANT`.

No IBA row is overruled, so no tree argument against a placement is needed anywhere in this review.

The family review `interpro/panther/PTHR19944/PTHR19944-review.yaml` **positively supports** these
rows: it records PTN000460629 as a SOUND placement for both `GO:0042613` and `GO:0042605`, and
scopes `GO:0042605` `SUBFAMILY_ONLY` to six classical subfamilies that include PTHR19944:SF86 (DR
alpha) and PTHR19944:SF99 (DRB1 beta) — "Classical MHC class II alpha and beta chains
(PTN000460629) jointly form the open-ended alpha1-beta1 peptide-binding groove that binds 10-30
residue antigenic peptides" [file:interpro/panther/PTHR19944/PTHR19944-review.yaml].

This is the **opposite verdict** from the one the same term earns on HLA-DMA and HLA-DMB in this
same PR, and that is correct rather than inconsistent: the classical chains are the subfamilies the
node was seeded from, whereas DM and DO are non-classical chaperones the family-root placement
reaches by over-propagation.

One IBA row is graded down for a different reason. `GO:0023026` MHC class II protein complex
binding is seeded only by HLA-DOA, HLA-DOB, HLA-DMA and HLA-DMB — the four non-classical chaperone
chains, whose ligand *is* the assembled classical molecule. Propagated to the classical chains it
conflates catalyst with substrate. But the term happens to be **true** of HLA-DRA for an
independent, curated reason: HLA-DR binds the HLA-DM heterodimer directly ("Interacts with HLA-DM
heterodimer; this interaction is direct" [file:human/HLA-DRA/HLA-DRA-uniprot.txt]), and HLA-DM is
itself an MHC class II protein complex. So the row is KEEP_AS_NON_CORE with a `ROLE_CONFLATION`
propagation review, not REMOVE, and no family/gene disagreement arises.

## T cell process rows

`GO:0001916`, `GO:0002469`, `GO:0032831`, `GO:0043382`, `GO:0045622`, `GO:0050778`, `GO:0050870`,
`GO:2000516`. The question is which entity performs each step. A peptide-MHC class II complex is the
**ligand** the TCR reads; the differentiation, proliferation, cytokine output and killing are
executed by the T cell. The DR molecule does perform a step — it binds and displays the peptide that
triggers the response — so these are not false, but they sit downstream of the gene's own activity.
All are **KEEP_AS_NON_CORE** except `GO:0002469` myeloid dendritic cell antigen processing and
presentation, which is **ACCEPT**: unlike the others, that term names the presenting step itself,
and PMID:29884618 shows HLA-DR on HIV-infected dendritic cells presenting Gag293 with the pMHC-TCR
interfaces solved crystallographically.

Where allele-specificity bears on the grade: PMID:28467828 is DRB1*01:01 (COL4A3 self peptide to
FOXP3+ Tregs); PMID:15265931 maps restriction to DRB1*04 and DQB1*03; PMID:27591323 spans several
DRB1 allotypes, which argues *against* an allele-specific reading. On the alpha chain none of these
caveats bites, because the chain is invariant — recorded explicitly in each `reason`.

`GO:0002491` antigen processing and presentation of **endogenous** peptide via MHC class II is a
real but less canonical route: CLIP is endogenous (from CD74) and PMID:15322540 shows it displayed
at the surface of mature DCs, and UniProt separately records autophagy-delivered cytosolic and
nuclear peptides. KEEP_AS_NON_CORE.

## `GO:0005515` bare protein binding (2 rows) — both MODIFY

The protein-binding policy forbids `MARK_AS_OVER_ANNOTATED` here and prefers MODIFY where the cited
paper supports a more informative function. Both rows do:

- IPI with UniProtKB:P01730 (CD4), PMID:27114505 → **`GO:0042609` CD4 receptor binding**. UniProt:
  "Interacts (via alpha-2 domain) with CD4 (via Ig-like V-type domain); this interaction increases
  the affinity of TCR for peptide-MHCII" and "The alpha-2 Ig-like domain mediates the interaction
  with CD4 coreceptor." HLA-DRB1 already carries `GO:0042609` by IPI, so the two chain reviews agree.
- IPI with P02458 (COL2A1) and P01911 (the beta chain), PMID:9354468 → **`GO:0042605` peptide
  antigen binding**. The structure resolves a COL2A1-derived self peptide in the groove of
  DRA*01:01/DRB1*04:01; `GO:0042605` is already asserted and accepted on eight other rows.

## No keratin-17 counterparts on the alpha chain

HLA-DRB1 carries four rows derived from keratin-17 papers (`GO:0005200`, `GO:0005882`,
`GO:0008544`, and `GO:0007010` by automatic inference from the first). **HLA-DRA carries none of
them**, and neither PMID:1281771 nor PMID:7539673 appears anywhere in this gene's references. The
asymmetry is itself evidence about the error: if the mis-assignment reflected anything about MHC
class II biology, or about how the DR heterodimer is annotated, it would have reached both chains.
It reached one chain's reference list only — which is the shape of a per-paper mis-keying, not of a
biological claim about the complex. See `genes/human/HLA-DRB1/HLA-DRB1-notes.md` for the full
analysis and the resource-level check.

## Checks run

- **Reactome**: all 39 `Reactome:R-HSA-*` ids cited by this review were confirmed present under
  `reactome/` before being quoted. None is missing, so nothing had to fall back to `UNDECIDED`.
- **Term status** (QuickGO, 2026-12-26): `GO:0002505` live and an `is_a` child of `GO:0002504`;
  `GO:0042609` live; `GO:0005886`/`GO:0005765`/`GO:0031902`/`GO:0005789`/`GO:0001772` confirmed
  descendants of `GO:0016020`; `GO:0070062` confirmed a descendant of `GO:0005576`; `GO:0019886`
  confirmed **not** a descendant of `GO:0006955`, which is why `GO:0006955` is KEEP_AS_NON_CORE and
  not `TOO_GENERAL`. `GO:0001948` resolves to `GO:0005515`, i.e. it has been merged away — do not
  use it for glycoprotein binding.
- **No `-goa.tsv` is cited anywhere in `supported_by`.** The tsv was consulted only for annotation
  dates and `assigned_by`, which is reasoning material, not evidence.

## Open for a maintainer

1. GO has no molecular function term for **superantigen binding by MHC class II**, although UniProt
   records direct interactions of HLA-DRA with five staphylococcal enterotoxins and with Epstein-Barr
   virus gp42 and there is a ternary enterotoxin-H/MHC-II/TCR structure. The only existing term is
   the process `GO:0042722` alpha-beta T cell activation by superantigen. Raised in
   `suggested_questions` rather than asserted.
2. `GO:0002505` currently has no human annotation of its own: the comparator query returned only
   orthology-propagated rows seeded from mouse UniProtKB:Q9CQW2. The MODIFY stands on this row's own
   evidence, but a curator may want to know that it would be the first direct human annotation to
   that term.
