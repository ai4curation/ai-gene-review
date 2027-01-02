# ST8SIA6 (human, UniProtKB:P61647) — review notes

## Why this gene is in the batch

GOA carries 19 rows on P61647 and not one is a positive experimental annotation on
the human protein: 3 IBA, 7 IEA, 7 ISS and 2 TAS (counted over the gene's own
`ST8SIA6-goa.tsv` with `cut -f9 | sort | uniq -c`, 19 data rows in total; the same
file gives 11 distinct GO terms with `cut -f5 | sort -u`). QuickGO, queried as
`annotation/search?geneProductId=P61647&limit=200` on 2027-01-01, returns the same
19 rows with the same evidence-code breakdown, so the local file is complete.
Per reference, counted with `grep -c` over that file: GO_REF:0000033 (PAINT) 3,
GO_REF:0000107 (Ensembl compara) 3, PMID:11980897 (the BHF-UCL ISS set) 7,
Reactome:R-HSA-1022133 2, and one row each for GO_REF:0000002, GO_REF:0000044,
GO_REF:0000116 and GO_REF:0000120. 3 + 3 + 7 + 2 + 4 = 19. No two data rows are
byte-identical (`tail -n +2 ... | sort | uniq -d` returns nothing), so no duplicate
defect arises.

The gap is real but narrow: experimental work on the **human** enzyme does exist, it
is simply not in GOA. That is the main thing this review adds.

## What the protein is

- 398 aa, 44836 Da, entry version 154, sequence version 1, read off the SQ line of the
  gene's own record: [source: file:human/ST8SIA6/ST8SIA6-uniprot.txt "SEQUENCE   398 AA;  44836 MW;"]
  (not from a paper abstract; the mouse paper independently reports 398 residues for
  the mouse orthologue).
- Type II single-pass membrane protein: cytoplasmic 1-3, one transmembrane helix
  [source: file:human/ST8SIA6/ST8SIA6-uniprot.txt "TRANSMEM        4..24"]
  annotated as a signal-anchor, and a lumenal domain 25-398. The topology is
  `ECO:0000255` (sequence analysis), which CLAUDE.md counts as valid computational
  evidence.
- Glycosyltransferase family 29 (GT29):
  [source: file:human/ST8SIA6/ST8SIA6-uniprot.txt "Belongs to the glycosyltransferase 29 family."]
  with Pfam PF00777 Glyco_transf_29, InterPro IPR001675 and IPR012163, and the
  GT29_ST8SIA6 CDD model cd23991.
- Catalytic machinery is intact, by similarity to human ST8SIA3 (O43173):
  [source: file:human/ST8SIA6/ST8SIA6-uniprot.txt "ACT_SITE        370"]
  plus substrate-binding positions 214, 236-238 and 322-324 and two disulfides
  (186-335, 200-395). There is no residue-loss argument to make here, so none of the
  catalytic verdicts rests on one.
- PANTHER places it in family PTHR11987 (label read from `interpro/panther/panther.obo`:
  ALPHA-2,8-SIALYLTRANSFERASE) and subfamily PTHR11987:SF29 (ALPHA-2,8-SIALYLTRANSFERASE 8F):
  [source: file:interpro/panther/PTHR11987/PTHR11987-entries.csv "P61647,...,protein,9606,Homo sapiens,Homo sapiens (Human),ST8SIA6,398,PTHR11987:SF29,...,True"]
  That entries file is a 25-protein representative subset of a family with 7374 members
  (counters in `PTHR11987-metadata.yaml`), so it is a lead, not proof.
- Expression: the cloning paper reports
  [source: PMID:16120058 "Transcriptional expression analysis showed that the newly identified gene was constitutively expressed at low levels in various human tissues and cell lines."]
  The record's HPA cross-reference line reads `Tissue enhanced (brain, breast, lung)`.
  The mouse paper reports ubiquitous expression with a kidney maximum, which is a
  rodent observation and is not carried over here.

