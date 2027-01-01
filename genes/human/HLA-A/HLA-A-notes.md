# HLA-A curation notes

Reviewer journal for the GOA review of human HLA-A (UniProtKB:P04439, `HLAA_HUMAN`, 365 aa), reviewed
together with its paralog HLA-B so that shared terms are treated consistently. 168 GOA rows, all seeded
`PENDING` — the largest file in this batch and heavily repetitive (18 plasma-membrane rows, 16
`GO:0042605`, 14 `GO:0098553`, 9 `GO:0006955`, 7 `GO:0036037`, 7 `GO:0030881`). Repeated rows were
reasoned about as groups and each group given one shared rationale with per-row evidence, so that rows
sharing a term never contradict each other.

**Provider deep research was unavailable for this gene.** No deep-research provider works in this
environment (no API key configured; provider runs timed out), so there is no
`HLA-A-deep-research-*.md` file and none was written by hand, as the repository forbids. The literature
synthesis lives in this file and in the `review.reason` fields of the YAML, built from the 44 cached
publications in `publications/`, the 32 cached Reactome entries in `reactome/`, `HLA-A-uniprot.txt` and
`HLA-A-phylo.yaml`.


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

Final action histogram: ACCEPT 106, KEEP_AS_NON_CORE 35, MARK_AS_OVER_ANNOTATED 17, MODIFY 5, REMOVE 3,
TOO_GENERAL 1, UNDECIDED 1.

## What the gene product is

HLA-A is the heavy (alpha) chain of a classical MHC class **Ia** molecule, a single-pass type I membrane
glycoprotein that binds 8-13-residue peptides in its alpha-1/alpha-2 cleft
[source: file:human/HLA-A/HLA-A-uniprot.txt "Typically presents intracellular peptide antigens of 8 to 13 amino acids that arise from cytosolic proteolysis via IFNG-induced immunoproteasome or via endopeptidase IDE/insulin-degrading enzyme"]
and displays them to CD8-positive T cells as a heterotrimer with beta-2-microglobulin
[source: file:human/HLA-A/HLA-A-uniprot.txt "Heterotrimer that consists of an alpha chain HLA-A, a beta chain B2M and a peptide (peptide-HLA-A-B2M)"].
The alpha-1/alpha-2 helices contact the TCR
[source: file:human/HLA-A/HLA-A-uniprot.txt "HLA-A (via polymorphic alpha-1 and alpha-2 domains) interacts with antigen-specific TCR (via CDR3 domains)"]
and the invariant alpha-3 domain binds CD8
[source: file:human/HLA-A/HLA-A-uniprot.txt "The alpha-3 Ig-like domain mediates the interaction with CD8 coreceptor."].

## The standing trap: allele scope

Nearly every experimental row rests on one or a few allotypes, and the notable cases are recorded in
the rows themselves.

- **`GO:0042270` carries both polarities, from one paper, for different allotypes.** Rows 108 and 109
  are a positive and a NOT annotation, both IDA from PMID:18502829
  [source: PMID:18502829 "We show that expression of HLA A*2301, A*2402, or A*3201 but not HLA A*2501 protects target cells from lysis by KIR3DL1(+) NK cells."],
  with the structural explanation
  [source: PMID:18502829 "HLA A25 differs at amino acid 90, close to the serologic Bw4 epitope, from A23/24/32 and from Bw4(+) HLA-B antigens."].
  Both are `ACCEPT` with a `consistency_exception` on each. Validation reports the pair at INFO with
  the exception text, which is the intended outcome.
- **`GO:0042610` CD8 receptor binding is not uniform across the locus either.** HLA-Aw68.1 and
  HLA-Aw68.2 carry Val instead of Ala at position 245 and do not bind CD8
  [source: PMID:2784196 "Two molecules, HLA-Aw68.1 and HLA-Aw68.2, which do not bind CD8, have a valine residue at position 245 whereas all other HLA-A,B,C molecules have alanine."].
  The row is accepted as a gene-level activity with the exception stated rather than treated as
  invariant.
