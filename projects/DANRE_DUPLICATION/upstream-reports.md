# Zebrafish TGD pairs: reports for upstream curators

Back to [Zebrafish Genome Duplication and Paralog Pairs](../DANRE_DUPLICATION.md).

Findings from the pair reviews that belong to PANTHER or to ZFIN rather than to this
repository. **None has been filed yet.** Each report below is written to stand alone so it
can be pasted into the resource's channel (the PANTHER/GO helpdesk for items 1-5, the ZFIN
curator contact for items 6-7). After filing one, record the ticket link and date in its
Status line, and set `report_status`/`report_url` on the matching `source_defects` entry
where there is one.

## Which findings are machine-readable, and which are only here

Two of the seven are recorded as `source_defects` inside a gene review, so
`just export-source-defects` carries them into `reports/source-defects/PANTHER.md`
alongside the rest of the corpus:

| Finding | Recorded on |
|---|---|
| 1. PTHR21292 subfamily placement | [`exoc3l2a`](../../genes/DANRE/exoc3l2a/exoc3l2a-ai-review.yaml), the GO:0000149 IBA row |
| 2. PTHR14167 subfamily placement | [`sh3glb2a`](../../genes/DANRE/sh3glb2a/sh3glb2a-ai-review.yaml), the GO:0016020 row |
| 6. ZFIN col1a1a genotype attribution | [`col1a1a`](../../genes/DANRE/col1a1a/col1a1a-ai-review.yaml), two GO:0001501 IMP rows |

The other four cannot be, and this page is their only record. A `SourceDefect` has to hang
off a record this repository reviews — an annotation row, a GO-CAM activity, a UniProt
isoform, a rule receipt — and:

- items 3 and 4 concern zebrafish genes (*avp*, *oxt*, *myh10*, *myh14*) that have no gene
  review here, so there is no row to attach a defect to;
- item 5 is a field of a PANTHER bulk download that produced no GO annotation, so no
  annotation row is defective;
- item 7 concerns ZFIN **expression** records, which are not GO annotations at all.

Items 3-5 are errors in PANTHER's ortholog and paralog *data files*; items 1-2 are errors in
its protein *classification* that distort GO propagation onto reviewed genes. That is the
line this page draws, and it is why only the second kind is exportable.

| # | Target | Recipient | Kind | Status |
|---|--------|-----------|------|--------|
| 1 | PTHR21292 subfamilies SF18/SF17 for exoc3l2a, exoc3l2b | PANTHER | subfamily placement | not filed |
| 2 | PTHR14167 subfamily SF68 for sh3glb2a | PANTHER | subfamily placement | not filed |
| 3 | `AllParalogs` duplication branch for avp/oxt | PANTHER | duplication-node placement | not filed |
| 4 | `AllParalogs` duplication branch for myh10/myh14 | PANTHER | duplication-node placement | not filed |
| 5 | `AllOrthologs` human ortholog of col1a1a, col1a1b | PANTHER | orthology call | not filed |
| 6 | col1a1a GO:0001501 IMP rows, genotypes ZDB-GENO-180503-7 and -8 | ZFIN | wrong gene (genotype attribution) | not filed |
| 7 | gad1a expression records traced to the Martin 1998 plasmid | ZFIN | probe identity | not filed |

## 1. PTHR21292 classifies the zebrafish EXOC3L2 co-orthologs with TNFAIP2

**Records.** Subfamily assignments `PTHR21292:SF18` for exoc3l2a (A0A8N7TEH3) and
`PTHR21292:SF17` for exoc3l2b (A0A8M9Q5H9, the current UniProt entry for the gene; the
accession in the PANTHER tree, A0A8M3B147, has since been deleted from UniProt), both named
after tumor necrosis factor alpha-induced protein 2; human EXOC3L2 is in `PTHR21292:SF7`.
Our reviews:
[`exoc3l2a`](../../genes/DANRE/exoc3l2a/exoc3l2a-ai-review.yaml),
[`exoc3l2b`](../../genes/DANRE/exoc3l2b/exoc3l2b-ai-review.yaml); pair page
[exoc3l2a / exoc3l2b](pairs/exoc3l2a_exoc3l2b/exoc3l2a_exoc3l2b.md).