## What the enzyme does — the two papers that characterise it

Neither is cited by any GOA row except through the ISS set, and neither is in the
Affinage record.

**Mouse (PMID:11980897, Takashima et al. 2002, abstract only in our cache —
`full_text_available: false`).** The paper MGI and BHF-UCL curated for every IDA row on
the mouse orthologue Q8K4T1:
[source: PMID:11980897 "The recombinant soluble form of ST8Sia VI expressed in COS-7 cells exhibited alpha2,8-sialyltransferase activity toward both glycolipids and glycoproteins that have the NeuAcalpha2,3(6)Gal sequence at the nonreducing end of their carbohydrate groups."]
The product is a single added sialic acid, not a chain:
[source: PMID:11980897 "This enzyme formed NeuAcalpha2,8NeuAc structures, but not oligosialic or polysialic acid structures."]
and the ranking of acceptors is explicit in both directions:
[source: PMID:11980897 "Analysis of the fetuin sialylated by ST8Sia VI indicated that ST8Sia VI prefers O-glycans to N-glycans as acceptor substrates."]
[source: PMID:11980897 "Substrate specificities and kinetic properties also showed that ST8Sia VI prefers O-glycans to glycolipids as acceptor substrates."]
Free oligosaccharides are also substrates:
[source: PMID:11980897 "ST8Sia VI also exhibited activity toward oligosaccharides such as sialyllactose and sialyllactosamine, and the structure of the minimal acceptor substrate for ST8Sia VI was determined as the NeuAcalpha2,3(6)Gal sequence."]

**Human (PMID:16120058, Teintenier-Lelievre et al. 2005, abstract only in our cache —
`full_text_available: false`, PMC1316308 is listed but `just fetch-pmid` could not
retrieve the body).** This is the experiment on the protein under review:
[source: PMID:16120058 "We have isolated a full-length cDNA clone from the breast cancer cell line MCF-7 that encoded a type II membrane protein of 398 amino acid residues with the conserved motifs of sialyltransferases."]
[source: PMID:16120058 "Detailed substrate specificity analysis of the hST8Sia VI recombinant enzyme in vitro, revealed that this enzyme required the trisaccharide Neu5Acalpha2-3Galbeta1-3GalNAc (where Neu5Ac is N-acetylneuraminic acid and GalNAc is N-acetylgalactosamine) to generate diSia (disialic acid) motifs specifically on O-glycans."]
and in human cells:
[source: PMID:16120058 "We have established a mammary cell line (MDA-MB-231) stably transfected with the full-length hST8Sia VI and the analysis of sialylated carbohydrate structures expressed at the cell surface clearly indicated the disappearance of Neu5Acalpha2-3-sialylated structures."]
Neu5Ac-alpha-2,3-Gal-beta-1,3-GalNAc is the sialylated core 1 O-glycan. Its
GalNAc-alpha-Ser/Thr linkage does not occur on N-glycans, whose corresponding
terminus is Neu5Ac-alpha-2,3-Gal-beta-1,4-GlcNAc, so the human acceptor requirement
is an O-glycan requirement as stated. (It is *not* unique to O-glycans in the
abstract's wording: the same trisaccharide terminates the ganglio-series gangliosides
GM1b and GD1a, which is why the ganglioside rows are marked over-annotated rather
than removed.)

UniProt's own FUNCTION block states the same ranking and is tagged
`ECO:0000250|UniProtKB:Q8K4T1`, i.e. inferred from the mouse orthologue:
[source: file:human/ST8SIA6/ST8SIA6-uniprot.txt "Alpha-2,8-sialyltransferase that prefers O-glycans to N-glycans or glycolipids as acceptor substrates."]
[source: file:human/ST8SIA6/ST8SIA6-uniprot.txt "The minimal acceptor substrate is the NeuAc-alpha-2,3(6)-Gal sequence at the non-reducing end of their carbohydrate groups."]

