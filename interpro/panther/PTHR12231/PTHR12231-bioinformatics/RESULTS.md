# PTHR12231 (NCAM branch): zebrafish NCAM locus crosswalk and annotation-transfer audit

Script: `ncam_crosswalk.py` (this folder). Outputs: `ncam_members.tsv`,
`ncam_unkeyed_entries.tsv`, `ncam_go_annotations.tsv`, `ncam_identity_matrix.tsv`.
Run on 2027-01-02 against UniProtKB REST, QuickGO and the live PANTHER API
(which serves release 20; this repository pins PANTHER 19.0 with a PAINT
snapshot of 2026-08-28, so every release-20 reading below is flagged as such).

## Question

The PTHR12231 NCAM family report flags a zebrafish nomenclature conflict that
can misassign experimental evidence: `ncam1b` (ZFIN `ZDB-GENE-010822-2`) carries
the historical alias `ncam3`, while a separate current locus
(ZFIN `ZDB-GENE-131127-340`) is the gene actually named `ncam3`. The 2012
phylogeny behind the report sampled three zebrafish genes under the legacy names
zNCAM, zPCAM and zOCAM; five NCAM-named loci are now distinguished.

This survey answers the mechanical half of that problem:

1. Which current locus does each legacy name resolve to, and how large is the
   collision if a reader resolves a name rather than an identifier?
2. Where does each locus sit in PANTHER, and do the available sources agree?
3. Are any PAINT/IBA rows transferred across these paralogs inappropriately?
4. Is the current `ncam3` locus an NCAM1 paralog at all, and is it the
   counterpart of the spotted gar `ncam3` model?

## Summary of findings

### 1. The legacy names resolve unambiguously, but only by identifier (`ncam_members.tsv`)

UniProtKB gene-name synonyms carry two of the three legacy names, each on exactly
one locus:

| legacy name | current locus | ZFIN | PANTHER subfamily (UniProt cross-reference) |
|---|---|---|---|
| zPCAM | `ncam1b` | ZDB-GENE-010822-2 | PTHR12231:SF239 (29/31 entries) |
| zOCAM | `ncam2b` | ZDB-GENE-010822-1 | PTHR12231:SF231 (6/6 entries) |
| zNCAM | no UniProtKB gene-name match | — | — |

- **zPCAM is tied to `ncam1b` and to nothing else.** A UniProtKB gene-name query
  for `zPCAM` in *Danio rerio* returns entries of ZDB-GENE-010822-2 only, so the
  report's instruction to keep zPCAM evidence on `ncam1b` is consistent with the
  current records.
- **zOCAM is tied to `ncam2b`.** One further entry, `A0A8N7UZN7` (795 aa, primary
  gene name still `ncam2`, synonyms `sb:eu836` and `zOCAM`), carries the alias but
  has **no ZFIN cross-reference at all**, so it is invisible to any ZFIN-keyed
  lookup.
- **zNCAM resolves to nothing.** The literal string is absent from every
  UniProtKB gene-name field for *Danio rerio*. `ncam1a` (ZDB-GENE-990415-31)
  instead carries the synonyms `ncam`, `ncam1`, `fj56g09` and `wu:fj56g09`. Any
  crosswalk that expects to find zNCAM as an alias will fail silently; the legacy
  name has to be resolved from the publication, not from the record.

### 2. The `ncam3` alias collision is 32 entries to 2 (`ncam_unkeyed_entries.tsv`)

A UniProtKB gene-name query for `ncam3` in *Danio rerio* returns **34 entries**.
Only **2** of them (`X1WF51`, 687 aa and `A0AB32T6X2`, 645 aa) belong to the
current `ncam3` locus ZDB-GENE-131127-340. The other **32** belong to `ncam1b`
through the historical alias: 31 keyed to ZDB-GENE-010822-2 and one
(`A0A8M1P9A2`, 1031 aa) with no ZFIN cross-reference.

So a name-based lookup of zebrafish `ncam3` lands on `ncam1b` about 94% of the
time. This is the measured size of the hazard the report describes, and it is the
reason evidence for either gene must be attached by ZFIN identifier or UniProtKB
accession rather than by symbol.

Three entries in total carry a locus' gene name but **no ZFIN cross-reference**
(`A0A8M1PAU4` for `ncam1a`, `A0A8M1P9A2` for `ncam1b`, `A0A8N7UZN7` for
`ncam2b`). All three are full-length precursor-style entries, not fragments, so a
ZFIN-keyed inventory of these loci is systematically incomplete by three entries.

### 3. PANTHER placement is ambiguous in three distinct ways (`ncam_members.tsv`)

The table records UniProt's PANTHER cross-reference and, where PANTHER's own
reference proteome carries the accession, PANTHER's release-20 call. Three
separate problems show up, and they are different in kind.