**Problem.** Sequence does not support the placement. Each zebrafish copy is 35-36%
identical to human EXOC3L2 and only 19.7-21.9% identical to EXOC3, EXOC3L1, EXOC3L4 and
TNFAIP2, and zebrafish carries its own *exoc3l4*, *tnfaip2a* and *tnfaip2b* genes, each only
about 17-22% identical to either copy. Synteny agrees: three *exoc3l2a* neighbours have human
orthologues within 5 Mb of EXOC3L2 at 19q13.32, and none of either neighbourhood maps near
EXOC3L4 or TNFAIP2 on chromosome 14. ZFIN names both genes after EXOC3L2, and Ensembl
Compara calls human EXOC3L2 a one-to-many ortholog of each copy. The paralogs are separate
vertebrate genes, not one group
[source: PMID:36362885 "Notably, Exoc3 has four homologous genes, called Exoc3-like 1 (Exoc3l1), Exoc3-like 2 (Exoc3l2), Exoc2-like 3 (Exoc3l3, also called tumor necrosis factor, alpha-induced protein 2, Tnfaip2) and Exoc3-like 4 (Exoc3l4) in vertebrates."].

**Why it matters.** Two annotation consequences follow. The ortholog table names EXOC3L4,
not EXOC3L2, as the human ortholog of both copies (see item 5 for the same kind of error in
another family). And the zebrafish copies sit beside the EXOC3/TNFAIP2 paralogs rather than
beside EXOC3L2 when function descends from the family-wide node PTN000480155, which is how
GO:0000149 SNARE binding — whose only experimental donor is budding-yeast Sec6, aligning at
11% identity over 65% of the protein — reaches *exoc3l2a*. Human EXOC3L2 itself has no IBA
rows from that node, while EXOC3, EXOC3L1, EXOC3L4 and TNFAIP2 do.

**Requested change.** Check whether the zebrafish genes belong in SF7 with EXOC3L2. We could
not determine whether the PTHR21292 tree groups them with TNFAIP2 or whether only the
subfamily HMM assignment does; if it is the tree, correcting it would also move the EXOC3L4
ortholog call and the node that the SNARE-binding IBA descends from.

## 2. PTHR14167 places sh3glb2a in a drebrin-like subfamily, away from its own ohnolog

**Records.** Subfamily assignment `PTHR14167:SF68` ("DREBRIN-LIKE PROTEIN-RELATED") for every
*sh3glb2a* UniProt entry, including the reviewed A0A8M1N8K5, against `PTHR14167:SF106`
("ENDOPHILIN-B2 ISOFORM X1") for *sh3glb2b* (A0A8M9Q303). Our reviews:
[`sh3glb2a`](../../genes/DANRE/sh3glb2a/sh3glb2a-ai-review.yaml),
[`sh3glb2b`](../../genes/DANRE/sh3glb2b/sh3glb2b-ai-review.yaml); pair page
[sh3glb2a / sh3glb2b](pairs/sh3glb2a_sh3glb2b/sh3glb2a_sh3glb2b.md).

**Problem.** The two proteins are co-orthologs of vertebrate SH3GLB2 and do not differ in the
way that split implies. Against human SH3GLB2 they are almost equally conserved region by
region — 85.2% and 85.2% identical across the membrane-binding amphipathic helix, 76.9% and
78.8% across the BAR domain, 88.5% and 86.9% across the SH3 domain — and both end in the same
C-terminal SH3 sequence as human SH3GLB2. The endophilin B architecture the family is named
for is intact in both
[source: PMID:28455444 "The endophilin B family of proteins contains an N-terminal Bin/amphiphysin/Rvs (N-BAR) domain that induces membrane curvature to regulate intracellular membrane dynamics."].

**Why it matters.** PAINT's endophilin node PTN009017136 reaches *sh3glb2b*, which carries
membrane, membrane organization, endocytosis and protein-macromolecule adaptor IBAs, and never
reaches *sh3glb2a*, which carries no IBA rows at all. The apparent asymmetry between the two
copies is an artefact of classification, not of biology, and it cannot be worked around by
picking another accession: every *sh3glb2a* entry is in SF68 and each has a single GOA row.

**Requested change.** Check whether *sh3glb2a* belongs in the endophilin-B2 subfamily. Our
review adds membrane by ISS and deliberately leaves the matching process terms for a
corrected placement to restore.

## 3. `AllParalogs` places the avp-oxt duplication on the teleost branch

**Record.** In PANTHER v19 `AllParalogs.tar.gz`, the zebrafish *avp* (Q8AV79) - *oxt*
(Q8UUT8) paralogy, family PTHR11681 (NEUROPHYSIN), is placed on the branch
`Neopterygii|Teleostei`. Transcribed into
[`panther_tgd_pairs.tsv`](panther_tgd_pairs.tsv) and drawn as sample 19 in
[`random_sample.tsv`](random_sample.tsv).

