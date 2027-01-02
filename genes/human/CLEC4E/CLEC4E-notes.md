# CLEC4E (Q9ULY5) — curation notes

Journal for the GO annotation review of human CLEC4E (Mincle; macrophage-inducible
C-type lectin; CLECSF9). 36 seeded GOA rows reviewed plus two proposed rows.
Provenance is inline as `[source: PMID:nnnn "verbatim text"]`; every quote below was checked
against the cached `publications/` entry, the cached `reactome/` entry or the named
file in this folder with the repository's own quote matcher
(`python -m ai_gene_review.validation.quote_check`).

## 1. What the protein is

A 219-residue type II single-pass membrane protein: a 19-residue cytoplasmic
N-terminus, a signal-anchor helix
(`TRANSMEM 20..40`) [source: file:human/CLEC4E/CLEC4E-uniprot.txt "Helical; Signal-anchor for type II membrane protein"],
and everything from residue 41 outward outside the cell
(`TOPO_DOM 41..219`) [source: file:human/CLEC4E/CLEC4E-uniprot.txt "Extracellular"],
including the single C-type lectin domain
(`DOMAIN 87..206`) [source: file:human/CLEC4E/CLEC4E-uniprot.txt "C-type lectin"].
Two calcium sites are resolved in the human crystal structures, the second built from
the EPN motif that sets glucose/mannose specificity
(`MOTIF 169..171`) [source: file:human/CLEC4E/CLEC4E-uniprot.txt "Confers specificity for glucose/mannose-type carbohydrates"],
and the structures show a feature that sets this family apart from ordinary lectins
[source: PMID:24101491 "However, Mincle and MCL uniquely possess shallow hydrophobic regions found adjacent to their putative sugar binding sites, which reasonably locate for recognition of fatty acid moieties of glycolipids."].
The PANTHER 19.0 alignment reads the same motif independently, as a substitution of the
galactose-specific QPD triad of ASGR1
[source: file:human/CLEC4E/CLEC4E-phylo.yaml "in the PANTHER 19.0 family alignment CLEC4E has E169 at anchor UniProtKB:P07306 Q240 (substituted), P170 at P241 (retained) and N171 at D242 (substituted)."].

## 2. The central annotation question: who performs which step

Mincle has no ITAM. The 19-residue tail does nothing on its own, and the signalling
work is done by a partner
[source: file:human/CLEC4E/CLEC4E-uniprot.txt "Interacts with signaling adapter Fc receptor gamma chain/FCER1G to form a functional complex in myeloid cells"],
whose tyrosines are the ones that get phosphorylated
[source: Reactome:R-HSA-5621355 "Ligation of CLEC6A (C-type lectin domain family 6 member A/Dectin-2) and CLEC4E (Mincle) with their appropriate ligands trigger the tyrosine phosphorylation of the immune receptor tyrosine-based activation motif (ITAM) in the cytoplasmic tail of FCER1G chain."],
and whose phosphotyrosines SYK reads
[source: Reactome:R-HSA-5621366 "Tyrosine phosphorylation of the FCER1G ITAM recruits SYK and initiates a signaling cascade, leading to the activation of transcription factors such as NF-kB via CARD9-BCL10-MALT1"].

An earlier draft of this review tried to express that split in the ontology, recording
`GO:0038023` under `contributes_to_molecular_function` while putting `GO:0038187` in
`molecular_function`. That is incoherent and has been removed: `GO:0038187` *is_a*
`GO:0038023` (checked live against QuickGO's ancestor chart, which returns `GO:0038023`
for `GO:0038187`), so asserting the child already entails the parent, and the schema
defines `contributes_to_molecular_function` as an activity the product does **not**
independently enable. A gene product cannot both enable a term and merely contribute to
that term's parent. Mincle is a signaling receptor in GO's sense; what it does not do is
the transmitting step on its own.

So the division of labour below is biology recorded in prose and in the row reasons, not
a pair of ontology slots:

- **Mincle's own (`enables`, `core_functions.molecular_function`).** Ligand binding.
  `GO:0038187 pattern recognition receptor activity` is Mincle's own because the
  definitional act of that term is *combining with* a PAMP, and the isolated refolded
  human extracellular domain does exactly that with no adaptor present
  [source: PMID:18509109 "The human and mouse homologues bound yeast extract, and the isolated dimeric and monomeric species also demonstrated the recognition of whole C. albicans yeast cells."].
  Likewise `GO:0051861 glycolipid binding`, `GO:0030246 carbohydrate binding` and
  `GO:0005509 calcium ion binding`.
- **The partner's.** The *transmitting* half of `GO:0038023 signaling receptor activity`
  is FCER1G's ITAM and SYK's kinase activity, not anything Mincle's 19-residue tail does.
  The deep-research report reaches the same reading
  [source: file:human/CLEC4E/CLEC4E-deep-research-claude-code.md "Mincle has no signalling motif of its own in the pathway as described."].
  This is why the `enables` IEA row on `GO:0038023` was MODIFYed to `GO:0038187` — the
  specific term names the step the row's own evidence shows Mincle performing — and why
  `suggested_questions` asks whether GO should have a term for the Mincle-FCER1G pair.
  It is *not* recorded as a `contributes_to_molecular_function`, for the parent/child
  reason above.

No row was downgraded to `contributes_to` as a qualifier either; the GOA qualifiers are
inert for review purposes, and the distinction is carried in the row reasons and the
core-function description.

## 3. Protein binding

Three `GO:0005515` rows, all from one Y2H screen
[source: PMID:32296183 "We screened this search space a total of nine times with a panel of three Y2H assay versions"],
with partners CXCL9, NKG7 and FAM3C. All three are **REMOVE**, per the protein-binding
policy, and in each case the row's `reason` states that removal does not dispute the
interaction. No informative replacement exists: none of the three partners is a ligand,
an adaptor or a downstream relay of this receptor, so no molecular function of Mincle
follows from the pair. A topology observation points the same way without being the
reason — Mincle's only globular domain is extracellular, while Y2H scores an interaction
in the yeast nucleus. The provider research agrees
[source: file:human/CLEC4E/CLEC4E-deep-research-claude-code.md "The three generic ... annotations (CXCL9, FAM3C, NKG7) come from one interaction screen. I found no functional support for them."] (the words left out are the phrase it puts in quotes, protein binding).
The informative MF terms the gene does deserve are already present on other rows
(`GO:0038187`, `GO:0051861`, `GO:0030246`, `GO:0005509`), which is why nothing was
MODIFYed into a specific binding term here.

## 4. Human versus mouse, ligand by ligand

The receptors differ measurably, and the deep research is emphatic about it
[source: file:human/CLEC4E/CLEC4E-deep-research-claude-code.md "Do not transfer ligand specificity between mouse and human without checking."].
Which rows rest on which species:

| Claim | Human evidence | Mouse evidence |
|---|---|---|
| TDM / acylated trehalose binding | human CRD mutagenesis and analogue series [PMID:25028392], human crystal structures and mutants [PMID:24101491] | ligand identification and knockouts [PMID:20008526] |
| Candida albicans binding | refolded human CRD binds whole yeast [PMID:18509109]; monocyte cytokine requirement [PMID:22641025] | knockout susceptibility and TNF [PMID:18490740] |
| alpha-mannose / Malassezia | none directly | glycoconjugate array and knockouts [PMID:19171887] |
| Cholesterol crystals | human only; mouse Mincle does not respond [PMID:26296894] | negative |
| SAP130 / damage sensing | none directly | [PMID:18776906] |
| Phagocytic cup, phagocytic vesicle membrane | none | [PMID:18490740], transferred as ECO:0000250 / ISS / IEA |

Consequences for the rows: `GO:0061760 antifungal innate immune response` (three rows) is
carried mainly by mouse genetics
[source: PMID:18490740 "In addition, mice lacking Mincle showed a significantly increased susceptibility to systemic candidiasis."],
with human support limited to binding and a monocyte cytokine requirement
[source: PMID:22641025 "Expression on monocytes was inversely correlated with phagocytosis and yeast killing, but was necessary for the induction of inflammatory cytokines in response to ex vivo Candida challenge."];
`GO:0001819` likewise has a mouse donor and human corroboration; the two `GO:0030670`
rows and the `GO:0001891` row are mouse-only and are kept as non-core; and
`GO:0051861 glycolipid binding`, despite arriving by IEA and ISS from mouse, is one of the
best-evidenced *human* claims on the gene.