- **Peptide-binding specificity is an allotype property, not a gene property.** The sharpest
  demonstration on this gene: two allotypes of the same serotype fall into different peptide-binding
  supertypes
  [source: PMID:23566939 "Herein, we determined the structures of HLA-A*6801 and HLA-A*6802 presenting three typical A3 and A2 supertype-restricted peptides, respectively."].
  Each of the 16 `GO:0042605` rows names its allotype in `reason` (A*01:01, A*02:01, A*03:01, A*11:01,
  A*68:01, A*68:02); the gene-level claim that the product binds peptide antigen is not allele-scoped,
  and UniProt says as much
  [source: file:human/HLA-A/HLA-A-uniprot.txt "Can bind different peptides containing allele-specific binding motifs, which are mainly defined by anchor residues at position 2 and 9"].
- **KIR3DL1 recognition is motif-restricted.**
  [source: file:human/HLA-A/HLA-A-uniprot.txt "Alleles A*23:01; A*24:02 and A*32:01 interact (via Bw4 motif) with KIR3DL1 on NK cells; this interaction is direct."]
- **TAP association is where HLA-A and HLA-B genuinely differ.** The same survey that forced a NOT row
  on HLA-B supports HLA-A positively
  [source: PMID:8617941 "Most HLA-A and -C alleles tested interacted efficiently with TAP, whereas a considerable number of HLA-B alleles associated very inefficiently or not at all with TAP."].
  HLA-A therefore carries only positive `GO:0046977` rows, and the asymmetry is stated in both reviews
  rather than smoothed over.
- **Association is not participation.** The disease/association framings here — A*31:01 and
  carbamazepine hypersensitivity (UniProt), A*68 and A*03 with S. aureus carriage (PMID:22321387) — are
  never used as evidence that the product performs a step.

## Complex-level versus chain-level evidence

Most structural rows were obtained on the assembled heterotrimer. Where that mattered:

- `GO:0042612` and `GO:0042824` are `part_of`, subunit relations, so complex-level structures are the
  right evidence and the rows are accepted.
- `GO:0030881` (B2M binding) is a chain-level activity located on the alpha-3 domain
  [source: Reactome:R-HSA-983146 "The two chains are linked noncovalently via interaction of B2M and the alpha3 domain of MHC HC."].
  The merged `genes/human/B2M` review makes the mirror judgement, **removing** `GO:0042605` from B2M
  because the peptide cleft is entirely the heavy chain's. The two reviews agree on the division of
  labour.
- `GO:0002502` (peptide antigen assembly with MHC class I protein complex) is accepted because the
  groove the peptide enters belongs to the heavy chain
  [source: PMID:36104323 "Here, we present the 2.7-Å crystal structure of a tapasin-ERp57 heterodimer in complex with peptide-receptive MHC I."].
- `GO:0062061` (TAP complex binding) is accepted on genuinely complex-level evidence, which is correct
  because the *partner* is a complex, not because the claim is complex-level for HLA-A
  [source: PMID:8630735 "By coimmunoprecipitation there is no detectable association of the T134K molecule with the TAP complex."].

## `GO:0003723` RNA binding (HDA, PMID:22658674): MARK_AS_OVER_ANNOTATED

Checked the cached record: `full_text_available: false`, abstract only. The paper is Castello et al.'s
mRNA interactome-capture atlas
[source: PMID:22658674 "Employing two complementary protocols for covalent UV crosslinking of RBPs to RNA, we describe a systematic, unbiased, and comprehensive approach, termed ... interactome capture, ... to define the mRNA interactome of proliferating human HeLa cells."]
yielding 860 proteins
[source: PMID:22658674 "We identify 860 proteins that qualify as RBPs by biochemical and statistical criteria, adding more than 300 RBPs to those previously known and shedding light on RBPs in disease, RNA-binding enzymes of intermediary metabolism, RNA-binding kinases, and RNA-binding architectures."].
It is an unbiased screen, not a study of HLA-A, and it offers no mechanism for this protein.

The topology argument is decisive about relevance, not about whether the measurement happened: HLA-A is
a single-pass type I membrane glycoprotein
[source: file:human/HLA-A/HLA-A-uniprot.txt "Single-pass type I membrane protein"]
whose mature chain faces the ER lumen and then the extracellular space, with only a short cytosolic
tail and no annotated nucleic-acid-binding domain, site or region anywhere in the UniProt record.
Abundant membrane and secretory proteins are a known recurring class in interactome-capture datasets.

