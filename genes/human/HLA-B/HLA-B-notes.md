# HLA-B curation notes

Reviewer journal for the GOA review of human HLA-B (UniProtKB:P01889, `HLAB_HUMAN`, 362 aa),
reviewed together with its paralog HLA-A so that shared terms are treated consistently.
106 GOA rows, all seeded `PENDING`.

**Provider deep research was unavailable for this gene.** No deep-research provider works in this
environment (no API key configured; provider runs timed out), so there is no
`HLA-B-deep-research-*.md` file and none was written by hand, as the repository forbids. The
literature synthesis for the review therefore lives in this file and in the `review.reason` fields of
the YAML, built from the 32 cached publications in `publications/`, the 25 cached Reactome entries in
`reactome/`, `HLA-B-uniprot.txt` and `HLA-B-phylo.yaml`.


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

HLA-B is the heavy (alpha) chain of a classical MHC class **Ia** molecule and the most polymorphic
protein-coding locus in the human genome
[source: file:human/HLA-B/HLA-B-uniprot.txt "The most polymorphic of the mammalian genome. Polymorphic residues encode for alpha-1 and alpha-2 domains of the peptide-binding cleft, where they contribute to variations in peptide binding and TCR recognition among different alleles."].
It is a single-pass type I membrane glycoprotein that forms an obligate heterotrimer
[source: file:human/HLA-B/HLA-B-uniprot.txt "Heterotrimer that consists of an alpha chain HLA-B, a beta chain B2M and a peptide (peptide-HLA-B-B2M)"],
binds 8-10-residue peptides in the alpha-1/alpha-2 cleft
[source: Reactome:R-HSA-8951499 "The peptide binding groove in MHC class I molecules is formed by the intimate association of the alpha1 and alpha2 domains of the heavy chain."],
and displays them to CD8-positive T cells
[source: file:human/HLA-B/HLA-B-uniprot.txt "Only optimally assembled peptide-HLA-B-B2M trimer translocates to the surface of antigen-presenting cells, where it interacts with TCR and CD8 coreceptor on the surface of T cells."].

## The standing trap: allele scope

Almost every experimental row on this gene was obtained on one or a few allotypes. Where the grade
turned on that, it is said in the row's `reason`. The cases:

- **TAP binding is allele-dependent, and GOA records both polarities.** Rows 82 and 83 are a positive
  and a NOT annotation to `GO:0046977`, both IDA from the same paper
  [source: PMID:8617941 "Most HLA-A and -C alleles tested interacted efficiently with TAP, whereas a considerable number of HLA-B alleles associated very inefficiently or not at all with TAP."].
  Both are true, of different HLA-B allotypes. Independent confirmation from the other direction:
  [source: PMID:9620674 "The unusual ability of HLA-B*2705 to form peptide complexes without associating with TAP or tapasin confers flexibility in the repertoire of peptides presented by this molecule."]
  and HLA-B*4402 is highly tapasin-dependent. Both rows are therefore `ACCEPT` with a
  `consistency_exception` on each, rather than deciding between them. Validation reports the pair at
  INFO with the exception text, which is the intended outcome.
- **Peptide-binding motifs are allele properties.** `GO:0042605` row 80 rests on 57 peptides eluted
  from one allotype
  [source: PMID:23646949 "In this study, we searched for peptides bound to the HLA-B*13:01 molecule; 57 HLA-B*13:01-bound peptides in total were identified and 54 peptides were used to calculate frequency of amino acid residues to obtain binding motifs of HLA-B*13:01 molecule."].
  The motif (L/Q at P2, D at P3, L at P9) is scoped to B*13:01; the gene-level claim that the product
  binds peptide antigen is not, and UniProt says as much
  [source: file:human/HLA-B/HLA-B-uniprot.txt "Can bind different peptides containing allele-specific binding motifs, which are mainly defined by anchor residues at position 2 and 9"].
- **The whole PMID:20008523 cluster is a two-allele comparison.** Five rows (`GO:0005102`,
  `GO:0002667`, `GO:0032655`, `GO:0032675`, `GO:2001198`) come from one study of HLA-B*3503 (B*35-Px)
  versus HLA-B*3501 (B*35-PY)
  [source: PMID:20008523 "Here, we show that the B*35-Px molecule B*3503 binds with greater affinity to immunoglobulin-like transcript 4 (ILT4), an inhibitory MHC class I receptor expressed on dendritic cells, than does the B*35-PY molecule B*3501, even though these two B*35 molecules differ by only one amino acid and present identical HIV-1 epitopes."].
  The regulatory rows are kept as non-core with the allele scope stated; `GO:0002667` is marked
  over-annotated because anergy was never assayed (see below).
