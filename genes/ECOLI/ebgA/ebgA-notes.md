# ebgA (P06864) — Evolved beta-galactosidase subunit alpha

## Why this gene was picked up

Reviewed as part of a triage of the Claude Conjectures catalog
(`projects/CLAUDE_CONJECTURES.md`). Conjecture 32,
<https://conjectures.claude.com/genome-gazing/32>, proposes that the natural
substrate of Ebg is galactosyl-hydroxylysine (Gal-Hyl) released from collagen,
with YgjK stripping the glucose in the periplasm and YgjI importing Gal-Hyl for
Ebg to cleave in the cytoplasm. **The conjecture page itself is AI-generated and
not peer reviewed; nothing in this review is supported by it.** Every claim below
is anchored to a primary paper, the UniProt record, or the PANTHER tree extract.

## What Ebg is

EbgA is the large (alpha) subunit of the second beta-galactosidase of *E. coli*
K-12, encoded at 59 min, separate from the *lac* operon at 10 min. The enzyme is
a heterooctamer of four alpha and four beta (EbgC) subunits
[PMID:1540130, "strongly suggests an alpha 4 beta 4 quaternary structure for the
enzyme"]. The catalytic machinery is intact and conventional for glycoside
hydrolase family 2: Glu449 is the proton donor (ECO:0000269|PubMed:6411710) and
Glu512 the nucleophile.

Ebg was discovered by selecting *lacZ*-deletion strains for growth on lactose
[PMID:4124306, "Mutants of E. coli K12 with deletions of the beta-galactosidase
gene (lacZ) can reacquire the ability to hydrolyze beta-galactosides during
prolonged intense selection for growth on lactose"]. Crucially, the authors
already concluded that the ancestral gene was not a lactose gene: they
"suggest that a gene not involved in lactose utilization has been progressively
changed into a form capable of specifying a beta-galactosidase".

## The central point for this review: wild-type Ebg is not a lactase

This is stated plainly, in three independent places:

- [PMID:6793063 (Hall 1981), "Wild-type ebg enzyme, the second beta-galactosidase
  of Escherichia coli K12, does not permit growth on lactose."] Single *ebgA*
  point mutations are what "alter the enzyme so that it hydrolyzes lactose or
  lactulose effectively".
- [PMID:9718732 (Hall & Malik 1998), "The wild-type ebgA (evolved
  beta-galactosidase) gene of Escherichia coli encodes a virtually inactive
  beta-galactosidase, but that gene has the potential to evolve sufficient
  activity to replace the lacZ gene for growth on the beta-galactoside sugars
  lactose and lactulose."]
- UniProt's own curated FUNCTION line: "The wild-type enzyme is an ineffective
  lactase. Two classes of point mutations dramatically improve activity of the
  enzyme."

So the GOA row `GO:0005990 lactose catabolic process` describes laboratory
evolvants, not the wild-type gene product under review. The same paper that
supplies the phrase "evolved beta-galactosidase" is the paper that says the
wild-type does not do it.

## What the tree says about that row

`just phylo ECOLI ebgA` (PANTHER 19.0) resolves all three IBA rows to one node:

- PAINT node **PTN001600393 is the family root of PTHR46323, a speciation node at
  LUCA**, 74 leaves in 48 species.
- The **single seed is LacZ (UniProtKB:P00722)**, 6 steps below that node.
- `target_in_seed_clade: false` — ebgA is **not** inside the clade the seed spans.
- LacZ shares only **33% identity** with EbgA over 963 aligned columns.

Hall & Malik put a number on the same divergence: "Ebg is part of an ancient
clade that diverged from the paralogous lacZ beta-galactosidase over 2 billion
years ago" [PMID:9718732]. A substrate-specific *process* term asserted at the
root of such a family, from one seed on the other side of that split, is
precisely the over-propagation pattern catalogued in `projects/IBA_REVIEW.md`.

**Evidence against this reading, which the review must answer:** the extract
calls the seed "an ortholog across horizontal-transfer nodes of ebgA". That is
the weakest form of ortholog call — `one_to_one_orthologs: 0`, and CLAUDE.md
notes that a seed with a horizontal-transfer node between it and the gene is
never a one-to-one ortholog. It also does not touch the experimental point: the
wild-type enzyme does not grow on lactose, whatever its relationship to LacZ.

The *molecular function* row from the same node is a different matter. Ebg is a
real beta-galactosidase (EC 3.2.1.23, intact Glu449/Glu512), so
`GO:0004565 beta-galactosidase activity` is correct and is the core function.
Only the lactose-specific process claim fails.

## The orphan-substrate problem, and the conjecture's proposal

The natural substrate of wild-type Ebg has never been identified. That is a real
biological unknown, not an uncurated fact, and it has stood since 1973.

Conjecture 32's reasoning for Gal-Hyl runs through YgjK, encoded four genes away
(b3080 vs *ebgA* b3076). A glycosynthase mutant of YgjK accumulated most product
with galactose as acceptor, giving the disaccharide
2-O-alpha-D-glucopyranosyl-alpha-D-galactopyranose [PMID:23826932, "the largest
amount of glycosynthase product accumulated when galactose was employed as an
acceptor molecule"; "These results suggest that sugars containing the Glc12Gal
structure are the most likely candidates for"]. Collagen carries that same
disaccharide on hydroxylysine. Removing the glucose would leave Gal-Hyl, a
beta-galactoside — and Ebg is a beta-galactosidase.

The locus is consistent with a pathway: *ebgR* (b3075), *ebgA* (b3076), *ebgC*
(b3077), *ygjI* (b3078, APC-superfamily inner-membrane transporter, 13 TM
segments), *ygjJ* (b3079), *ygjK* (b3080, GH63, **signal peptide 1..22**, so
exported). Periplasmic deglucosylation, import of the amino-acid-linked
remainder, cytoplasmic cleavage.

The catalog reports an unreplicated test: purified EbgAC converted 20–33% of
10 mM Gal-Hyl within 5 min to spots co-migrating with galactose and
hydroxylysine, with no product from EbgA alone, only a trace from the E512Q
nucleophile mutant, and none without enzyme. Note that E512Q matches UniProt's
annotated nucleophile exactly, which is a point in the experiment's favour. But
the catalog's own stated limitation is decisive for curation: "Cleavage at high
concentration does not establish that Gal-Hyl is Ebg's natural substrate. The
results rest on one unreplicated run that lacked a time-zero sample and
identified products only by co-migration and staining." The supporting document
(Yoon et al. 2026) is a technical paper, not a peer-reviewed publication.

**Decision: no `NEW` annotation.** A specific Gal-Hyl galactosidase activity is
not established, and `GO:0004565` already covers what the result shows. The
substrate question is recorded as a `knowledge_gaps` entry and the pathway test
as `suggested_experiments`. A module for the proposed three-step pathway would
assert more than the evidence carries and is deliberately not created.

There is also a specific argument against the pathway worth keeping on record:
the catalog notes that a known route for degrading the released hydroxylysine
was *rarer* in genomes encoding Ebg-clade enzymes (0.9%) than in control genomes
(5.9%). If the pathway's point were hydroxylysine catabolism, that is backwards;
if its point is the galactose, it is not.

## Protein-binding rows

Three `GO:0005515` IPI rows all name UniProtKB:P32053 (*intA*, a prophage
integrase) and come from the three large *E. coli* interactome screens
[PMID:15690043, PMID:19402753, PMID:24561554]. Bare protein binding is
uninformative and is removed under the repo's protein-binding policy; an
integrase partner for a cytoplasmic glycosidase has no functional reading and
nothing more specific can be put in its place.