## Human-cell loss-of-function evidence (new, unannotated)

PMID:42698897 (2026, `full_text_available: true`) knocked ST8SIA6 down with shRNA in
the human colorectal lines HCT116 and T5088 and read out the alpha-2,8-disialyl
epitope with Siglec-7:
[source: PMID:42698897 "Total MUC16 expression was comparable between control and sh-ST8SIA6 cells, whereas Siglec-7-enriched MUC16 was reduced in sh-ST8SIA6 cells (Fig. 3C)."]
The authors state their own limit:
[source: PMID:42698897 "These findings suggest that ST8SIA6 knockdown reduces the Siglec-7 reactivity of MUC16, although the precise MUC16 O-glycan structures remain unresolved."]
MUC16 is a mucin, i.e. an O-glycan-dense glycoprotein, so this is a human-cell,
endogenous-protein line for the same chemistry the 2005 paper showed in vitro.

The same paper contains the only human-cell test of the N-glycan claim:
[source: PMID:42698897 "No clear difference in disialylated N-glycan compositions was detected between control and ST8SIA6-knockdown cells."]
with the authors' caveat, which must be carried with it:
[source: PMID:42698897 "However, because this analysis was restricted to released N-glycans and did not resolve sialic acid linkage, it does not address the extensively represented O-glycans of MUC16 or establish the presence or absence of α2,8-linked structures."]

## The N-glycan processing row: an over-propagation, checked three ways

ROW02, `GO:0006491` N-glycan processing, IBA from PAINT node PTN000241531. The PAINT
export agrees with the GOA row item for item and date for date — three seeds, no node
self-reference in the export, both dated 20200305:
[source: file:interpro/panther/PTHR11987/PTHR11987-paint.tsv "PTHR11987	PTN000241531	GO:0006491	P	IBD	false	UniProtKB:O43173|UniProtKB:Q92186|UniProtKB:Q92187	taxon:	20200305"]
so there is no extract-versus-row discrepancy to report. The whole PAINT slice for this
family is three IBD rows and no losses (`grep -c . PTHR11987-paint.tsv` = 4, one of them
the header).

1. **The seeds are the N-glycan-acting members.** O43173 is human ST8SIA3, Q92186 human
   ST8SIA2 and Q92187 human ST8SIA4, each resolved in the family entries file and the
   EBI proteins API, not from memory. ST8SIA2 and ST8SIA4 are the NCAM
   polysialyltransferases and ST8SIA3 acts on Sia-alpha-2,3-Gal-beta-1,4-GlcNAc-R.
2. **Only the seeds have experimental grounding.** QuickGO for `GO:0006491` with
   `goUsage=exact`, `taxonId=9606` (2027-01-01) returns 62 exact-term annotations; of the
   six human ST8SIA genes, ST8SIA2, ST8SIA3 and ST8SIA4 each carry an IDA (BHF-UCL, and
   UniProt for ST8SIA3) while ST8SIA1, ST8SIA5 and ST8SIA6 carry the IBA alone. So the
   node's term reaches all six descendants and is experimentally supported on exactly the
   three that seeded it.
