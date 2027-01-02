---
title: "Pseudomonas and E. coli Genes Re-Review: REMOVE actions"
species: [PSEPK, PSEAE, ECOLI]
autolink_exclude: [old]
---

# Re-review of REMOVE actions in Pseudomonas and E. coli gene reviews

Back to the [human REMOVE re-review](REMOVE_RE_REVIEW.md). This is the sixth
pass of that re-review, after the human reviews, the mouse and rat reviews
([ai4curation/ai-gene-review#6513](https://github.com/ai4curation/ai-gene-review/pull/6513)),
the [yeast reviews](YEAST_REMOVE_RE_REVIEW.md), the
[worm, fly and fission yeast reviews](WORM_FLY_POMBE_REMOVE_RE_REVIEW.md) and
the [Arabidopsis reviews](ARATH_REMOVE_RE_REVIEW.md).
Tracked in [#4097](https://github.com/ai4curation/ai-gene-review/issues/4097).

**Bottom line:** every annotation row with `action: REMOVE` in `genes/PSEPK`
(*Pseudomonas putida* KT2440), `genes/PSEAE` (*Pseudomonas aeruginosa* PAO1)
and `genes/ECOLI` (*Escherichia coli* K-12) was examined against the current
review rules (read and applied on 25 December 2026 at commit `9aa38945d28` of
main). There were 1,807 such rows, in 619 of the 2,274 review files. 1,214 are
bare `protein binding` rows, which the protein-binding policy removes as
uninformative; they were audited by script and none changed action. Of the
other 593 rows, in 398 reviews, 89 are `IBA` rows that the
[IBA re-review](../IBA_REVIEW/rereview-2026-11-21/README.md) of 21 November
2026 had upheld against their PAINT trees; they were checked for consistency
only.
The remaining 504 rows were read one at a time.
**10 of them (2%) no longer say REMOVE**, two of which are left `UNDECIDED`
because the paper behind them could not be read in full. 11 rows that stay
REMOVE have a corrected record: four have a reason that was missing or wrong,
and seven `IBA` rows now cite the gene's place in the PANTHER tree. No new
source defect was recorded; one was withdrawn, one now asks for a different
change, and three that were recorded as confirmed are now probable and ask
for a check. 17 review files were edited. No row was changed to REMOVE.

The row-level record is in
[`bacteria_remove_rereview_changes.yaml`](bacteria_remove_rereview_changes.yaml):
every changed row with its old and new action and the rule applied, the
REMOVE rows that were examined closely and kept, and the rows outside this
pass that it shows to need another look.

## Numbers

| | *P. putida* | *P. aeruginosa* | *E. coli* | Total |
|---|---:|---:|---:|---:|
| Review files | 1,146 | 522 | 606 | 2,274 |
| Reviews with REMOVE rows | 173 | 132 | 314 | 619 |
| REMOVE rows | 234 | 217 | 1,356 | 1,807 |
| Bare `protein binding` | 0 | 17 | 1,197 | 1,214 |
| Substantive rows | 234 | 200 | 159 | 593 |
| `IBA`, upheld by the IBA re-review | 0 | 47 | 42 | 89 |
| Read in this pass | 234 | 153 | 117 | 504 |
| No longer REMOVE | 2 | 5 | 3 | 10 |
| REMOVE kept, record corrected | 4 | 7 | 0 | 11 |
| Reviews edited | 6 | 8 | 3 | 17 |

The 593 substantive rows by evidence code: 386 `IEA`, 98 `IBA`, 42 `IMP`,
35 `IDA`, 13 `NAS`, 10 `ISS`, 3 `IPI`, 2 each of `EXP` and `ISM`, and 1 each
of `IEP` and `TAS`. Two are NOT rows. None is a no-data row.

New actions of the 10 rows: `MARK_AS_OVER_ANNOTATED` 4, `MODIFY` 2,
`UNDECIDED` 2, and one each of `ACCEPT` and `KEEP_AS_NON_CORE`. By evidence
code they are 4 `IDA`, 2 `IEA`, and one each of `IMP`, `ISM`, `IEP` and `NAS`.

## Why so few rows changed

In the human and in the mouse and rat reviews, 23% of the substantive REMOVE
rows changed; in yeast it was 6%, in worm, fly and fission yeast 8% of the
rows read, and in Arabidopsis 10%. Here it is 2% of the rows read.

- **Two thirds of the rows are electronic, and the removals say why the
  mapping fails for the protein.** 386 of the 593 rows are `IEA`, and in
  *P. putida* 223 of 234. Typical reasons are a reaction that belongs to
  another enzyme (PSEPK/moaA given the reaction of MoaC, PSEPK/phnX given a
  phosphoglycolate phosphatase activity), a polymer or substrate the protein
  does not handle (hyaluronan biosynthesis on the alginate polymerase
  PSEPK/alg8), or a pathway that the organism cannot run (PSEPK/galE,
  PSEPK/liuC, PSEPK/ubiE). These are biological arguments about the gene, and
  a removal that rests on one was left alone.
- **Two fifths of the rows already carried a source defect.** 234 of the 593
  rows have a `source_defects` entry for the error that justifies the removal,
  108 of them in the *P. aeruginosa* reviews. Most of those come from the
  [PseudoCAP project](../PSEUDOCAP.md), which checked the PseudoCAP rows of
  the proteins it reviewed against their papers.
- **The phylogenetic rows were settled first.** 89 of the 98 `IBA` rows carry
  a verdict from the IBA re-review, each with a ground in the tree. This pass
  did not read them again. The other nine were read here (see below).
- **Experimental rows are removed on what the paper or a later paper shows.**
  A purified protein that does not bind the ligand (PSEAE/braC), a location
  that the cited paper itself contradicts (PSEAE/pvdQ), an outer membrane
  channel placed on the plasma membrane (ECOLI/tolC), a glycosyltransferase
  activity that a later direct assay did not find (ECOLI/ftsI), and measured
  activities at the noise level of a paralog where the organism has a
  dedicated enzyme (ECOLI/epd, ECOLI/yciO).

Four of the ten changes came from reading a row beside another row on the
same term: in the same review (ECOLI/CpxP), in the review of a partner
annotated from the same paper (PSEAE/pvdT, ECOLI/iscS), or in the other
reviews that carry the same row from the same study (ECOLI/glxR).

## Method

The method is that of the earlier passes: a triage by script, then every row
read in its review, with the cited paper where the argument depends on it. A
REMOVE that rests on a biological argument was left alone, also where another
action would have been defensible. Five checks did most of the work here.

- **Rows without a reason.** Three *P. putida* REMOVE rows had a summary and
  no `reason`. Each claim was examined against the UniProt record, InterPro
  and the cited study before a reason was written.
- **The same term was compared across reviews and across the three
  organisms.** Where one review removes a row that another review of the same
  term from the same source keeps, marks or redirects, the two were read
  together.
- **Statements about the ontology were checked against GO.** Two removals
  read `periplasmic side of plasma membrane` more narrowly than its
  definition, and one treated `cytoplasm` as a broader statement of
  `plasma membrane`, which GO excludes from the cytoplasm. In a prokaryote
  cytoplasm is a compartment claim, so a cytoplasm row is removed only when
  the protein is somewhere else.
- **`IBA` rows without a verdict from the IBA re-review.** There are nine
  (eight in *P. aeruginosa*, one in *E. coli*). For each, the gene's
  `GENE-phylo.yaml` was read. Two already quoted it (PSEAE/PA0655,
  ECOLI/cmoA); seven did not.
- **Wrong-gene and wrong-reference claims follow the ruling of 16 November
  2026.** A defect is `CONFIRMED` only where the full text was read or the
  record itself settles it. The four rows of PSEPK/hmgA are an example of the
  second kind: the abstract names HmgA as the dioxygenase and HmgR as the
  repressor whose DNA binding the rows describe. The two rows of PSEAE/PA5134
  are the opposite case: the title and abstract of their paper are about the
  protein of another organism, which the unread text could overturn, so the
  claim is a query and the rows are undecided.

Full texts that are not in the cache could not be retrieved from this
session: the PubMed Central interface answered that the publisher does not
allow the download, and for the PSEAE/PA5134 paper the repository's fetcher
cached the abstract only. No other route was tried. The rows that depend on
such a paper are listed in the record under `full_text_not_read`.

## Rows changed

### A paper that could not be read in full (2)

PSEAE/PA5134, signal transduction and cell wall biogenesis (both `IDA`):
two PseudoCAP rows from one paper whose title and abstract describe the CtpA
protease of *Staphylococcus aureus*. Both had been removed with a confirmed
wrong-reference defect that asked PseudoCAP to delete them. Only the title
and abstract were read, and under the ruling of 16 November 2026 an abstract
about another organism supports a query at most: it does not show what the
curator saw. The full text could not be obtained. Both rows are now
`UNDECIDED` and carry a full-text request, and the two defects are queries
(`PROBABLE`, `CHECK`). QuickGO lists three rows from the paper, all on this
protein and all made by PseudoCAP on one day.

- Signal transduction: the gene is itself a seed of the `IBA` row on the same
  term, which the review had marked as an over-annotation on the ground that
  the seed is a wrong reference. That row was not a REMOVE row; it is now
  `UNDECIDED` with its seed and quotes the gene's phylo extract, and its
  request to PAINT is conditional on the answer to the query. What is known
  of the *P. aeruginosa* protease speaks against a signalling role, but it
  does not show which experiment the row records.
- Cell wall biogenesis: the claim is not shown to be wrong for the protein.
  A *P. aeruginosa* study that no annotation row cites shows that CtpA
  degrades four predicted peptidoglycan cross-link hydrolases and that the
  null mutant has fewer cross-links (PMID:30018106). It was added to the
  review as a reference and is named in the defect as a candidate for the
  intended paper. Whether cell wall biogenesis is the right term for that
  role was not judged.

### Same term on another row of the review (1)

ECOLI/CpxP, unfolded protein binding (`ISM`): the term is obsolete. The
review redirects the `IDA` row from the same paper to enzyme-substrate
adaptor activity, for the handing of misfolded proteins to the protease
DegP, and it removed this row, which rests on the substrate-binding cleft
in the structure from that paper. Now `MODIFY` to the same term. The `IBA`
row on the obsolete term stays REMOVE: PAINT has withdrawn that assertion.

### The identical row in the review of a partner (2)

- PSEAE/pvdT, pyoverdine biosynthetic process (`IMP`): PseudoCAP made this
  row from one mutant screen for the three components of the pyoverdine
  efflux pump. The mutants make pyoverdine and fail to export it. The reviews
  of PSEAE/pvdR and PSEAE/opmQ redirect the row to siderophore transmembrane
  transport; this review removed it on the same argument. Now `MODIFY` to
  siderophore transmembrane transport, and the source defect asks PseudoCAP
  to re-point the row and no longer to delete it. The review also proposes
  the term as a new row, with the papers that show the export defect; the two
  are one request, and the new row says so.
- ECOLI/iscS, detection of UV (`NAS`): ComplexPortal made this row from one
  paper for the cysteine desulfurase and for ECOLI/thiI, which together
  supply the sulfur of the 4-thiouridine in tRNA. That nucleoside has been
  proposed as the chromophore of the growth delay that near-ultraviolet light
  induces. Neither protein detects anything. The partner's review marks the
  row as an over-annotation of a real dependency, and this review removed it.
  Now `MARK_AS_OVER_ANNOTATED`, with the chromophore statement quoted from
  the abstract of a second paper.

### An expression row that most reviews mark (1)

ECOLI/glxR, DNA damage response (`IEP`): from a microarray study of the
response to mitomycin C, in which nearly 30% of the genes changed expression.
The *E. coli* reviews hold 24 rows from it. Before this pass 16 were
`MARK_AS_OVER_ANNOTATED`, 5 `KEEP_AS_NON_CORE`, 1 `MODIFY` (ECOLI/recA, to
SOS response), 1 `UNDECIDED`, and this one REMOVE. The removal argued that
responding is not participating. That is the argument for marking the row:
the change in expression is not disputed, and the definition of the term
covers changes in gene expression after DNA damage. Now
`MARK_AS_OVER_ANNOTATED`. Only the abstract is cached, so the entry for the
gene in the tables of the paper was not checked.

### Periplasmic side of plasma membrane on inner-membrane proteins (2)

GO defines the term as "the leaflet of the plasma membrane that faces the
periplasm, including any protein embedded in, attached to, or peripherally
associated with it". Two PseudoCAP `IDA` rows had been removed on the reading
that the term is for proteins on the periplasmic face, which a transporter
with twelve transmembrane helices is not. An embedded protein is included,
so the term is not false of either protein, and the two rows differ only in
what their papers show.

- PSEAE/wzx: the paper, read in full, maps the topology of the O-antigen
  flippase with reporter fusions: both termini in the cytoplasm, twelve
  transmembrane segments and three relatively large periplasmic loops. Part
  of the protein is observed on the periplasmic side. Now `KEEP_AS_NON_CORE`,
  as the identical row from the same paper is in the review of the ligase
  WaaL; the plasma membrane row carries the location of the function. The
  `WRONG_TERM` defect is withdrawn, and so is the earlier verdict that the
  row is a wrong seed of the plasma membrane IBD.
- PSEAE/pmpM: the paper, also read in full, has no topology or localisation
  experiment. Its membrane data are transport assays in everted vesicles,
  which show a plasma membrane transporter and resolve no leaflet. Now
  `MARK_AS_OVER_ANNOTATED`. The defect stays, and so does the verdict that
  the paper does not support the row as a seed. It asks PseudoCAP to delete
  the row because no experiment is behind it, not because the term is false.

The same term stays REMOVE on the six author-statement rows of ECOLI/tolC,
where it names the wrong membrane.

### A true term removed as a duplicate (1)

PSEPK/pobA, FAD binding (`IEA`): the removal granted that the term is true
and called it "a redundant duplicate" of flavin adenine dinucleotide binding,
which the review accepts. FAD binding is the child of that term which names
the oxidised cofactor, the two rows come from different InterPro signatures,
and the crystal structure of this protein was solved with FAD bound. A true
term is not removed to deduplicate. Now `ACCEPT`, like the row it was said to
duplicate. The term is on 31 rows in the three organisms, and this was the
only REMOVE among them.

### Plausible, unsupported and not contradicted (1)

PSEPK/oprF, calcium ion binding (`IEA`): from the InterPro2GO mapping of a
thrombospondin type 3 repeat-like signature. The removal said that no
experiment shows calcium binding by OprF and placed the signature in the
acidic C-terminal region. InterPro places it at residues 192 to 225, in the
linker between the barrel and the OmpA-like domain, on an aspartate-rich
stretch of the kind that binds calcium in thrombospondin repeats. The review
found no test of it, and nothing argues against it. Now
`MARK_AS_OVER_ANNOTATED`.

The row carried a quotation from the gene's deep-research file that is not
in that file, which does not mention calcium. It was dropped, and so was the
same quotation under the findings of the reference entry. The five other
quotations that the review took from the file were not in it either; they
were replaced by sentences of the file, and the five entries of the review
in the local quote baseline were removed. No action changed for that.

## REMOVE rows kept, with a corrected record (11)

### A reason written or corrected (4)

- PSEPK/clpB, regulation of DNA-templated transcription (`IEA`): no reason.
  The term comes from the sigma-54 interaction domain signature, which
  InterPro places across the second nucleotide-binding domain of ClpB, an
  ATPase module of the kind that sigma-54 activators also have. The record
  has no DNA-binding domain, and the sequence lacks the GAFTGA loop through
  which sigma-54 activators contact sigma-54.
- PSEPK/nspC, diaminopimelate decarboxylase activity (`IEA`): no reason. A
  TreeGrafter transfer within a family named for diaminopimelate
  decarboxylase. The record places the protein in the carboxynorspermidine
  decarboxylase subfamily, and the enzyme of that subfamily whose substrate
  range was measured had no activity with meso-diaminopimelate. The KT2440
  protein itself has not been assayed, and the reason says so.
- PSEPK/wspR, plasma membrane (`IEA`): no reason. The location rests on one
  association-rule line of the record. The protein has receiver, PAS, GGDEF
  and EAL domains and no transmembrane segment, signal peptide or lipidation
  site.
- PSEPK/pyrD, cytoplasm (`IEA`): the reason kept "the more specific" plasma
  membrane row, as if cytoplasm were its parent. GO excludes the plasma
  membrane from the cytoplasm, so the two rows are rival claims. The removal
  stands on the other ground: the type 2 dihydroorotate dehydrogenase is a
  peripheral membrane protein, and the mapping comes from a catalytic-domain
  signature that it shares with soluble relatives.

### IBA rows that now cite the tree (7)

A REMOVE on an `IBA` row has to quote that row's summary from the gene's
phylo extract, say what the tree shows, and answer what stands against the
removal. These seven rows had no verdict from the IBA re-review and did not
cite the tree. Each now quotes its summary in full, and each reason ends with
the tree reading.

| Row | Term | The tree | The removal rests on |
|---|---|---|---|
| PSEAE/pvdN | cysteine desulfurase activity | Against: pvdN is inside the clade the five seeds span, and every seed is an ortholog | What PvdN does: a periplasmic tailoring step of pyoverdine synthesis |
| PSEAE/pyrQ | allantoinase activity | Against: the allantoinase AllB of *E. coli* is a one-to-one ortholog in the same branch | The gene is a dihydroorotase by complementation, the organism has no annotated allantoinase, and PAINT pruned the term from the neighbouring dihydroorotase clade |
| PSEAE/pyrQ | purine nucleobase catabolic process | For: both seeds are eukaryotic and sit in one branch that does not contain pyrQ | The tree, and the same gene evidence |
| PSEAE/soxA | plasma membrane | Against: the single seed, LhgD of *E. coli*, is a one-to-one ortholog | The placement of the protein in the family is disputed: the alignment covers 38% of it at 18% identity, and the sarcosine oxidase is soluble |
| PSEAE/soxA | (S)-2-hydroxyglutarate dehydrogenase activity | Against: all five seeds are orthologs | The same dispute, the four-subunit architecture and the sarcosine phenotype of the mutant |
| PSEAE/spuC | S-adenosyl-L-methionine:8-amino-7-oxononanoate transaminase activity | For: the two bacterial seeds are paralogs of spuC across an ancient duplication | The tree, the measured putrescine aminotransferase activity, and the organism's own enzyme for the biotin step (PA0420) |
| PSEAE/spuC | biotin biosynthetic process | For: as above | As above |

In four of the seven the tree, as PANTHER reconciles it, stands against the
removal. The reasons say so and rest on evidence about the gene itself; none
claims the support of the tree where it has none.

## Source defects

No new defect was recorded. Six existing ones changed, all in the
*P. aeruginosa* reviews.

| Review | Defect | Before | Now |
|---|---|---|---|
| PSEAE/wzx | `WRONG_TERM` on periplasmic side of plasma membrane (PseudoCAP) | Delete the row (CONFIRMED) | Withdrawn: the paper supports the term |
| PSEAE/pvdT | `WRONG_TERM` on pyoverdine biosynthetic process (PseudoCAP) | Delete the row (PROBABLE) | Re-point to siderophore transmembrane transport (PROBABLE) |
| PSEAE/PA5134 | `WRONG_REFERENCE` on signal transduction and on cell wall biogenesis (PseudoCAP, two defects) | Delete the row (CONFIRMED) | Check whether the paper has an experiment on the protein (PROBABLE) |
| PSEAE/PA5134 | Query on the PAINT node of the signal transduction `IBA` row (GO Central) | Check (CONFIRMED) | Check (PROBABLE), conditional on the answer to the query above |
| PSEAE/pmpM | `WRONG_TERM` on periplasmic side of plasma membrane (PseudoCAP) | Delete the row (CONFIRMED) | The same request; the explanation rests on the missing experiment alone |

Two defect reports of the PseudoCAP project were regenerated with its export
script, and these entries are their only changes:
[`PSEUDOCAP.md`](../PSEUDOCAP/defects/PSEUDOCAP.md), with 306 open defects,
from 307, and [`GO_CENTRAL.md`](../PSEUDOCAP/defects/GO_CENTRAL.md), with 120
as before.

## Protein binding audit

The 1,214 bare `protein binding` REMOVE rows are in 277 reviews: 1,197 in
*E. coli*, 17 in *P. aeruginosa* and none in *P. putida*. 1,207 are `IPI`
rows, 5 `IDA` and 2 `EXP`. None is negated, each has a reason and each is in
the gene's annotation file. No action changed.

## Close calls and follow-ups

The record marks two retained removals as close calls:

- PSEPK/prpD, iron-sulfur cluster binding from an InterPro signature. The
  removal cites the purified *Salmonella* enzyme, which had no iron-sulfur
  centre. The *E. coli* review keeps the same term as non-core, on a direct
  assay that reports a labile cluster in the *E. coli* enzyme and on the
  InterPro row beside it. The two orthologs disagree in the literature and
  the *P. putida* enzyme has not been examined.
- PSEPK/pqqD1 and PSEPK/pqqD2, quinone binding from an InterPro signature.
  The removal argues that the mapping confuses membership of the PQQ pathway
  with binding of its product, and also says that the row should go "unless
  direct quinone-binding evidence emerges", which is how an unsupported claim
  is described.

Rows outside this pass that it shows to need another look:

- PSEAE/PA5134: three rows are undecided until the full text of the
  *S. aureus* paper is read. The *P. aeruginosa* study of the CtpA substrates
  was added as a reference, and the description, one question and the
  suggested experiment were brought up to date with it; the other rows and
  the core function were not judged again against it.
- PSEAE/prc accepts its own `IBA` row on signal transduction and calls the
  PA5134 seed of that node wrong. The PA5134 review now records a query, so
  that wording says more than its source. The PseudoCAP project page lists
  the two PA5134 rows among the seeds that are confirmed wrong from the text;
  status pages are updated separately.

- PSEPK/wspR reviews Q88D68, locus PP_4959, a receiver-PAS-GGDEF-EAL protein.
  That is the architecture the literature gives for Rup4959 of KT2440, and
  not that of the response regulator of the Wsp chemosensory system. The
  folder symbol and the papers behind the proposed rows should be checked
  against the identity of the protein. Only the locus number and the
  architecture were compared here.
- PSEPK/carA, PSEPK/carB and PSEPK/cbcX correct a qualifier by removing the
  `enables` row and proposing a `contributes_to` row. Elsewhere the reviews
  record a `WRONG_QUALIFIER` source defect on a row that is kept: of the 494
  rows with such a defect, 487 are kept and 7 are REMOVE. One form should be
  chosen.
- The sarcosine oxidase alpha subunit carries iron-sulfur cluster binding as
  `ACCEPT` in PSEAE/soxA and as REMOVE in PSEPK/soxA.
- PSEAE/ubiE accepts menaquinone biosynthetic process; PSEPK/ubiE removes it
  because KT2440 has no menaquinone pathway.
- PSEAE/pvdR and PSEAE/opmQ are `MODIFY` to siderophore transmembrane
  transport, while their source defects ask for a re-point to the parent
  term, siderophore transport.
- The source defect on the plasma membrane `IBA` row of PSEAE/soxA says that
  the protein is in neither cached file of the PANTHER family, so that no
  PAINT action could name a leaf. The phylo extract has a leaf for it. The
  family review should check whether a PAINT action is now possible.
- 83 `IBA` REMOVE rows that the IBA re-review upheld do not quote the phylo
  extract in the review itself (42 in *P. aeruginosa*, 41 in *E. coli*).
  Their tree grounds are in the results table of the IBA re-review.
- ECOLI/fepE redirects ferric-enterobactin import into cell (`IMP`) to O
  antigen biosynthetic process, which is neither a refinement nor a
  correction of sign.
- Six *P. putida* REMOVE rows are not annotations: they are proposals of an
  earlier review pass (five flavonoid catabolic process rows at the fde locus
  and one sulfite reductase row of PSEPK/cysI) that a later pass withdrew by
  setting REMOVE.
- Two generated tables still record the two *P. putida* rows that changed as
  removed (`projects/INTERPRO/suspect_interpro_mappings.tsv` and the RefSeq
  comparison for PSEPK), and the PseudoCAP project page still lists wzx among
  the location rows that the assay cannot support. The export script would
  also add two defects from other work to the PseudoCAP project's UniProt
  report; that file was left as it is.

A sweep for transfers of the changed rows to other reviews, modules and
family reviews found none that depends on the old action. Two places refer
to a changed row and now say more than the review does: the wording of
PSEAE/prc and the PseudoCAP project page, both noted above.

## Changes after review

The review of the pull request led to these changes on 26 December 2026.
They are included in the text and the numbers above.

- PSEAE/PA5134: the two rows from the *S. aureus* paper are `UNDECIDED`.
  The first had been changed to `MARK_AS_OVER_ANNOTATED` and the second kept
  as REMOVE, each on a wrong-reference claim read from the abstract. The
  `IBA` row that the first one seeds is `UNDECIDED` with it.
- The other REMOVE rows that carry a wrong-gene or wrong-reference defect
  were then checked for the same fault. There are 24 in the three organisms.
  The 19 confirmed defects rest on a full text that the review says was read
  (12) or on the record itself (7): the abstract maps the loci to their
  names, or the protein is another one by its length, family or neighbouring
  gene. Of the five probable ones, two rest on an abstract alone (PSEAE/ccmC,
  PSEAE/fimT). Both are queries already, and their removals rest on an
  argument about the protein. The 73 REMOVE rows with other evidence than
  `IEA` or `IBA` whose source is not cached in full were read again as well:
  none rests on the organism or gene of an abstract alone. No other row
  changed.
- PSEPK/oprF: of the seven quotations from the deep-research file, the two
  on calcium binding were dropped and five were replaced, and the baseline
  entries were removed.
- PSEAE/pmpM, PSEAE/pvdT and ECOLI/glxR: one sentence each was reworded so
  that the defect, the proposed row and the summary agree with the reason
  beside them. No action changed.