Per CLAUDE.md's tiers for measured-but-unexplained activity this is real data of unknown relevance:
`MARK_AS_OVER_ANNOTATED`. It is explicitly **not** removed merely for being surprising, and no mechanism
is invented for it. Context, not proof: this row belongs to the same 2019-12-19 UniProt batch as the
seven rows citing the HLA-E paper PMID:25631937, and neither paper is cited anywhere in the curated
UniProt entry for HLA-A (checked by grep). A suggested experiment is recorded for how the claim could
be settled.

## `GO:0032398` MHC class Ib protein complex (IPI, PMID:10843695): MODIFY to `GO:0042612`

GO's definitions settle this. `GO:0032398` is "A transmembrane protein complex composed of a MHC class
**Ib** alpha chain and, in most cases, an invariant beta2-microglobin chain ... Class Ib here refers to
non-classical class I molecules, such as those of the CD1 or HLA-E gene families", while `GO:0042612`
says "Class I here refers to **classical** class I molecules". HLA-A is classical class Ia.

The cited paper makes it sharper, not weaker: it is a crystal structure of HLA-A2 itself
[source: PMID:10843695 "The crystal structure of the human class I MHC molecule HLA-A2 complexed with of an octameric peptide, Tax8 (LFGYPVYV), from human T cell lymphotrophic virus-1 (HTLV-1) has been determined."].
So the IPI records a classical, not a non-classical, complex. `MODIFY` to `GO:0042612` (already
accepted on five IDA rows of this gene), with `source_defect` WRONG_TERM / COMPLEX_PORTAL / REPOINT /
CONFIRMED. `GO:0002477` (also ComplexPortal, same PMID, same 2025-10-16 batch) is repointed to
`GO:0019885` the same way, and `GO:0002715` is kept as non-core with a PROBABLE WRONG_REFERENCE query.

This matches the merged B2M review, which repointed its own `GO:0002477` rows (including the one citing
PMID:10843695) to `GO:0019885` while correctly **accepting** `GO:0032398`, because B2M really is a
subunit of class Ib complexes. The heavy chain is where the term is wrong. All six ComplexPortal class
Ib rows across HLA-A and HLA-B look like one systematic scoping error and are flagged for a single
upstream request.

## The antibacterial cluster: who performs the step?

Three rows, all resting on PMID:25631937 or PMID:22321387.

**`GO:0016045` detection of bacterium (IMP, PMID:22321387): REMOVE.** Full text read. The study is a
case-control comparison of HLA-A, -B and -DRB1 allele frequencies in 70 dialysis and 46 kidney
transplant patients with and without nasal *S. aureus* carriage
[source: PMID:22321387 "This study aimed to investigate the association between HLA class I (HLA-A and -B) and class II (HLA-DRB1) molecules and nasal carriage of S. aureus in dialysis and kidney transplant patients at a hospital in Southern Brazil."],
and its own conclusion is framed as association
[source: PMID:22321387 "In addition, HLA-A*68 (dialysis patients) and HLA-A*03 and HLA-B*15 (transplant patients) appear to be associated with increased resistance to S. aureus nasal"].
`GO:0016045` is "The series of events in which a stimulus from a bacterium is received and converted
into a molecular signal". The class I heavy chain binds no bacterial ligand and initiates no signal in
the cell carrying it; detection is done by pattern-recognition receptors, and the peptides HLA-A
displays are proteasome products of proteins already inside the cell. The claimed **activity**, not
just its grade, is wrong, so `REMOVE` rather than a downgrade. No kept term here is a descendant of
`GO:0016045`, so nothing becomes inconsistent. The defect is `PROBABLE`, not `CONFIRMED`, because the
judgement rests on reading a whole paper for an *absence*.