3. **The orthologue has nothing better.** Q8K4T1 carries 15 annotations in QuickGO
   (2027-01-01) and its `GO:0006491` row is also an IBA from the same node. Its four
   `is_a`/`part_of` descendants (`GO:0016256`, `GO:0016258`, `GO:0140277`, `GO:1904381`,
   from QuickGO's descendants endpoint) appear on neither the mouse nor the human entry,
   so the absence of experimental support is not an artefact of looking only at the exact
   term.

Against that stands the mouse paper's fetuin result, which implies some N-glycan activity
in vitro, and this is why the verdict is `MARK_AS_OVER_ANNOTATED` rather than `REMOVE`.

`data.pantherdb.org` is refused in this environment and
`.cache/panther_release/PANTHER19.0.sqlite` is absent, so
`python -m ai_gene_review.etl.gene_phylo human ST8SIA6` exits with
`FileNotFoundError` and no `ST8SIA6-phylo.yaml` exists or can be generated. The
expected `missing_tree_evidence` warning therefore stands on this row. There is no
`interpro/panther/PTHR11987/PTHR11987-review.yaml`, so no family review exists to
disagree with and `family_gene_crosscheck` has nothing to check.

## Gangliosides and glycolipids

ROW08 and ROW13 (`GO:0001574` ganglioside biosynthetic process) and ROW17
(`GO:0009247` glycolipid biosynthetic process) all trace to the one mouse in vitro
result above. Three things place them in the "real activity, relevance unknown" tier of
`projects/ENZYME_SPECIFICITY.md` rather than in the noise tier or the genuine-secondary
tier:

- The mouse paper itself ranks glycolipids below O-glycans, by kinetics.
- Human has dedicated ganglioside alpha-2,8-sialyltransferases, ST8SIA1 (GD3 synthase)
  and ST8SIA5 (GD1c/GT1a/GQ1b synthase). Their GOA rows are worth noting for what they
  do **not** say: neither carries `GO:0001574` at all. QuickGO per accession
  (2027-01-01) shows ST8SIA1 (Q92185) and ST8SIA5 (O15466) on `GO:0006688`
  glycosphingolipid biosynthetic process instead, by TAS and ISS. The exact-term
  `GO:0001574` cohort in human (33 annotations, `goUsage=exact`, 2027-01-01) includes
  ST3GAL, ST6GALNAC, B4GALT, B4GALNT1 and B3GALT4 members and, of the ST8Sia family, only
  ST8SIA2, ST8SIA3, ST8SIA4 and ST8SIA6. So `GO:0001574` on this gene is not the term the
  enzymes named for ganglioside synthesis carry; it is a BHF-UCL convention applied across
  the ST8SIA family.
- No reported phenotype in any species measures ganglioside content. The published
  loss-of-function work on the orthologue is immunological, with a preimplantation
  dsRNA screen hit (PMID:27869233) and an anchorage-independent growth phenotype in
  melanoma cells (PMID:35390672) beside it.

What is *not* established is a fold-difference against ST8SIA1, so the
`REMOVE` tier's quantitative criterion is unmet and the verdict stops at
`MARK_AS_OVER_ANNOTATED` on all three rows.

A related oddity in the UniProt record: all ten CATALYTIC ACTIVITY blocks
(`grep -c "CATALYTIC ACTIVITY"` = 10, `grep -c "Reaction="` = 10) are ganglioside
reactions — GM3 to GD3, GD1a to GT1a, GM1b to GD1c, GT1b to GQ1b and two GM4
reactions — and every one is tagged `ECO:0000250|UniProtKB:Q8K4T1`
(`grep -c "Evidence={ECO:0000250|UniProtKB:Q8K4T1}"` = 10). Not one reaction describes
the O-glycan acceptor that the same record's FUNCTION line calls the preferred one.
ROW05, the RHEA IEA row, cites eight of those ten Rhea ids (41760, 41768, 41772, 48288,
48912, 48924, 48928, 48932; RHEA:47576 and RHEA:48916, the GM1b/GD1c pair, are not in
its WITH/FROM). This is filed as a `MISSING_STATEMENT` defect against UNIPROT.

## Where does it sit? ER or Golgi, and why the review says neither

Two rows claim `GO:0000139` Golgi membrane: ROW04 from the UniProt subcellular-location
keyword SL-0134, and ROW12 a Reactome TAS. The UniProt statement behind ROW04 is an
uncited curator inference:
[source: file:human/ST8SIA6/ST8SIA6-uniprot.txt "SUBCELLULAR LOCATION: Golgi apparatus membrane {ECO:0000305}"]
`ECO:0000305` is curator inference, and the line cites no publication. Reactome's
`R-HSA-1022133` has no cached entry under `reactome/` (the directory holds 11672 files
and none of them is `R-HSA-1022133.md`, and `grep -rl P61647 reactome/` returns
nothing), so nothing can be quoted for ROW12 and nothing is.

The only localisation experiment on this protein in any species says the opposite:
[source: PMID:35390672 "Moreover, unlike other sialyltransferases, St8sia6 localized to the endoplasmic reticulum (ER)."]
[source: PMID:35390672 "We found that the localization to the Golgi apparatus could be regulated by swapping experiments using St8sia2; however, the malignant phenotype did not change."]
That paper is mouse St8sia6, upregulated in B16 melanoma cells, and is abstract-only in
our cache (`full_text_available: false`), so the marker controls and the construct cannot
be read.

`projects/ORGANELLES.md` rule 8 sets the bar for this exact row: a `GO:0000139` row
"needs the protein's own TM plus a marker-controlled assay on the endogenous protein
(the type II glycosyltransferase pattern)". Half the test is met — the protein has its
own TM at 4-24 and is precisely a type II glycosyltransferase — and half is not: there
is no marker-controlled assay on the endogenous protein in any species, and rule 9 adds
that readable human evidence can rescue an unreadable donor "for the root, never for a
sub-compartment". Rule 9's ladder also fixes the action: an unreadable source
contradicted by an abstract that implies the assignment is wrong is `UNDECIDED`; neither
row is a projection — one is a keyword mapping and the other a Reactome TAS — so that
bullet applies by analogy. Both rows get that, with a `FIND_SUPPORT` full-text request
on PMID:35390672.

No `NEW` row follows. `GO:0005789` ER membrane would need a TM plus an ER-specific assay
on the endogenous protein, and what exists is overexpression of the mouse orthologue in a
mouse line. `GO:0005794` Golgi apparatus is an `is_a`/`part_of` ancestor of `GO:0000139`
(QuickGO, 2027-01-01), which CLAUDE.md's flat redundancy bar forbids proposing, and there
is no positive Golgi line to propose it from anyway. Consequently `core_functions` names
no location at all.

## Reactome names the wrong gene in its N-glycan summary

Searching the cached Reactome entries for this gene's symbol returns exactly one file,
`reactome/R-HSA-975902.md` (ST6GAL1 transfers Neu5Ac to terminal Gal of N-glycans),
whose summary ends:
[source: Reactome:R-HSA-975902 "ST8Sia II (ST8SIA2), ST8Sia III (ST8SIA3), and ST8Sia IV (ST8SIA6) have alpha-2,8-activity (Angata et al. 1997, Angata et al. 2000, Angata & Fuduka 2003)."]
ST8Sia IV is ST8SIA4, not ST8SIA6: UniProt Q92187 (ST8SIA4) carries the
alternative name Sialyltransferase St8Sia IV, while P61647 carries Sialyltransferase
St8Sia VI, both read off the records themselves. The Angata papers are polysialyltransferase
papers and predate the cloning of ST8Sia VI. The record's own Reactome cross-references
place P61647 in R-HSA-975577 N-Glycan antennae elongation, the pathway this reaction sits
in, which is consistent with the mis-identification having reached the participant lists.
Filed as a `WRONG_STATEMENT` defect against REACTOME at `PROBABLE`/`CHECK`: the
participant list of R-HSA-975902 and of R-HSA-1022133 cannot be read here, so which of
the two names Reactome meant to fix is left to the curators.

## One repo-cache observation, not an upstream defect

The committed InterPro2GO snapshot still maps this gene's two signatures to a term GO
retired:
[source: file:rules/arba/_interpro2go.txt "InterPro:IPR001675 Glycosyl transferase family 29 > GO:obsolete protein glycosylation ; GO:0006486"]
QuickGO (2027-01-01) confirms `GO:0006486` is obsolete with no `replaced_by`. The live
mapping has moved on: the InterPro release dated 2026/10/30, fetched from the EBI FTP
mirror on 2027-01-01, maps both IPR001675 and IPR012163 to `GO:0008373` and `GO:0009101`,
which is exactly what ROW06 and ROW07 assert. So GOA is current and the repo snapshot is
stale; no defect is filed against INTERPRO.

## The ISS set and the ISO question

All seven ISS rows name `UniProtKB:Q8K4T1` in WITH/FROM and PMID:11980897 as the
reference, and all seven were assigned by BHF-UCL (read from the ASSIGNED BY column).
Querying that donor accession in QuickGO (2027-01-01) shows it carries **every one** of
the transferred terms experimentally: `GO:0006493`, `GO:0009247`, `GO:0016051` and
`GO:0008373` by IDA from MGI, and `GO:0001574`, `GO:0009100` and `GO:0009311` by IDA from
BHF-UCL, all from PMID:11980897. Since the donor does carry each term, ISO would fit these
rows as well; they are left as ISS, which asserts no less and is the code this programme
emits. The assigner split matters for routing: the mouse rows are part MGI and part
BHF-UCL, so a defect about the mouse ganglioside row would go to BHF-UCL (ARUK_UCL in the
schema's resource list) and not to MGI. None is filed.

## The mouse-only literature, and why none of it becomes an annotation here

- The ST8Sia6 immunology programme (PMID:32350083, PMID:34074677, PMID:35379746,
  PMID:40759576, PMID:42134318) is mouse knockout and transgenic work showing that the
  alpha-2,8-disialyl product is a ligand for Siglec-E, and for human Siglec-7 and Siglec-9.
  The gene product makes the ligand; the immune regulation is done by the Siglec-bearing
  cell. Under CLAUDE.md's participation test that is acting on the signal, not performing
  the named process, and the evidence is in any case not human. It is raised as a question,
  not annotated.
- PMID:42134318 does supply good orthologue evidence for the chemistry: glycoform-specific
  antibodies (1B11 for CD43, 23G2 for CD45RB, both masked by sialic acid) bind more in
  ST8Sia6 knockout T cells, i.e. the mouse enzyme sialylates O-glycans on CD43 and CD45
  in vivo. Its abstract says "altered glycosylation", not direct sialylation.
- PMID:39791710 is titled for the human gene but its functional work is mouse: the
  construct is
  [source: PMID:39791710 "A lentiviral vector containing the complete coding sequence of murine St8sia6 (pLVEXP01-puro-mSt8sia6) was obtained from Cyagen Biosciences (Suzhou, China)."]
  and the cells are 4T1, a mouse mammary line; the human component is TIMER/HPA
  bioinformatics. Its direct-modification conclusion,
  [source: PMID:39791710 "Taken together, these results demonstrated that CD24 is directly modified by ST8SIA6."]
  rests on immunofluorescence co-localisation, a Siglec-E Fc stain and a co-immunoprecipitation,
  not on a glycan-structure or enzyme assay.
- Mouse Q8K4T1's one non-glycan row, `GO:0001835` blastocyst hatching (IMP, MGI,
  PMID:27869233), is a hit in a large dsRNA screen whose authors flag it as
  expression-incongruous:
  [source: PMID:27869233 "Similarly, Akap3, Ankrd7, Fbll1, Ppp4r4, St8sia6 and Ube2a are not expressed in later stages but are required for successful OG."]
  A screen hit with no mechanism shows necessity, not participation; it is not
  transferred here.

## Row-by-row verdicts

| Row | Term | Code | Action |
|---|---|---|---|
| 01, 05, 11 | GO:0003828 alpha-N-acetylneuraminate alpha-2,8-sialyltransferase activity | IBA, IEA, TAS | ACCEPT (core) |
| 06, 15 | GO:0008373 sialyltransferase activity | IEA, ISS | TOO_GENERAL |
| 14 | GO:0006493 protein O-linked glycosylation | ISS | ACCEPT (core) |
| 02 | GO:0006491 N-glycan processing | IBA | MARK_AS_OVER_ANNOTATED |
| 07 | GO:0009101 glycoprotein biosynthetic process | IEA | TOO_GENERAL |
| 09, 16 | GO:0009100 glycoprotein metabolic process | IEA, ISS | TOO_GENERAL |
| 03, 10, 18 | GO:0009311 oligosaccharide metabolic process | IBA, IEA, ISS | KEEP_AS_NON_CORE |
| 19 | GO:0016051 carbohydrate biosynthetic process | ISS | KEEP_AS_NON_CORE |
| 08, 13 | GO:0001574 ganglioside biosynthetic process | IEA, ISS | MARK_AS_OVER_ANNOTATED |
| 17 | GO:0009247 glycolipid biosynthetic process | ISS | MARK_AS_OVER_ANNOTATED |
| 04, 12 | GO:0000139 Golgi membrane | IEA, TAS | UNDECIDED |
| — | GO:1990743 protein sialylation | IDA (proposed) | NEW |

19 existing rows reviewed plus one NEW row, so the review holds 20 annotation entries.

`GO:0009311` and `GO:0016051` are kept rather than called too general because nothing
asserted on this gene is an `is_a`/`part_of` descendant of either: QuickGO closures
(2027-01-01) put `GO:0009311` and `GO:0016051` under `GO:0005975` carbohydrate metabolic
process, and none of `GO:0001574`, `GO:0006493`, `GO:0009100`, `GO:0009101` or
`GO:0009247` has either in its closure.

## The one NEW row

`GO:1990743` protein sialylation, definition "A protein modification process that
results in the addition of a sialic acid unit to the end of an oligosaccharide chain in
a glycoprotein." It is in GOA for this gene under no evidence code, and it is neither an
`is_a`/`part_of` ancestor nor a descendant of any of the 11 terms the gene carries: its
QuickGO closure (2027-01-01) is `GO:0008150`, `GO:0008152`, `GO:0009987`, `GO:0019538`,
`GO:0036211`, `GO:0043170`, `GO:0043412`, `GO:0044238` and `GO:0097503` — sharing
`GO:0019538` and `GO:0043170` with `GO:0006493` but neither containing nor contained by
it, and it is a leaf (its exact-term and `is_a`/`part_of` descendant-inclusive counts
are both 12).

The comparator check is positive and on same-role genes: of 12 exact-term annotations
GO-wide, the two human ones are ST3GAL1 and ST6GALNAC2, both by IDA, both
sialyltransferases acting on glycoprotein O-glycans — the same role this gene has. The
term is thinly used, which is why its absence here is not by itself evidence of a gap;
what makes it one is that the human protein's own characterisation paper shows exactly
the reaction the definition describes, and GOA records no experimental row of any kind
for this gene.

## Open questions and curation gaps

- Curation gap, not a knowledge gap: PMID:16120058 and PMID:42698897 are experimental
  work on the human protein and neither is in GOA. The `GO:0003828` and `GO:0006493` rows
  should carry them.
- Curation gap: the mouse `GO:0001574` row (BHF-UCL, IDA, PMID:11980897) propagates a
  dispreferred in vitro acceptor class as a process; the same question applies to the
  mouse row and to the PAINT treatment of the family.
- Knowledge gap, biological: where in the secretory pathway the human protein works, and
  which human glycoproteins carry its product. One mouse overexpression study says ER; the
  family default says Golgi; no human experiment exists.
- Knowledge gap, biological: whether human ST8SIA6 generates Siglec-7 and Siglec-9 ligands
  in human tissue as the mouse enzyme does for Siglec-E.