**(a) UniProt's cross-reference for human NCAM1 is wrong.** `P13591` carries the
UniProt cross-reference PTHR10075:SF103, whose release-19 name is
`ROUNDABOUT HOMOLOG 4` under PTHR10075 `BASIGIN RELATED`. PANTHER's own API
returns PTHR12231:SF239 for the same accession, mouse `P13595` and rat `P13596`
return PTHR12231:SF239 as well, and `PTHR12231-paint.tsv` lists
`UniProtKB:P13591` as an IBD seed at PTN000456776. The cross-reference is the lone
outlier against three independent readings, so it is a candidate `WRONG_GENE_PRODUCT`
source defect against UNIPROT rather than a PANTHER problem. Note that human NCAM1
is consequently absent from `PTHR12231-entries.csv`, InterPro's reviewed-protein
inventory for the family, while human NCAM2 `O15394` is present — the NCAM family
page under-reports its best-characterised member.

**(b) The NCAM1 orthology group is split across two PANTHER families in release
20.** PANTHER returns PTHR13817:SF96 for zebrafish `ncam1a` (`A0AB32TEP5`) and for
spotted gar NCAM1 (`W5MB75`), but PTHR12231:SF239 for zebrafish `ncam1b`
(`A0A8M3B0V3`) and for human, mouse and rat NCAM1. Both subfamilies are named
`NEURAL CELL ADHESION MOLECULE 1` in the pinned release-19 PANTHER vocabulary,
PTHR12231 being `CTX-RELATED TYPE I TRANSMEMBRANE PROTEIN` and PTHR13817 being
`TITIN`. The zebrafish NCAM1 co-ortholog pair is therefore split between two
families, with one half sitting in a family named after an unrelated protein. This
is a release-20 reading and must be re-checked against the pinned release before
it is taken upstream, but it is the most consequential placement problem found
here, and it lines up with the IBA gap in finding 4: the PAINT node that annotates
this branch, PTN000456776, is recorded in five families' cached PAINT files
(PTHR12231, PTHR14334, PTHR14340, PTHR44170 and PTHR45080) and **not** in
PTHR13817's, so a gene classified into PTHR13817 sits outside every family that
records the node.

**(c) Isoform entries of one locus are split between two families by the UniProt
cross-reference.** For `ncam1a`, 7 of 14 entries carry PTHR12231:SF239 and 7 carry
PTHR45080:SF29 (`NEURAL CELL ADHESION MOLECULE 1-LIKE ISOFORM X1`, in the family
named `CONTACTIN 5`); for `ncam1b` the split is 29 to 2. Since these are alternative
protein products of a single gene, the split is a classification artifact of
per-sequence HMM scoring rather than a biological statement, and it means the
family membership of these loci depends on which entry is sampled. `ncam2a` (9
entries) and `ncam2b` (6 entries) are internally consistent at PTHR12231:SF231.

### 4. No inappropriate cross-paralog IBA transfer is present in GOA today (`ncam_go_annotations.tsv`)

277 GOA rows were retrieved across all 67 entries. Every IBA row in the set is the
same one: `is_active_in GO:0043005` neuron projection, from PAINT node
**PTN000456776** (taxon 33213, Bilateria), seeded from fly, mouse, rat and human
NCAM-family genes. It is present on `ncam2a`, `ncam2b`, spotted gar NCAM2, human
NCAM1 and human NCAM2.

- **There is no glycan-dependent or axon-guidance IBA on any of these loci**, so
  the transfer the report warns about has not happened. The query returns positives
  on 5 of the 10 loci surveyed, so this negative is a real absence and not an empty
  result from a malformed request.
- **The reverse problem exists instead: NCAM1-type fish genes receive no IBA at
  all.** `ncam1a`, `ncam1b` and gar NCAM1 have no IBA row, while every NCAM2-type
  gene surveyed has one. For `ncam1a` and gar NCAM1 the family split in finding 3(b)
  is a sufficient explanation, since PTHR13817 is not among the families whose PAINT
  files record PTN000456776. For `ncam1b` it is not: PANTHER places it inside
  PTHR12231:SF239, a family that does record the node. The same holds for the current
  `ncam3` locus, which sits in PTHR45080, also a family that records the node, and
  still has no IBA. Those two absences are therefore node-level rather than
  family-level — whether either gene descends from PTN000456776 in the PAINT release
  that emitted these rows (they are dated 2024-09-18) has to be read off the tree with
  `just phylo`, not inferred from family membership.