**`GO:0019731` antibacterial humoral response (IDA, PMID:25631937): MARK_AS_OVER_ANNOTATED.**
Participation first: the protective work is done by B cells and T cells
[source: PMID:25631937 "These CD8 T cells produce type 2 cytokines upon antigenic in vitro stimulation, help B cells for Ab production, and mediate limited TRAIL-dependent cytolytic and microbicidal activity toward M. tuberculosis infected target cells."]
— the B cell makes the antibody and the T cell delivers TRAIL. A class I heavy chain that displays a
peptide participates in **presentation**, the term GO provides for exactly that contribution. Note the
instructive contrast with B2M, whose equivalent `GO:0019731` row is kept as non-core in its COMPLETE
review on the strength of PMID:23144825, in which soluble B2M itself has direct, potassium-dependent
bactericidal activity. That is a genuinely direct antibacterial chemistry, and there is no counterpart
for the HLA-A heavy chain — so the brief's possibility that "one of these may concern a genuinely direct
antibacterial activity" resolves to: yes, but on B2M, not here.

**`GO:0050830` defense response to Gram-positive bacterium (IDA, PMID:25631937):
MARK_AS_OVER_ANNOTATED**, on the same participation grounds. (The organism is also a borderline fit:
*M. tuberculosis* is acid-fast rather than straightforwardly Gram-positive, though it sits in the
Gram-positive Actinobacteria.)

### The PMID:25631937 attribution problem

The paper is about **HLA-E**, a non-classical class Ib molecule, and its abstract explicitly contrasts
that with classical class Ia
[source: PMID:25631937 "In humans, M. tuberculosis reactive CD8 T cells typically recognize peptides associated to classical MHC class Ia molecules, but little information is available on CD8 T cells recognizing M. tuberculosis Ags presented by nonclassical MHC class Ib molecules."].
It is nevertheless cited on HLA-A for seven rows, all assigned by UniProt on 2019-12-19: `GO:0001916`,
`GO:0019731`, `GO:0030881` (IC), `GO:0042605`, `GO:0042612`, `GO:0050830`, `GO:2000566`. Two supporting
leads: the paper is not cited anywhere in the curated UniProt entry for HLA-A (checked by grep), and the
rows are a same-day batch.

Calibration matters here. CLAUDE.md warns against asserting a wrong gene from an abstract, and a
same-day batch across a family is "a deliberate practice, not a slip". The cached record is
abstract-only, so the full text could contain HLA-A-restricted controls. Therefore each of the seven
rows carries a `WRONG_GENE_PRODUCT` defect at **SUSPECTED** with `requested_change: CHECK`, and the
attribution is never the sole basis of an action:

- `GO:0042605`, `GO:0042612`, `GO:0030881` — `ACCEPT`. The claims are established beyond doubt by the
  other 15, 4 and 6 rows respectively; only the reference choice is queried.
- `GO:0001916` — `KEEP_AS_NON_CORE`, as for the other four rows on that term.
- `GO:0019731`, `GO:0050830`, `GO:2000566` — `MARK_AS_OVER_ANNOTATED`, on the **participation**
  argument, which stands whichever gene the paper assayed.

## Participation test across the T cell and NK rows

Policy applied uniformly, and stated in each `reason`: the heavy chain performs the display step; what
the responding lymphocyte then does is performed by the lymphocyte. Terms that name the lymphocyte's own
activity or its intracellular signalling are over-annotations; terms that say the molecule *modulates
the rate* of a lymphocyte process are kept as non-core, because an extracellular ligand whose engagement
raises that rate genuinely is a regulator; and the one term where the molecule itself does the work is
accepted.

