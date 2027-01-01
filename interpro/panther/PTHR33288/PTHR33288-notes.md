# PTHR33288 evidence: an unnamed family holding two unrelated plastid proteins

PANTHER's own name for PTHR33288 is "FAMILY NOT NAMED". That is not an oversight to be
tidied up with a descriptive label; it is the first piece of evidence, and the rest of
this file is an attempt to say why no name fits.

## Composition: a clean two-way split by protein identity

PTHR33288 has exactly two subfamilies. `panther.obo`, built from PANTHER's own HMM
classifications, gives both as direct children of the family:

    PANTHER:PTHR33288:SF4  PHOTOSYSTEM I ASSEMBLY PROTEIN YCF4
    PANTHER:PTHR33288:SF10 CYTOCHROME F

The InterPro-served member table for the family (`PTHR33288-entries.csv`, 278 rows, a
sample of the 29,392 members the metadata reports) partitions perfectly between them:

| subfamily | rows | gene symbols | protein names | length min / median / max |
|---|---|---|---|---|
| SF10 CYTOCHROME F | 159 | `petA` 158, `petA-B` 1 | Cytochrome f 158, "Cytochrome f, chloroplastic" 1 | 300 / 320 / 496 |
| SF4 PHOTOSYSTEM I ASSEMBLY PROTEIN YCF4 | 119 | `ycf4` 117, `ycf4-B` 1, **`petA` 1** | Photosystem I assembly protein Ycf4 118, **Cytochrome f 1** | 176 / 184 / 342 |

The split is by protein identity, not by anything a family model would group: the
length distributions barely meet (the medians differ by a factor of 1.7, and only two of
the 119 SF4 members reach the shortest SF10 member), and 110 of the source taxa
contribute a member to *both* subfamilies — one petA and one ycf4 per plastid genome,
which is what two different genes look like, not what a paralogous family looks like.

### The one cross-assigned member, which settles the matter

Of the 278 members, exactly one is assigned across the divide, and it is decisive.
**Q7NCE0 is placed in SF4, the Ycf4 subfamily, and it is a cytochrome f.** It is also the
342-aa outlier that stretches the SF4 length range above.

Verified by live query against UniProt (`https://rest.uniprot.org/uniprotkb/Q7NCE0.txt`),
not inferred from the member table:

    ID   CYF_GLOVI               Reviewed;         342 AA.
    DE   RecName: Full=Cytochrome f;
    GN   Name=petA; OrderedLocusNames=glr3039;
    OS   Gloeobacter violaceus (strain ATCC 29082 / PCC 7421).
    DR   InterPro; IPR002325; Cyt_f.          (and IPR024058, IPR024094, IPR036826, IPR011054)
    DR   Pfam; PF01333; Apocytochr_F_C; 1.
    DR   Pfam; PF16639; Apocytochr_F_N; 1.
    DR   PROSITE; PS51010; CYTF; 1.
    DR   PANTHER; PTHR33288:SF4; PHOTOSYSTEM I ASSEMBLY PROTEIN YCF4; 1.

A *reviewed* Swiss-Prot cytochrome f, carrying every cytochrome f signature — both Pfam
domains, the CYTF PROSITE profile, all four cytochrome f InterPro entries — and not a
single Ycf4 signature, is labelled a photosystem I assembly protein by PANTHER.

This is the strongest evidence in the analysis, because it is not an argument about where
a boundary should fall. PANTHER's two subfamily HMMs cannot reliably tell cytochrome f
from Ycf4, which is what one expects of models trained over an alignment with no shared
sequence basis to align. The consequence is concrete rather than theoretical: anything
reading subfamily names as functional labels will describe *Gloeobacter* cytochrome f,
one of the better-studied cyanobacterial b6-f subunits, as a photosystem I assembly
factor.

## No shared sequence basis whatsoever

The two groups have no signature in common. Taking the Populus pair as representatives
(`genes/POPTR/petA/petA-uniprot.txt`, `genes/POPTR/ycf4/ycf4-uniprot.txt`):