The *Candida* story is genuinely unresolved and is recorded as a knowledge gap
[source: file:human/CLEC4E/CLEC4E-deep-research-claude-code.md "The *Candida* evidence is mixed.** Human and mouse Mincle were reported to bind *C. albicans* [22], and Mincle-deficient mice are more susceptible to systemic candidiasis [23]. The 50-species screen, however, recognized only *Malassezia* [20], and the *Candida* ligand remains unidentified [2]."].

## 5. Two terms are not redundant with each other

It is tempting to treat `GO:0030246 carbohydrate binding` as superseded by
`GO:0051861 glycolipid binding` — the deep research says as much, rating glycolipid
binding more informative than carbohydrate binding
[source: file:human/CLEC4E/CLEC4E-deep-research-claude-code.md "Glycolipid binding | High; more informative than"].
Checked live against QuickGO, that is wrong for GO's structure: the ancestors of
`GO:0051861` are `GO:0008289 lipid binding` and `GO:0097367 carbohydrate derivative
binding`, not `GO:0030246`. And human Mincle binds free sugar as well as glycolipid
[source: PMID:25028392 "The results support a mechanism of binding acylated trehalose derivatives to human mincle that is very similar to the mechanism of binding to bovine mincle, in which one glucose residue in the trehalose headgroup of the glycolipid is ligated to the principle Ca(2+)-binding site in the carbohydrate-recognition domain, with specificity for the disaccharide resulting from interactions with the second glucose residue."].
Both rows are ACCEPTed and both appear in `core_functions`. This is the one point where
this review disagrees with the provider report, and it is recorded in that file's
`reference_review`.

## 6. The IBA rows and the tree

`just paint-losses human CLEC4E` reports **no IRD or IKR on this lineage** (it also notes
that Q9ULY5 is not a leaf of PTHR22803, the family UniProt cross-references, while the
phylo extract places it in PTHR22802 — see §8). All four IBA rows are ACCEPTed; the tree
was read first and the four differ a lot in how much the node itself carries:

- `GO:0038187` — node PTN001105054, CLEC4E among the seeds
  [source: file:human/CLEC4E/CLEC4E-phylo.yaml "CLEC4E is itself a seed: its own experimental annotation is among the evidence for the node."].
  That is expected and is *not* circular; no source was marked `CIRCULAR_OR_REDUNDANT`
  anywhere in this review.
- `GO:0061760` — the strongest placement
  [source: file:human/CLEC4E/CLEC4E-phylo.yaml "They sit in 3 of the 4 branches below the node, so the node is their common ancestor; 1 of them shares CLEC4E's own branch below it (PTN000515069). By the tree the seeds are 1 one-to-one ortholog and 3 paralogs of CLEC4E."].
- `GO:0009897` and `GO:0030246` — both hang from the family root with paralog-only seed
  sets
  [source: file:human/CLEC4E/CLEC4E-phylo.yaml "By the tree the seeds are 22 paralogs of CLEC4E."].
  Short or paralog-heavy seeding is not by itself weak support, and here it did not have
  to be: both claims are settled directly on the human protein (topology for the first,
  structure and binding for the second), so the rows are accepted on the target's own
  evidence with the limit of the node stated in `reason`.

Each IBA row carries a `propagation_review` naming the PANTHER node as the source entity
with a per-source comment, rather than a bare enum block.

## 7. Two proposed rows

- **`GO:0002223 stimulatory C-type lectin receptor signaling pathway`** (IMP,
  PMID:24101491). Participation: Mincle performs the initiating step — it binds the
  glycolipid, and ligand-bound Mincle is the half of the complex that presents the ITAM.
  Comparator check (positive control confirmed first; the query returns 48 human
  annotations, so it can return a positive):
  `https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO:0002223&taxonId=9606&geneProductType=protein&limit=100`
  — CLEC6A/Dectin-2 carries the term (IEA GO_REF:0000107, ISS GO_REF:0000024) and
  CLEC7A/Dectin-1 carries it (ISS GO_REF:0000024), both same-role CLRs; CLEC4E does not.
  The absence is explicable rather than principled: Reactome mapped the term from the
  parent pathway R-HSA-5621481 (C-type lectin receptors), while CLEC4E sits in the
  Dectin-2 family sub-pathway R-HSA-5621480. Checked live that `GO:0002223` is neither an
  ancestor nor a descendant of `GO:0002221`, which the gene already carries.