| term | who performs the step | action |
|---|---|---|
| `GO:0042270` protection from NK cytotoxicity (×3) | **HLA-A** — its own presence and recognition by inhibitory KIR is the mechanism | ACCEPT |
| `GO:0001916` pos. reg. T cell cytotoxicity (×5) | the CTL kills; HLA-A supplies the trigger | KEEP_AS_NON_CORE |
| `GO:2000568` pos. reg. memory T cell activation | the memory T cell activates | KEEP_AS_NON_CORE |
| `GO:2001187` pos. reg. CD8 T cell activation | the CD8 T cell activates | KEEP_AS_NON_CORE |
| `GO:0002726` pos. reg. T cell cytokine production | the T cell secretes | KEEP_AS_NON_CORE |
| `GO:0032729` pos. reg. type II interferon production | the T cell makes IFN-gamma | KEEP_AS_NON_CORE |
| `GO:0001913` T cell mediated cytotoxicity | the CTL kills | MARK_AS_OVER_ANNOTATED |
| `GO:0002419` T cell cytotoxicity vs tumour target (×3) | the CTL kills | MARK_AS_OVER_ANNOTATED |
| `GO:0036037` CD8-positive alpha-beta T cell activation (×7) | the CD8 T cell activates | MARK_AS_OVER_ANNOTATED |
| `GO:0050852` T cell receptor signaling pathway | the pathway runs inside the T cell | MARK_AS_OVER_ANNOTATED |
| `GO:2000566` pos. reg. CD8 T cell proliferation | the CD8 T cell proliferates (and the paper is HLA-E) | MARK_AS_OVER_ANNOTATED |

`GO:0042270` is the exception that proves the rule: nothing else on the target cell performs the
protection, and the molecule protects by being recognised
[source: PMID:8839770 "The results suggest that NK protection is mediated by HLA-A11 molecules carrying a particular set of peptides that are translocated to the site of MHC class I assembly in the ER in a TAP-independent fashion."].
Of this term's 25 annotations, HLA-A, HLA-B, HLA-E, HLA-G and mouse H2-T13 account for ten — a settled
family convention.

`GO:2001187` is kept while `GO:0036037` is over-annotated **deliberately**: the regulation term says
HLA-A modulates the rate of activation, which a surface ligand does; the plain term says HLA-A performs
the activation, which it does not. The two are not inconsistent under the ancestry rules either, because
regulation terms are not `is_a` children of what they regulate.

### Comparator checks (QuickGO, by term id, positives confirmed in every query)

- `GO:0036037`: 16 annotations in human+mouse; **7 are HLA-A's own**, HLA-E 1, the rest CLEC4A (and
  mouse orthologs) and mouse Wdfy4. Mouse H2-K1, H2-D1, HLA-B and HLA-C — the same-role comparators —
  are absent. The query returns those positives, so the absence is real, and it indicates a convention
  in which the term is used for molecules that *modulate* T cell activation.
- `GO:0002419`: 5 annotations total — HLA-A ×3 plus TRA and TRB, which are the T cell's own receptor
  chains and do perform the recognition step inside the killer cell.
- `GO:0001913`: 28 annotations, dominated by the killing machinery (PRF1, GZMB, GZMM, CTSC, CTSH,
  SERPINB9) with a few target-cell ligands (MICA, Raet1e, CADM1, CRTAM); HLA-A ×1.
- `GO:0050852`: 459 annotations, overwhelmingly TCR-proximal machinery (CD3E, LCK, ZAP70, LAT, FYB1);
  HLA-A ×1.
- `GO:2000566`: 7 annotations — HLA-A and HLA-E from the one paper, plus XCL1, PTPN22, mouse Cd244, all
  acting *on* the T cell.
- `GO:0001916`: 158 annotations including CD1A-E by IBA and mouse H2-K1/H2-D1 by both IBA and IDA — a
  real family convention, which is why these rows are kept rather than over-annotated.

No `NEW` row was proposed on this gene, so the comparator checks were used only to grade existing rows,
never to manufacture one.

## The antigen-presentation family: ancestry checked, not guessed

QuickGO ancestry (`is_a` + `part_of`) for the precomposed terms on this gene:

- `GO:0019885` ⊂ GO:0019883, GO:0019882, GO:0002483, GO:0002474, GO:0048002, GO:0002376
- `GO:0002485` ⊂ GO:0002484, **GO:0019885**, GO:0019883, GO:0019882, ...
- `GO:0042590` ⊂ GO:0002478, GO:0019884, GO:0019882, GO:0002474, ...
- `GO:0002502` ⊂ GO:0002501, GO:0002396, GO:0002397, GO:0019882, GO:0022607, GO:0043933, ...
- `GO:0019882` ⊂ GO:0002376 only