| | petA / cytochrome f (A4GYS4) | ycf4 / Ycf4 (A4GYS2) |
|---|---|---|
| Pfam | PF01333 Apocytochr_F_C, PF16639 Apocytochr_F_N | PF02392 Ycf4 |
| InterPro | IPR002325, IPR024058, IPR024094, IPR036826, IPR011054 | IPR003359 |
| PROSITE | PS51010 CYTF | — |
| HAMAP | MF_00610 Cytb6_f_cytF | MF_00437 Ycf4 |
| SUPFAM | SSF103431, SSF49441, SSF51246 | — |
| architecture | cleaved presequence, large lumenal beta-sandwich with covalent c-type heme, single C-terminal TM helix | two TM helices, both termini lumenal, no cofactor |
| length | 320 aa | 184 aa |

Pfam, InterPro, PROSITE, HAMAP and SUPERFAMILY are unanimous: there is no domain, fold
or motif shared between cytochrome f and Ycf4. Nor is there a functional overlap that
could substitute for one — cytochrome f is an electron carrier that operates inside the
cytochrome b6-f complex, and Ycf4 is a biogenesis factor for a different complex
altogether, photosystem I, in which it is not a subunit.

## What PANTHER's tree asserts, and why it cannot be right

The PANTHER 19.0 reference tree for the family (232 nodes, 138 leaves) does not merely
list the two groups side by side; it reconciles them. Reading the tree out of the pinned
release database gives:

- The root, AN0, is a **horizontal-transfer** node (`Ev=0>0`) with three children.
- **AN5 is a duplication node** (`Ev=1>0`) covering 135 of the 138 leaves — 79 petA and
  56 ycf4 — and it is the node at which the two subfamilies join.
- Below AN5 the two groups are otherwise cleanly reciprocally monophyletic, each
  recapitulating plant phylogeny: from POPTR petA (AN113) the path to AN5 runs
  Malpighiales, fabids, eurosids, rosids, Pentapetalae, eudicotyledons, Mesangiosperma,
  Magnoliophyta, Tracheophyta, Streptophyta, Viridiplantae, then a horizontal transfer at
  AN10 and SAR/HA_supergroup; from POPTR ycf4 (AN214) it runs through the same plant
  nodes to AN5.

So PANTHER is asserting that cytochrome f and Ycf4 are **paralogs descended from a gene
duplication** at AN5. A duplication is a claim of common ancestry between the two
sequences, and every sequence-signature resource that looks for such ancestry finds none.
The tree below AN5 is a pair of ordinary, well-formed gene trees; it is only the join
between them that has no support.

Reproduce the tree reading with (after `just fetch-panther-release`):

```python
import sqlite3, zlib, sys
sys.path.insert(0, "src")
from ai_gene_review.etl.panther_release import parse_tree, parse_long_id

con = sqlite3.connect(".cache/panther_release/PANTHER19.0.sqlite")
tree = parse_tree(zlib.decompress(
    con.execute("select tree from family where family=?", ("PTHR33288",)).fetchone()[0]).decode())
sub = dict(con.execute("select an, subfamily from node where family=?", ("PTHR33288",)))
# AN0 event == HORIZONTAL_TRANSFER; AN5 event == DUPLICATION;
# the leaves below AN5 split cleanly into sub[...] == PTHR33288:SF10 and PTHR33288:SF4.
```

`.cache/panther_release/` is a git-ignored build artifact, so it is not cited as a
`file:` source anywhere in the review; the facts above are stated in prose and this
snippet is how to check them.

## A hypothesis about the mechanism, offered as a hypothesis

In both reviewed species the two genes are **plastome neighbours**, two loci apart with
*cemA* between them: `Poptr_cp034` (ycf4) and `Poptr_cp036` (petA) in *Populus
trichocarpa*, `MsiCp_p034` (ycf4) and `MsiCp_p036` (petA) in *Miscanthus sinensis*. The
*Miscanthus* plastome has the canonical grass gene order [source: PMID:28125648 "The gene order was identical in E. arundinaceus, M. sinensis, and S. officinarum."], so the arrangement
is general across the clade.

That adjacency, together with the strict one-petA-plus-one-ycf4-per-plastome pattern in
the member table, is consistent with the family having been seeded from plastid gene
neighbourhoods or from a record spanning both adjacent open reading frames, rather than
from sequence similarity. **This is a hypothesis and is not established here.** PANTHER's
clustering inputs are not visible from the data in this repository, and the observation
is equally consistent with a spurious low-complexity or transmembrane-composition match
between the two sequences. It is recorded because it suggests where to look, not as a
finding.

## PAINT has never touched the family, so nothing propagates

`just fetch-panther-paint PTHR33288` resolves 232 nodes and reports **no node-level
annotations**; `just phylo-family PTHR33288` writes nothing, reporting "no PAINT slice or
tree". Consequently:

- There are no IBD, IRD or IKR assertions anywhere in the family, so no `node_assessments`
  can be made and no PAINT change request is available as a remedy.
- No IBA row exists on any of the four reviewed genes — `just phylo` writes nothing for
  each of them ("no IBA rows; nothing written"), consistent with their GOA files, whose
  rows are all IEA from InterPro2GO (`GO_REF:0000002`) and UniRule (`GO_REF:0000120`).
- The incoherent family is therefore **inert**: it currently contributes nothing to GO
  annotation, and splitting it would break no PAINT link.

## Not a UniProt cross-reference error

The question this review was opened to answer was whether one of the four UniProt
`DR PANTHER` lines is wrong. It is not. All four records agree with PANTHER's own
classification and with each other, and each names the correct subfamily:

| entry | gene | PANTHER lines |
|---|---|---|
| A4GYS4 (POPTR) | petA | `PTHR33288`, `PTHR33288:SF10; CYTOCHROME F` |
| A0A0S2RM94 (MISSI) | petA | `PTHR33288`, `PTHR33288:SF10; CYTOCHROME F` |
| A4GYS2 (POPTR) | ycf4 | `PTHR33288`, `PTHR33288:SF4; PHOTOSYSTEM I ASSEMBLY PROTEIN YCF4` |
| A0A0S2RM97 (MISSI) | ycf4 | `PTHR33288`, `PTHR33288:SF4; PHOTOSYSTEM I ASSEMBLY PROTEIN YCF4` |

The defect is upstream of UniProt, in PANTHER's family boundary.

## No replacement family id is proposed

Re-pointing a family is a judgement about evolutionary placement, and this review does
not make one. The constructive request is that PTHR33288 be **split** into a cytochrome f
family and a Ycf4 family, each of which PANTHER would then be able to name. Which
accessions those should carry is PANTHER's to decide. Accordingly, no `term` is asserted
for a unifying family anywhere in the gene reviews or modules, and
`modules/thylakoid_light_reactions.yaml` is left as it stands — it already describes
cytochrome f with `preferred_term` and no family `term`, which is the correct encoding
given this finding.

## InterPro's generated description asserts the opposite

`PTHR33288-metadata.yaml`, fetched from the InterPro API, carries a machine-generated
name and description (`is_llm: true`, `is_reviewed_llm: false`) presenting PTHR33288 as
"Photosystem I assembly/Cytochrome b6-f complex" and "The Ycf4/Cytochrome f family". That
text asserts the family is a family. It is flagged in the record as unreviewed LLM output
and should not be read as InterPro curatorial endorsement of the grouping; this review
disagrees with it. The metadata file is a fetched artifact and is left unedited.

## PR #9814 review follow-up, 2026-12-26

`ai4c-reviewer[bot]` requested changes on one item, and it was a fair hit on this family
review.

The `GO:0015979` FAMILY_WIDE `term_assessment` cited `supporting_text` quoted from **this
same notes file**, and the sentence it quoted ("Pfam, InterPro, PROSITE, HAMAP and
SUPERFAMILY are unanimous...") argues *heterogeneity* — a different proposition from the
assessment's actual claim, which is that photosynthesis holds for every member. Two faults
in one item: the quote did not support the claim it was attached to, and it was a
self-citation to mutable prose written in the same PR, which CLAUDE.md asks to avoid when
a stable record says the same thing. It also created an incoming-quote dependency, so
rewording a sentence here later would have broken `just validate-quotes` in a file nobody
had touched.

Fixed by citing the stable records instead: the `CC FUNCTION` lines of the two Populus
entries, which are what actually establish the family-wide claim — SF10 operates the
photosynthetic electron transport chain, SF4 builds a photosystem, and `GO:0015979` is the
only term broad enough to cover both. `scope_reason` now says that explicitly rather than
leaving the reader to connect the quotes to the claim.

The reviewer independently confirmed the substantive findings against committed data,
including Q7NCE0's placement in `PTHR33288-entries.csv` (noting that the one
`Cytochrome f, chloroplastic` row's embedded comma shifts the CSV column), the
`IPR003359 → GO:0009522` mapping in `rules/arba/_interpro2go.txt`, whose InterPro entry
name is itself "Photosystem I Ycf4, **assembly**" mapped to a component term, and the petA
residue claims counted off the `SQ` block. It supported taking the split request to PANTHER.