- **NK receptor recognition is motif-restricted.** Only Bw4-bearing allotypes are KIR3DL1 ligands
  [source: file:human/HLA-B/HLA-B-uniprot.txt "Residues 101-107 determine Bw4/Bw6 motifs, which serologically distinguish HLA-B alleles. Each HLA-B allele possesses either the Bw4 or Bw6 motif. Only HLA-B alleles bearing the Bw4 epitope are recognized by NK cell inhibitory receptor KIR3DL1"],
  and CD94/Kp43 reads only some
  [source: PMID:8046333 "Finally, we show that Kp43 molecules function as receptors only for some HLA-B alleles and that still undefined receptor(s) must exist for other HLA-B alleles including B27."].
  KIR2DL1 bound only two HLA-B complexes out of a 97-protein class I panel
  [source: PMID:28546555 "1a) also binding to eight HLA-C1 complexes (HLA-C*01:02,*03:02,*03:03,*03:04,*07:02,*08:01,*12:03,*16:01) as well as two HLA-B complexes (HLA-B*46:01 and HLA-B*73:01)."].
- **Association is not participation.** The disease framings encountered here - B*13:01 and
  trichloroethylene hypersensitivity, B*35-Px and HIV-1 progression, B*15 and *S. aureus* carriage -
  are associations. None of them is used as evidence that the product performs a step.

## Complex-level versus chain-level evidence

Several rows rest on results obtained on the assembled heterotrimer or on a ComplexPortal complex
record rather than on the heavy chain alone. Where that mattered:

- `GO:0042612` (MHC class I protein complex) is `part_of`, which is the right relation for a subunit,
  and is accepted.
- The peptide-loading-complex Reactome rows support the **lumenal side of the ER membrane** location
  for the heavy chain itself, because the chain's ectodomain is what faces the lumen
  [source: Reactome:R-HSA-983145 "The newly synthesized MHC class I heavy chain (HC) translocates into the endoplasmic reticulum (ER) and binds rapidly to calnexin (CNX), a transmembrane calcium-dependent lectin with chaperone activity."].
- `GO:0030881` (beta-2-microglobulin binding) is a genuine chain-level activity: the alpha-3 domain is
  the binding site
  [source: Reactome:R-HSA-983146 "The two chains are linked noncovalently via interaction of B2M and the alpha3 domain of MHC HC."].
  Note the mirror-image judgement in the COMPLETE `genes/human/B2M` review, which **removed**
  `GO:0042605` from B2M because the peptide cleft belongs entirely to the heavy chain. The two reviews
  agree.

## The ComplexPortal class Ib batch

Three rows (`GO:0002477` IDA, `GO:0032398` IPI, `GO:0002715` NAS) were all made by ComplexPortal on
2025-10-16 citing PMID:9892618. Full text read: that paper determines the crystal structures of
**HLA-A2.1**/p1049 and mouse **H-2Db**/p1027
[source: PMID:9892618 "The T cell receptor (TCR), from a xeno-reactive murine cytotoxic T lymphocyte clone AHIII12.2, recognizes murine H-2Db complexed with peptide p1027 (FAPGVFPYM), as well as human HLA-A2.1 complexed with peptide p1049 (ALWGFFPVL)."].
It contains no class Ib molecule (`class Ib`, `HLA-E`, `CD1` do not occur), no NK cell experiment, and
HLA-B only three times, all as HLA-B7 in a citation of someone else's mutagenesis.

GO's definitions settle the term question. `GO:0032398` is "A transmembrane protein complex composed
of a MHC class Ib alpha chain ... Class Ib here refers to non-classical class I molecules, such as
those of the CD1 or HLA-E gene families", while `GO:0042612` says "Class I here refers to classical
class I molecules". HLA-B is classical class Ia, so:

- `GO:0032398` -> `MODIFY` to `GO:0042612`, `source_defect` WRONG_TERM / COMPLEX_PORTAL / REPOINT /
  CONFIRMED.
- `GO:0002477` -> `MODIFY` to `GO:0019885`, same defect shape. This matches how the identical
  ComplexPortal batch was adjudicated in the merged B2M review (which repointed its own `GO:0002477`
  rows to `GO:0019885`), while B2M correctly **accepted** `GO:0032398`, because B2M really is a
  subunit of class Ib complexes. The heavy chain is where the term is wrong.
- `GO:0002715` -> `KEEP_AS_NON_CORE` (the NK-regulatory claim is true of HLA-B by another route) with
  a PROBABLE WRONG_REFERENCE defect on the citation.