- **`GO:0015485 cholesterol binding`** (IDA, PMID:26296894). The human-specific ligand
  [source: PMID:26296894 "Purified cholesterol in plate-coated and crystalized forms activates reporter cells expressing hMincle but not murine Mincle (mMincle)."],
  with specificity tested both ways
  [source: PMID:26296894 "Importantly, other related CLRs did not bind cholesterol crystals, whereas other steroids were not recognized by hMincle."].
  Term checked live: current, 183 human annotations.

Nothing else was proposed. In particular no row was added for the FcRgamma coupling
itself: the ITAM and the kinase recruitment are FCER1G's and SYK's work, so under the
participation test Mincle does not perform that step. The relationship is left as a
`suggested_questions` entry asking whether GO should have a complex term for the pair,
which is the right place for it until such a term exists.

## 8. Source records

One `source_defects` entry, on the `GO:0051861` ISS row: UniProt Q9ULY5 tags two
statements `ECO:0000269|PubMed:23602766` — the TISSUE SPECIFICITY line
[source: file:human/CLEC4E/CLEC4E-uniprot.txt "Expressed in monocytes and macrophages."]
and the TDM clause of FUNCTION — but that paper is a mouse study of MCL whose headline
result is the opposite attribution
[source: PMID:23602766 "TDM-induced acquired immune responses, such as experimental autoimmune encephalomyelitis (EAE), was almost completely dependent on MCL, but not Mincle."].
`ECO:0000269` on a human entry reads as human experimental evidence; if the full text has
no human data the right tag is `ECO:0000250|UniProtKB:Q9R0Q8`, as used elsewhere in the
same paragraph. Filed as `requested_change: CHECK`, `confidence: SUSPECTED`, because only
the abstract was read. The claim itself is independently true for human
[PMID:22641025].

Not filed as a defect, but worth a curator's eye and recorded as a
`suggested_questions` entry: UniProt cross-references PANTHER family **PTHR22803**, while
the PANTHER 19.0 tree that contains Q9ULY5 — and from which all four IBA rows descend —
is **PTHR22802**. `just paint-losses human CLEC4E` reports "PTHR22803: Q9ULY5 is not a
leaf of this tree; losses not checked." Which placement is current could not be settled
from the files in this repository, so no id was asserted either way.

Six Reactome TAS rows all assert `GO:0005886` and all were kept. Four of them
(R-HSA-5621347, R-HSA-5621363, R-HSA-5621366 and R-HSA-5621370) have summaries that name
SYK or PLCG2 rather than CLEC4E; the Reactome ContentService participant list was checked
for each, and every one contains `UniProt:Q9ULY5` as part of the ligand-bound receptor
complex, so none is a mis-keyed row.

## 9. Counts

| Action | Rows |
|---|---|
| ACCEPT | 25 |
| KEEP_AS_NON_CORE | 3 |
| TOO_GENERAL | 3 |
| MODIFY | 2 |
| REMOVE | 3 |
| NEW | 2 |
| **Total** | **38** (36 seeded + 2 proposed) |

`uv run python -m ai_gene_review.validation.quote_check genes/human/CLEC4E/CLEC4E-ai-review.yaml`
→ 146 quotes, all verified, none baselined. `just validate human CLEC4E` → valid.

## 10. PMIDs fetched for this review

`just fetch-pmid` was run for 18509109, 19171887, 20008526, 22641025, 23602766,
24721577, 25028392 and 26296894. Full text is cached for 20008526 and 25028392; the rest
are abstract-only, which is stated in each row that quotes them. Already present:
10528209, 18490740, 18776906 (abstract-only) and 32296183 (full text).