So `GO:0002485` really is a child of `GO:0019885`, while `GO:0042590` (exogenous) is a sibling branch,
and `GO:0019882` is the common pathway-level ancestor of all of them. All are accepted: the
TAP-dependent and TAP-independent children are not redundant with each other (they differ in route) and
the exogenous route is genuinely distinct from the endogenous one (it differs in where the antigen comes
from and where loading happens). `GO:0019882` is `ACCEPT`, not `TOO_GENERAL` — pathway-level but
respectably specific, which the 2026-11-14 ruling keeps.

No precomposed "X involved in Y" term was MODIFYed on this gene, so no `review.decomposed_into` was
needed. The two MODIFYs that touch this family (`GO:0002477` → `GO:0019885`, `GO:0032398` →
`GO:0042612`) are lateral scope corrections between class Ib and class Ia, not decompositions, and in
both cases the replacement is a claim this review `ACCEPT`s on other rows.

## The IBA rows (9)

No PAINT losses lie on HLA-A's lineage (`paint_losses_on_path: []` for all nine rows), so no
`propagation_review.paint_losses` entries were needed. Eight IBAs are accepted or kept; one is
overruled.

`GO:0002476` (class Ib endogenous presentation) is `MARK_AS_OVER_ANNOTATED`. The IBD sits at
PTN002497567, a Mammalia speciation node with 273 leaves and 26 subfamilies spanning both the classical
and non-classical branches. The sentences that stand **against** the verdict are quoted in the row:
"HLA-A is inside that clade", and the seeds sit in one branch below the node. Being inside the clade is
the problem, not a defence — the node is too inclusive for a term whose definition excludes the branch
HLA-A sits on. The extract also records "By the tree the seeds are 6 paralogs of HLA-A", with no
one-to-one ortholog, and — unlike the other five IBA rows on this gene — HLA-A is **not** itself a seed
for this term.

The real HLA-A/class Ib relationship runs the other way: the HLA-A signal peptide supplies the VL9
nonamer that HLA-E presents
[source: file:human/HLA-A/HLA-A-uniprot.txt "The VL9 peptide/epitope (VMAPRT[V/L][L/V/I/F]L) derived from the signal sequence is loaded onto HLA-E and enables HLA-E expression at the plasma membrane."].
HLA-A is the *source of the antigen*, not the presenting molecule — the `ROLE_CONFLATION` recorded in
the row's `propagation_review`, with `root_cause: TERM_SCOPING_PROBLEM`. Not removed, because endogenous
presentation by a class I heavy chain is right for HLA-A and is accepted under `GO:0019885`,
`GO:0002485` and `GO:0002486`.

For `GO:0001916`, `GO:0005102`, `GO:0006955`, `GO:0030881`, `GO:0042605` and `GO:0002486` the extract
records that "HLA-A is itself a seed: its own experimental annotation is among the evidence for the
node". Per the repository's IBA policy this is expected and marks experimental grounding; it is never
`CIRCULAR_OR_REDUNDANT`.

## The two unusually specific locations

- **`GO:0005797` Golgi medial cisterna (IDA, PMID:8805302): UNDECIDED.** MHC class I certainly transits
  the medial Golgi — that is where endoglycosidase H resistance is acquired — but neither the abstract
  nor the rest of the cached record (abstract-only) states a medial-cisterna localisation, and this is
  more specific than the Golgi apparatus and Golgi membrane rows accepted here. The curator read the
  full text; per CLAUDE.md the standing rule when the evidence cannot be verified is `UNDECIDED`, so a
  `full_text_request` (FIND_SUPPORT) is attached asking for endoglycosidase H conversion kinetics or
  medial-Golgi marker colocalisation. If the evidence is Endo H kinetics, the right reading is transit,
  which would make the row a non-core transit location.
- **`GO:0070971` endoplasmic reticulum exit site (IDA, PMID:20946353): KEEP_AS_NON_CORE.** This one does
  have its own evidence
  [source: PMID:20946353 "These amino acids, conserved in nearly all known human MHC-I alleles, serve as the ER export signal by binding to the Sec23/24 complex, a structural component of coat protein complex II (COPII) vesicles that mediate ER-to-Golgi trafficking."]
  and Reactome models the step explicitly
  [source: Reactome:R-HSA-983138 "When the loaded peptide is of a sufficiently high-affinity the trimeric complex is transported to a special ER exit site by a putative cargo receptor, B cell receptor-associated protein (BAP31), where it translocates to the cell surface, possibly by transport in COPII-coated vesicles."].
  A discrete, real station on the export route; non-core because assembly and loading happen before it.