**Problem.** That branch is after the spotted-gar split and before the zebrafish-medaka
split, i.e. the teleost-specific genome duplication, so the call asserts that *avp* and *oxt*
are TGD ohnologs. They are not: AVP and OXT are distinct, long-established vertebrate genes,
both present in the human genome, so their duplication predates the teleost lineage
entirely. PANTHER's own ortholog columns say as much — both human AVP and human OXT are
listed as orthologs of *both* zebrafish genes (`AVP(O);OXT(O)`), which is inconsistent with a
duplication inside Teleostei. Ensembl Compara places the duplication at `Actinopterygii`, and
the pair was rejected at the Compara confirmation step of batch 4.

**Why it matters.** It is a specificity error in a file used to enumerate ohnolog pairs, and
for this repository it was caught only because every drawn pair was independently checked
against Compara. Of 34 drawn pairs with annotations only 18 (53%) survived that check.

**Requested change.** Check the duplication-node placement for PTHR11681. No GO annotation
needs changing on this account.

## 4. `AllParalogs` places the myh10-myh14 duplication on the teleost branch

**Record.** Zebrafish *myh10* (A0A8M3BA62) - *myh14* (A0A8M3AQG4) paralogy, family PTHR45615
(MYOSIN HEAVY CHAIN, NON-MUSCLE), on branch `Neopterygii|Teleostei`. Transcribed into
[`panther_tgd_pairs.tsv`](panther_tgd_pairs.tsv) and drawn as sample 13 in
[`random_sample.tsv`](random_sample.tsv). The branch and both accessions above are PANTHER's
own, from the pairs file; the sample row instead lists A0A8M2B482 for *myh14*, which is the
sibling UniProt entry that `scripts/sample_pairs.py` selects as the gene's best-annotated
accession, and it is the sample row that carries the Compara level below.

**Problem.** As for item 3: MYH10 and MYH14 are separate non-muscle myosin heavy-chain genes
that both exist in human, so the zebrafish pair is not an ohnolog pair. PANTHER lists both
human genes as orthologs of both copies (`MYH10(LDO);MYH14(O)` and `MYH10(O);MYH14(O)`).
Ensembl Compara places the duplication at `Opisthokonta`, far deeper than the TGD, and the
pair was likewise rejected at the confirmation step.

**Requested change.** Check the duplication-node placement for PTHR45615.

## 5. `AllOrthologs` names COL3A1 as the human ortholog of col1a1a and col1a1b

**Record.** The `human_orthologs` field for both *col1a1a* (Q6U1J5) and *col1a1b* (Q6PEI9) in
family PTHR24023 (COLLAGEN ALPHA) is `COL3A1(O)`. Transcribed into
[`panther_tgd_pairs.tsv`](panther_tgd_pairs.tsv). Pair page
[col1a1a / col1a1b](pairs/col1a1a_col1a1b/col1a1a_col1a1b.md).

**Problem.** Both are COL1A1 co-orthologs: *col1a1b* encodes the teleost-specific alpha3(I)
chain of type I collagen, and the published phylogeny places it with alpha1(I)
[source: PMID:14738308 "Results obtained with the newly isolated sequences of the zebrafish showed that the alpha3(I) chain is phylogenetically close to the alpha1(I) chain and support the hypothesis that the alpha3(I) chain arose from a duplication of the alpha1(I) gene."].
Both zebrafish loci also share synteny with the human and mouse COL1A1 locus (PMID:26876635, quoted on the
[pair page](pairs/col1a1a_col1a1b/col1a1a_col1a1b.md)), and the duplication is attributed to the TGD
[source: PMID:26876635 "The similarity between α1(I) and α3(I) suggested that the genes for both proteins probably originated from the duplication of an ancestor α(I) coding gene during the whole genome duplication event that occurred ~320 mya at the basis of teleost evolution"].
The same family also places the two genes in unrelated subfamilies: *col1a1a* in
`PTHR24023:SF1082` ("COLLAGEN TRIPLE HELIX REPEAT") and *col1a1b* in `PTHR24023:SF1112`
("COL_CUTICLE_N DOMAIN-CONTAINING PROTEIN-RELATED"), neither of which names a type I collagen
alpha chain.

**Why it matters.** Less than items 1 and 2: no GO annotation on either gene rests on the
COL3A1 call, and the TGD call itself is independently supported. It is reported because a
wrong ortholog in a large fibrillar-collagen family is exactly the kind of error that a later
propagation would inherit silently.

**Requested change.** Check the human ortholog assignment for the two zebrafish *col1a1*
genes in PTHR24023. `COL1A1` is the candidate; we did not read the family tree.

## 6. col1a1a GO:0001501 IMP rows supported by col1a1b and col1a2 genotypes