A weaker, separate query is recorded on the `GO:0002477` row: the reference assays no HLA-B at all, so
the gene-level row may be an expansion of a ComplexPortal class I complex defined over an HLA-A/-B/-C
protein set. That cannot be settled from the paper, so it is `SUSPECTED` / `CHECK` and is not the basis
of any action.

## The IBA rows (9)

No PAINT losses lie on HLA-B's lineage (`paint_losses_on_path: []` for all nine rows). Eight IBAs are
accepted or kept; one is overruled.

`GO:0002476` (class Ib endogenous presentation) is `MARK_AS_OVER_ANNOTATED`. The IBD sits at
PTN002497567, a Mammalia speciation node with 273 leaves and 26 subfamilies that subtends both the
classical and the non-classical branches, and all six seeds are non-classical paralogs (HLA-E P13747,
HLA-G P17693, HLA-F P30511 plus mouse class Ib genes). The sentences that stand **against** the
verdict are quoted in the row: HLA-B "is inside that clade", and the seeds include "1 ortholog across
later duplications". Being inside the clade is precisely the problem - the node is too inclusive for a
term whose definition excludes the classical branch - and no seed is a one-to-one ortholog.

There is a real HLA-B/class Ib relationship, and it runs the other way: the HLA-B signal peptide
supplies the VL9 nonamer that HLA-E presents
[source: file:human/HLA-B/HLA-B-uniprot.txt "The VL9 peptide/epitope (VMAPRT[V/L][L/V/I/F]L) derived from the signal sequence is loaded onto HLA-E and enables HLA-E expression at the plasma membrane."].
HLA-B is the *source of the antigen*, not the presenting molecule - the `ROLE_CONFLATION` recorded in
the row's `propagation_review`. Not removed, because the underlying biology (endogenous peptide
presentation by a class I heavy chain) is right for HLA-B under the accepted `GO:0002486`.

For `GO:0002486`, `GO:0001916`, `GO:0005102`, `GO:0006955` and `GO:0042605` the extract records that
"HLA-B is itself a seed: its own experimental annotation is among the evidence for the node". Per the
repository's IBA policy this is expected and is a marker of experimental grounding, never circular.

## Participation test: who performs the step?

- **Protection from NK cell mediated cytotoxicity (`GO:0042270`, 3 IDA rows) - HLA-B performs it.**
  The mechanism *is* the molecule's presence and recognition on the target surface; nothing else on
  the target cell does the work.
  [source: PMID:2784569 "The expression of transfected HLA, but not H-2, class I gene products resulted in loss of susceptibility to human NK-mediated conjugation and cytolysis."]
  and
  [source: PMID:8046333 "Thus, mAb-mediated masking of Kp43 molecules interferes with recognition of HLA-B7 and results in target cell lysis."].
  Of this term's 25 annotations, HLA-A, HLA-B, HLA-E, HLA-G and mouse H2-T13 account for ten - a
  settled family convention. `ACCEPT`.
- **Positive regulation of T cell mediated cytotoxicity (`GO:0001916`) - the CTL kills.** HLA-B
  supplies the activating ligand
  [source: PMID:2420472 "We demonstrate that the epitopes of nucleoprotein recognized by CTL in association with class I molecules of the major histocompatibility complex in both mouse and man can be defined with short synthetic peptides derived from the nucleoprotein sequence."].
  Kept as non-core: mouse H2-K1 and H2-D1 carry the term by IDA as well as IBA, so the assertion is a
  real convention, but the heavy chain's own activity is display.
- **Cytokine-production and dendritic-cell rows (`GO:0032655`, `GO:0032675`, `GO:2001198`) - the
  dendritic cell makes the cytokine and matures.** HLA-B regulates it from outside by engaging ILT4,
  and the effect is abolished by ILT4 knockdown
  [source: PMID:20008523 "Notably, after specific down-regulation of ILT4 surface expression on MDDCs using targeted siRNA-mediated gene knockout (Fig. 2 B), these inhibitory effects were abrogated and no difference was observed between the functional properties of MDDCs exposed to either the B*3503 or B*3501 tetramers (Fig. 2, C and E)."].
  Kept as non-core regulatory roles.
- **Regulation of T cell anergy (`GO:0002667`) - nothing performed anergy.** What was measured was
  allogeneic T cell proliferation in MLRs
  [source: PMID:20008523 "Using MDDCs from 11 donors, these studies showed that after dendritic cell maturation in the presence of HLA-B*3503 tetramers, proliferation of allogeneic CD4+ and CD8+ T cells was significantly impaired, compared with experiments in which MDDCs were matured while exposed to B*3501 tetramers refolded with the identical epitopes (Fig. 2, A and D)."].
  No anergy marker, restimulation test or IL-2 rescue. `MARK_AS_OVER_ANNOTATED` - a specific
  immunological state read into a proliferation read-out two cells downstream.