The experimental rows show no sign of misattribution between the two NCAM1
paralogs. PMID:21890892 supports `GO:0021961` posterior commissure morphogenesis
on `ncam1a` and `GO:0007411` axon guidance on `ncam1b` — two loci, two distinct
terms, one paper, which is what a study that knocks down both paralogs looks like.
That paper is not cached in `publications/` here, so the gene-level attribution was
not read and remains open. `ncam2b` carries `GO:0001666` response to hypoxia (IMP,
PMID:25840431); `ncam2a` carries only a 2006 ZFIN molecular-function ND row
alongside the IBA, which the ND policy leaves standing because an IBA is not
literature on the gene; and the current `ncam3` locus carries nothing but six IEA
rows.

### 5. The two `ncam3` genes are each other's closest relatives, but the lineage is old (`ncam_identity_matrix.tsv`)

Local BLOSUM62 percent identity between the longest entry of each locus:

| pair | identity | aligned columns |
|---|---|---|
| `ncam2a` – `ncam2b` | 78.5% | 795 |
| `ncam2b` – gar NCAM2 | 78.1% | 752 |
| `ncam2a` – gar NCAM2 | 74.9% | 793 |
| `ncam1a` – gar NCAM1 | 71.8% | 969 |
| `ncam1a` – `ncam1b` | 63.7% | 980 |
| `ncam1b` – gar NCAM1 | 64.0% | 1001 |
| **`ncam3` – gar ncam3** | **43.6%** | 617 |
| `ncam3` – gar NCAM1 | 34.3% | 661 |
| `ncam3` – human NCAM1 | 32.7% | 667 |
| `ncam3` – gar NCAM2 | 29.6% | 625 |

- **Zebrafish `ncam3` and the gar `ncam3` protein are reciprocal best hits** within
  this panel: each is closer to the other (43.6%) than to any NCAM1 or NCAM2
  sequence, in either direction.
- **They are nonetheless far more divergent than the genuine speciation pairs.**
  The zebrafish–gar comparison is 71.8% for NCAM1 and 74.9–78.1% for NCAM2, against
  43.6% here. Zebrafish `ncam3` is therefore **not** a third NCAM1 paralog thrown
  off by the teleost duplication: at 32.7–34.3% identity to NCAM1 it sits outside
  the NCAM1 group entirely, which is consistent with PANTHER placing it in
  PTHR45080 rather than in either NCAM subfamily.
- **`ncam1a`/`ncam1b` and `ncam2a`/`ncam2b` behave as the expected duplicate
  pairs.** Each `ncam2` paralog is ~75–78% identical to the single gar NCAM2, and
  `ncam1a` is closer to gar NCAM1 (71.8%) than `ncam1b` is (64.0%), so `ncam1b` is
  the faster-evolving member of its pair.

## What this does not settle

- **Identity is not a reconciled tree.** Reciprocal best hits are consistent with
  orthology but cannot separate a speciation node from a duplication followed by
  loss, and nothing here carries support values. The `ncam3` relationship in
  particular rests on one measurement between two divergent, possibly partial
  sequences (687 and 743 aa against 993–1068 aa for the NCAM1 entries compared).
- **The gar `ncam3` entity is not pinned.** UniProtKB `W5M7D3` is an
  Ensembl-derived entry (`ENSLOCT00000004299.1`) with no RefSeq cross-reference,
  while NCBI gene 102687927 is annotated on assembly GCF_040954835.1. They are both
  called `ncam3` in *Lepisosteus oculatus* and may well be the same locus, but that
  was not established, and PANTHER returned no family for `W5M7D3` at all (UniProt
  cross-references it to PTHR13817:SF73,
  `FIBRONECTIN TYPE-III DOMAIN-CONTAINING PROTEIN`).
- **No synteny was examined**, so the duplication-versus-speciation question the
  issue poses for `ncam3` is still open.
- **The release-20 placements were not checked against the pinned release 19.0**,
  and `just phylo` was not run (the PANTHER release is not fetched in this
  environment), so no PAINT node path, seed bracketing or loss annotation was read
  for any of these genes.

## Recommended next steps

1. Re-run finding 3(b) against the pinned PANTHER 19.0 classification and, if the
   split holds, raise the NCAM1 family split with PANTHER before any propagation
   change is requested. It is the upstream cause of the missing IBAs, and fixing
   the IBAs gene by gene would not address it.
2. File the human NCAM1 cross-reference (finding 3(a)) as a UNIPROT source defect
   when the first NCAM gene review in this family is written; it is checkable from
   the record and from PAINT without reading any paper.
3. Cache PMID:21890892 and confirm which of `ncam1a` and `ncam1b` each phenotype
   belongs to before either gene is reviewed. It is the only paper supporting an
   experimental process term on either paralog, and it supports a different term on
   each.
4. Build the reconciled tree with support values that the issue asks for, over the
   five zebrafish loci plus gar, human and an outgroup, before making any orthology
   statement about `ncam3`.