**Annotations.** Two ZFIN rows on col1a1a (UniProtKB:Q6U1J5), `acts_upstream_of_or_within`
GO:0001501 skeletal system development, IMP, PMID:30082390, with supporting genotypes
ZFIN:ZDB-GENO-180503-7 and ZFIN:ZDB-GENO-180503-8.

**Problem.** Neither genotype carries a col1a1a lesion. ZDB-GENO-180503-7 is
*col1a1b^dmh29/+*, an alpha3(I) glycine substitution; ZDB-GENO-180503-8 is *col1a2^dmh15/+*,
an alpha2(I) glycine substitution. The paper groups the three chains explicitly
[source: PMID:30082390 "and col1a1achi/+), α2(I) (col1a2dmh15/+), or α3(I) (col1a1bdmh29/+)."],
and a companion paper assigns dmh29 to col1a1b
[source: PMID:28835471 "while the dmh29 mutants exhibit mutations in a glycine residue of the col1a1b gene (G1123D)"]
and dmh15 to col1a2
[source: PMID:28835471 "In these mutants, we detected a mutant-specific nonsynonymous mutation in col1a2 (G882D) linked to the phenotype."].

**Requested change.** Re-point the ZDB-GENO-180503-7 row to col1a1b (UniProtKB:Q6PEI9) and
the ZDB-GENO-180503-8 row to col1a2 (UniProtKB:Q6IQX2). ZFIN already has a skeletal system
development row for col1a2 from this paper on genotype ZDB-GENO-190325-11. The term itself is
correct for col1a1a, which keeps it from four col1a1a alleles (dc124, dmh13, dmh14, sa1748),
so this is an attribution fix and not a retraction. Both defects are recorded as
`WRONG_GENE_PRODUCT` / `REPOINT` / `CONFIRMED` on the col1a1a review and are carried by
`just export-source-defects`.

## 7. gad1a expression records may rest on a gad1b probe

**Records.** ZFIN's curated *gad1a* brain expression records derived from the Lueffe et al.
papers, and any other *gad1a* record whose probe traces to the Martin et al. 1998 plasmid.
Pair page [gad1a / gad1b](pairs/gad1a_gad1b/gad1a_gad1b.md).

**Problem.** Older work calls *gad1b* `GAD67`, `gad67` or `gad1`. We compared the first
zebrafish GAD67 cDNA (GenBank AF017266, Martin et al. 1998) with both copies: its translation
is 99.6% identical to Gad1b and 90.9% to Gad1a, so that clone is *gad1b*. One group assigns
the old probes to *gad1b* accordingly
[source: PMID:26896392 "A mixture of two probes to gad1b (previously called gad67, probes used to be called gad67a and gad67b) and one probe to gad2 (previously called gad65) was used to label GABAergic cells [61, 62]."],
while the one published in situ comparison of the two copies traces its *gad1a* probe to the
same plasmid
[source: PMID:35769333 "For two-color RNA ISH, a gad1a (previously gad67a) containing plasmid (Martin et al., 1998) was linearized"].
If that plasmid is the AF017266 clone, the signal reported as *gad1a* is *gad1b*.

**This is a query, not a correction.** The probe sequence is not given in either paper, so it
cannot be settled from the published record. Independent data are consistent with the two
copies having different distributions rather than similar ones: single-cell RNA-seq of
lateral-line efferent neurons detects *gad1b* and not *gad1a*
[source: PMID:41950195 "Efferent neurons showed robust expression of gad2 and gad1b (but not gad1a [Fig 4B]), encoding for enzymes required for the synthesis of GABA [35,36]."],
and in the whole-embryo time course *gad1a* stays at 0.4-4 TPM while *gad1b* reaches 84 TPM
by day 5.

**Requested change.** Check the probe provenance on the *gad1a* expression records, and
record the probe identity where it can be established. This does not affect any GO annotation
on either gene.

## Still open, and not reports

Two items on the project's upstream list are decisions for this repository rather than
requests to a resource, and they are tracked in the
[project status](../DANRE_DUPLICATION.md#status):

- how to handle zebrafish genes whose GOA rows are split across UniProt accessions (the
  [accession audit](accession_audit.md) found *pax6a* missing 9 ZFIN experimental rows and
  *pax6b* 3 UniProt rows, on sibling accessions with identical sequence), and whether
  `fetch-gene` should merge rows from secondary accessions;
- whether to patch PANTHER-derived symbol gaps in
  [`panther_tgd_pairs.tsv`](panther_tgd_pairs.tsv) — *tmc2a* (E7FFT2) has an empty `id_a`
  field while its partner *tmc2b* has ZDB-GENE-060526-262, so the pair cannot be joined to
  ZFIN on identifier alone.