## Detection of bacterium (`GO:0016045`, IMP, PMID:22321387): REMOVE

Full text read. The study is a case-control comparison of HLA-A, -B and -DRB1 allele frequencies in
70 dialysis and 46 kidney transplant patients with and without nasal *S. aureus* carriage
[source: PMID:22321387 "This study aimed to investigate the association between HLA class I (HLA-A and -B) and class II (HLA-DRB1) molecules and nasal carriage of S. aureus in dialysis and kidney transplant patients at a hospital in Southern Brazil."].
For HLA-B it reports the dialysis arm flatly negative
[source: PMID:22321387 "Regarding HLA-B and HLA-DRB1, no allele was shown to be involved in protection against or susceptibility to carriage of S. aureus."].
`GO:0016045` is "The series of events in which a stimulus from a bacterium is received and converted
into a molecular signal". The class I heavy chain binds no bacterial ligand and initiates no signal in
the cell that carries it; detection is done by pattern-recognition receptors, and the peptides HLA-B
displays are generated by the proteasome from proteins already inside the cell. The claimed activity,
not just its grade, is wrong, so this is `REMOVE` rather than a downgrade. No kept term on this gene
is a descendant of `GO:0016045`, so the removal creates no inconsistency. The accompanying source
defect is graded `PROBABLE`, not `CONFIRMED`, because the judgement rests on reading a whole paper for
an *absence*, which is the weaker direction of evidence.

The same paper's `GO:0006955` (immune response) row is kept, because that term is independently true
of HLA-B; the row's own evidence is only an association and the `reason` says so.

## Bare `GO:0005515` (9 rows, all IntAct)

Per the protein-binding policy: `MODIFY` where the paper supports an informative MF, `REMOVE`
otherwise; never `MARK_AS_OVER_ANNOTATED`.

| partner | PMID | action |
|---|---|---|
| LILRB2/ILT4 (Q8N423) | 12853576, 24018270, 27649529 | MODIFY -> `GO:0005102` |
| KIR2DL3 (P43628) | 19858347 | MODIFY -> `GO:0005102` |
| KIR3DL1 (P43629) | 27649529 | MODIFY -> `GO:0005102` |
| KIR3DS1 (Q14943) | 27649529 | MODIFY -> `GO:0005102` |
| KIR2DL1 (P43626) | 28546555 | MODIFY -> `GO:0005102` |
| TAPBPL/TAPBPR (Q9BX59) | 26439010 | MODIFY -> `GO:0051087` |
| KIR2DS4 (P43632) | 19858347 | REMOVE |

The KIR2DS4 row is the one the literature contradicts
[source: PMID:19858347 "Further emphasizing its distinctive specificity, 2DS4-Fc did not bind to any HLA-B allotype, including B*4601 and B*7301, which carry the C1 epitope and are recognized by 2DL2 and 2DL3 (Fig."],
from a screen that covered 50 HLA-B allotypes
[source: PMID:19858347 "In this study, we examined the binding of soluble 2DS4-Fc fusion protein to 95 HLA class I allotypes (29 HLA-A, 50 HLA-B, and 16 HLA-C)."].
The removal rests on the protein-binding policy (uninformative, no justifiable replacement), not on
the contradiction; the `MISSING_NEGATION` defect is `SUSPECTED` / `CHECK` because the same paper
reports that a KIR2DS4 PV71-72QD swap mutant *did* acquire HLA-B binding, and IntAct may have curated
that experiment.

The TAPBPR repoint to `GO:0051087` is backed on HLA-B itself
[source: PMID:26439010 "As with HLA-A2, we observed that TAPBPR could enhance peptide binding to peptide-receptive HLA-B*08:01fos molecules."]
and by UniProt
[source: file:human/HLA-B/HLA-B-uniprot.txt "Interacts with TAPBPL; TAPBPL binds peptide-free HLA-B-B2M complexes or those loaded with low affinity peptides, likely facilitating peptide exchange for higher affinity peptides"].

## Broad terms

- `GO:0016020` membrane (2 rows) -> `TOO_GENERAL`. "Which membrane?" is the paradigm case, and
  `GO:0005886` is a kept descendant.