The two were judged on their own evidence and came out differently, which is the point.

## Root organelle terms

`GO:0005783` endoplasmic reticulum (×2) and `GO:0005794` Golgi apparatus (×1) are `ACCEPT`: never
`TOO_GENERAL`, never MODIFYed to a sub-compartment, per `projects/ORGANELLES.md`. The sub-compartment
rows (`GO:0005789`, `GO:0098553`, `GO:0000139`, `GO:0005797`, `GO:0070971`) sit **beside** them. The
ER-transit caveat in that policy is satisfied twice over here: there is direct evidence on the
endogenous pathway
[source: PMID:8805302 "Wild-type HLA-A2.1 molecules in TAP-deficient cells are retained in the ER, whereas T134K is rapidly released to the cell surface, but is unstable, suggesting a role for the TAP complex as an intracellular checkpoint that only affects the release of class I molecules with stably bound peptide ligands."],
and the ER is a functional location, not mere transit — chaperone binding, B2M pairing and peptide
loading all happen there
[source: Reactome:R-HSA-983145 "The newly synthesized MHC class I heavy chain (HC) translocates into the endoplasmic reticulum (ER) and binds rapidly to calnexin (CNX), a transmembrane calcium-dependent lectin with chaperone activity."].

## Bare `GO:0005515` (5 rows, all assigned by UniProt)

| partner | PMID | action |
|---|---|---|
| CD8A (P01732) | 9177355 | MODIFY → `GO:0042610` CD8 receptor binding |
| TAPBPL/TAPBPR (Q9BX59) | 23401559, 26869717 | MODIFY → `GO:0051087` protein-folding chaperone binding |
| SEC23A (Q15436) | 20946353 | REMOVE |
| HIV-1 Nef (P03406) | 12414957 | REMOVE |

The SEC23A row is removed because the molecular function demonstrated — cargo selection by the COPII
inner coat — belongs to Sec24, not to HLA-A; HLA-A contributes a recognition signal, which GO expresses
as a location (`GO:0070971`, `GO:0012507`, both kept here) and not as a molecular function, so there is
nothing informative to MODIFY to.

The Nef row is removed under the protein-binding policy **and** under
`projects/ADAPTIVE_IMMUNITY.md` rule 6 — "Viral immune evasion is annotated on the viral protein ... the
host protein gets no term for being targeted". The activity demonstrated is Nef's
[source: PMID:12414957 "In addition, they provide the first direct evidence indicating that Nef functions as an adaptor molecule able to link MHC-I to cellular trafficking proteins."],
so no replacement term is proposed and nothing is added in its place. Removal does not mean the
interaction is false; UniProt records analogous microbial interactions on this entry with HHV-8 MIR1 and
HTLV-1 p12I. Neither row is `MARK_AS_OVER_ANNOTATED`, which the policy forbids for bare protein binding.

## Viral immune evasion

Eight cited Reactome entries are viral-evasion events: HIV-1 Nef (R-HSA-182243, -182279, -182286,
-182263), human cytomegalovirus US11 dislocation (R-HSA-8943080, -8943083) and SARS-CoV-2 ORF8
(R-HSA-9755328, -9755359). Rule 6 applies, and it is respected: these entries support only **location**
rows (Golgi membrane, early endosome membrane, ER membrane, lumenal side of the ER membrane), which are
legitimate statements about where the host protein is, and each affected `reason` says so explicitly. No
process or molecular-function row on HLA-A rests on a viral protein targeting it, and the one bare
protein-binding row that did (Nef) is removed.

## Broad terms

