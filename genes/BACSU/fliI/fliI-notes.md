# fliI (P23445, BSU16270) — curation notes

CACAO batch 4. Two CACAO rows, both IMP from PMID:25313396 (strain DS6728): flagellum
assembly and swarming motility. Both sound. Fourteen rows: nine kept, three removed,
one too general by entailment, one non-core. **The largest single correction in the
batch.**

## One protein, two InterPro verdicts, and the contrast is the argument

This entry is annotated by InterPro twice over, from two kinds of signature, and the
two disagree about what the protein is:

| Signature | What it is | Rows | Verdict |
|---|---|---|---|
| IPR005714 | ATPase, type III secretion system, FliI/YscN | cytoplasm, ATP hydrolysis, T3SS protein secretion, T3SS complex | all correct |
| IPR022425 | FliI, clade 2 | flagellum assembly, flagellum-dependent motility | both correct |
| IPR000194 / IPR020003 | F1/V1/A1 nucleotide-binding domain; ATPase alpha/beta active site | ATP binding | correct |
| **IPR004100** | **ATPase, F1/V1/A1 complex, alpha/beta subunit, N-terminal domain** | **proton transmembrane transport**, ATP metabolic process | **one removed, one non-core** |

Where the signature knows which clade the protein belongs to, InterPro describes the
flagellar export ATPase exactly. Where the signature is the generic F-type catalytic
domain — shared by the F-, V- and A-type rotary ATPases *and* by the FliI/YscN export
ATPases — the chemistry of the rotary enzyme comes through with it. Proton
translocation in an F-type enzyme happens in the membrane-embedded sector, not in the
alpha/beta head the domain belongs to, and the export ATPase has no membrane sector at
all: it is a soluble protein with no transmembrane segment. Filed as a `WRONG_TERM`
defect against `InterPro:IPR004100`, `requested_change: CHECK`, since whether the
mapping is defensible for the rotary enzymes is InterPro's call. The ATP metabolic
process row from the same signature survives — the protein does hydrolyse ATP — but as
non-core, because that hydrolysis powers export rather than contributing to the cell's
energy metabolism.

## The PAINT node, and why the tree settles it

Two IBA rows assert that the protein is part of the F-type ATP synthase complex
(`GO:0045259`) and contributes to its rotational activity (`GO:0046933`). Both come
from node **PTN008558586** in PTHR15184, and the phylogeny extract is unusually
decisive. Quoting it verbatim:

> PAINT node PTN008558586 is a duplication node after LUCA before Eubacteria, with 330
> leaves in 130 species and 12 subfamilies. fliI (PTN000390098, PTHR15184:SF9) is 5
> steps below it, across 0 duplications […] They all sit in one branch below the node:
> their common ancestor is PTN008558589, a speciation node at Proteobacteria, covering
> 279 leaves, 2 steps below the PAINT node; fliI is outside that clade. By the tree the
> seeds are 10 paralogs of fliI.

Everything that could cut the other way is absent: `self_seed: false`, `orthologs: 0`,
no PAINT losses on the path, and the gene is not inside the clade the seeds span. The
ten seeds are the Arabidopsis, fission yeast, rat, budding yeast, bovine, human and
*E. coli* F1 alpha/beta chains; the nearest, *E. coli* AtpD, is 27% identical and joins
the gene only at the duplication itself. The gene's own subfamily is
`PTHR15184:SF9 SPI-1 TYPE 3 SECRETION SYSTEM ATPASE`.

So the node sits **above** the duplication that separates the F-type catalytic subunits
from the type III export ATPases, and was seeded entirely from the F-type side. Both
IBDs are recorded as `WRONG_TERM` / `GO_CENTRAL` / `CHECK` / `PROBABLE` /
`OVER_PROPAGATION` defects — two separate records, because PAINT prunes per annotation
and the two have to be moved independently. `CHECK` rather than a specific correction
because which descendant node the IBD belongs on is PAINT's judgement, and because the
two machines genuinely share the fold and the nucleotide site, which is what makes the
deep placement tempting in the first place.

The biological check is blunter than the tree: *B. subtilis* has a real F1Fo ATP
synthase encoded by the atp operon, and this is not a subunit of it. And the activity
row is wrong in direction as well as in machine — the export ATPase hydrolyses ATP to
drive export, it does not run the reaction backwards.

## A derived row removed with its premise

`GO:0015986` proton motive force-driven ATP synthesis comes from `GO_REF:0000108` with
`GO:0046933` as its WITH/FROM: it is a logical consequence of the ATP synthase activity
row. The inference is impeccable and no fault is recorded against the inference
reference; the input was wrong, so the row falls with it. Leaving it would preserve the
original error in a form whose provenance is harder to trace.

## UniProt

The entry is named **"Flagellum-specific ATP synthase"** and carries **EC 7.1.2.2** with
a proton-translocating reaction, all from a PROSITE ProRule (`ECO:0000255|PROSITE-
ProRule:PRU10106`), while its own FUNCTION line hedges: "Probable catalytic subunit of
a protein translocase … **or** a proton translocase". The family assignment itself
("Belongs to the ATPase alpha/beta chains family") is correct and is not disputed; what
was derived from it is. Recorded on the reference, and the kept ATP hydrolysis row
notes that any EC-class check flagging it should read that record rather than the row.

The validator did not in fact raise `ec_class_conflict` here, but the note stands for
whoever revisits the entry.

## Corrections after review (PR #9419)

- The `description` carried a sentence about this entry being "the source of most of the
  misannotation" on itself. That is curation commentary, which CLAUDE.md keeps out of
  `description`; the point is made in full in the source defects and reference reviews.
  Dropped.
- The core function's receipt was a tree-distance sentence, which says nothing about ATP
  hydrolysis. Repointed to the phylogeny extract's `subfamily_name: SPI-1 TYPE 3
  SECRETION SYSTEM ATPASE` and UniProt's `IPR005714; ATPase_T3SS_FliI/YscN` — family
  membership, which CLAUDE.md accepts as support for a function, and which here names the
  protein an ATPase of the export system outright.
- The `GO:0015986` row quoted a fragment of the `GO:0046933` node summary. The row is an
  IEA from the logical-inference reference, not an IBA, so no tree citation is required
  and the fragment was a dangling cross-reference. Dropped; the argument sits on the
  premise row where it belongs.

The `CHECK`-not-`REPOINT` choice for the two PAINT requests was independently confirmed
in review, with a detail worth keeping: `PTN008558589` is the *seeds'* MRCA, and the
extract records 299 leaves under `PTN008558588` against 279 under `PTN008558589`, so
about 20 F-type-branch leaves sit outside the seed clade and would silently lose the term
if the IBD were moved there. Naming a destination needs the subfamily breakdown PAINT
holds and the extract does not.