- `GO:0005102` signaling receptor binding (3 rows) -> `ACCEPT`, **not** `TOO_GENERAL`. Its GO children
  `GO:0042608` (TCR binding) and `GO:0042610` (CD8 receptor binding) are not annotated on HLA-B, so
  nothing kept here entails it, and it is the only term covering the KIR/LILR/CD94 engagements on
  which this gene's NK rows depend. The same reasoning is applied on HLA-A, where those two children
  *are* annotated - flagged for a maintainer below.
- `GO:0006955` immune response (7 rows) and `GO:0006952` defense response (1 row) ->
  `KEEP_AS_NON_CORE`. Neither is entailed by a kept term: `GO:0019882` and its children sit under
  `GO:0002376` (immune system process), not under `GO:0006955`, and `GO:0006955` is not under
  `GO:0006952` either (checked against QuickGO ancestry). The merged B2M review marked its single
  `GO:0006955` row `TOO_GENERAL` on the stated ground that `GO:0019885` is a child of it; that
  ancestry claim does not hold, which is why this review does not follow it.
- `GO:0019882` antigen processing and presentation -> `ACCEPT`. Pathway-level but respectably
  specific; under the 2026-11-14 ruling a broader term that still says something stays accepted.
- `GO:0009986` cell surface -> `ACCEPT` beside `GO:0009897`, because flow cytometry, surface
  biotinylation and surface-capture proteomics cannot resolve which face of the membrane the epitope
  sits on. Same treatment as the merged B2M review.

## Locations: consistency with B2M

`GO:0000139`, `GO:0005783`, `GO:0005794`, `GO:0012507` -> ACCEPT; `GO:0030670`, `GO:0031901`,
`GO:0055038`, `GO:0070062` -> KEEP_AS_NON_CORE. All four of the second group match the merged B2M
review exactly. `GO:0005576` extracellular region differs from B2M (which accepted it): B2M is a
secreted soluble chain, HLA-B is membrane-anchored, so for HLA-B the extracellular pool is the shed
and exosomal one and the row is non-core. `GO:0030667` secretory granule membrane is non-core: the
only evidence is a Reactome neutrophil-exocytosis step, with no direct granule-fraction data on HLA-B.

The ER rows are `ACCEPT`, not downgraded as mere transit, because the ER is a **functional** location
for this gene: chaperone binding, B2M pairing and peptide loading all happen there
[source: Reactome:R-HSA-983142 "The PLC loads antigenic peptides onto MHC class I molecules; components of the PLC cooperate to stabilize the MHC class I complex and optimally load peptides."].

## Reactome entries cited (all confirmed present in `reactome/` before citing)

R-HSA-983421, R-HSA-983427, R-HSA-983422, R-HSA-983424, R-HSA-983425, R-HSA-983426, R-HSA-983138,
R-HSA-983142, R-HSA-983145, R-HSA-983146, R-HSA-983161, R-HSA-1015702, R-HSA-1031716, R-HSA-1236943,
R-HSA-1236954, R-HSA-1236964, R-HSA-1236965, R-HSA-198955, R-HSA-199566, R-HSA-210298, R-HSA-6798743,
R-HSA-8863973, R-HSA-8951499, R-HSA-9755328, R-HSA-9755359. All 25 referenced by the GOA rows exist as
cached `reactome/R-HSA-NNNNNN.md` files; none had to be skipped.

## Viral immune evasion

Four cited Reactome entries are viral-evasion events (SARS-CoV-2 ORF8 binding and degrading class I
MHC: R-HSA-9755328, R-HSA-9755359). Under `projects/ADAPTIVE_IMMUNITY.md` rule 6 the evasion itself is
annotated on the viral protein and the host gets no term for being targeted. These entries are used
here only as support for **location** rows (lumenal side of the ER membrane), which is a legitimate
statement about where the host protein is, not a process term for being targeted. No process or
function row on HLA-B rests on a viral protein targeting it.

## Open for a maintainer

1. `GO:0005102` is `ACCEPT` on both HLA-A and HLA-B, with the reasoning stated per row, even though on
   HLA-A two of its children (`GO:0042608`, `GO:0042610`) are accepted and so strictly entail it. The
   case for keeping it is that those two children cover only the T-cell partners, while KIR, LILR and
   CD94/NKG2 engagement - the basis of the NK rows on both genes - has no child term at all. If a
   maintainer prefers strict ancestry, the HLA-A rows become `TOO_GENERAL` and the two genes diverge.
2. The ComplexPortal class Ib batch (three rows per gene, six across HLA-A and HLA-B, plus six already
   repointed on B2M) looks like a systematic scoping error in how ComplexPortal maps classical class I
   complex records onto the class Ib terms. It is worth raising upstream as one request rather than as
   nine separate row corrections.