- `GO:0016020` membrane → `TOO_GENERAL` ("which membrane?"; `GO:0005886` is a kept descendant).
- `GO:0005102` signaling receptor binding (×3) → `ACCEPT`, **not** `TOO_GENERAL`, even though the kept
  `GO:0042608` and `GO:0042610` strictly entail it. Those two cover only the T-cell partners; the
  parent is the only term covering KIR3DL1, KIR3DL2, LILRB1 and LILRB2 engagement, on which this gene's
  NK rows depend, and the two IPI rows cite LILRB2 and LILRB1 specifically. Flagged for a maintainer
  below — this is the one place where strict ancestry and informativeness pull apart.
- `GO:0006955` immune response (×9) → `KEEP_AS_NON_CORE`. Not entailed by anything kept: `GO:0019882`
  and its children sit under `GO:0002376`, not under `GO:0006955` (checked against QuickGO ancestry), so
  `TOO_GENERAL` is not licensed. The merged B2M review marked its single `GO:0006955` row `TOO_GENERAL`
  on the stated ground that `GO:0019885` is a child of it; that ancestry claim does not hold, which is
  why this review does not follow it.
- `GO:0009986` cell surface → `ACCEPT` beside `GO:0009897`, because surface staining and peptide elution
  cannot resolve which face of the membrane the epitope sits on. Same treatment as the B2M review.

## Locations: consistency with B2M and HLA-B

`GO:0000139`, `GO:0005783`, `GO:0005794`, `GO:0012507` → ACCEPT; `GO:0030670`, `GO:0031901`,
`GO:0055038`, `GO:0070062` → KEEP_AS_NON_CORE. All match the merged B2M review exactly, and all match
HLA-B. `GO:0005576` extracellular region differs from B2M (which accepted it): B2M is a secreted soluble
chain, HLA-A is membrane-anchored, so for HLA-A the extracellular pool is the shed and exosomal one and
the row is non-core — the same reasoning used on HLA-B. `GO:0042824` (MHC class I peptide loading
complex, ×2) is accepted and is consistent with the TAP1, TAP2 and TAPBP reviews delivered earlier on
this branch.

## Reactome entries cited (all confirmed present in `reactome/` before citing)

R-HSA-182243, R-HSA-182263, R-HSA-182279, R-HSA-182286, R-HSA-198955, R-HSA-199576, R-HSA-983138,
R-HSA-983142, R-HSA-983145, R-HSA-983146, R-HSA-983161, R-HSA-983421, R-HSA-983422, R-HSA-983424,
R-HSA-983425, R-HSA-983426, R-HSA-983427, R-HSA-1015702, R-HSA-1031716, R-HSA-1236943, R-HSA-1236954,
R-HSA-1236964, R-HSA-1236965, R-HSA-8863973, R-HSA-8943080, R-HSA-8943083, R-HSA-8951499,
R-HSA-9755328, R-HSA-9755359. All 29 referenced by the GOA rows exist as cached
`reactome/R-HSA-NNNNNN.md` files; none had to be skipped or replaced.

## Open for a maintainer

1. **`GO:0005102` ACCEPT vs TOO_GENERAL.** Accepted on both HLA-A and HLA-B with the reasoning stated
   per row, even though on HLA-A two of its children are accepted and strictly entail it. If a
   maintainer prefers strict ancestry, the three HLA-A rows become `TOO_GENERAL` and the two genes
   diverge on a term they otherwise share.
2. **The ComplexPortal class Ib batch** (three rows per gene; six across HLA-A and HLA-B, plus six
   already repointed on B2M) looks like one systematic scoping error in how ComplexPortal maps classical
   class I complex records onto the class Ib terms. Worth one upstream request rather than nine row
   corrections.
3. **The 2019-12-19 UniProt batch on HLA-A** (seven rows citing the HLA-E paper PMID:25631937, plus the
   `GO:0003723` RNA-binding row citing PMID:22658674) is recorded as eight SUSPECTED/PROBABLE queries.
   Someone with the full text of PMID:25631937 can settle whether HLA-A was assayed; if it was not, four
   of those rows become removals rather than over-annotations.
4. **Allele-restricted molecular functions have no clean representation.** `GO:0042610` is false for
   HLA-Aw68.1/68.2 and `GO:0042270` is false for A*25:01; at present the only mechanism is a NOT
   annotation plus a `consistency_exception`, which loses the allele identity. Raised as a
   `suggested_questions` entry.
