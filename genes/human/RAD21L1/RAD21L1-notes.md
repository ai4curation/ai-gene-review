# RAD21L1 (human, UniProtKB:Q9H4I0) — research notes

Reviewer working notes for the GO annotation review. Written 2027-01-01.
All database lookups below were made on 2027-01-01 unless another date is given.

## 1. What the entry is

- HGNC:16271, chromosome 20, 556 aa, 63324 Da, both read off the SQ line of the entry's own
  flat file (`SEQUENCE   556 AA;  63324 MW`), not from any paper's abstract.
- Swiss-Prot reviewed, `PE   1: Evidence at protein level`, two annotated splice isoforms
  (Q9H4I0-1 displayed, Q9H4I0-2 = VSP_038157 removing 437-468 plus VSP_038158 replacing
  495-556).
- Family: PANTHER PTHR12585 `SCC1 / RAD21 FAMILY MEMBER`, subfamily PTHR12585:SF19
  `DOUBLE-STRAND-BREAK REPAIR PROTEIN RAD21-LIKE PROTEIN 1`. Both labels read from
  `interpro/panther/panther.obo` by parsing the file, not from a terminal listing.
  InterPro signatures IPR039781 (Rad21/Rec8-like), IPR006909, IPR006910, IPR049589,
  IPR023093, IPR036390.
- Expression: `DR   HPA; ENSG00000244588; Tissue enriched (testis).` and
  `DR   Pharos; Q9H4I0; Tdark.` — i.e. a testis-restricted, pharmacologically dark protein.
- The only human-genetics observation in the entry is a variant of uncertain significance in
  one azoospermic man (VAR_087424, residues 515-556 missing, `ECO:0000269|PubMed:32741963`).
- **Every `CC` block in the entry (FUNCTION, SUBUNIT, SUBCELLULAR LOCATION) is
  `{ECO:0000250}` / `{ECO:0000250|UniProtKB:A2AU37}`, i.e. inferred by similarity from mouse
  Rad21l1.** Nothing in the human record is an experimental statement about the human protein.

## 2. GOA inventory (counted from the gene's own `-goa.tsv`, not by hand)

`tail -n +2 RAD21L1-goa.tsv | grep -c .` = **16 data rows**.

By evidence code (`cut -f9 | sort | uniq -c`): 4 IBA, 4 IEA, 5 ISS, 3 NAS.
There is no experimental row of any kind, which is why this gene was selected.

By reference (`cut -f10 | sort | uniq -c`): GO_REF:0000002 ×1 (InterPro2GO),
GO_REF:0000024 ×5 (UniProt ISS), GO_REF:0000033 ×4 (PAINT/IBA), GO_REF:0000044 ×2
(UniProt SubCell vocabulary), GO_REF:0000120 ×1 (combined UniProt IEA), PMID:32409525 ×3
(ComplexPortal NAS).

By term (`cut -f5 | sort | uniq -c`), 8 distinct terms over the 16 rows:
GO:0003682 ×1, GO:0005634 ×4, GO:0005694 ×3, GO:0007062 ×2, GO:0008278 ×1,
GO:0030893 ×3, GO:0034089 ×1, GO:1990414 ×1.

Two pairs of rows differ only in their DATE column: GO:0005634 ISS (20191110 and 20110222)
and GO:0005694 ISS (20191110 and 20110222). Both rows of each pair are reviewed separately
below and get the same verdict. No DUPLICATE_ASSERTION defect is filed: the donor
UniProtKB:A2AU37 carries several independent annotations to each of those two terms
(GO:0005634 by IDA from PMID:21242291, IDA from PMID:21527826, EXP from PMID:21274006 and
EXP from PMID:21743440; GO:0005694 by IDA from PMID:21242291 and EXP from PMID:21274006,
PMID:21527826 and PMID:21743440 — QuickGO, 2027-01-01), so a pair of ISS rows is most
simply read as one transfer per donor annotation rather than as a curator error.

## 3. Term obsoletion and ancestry checks

Every GO id used or authored here was resolved at QuickGO
(`/services/ontology/go/terms/GO%3Annnnnnn`) on 2027-01-01 and none is obsolete:
GO:0003682, GO:0005634, GO:0005694, GO:0007062, GO:0007129, GO:0007130, GO:0008278,
GO:0030893, GO:0034089, GO:0051177, GO:0070197, GO:0098653, GO:1990414, GO:0000800.
`cache/go/terms.csv` was deliberately not used (it is stale in this checkout).

Ancestor closures were fetched from QuickGO with `relations=is_a,part_of`, never from OLS.
Facts that decide verdicts below:

- **GO:0034089 is an is_a/part_of descendant of GO:0007062.** Its closure is GO:0008150,
  GO:0007062, GO:0034085, GO:0034089, GO:0051177, GO:0051276, GO:0016043, GO:0022402,
  GO:0071840, GO:0006996, GO:0009987, GO:0007049. So the NAS row and the two
  GO:0007062 rows make the same kind of claim at two depths and must get a coherent verdict.
- **GO:0008278 is an is_a ancestor of GO:0030893**, and GO:0030893's closure also includes
  GO:0005694 and GO:0032991. GO:0008278's own closure is GO:0005575, GO:0005622, GO:0008278,
  GO:0032991, GO:0043226, GO:0043228, GO:0043229, GO:0043232, GO:0110165, GO:0005694.
- **GO:0005694 is NOT a descendant of GO:0005634**; its closure includes GO:0005575,
  GO:0005622, GO:0005694, GO:0043226, GO:0043228, GO:0043229, GO:0043232, GO:0110165 and no
  nucleus term. The two location rows are therefore independent claims and neither is
  redundant on the other.
- **GO:0007130 synaptonemal complex assembly IS an is_a/part_of descendant of GO:0007129**
  (GO:0007129 appears in GO:0007130's ancestor closure; GO:0007130 appears in GO:0007129's
  descendant closure, whose members are GO:0007129, GO:0007130, GO:0030999, GO:0051026,
  GO:0051878, GO:0062120, GO:0062121). Only one of the two may be proposed.
- **GO:0070197 is neither an is_a/part_of ancestor nor a descendant of GO:0007129**, although
  the two closures share many ancestors (GO:0070192, GO:0045143, GO:0051321 and the roots).
- **GO:0000800 lateral element has GO:0005694 AND GO:0005634 in its is_a/part_of ancestor
  closure** (GO:0043229, GO:0043233, GO:0000228, GO:0043232, GO:0000800, GO:0005694,
  GO:0043226, GO:0110165, GO:0005575, GO:0005622, GO:0000795, GO:0043228, GO:0099086,
  GO:0000794, GO:0043227, GO:0000793, GO:0005634, GO:0070013, GO:0043231, GO:0031981,
  GO:0031974). Both of those terms are already on this gene, so the flat redundancy rule in
  CLAUDE.md bars proposing it, however good the cytology is. Same for GO:0000794.

GO:0007129's definition, transcribed word for word from QuickGO on 2027-01-01 (there is no
cached copy of the ontology here, so this is deliberately not written as a checkable quote
marker): [GO:0007129; quoted from QuickGO, not in our copy: The meiotic cell cycle process where side by side pairing and physical juxtaposition of homologous chromosomes is created during meiotic prophase. Homologous chromosome pairing begins when the chromosome arms begin to pair from the clustered telomeres and ends when synaptonemal complex or linear element assembly is complete.]
Its synonym `synapsis` is typed **narrow**, not exact, and `chromosomal pairing` is typed
related; so the term is broader than "synapsis" and narrower than "chromosome pairing"
generally.

No term used here appears on any obsoletion target list:
`projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/target_terms.tsv` was grepped for
GO:0007062, GO:0007129, GO:0007130, GO:0034089 and GO:1990414 and matched none. The single
hit for GO:0070197 in `projects/GO_TRACKER_BACKLOG/backlog.yaml` is issue 22045, about
SPARQL validation messages, not an obsoletion request, and GO:0070197 is not proposed here.

## 4. Key literature

### 4.1 Mouse: discovery and complex composition

Lee & Hirano 2011 (PMID:21242291, full text cached) identified RAD21L as the third
vertebrate α-kleisin. Every wet experiment in it is mouse, and the cached full text
contains the string human nowhere (grep, case-insensitively); the one place human sequence
enters is in silico, in the Fig 1A phylogenetic tree, whose accession list includes hsRAD21L
(BC157891). Co-immunoprecipitation from mouse testis extract:
[source: PMID:21242291 "SMC1α was coprecipitated with RAD21 but with neither RAD21L nor REC8, whereas SMC1β (and SMC3) was coprecipitated with all three kleisins."]
and
[source: PMID:21242291 "We found that RAD21 associated primarily with SA1 or SA2 ,whereas RAD21L and REC8 associated preferentially with STAG3."]
(the run-together comma before `whereas` is in the source). Localisation:
[source: PMID:21242291 "In the leptotene stage when the AEs started forming, RAD21L was already present and localized along the AEs"]
The paper also establishes the taxonomic range and the copy number that matter for the IBA
verdicts and for the ISS rows:
[source: PMID:21242291 "RAD21L was, however, not found in any of the invertebrate species including amphioxus, living proxies for the chordate ancestor (Putnam et al., 2008)."]
and
[source: PMID:21242291 "A single copy of the RAD21L gene was found in each of the vertebrate genomes sequenced so far."]
(the same claim also appears in the paper's introduction, as [source: PMID:21242291 "The orthologues of RAD21L are found in vertebrates, but not in invertebrate species."], but the Results sentences are quoted above in preference to it).

Gutiérrez-Caballero et al. 2011 (PMID:21527826, abstract only — `full_text_available: false`)
reached the same subunit composition independently, also in mouse testis. Its abstract
states no perturbation experiment, so it is cited here only for complex membership.

### 4.2 Mouse: the knockout, and the cohesion question

Herrán et al. 2011 (PMID:21743440, full text cached) made the Rad21l-null mouse. Phenotype:
[source: PMID:21743440 "It appeared that in the absence of RAD21L, synapsis between homologues was not completed"]
and the complex is required for it:
[source: PMID:21743440 "Overall, these data show that RAD21L is interacting in vivo with STAG3, leading to a functional and meiosis-specific cohesin complex, together with SMC3 and SMC1, that is essential for the synapsis of homologous chromosomes."]

The decisive negative results for the cohesion terms are in the same paper, in both sexes:
[source: PMID:21743440 "Although the OA-induced chromosomes from Rad21l −/− spermatocytes do not fully resemble metaphase I stage with a functional meiotic spindle, the maintenance of centromeric cohesion under these experimental conditions in Rad21l mutant spermatocytes ( Figure 6Bd–f and Bj–l ), together with the cytological localization of RAD21L in metaphase I and II ( Figure 2D, F and L ), indicates that RAD21L is not involved in chromosome cohesion in males."]
[source: PMID:21743440 "Diakinesis/metaphase I chromosomes from RAD21L-deficient oocytes were normal and 20 bivalents were always observed ( Supplementary Figure S8B ), indicating that RAD21L is not involved in chromosome cohesion during female meiosis."]

Ward et al. 2016 (PMID:27172213, full text cached) settled the division of labour with
double mutants:
[source: PMID:27172213 "This indicates that the RAD21L-containing cohesin complexes do not contribute significantly to cohesion between sister centromeres in Stag3 mutants."]
[source: PMID:27172213 "We demonstrate that STAG3/REC8 cohesins are critical for sister chromatid cohesion, and that RAD21L cohesins are uniquely required for normal pericentromeric heterochromatin clustering events."]
Note, against the verdict: the same paper's abstract reports that the double mutants are
more severe than the single mutants with regard to sister chromatid cohesion. That is a
statement about STAG3/REC8 complexes losing a partner, not about RAD21L performing cohesion,
and the sentence quoted above is the authors' own reading of their RAD21L arm.

Ishiguro et al. 2014 (PMID:24589552, full text cached) is the clearest positive statement of
what RAD21L does instead:
[source: PMID:24589552 "Our study reveals that homolog recognition is abolished in Rad21L knockout but largely retained in Rec8 knockout spermatocyte chromosomes."]
[source: PMID:24589552 "Overall, these results suggest that RAD21L plays a prominent role in DSB-independent homolog association and pairing, while REC8 may play a minor role in this process."]
[source: PMID:24589552 "Therefore, we assume that RAD21L plays only a minor role in canonical sister chromatid cohesion but a major role in homolog pairing and synapsis."]
The last sentence is why the cohesion rows are marked over-annotated rather than removed: the
authors say minor, not absent.

Rong et al. 2016 (PMID:27665783, full text cached) placed RAD21L interior to REC8 in the SC
by 3D-SIM and saw RAD21L, but not REC8, bridging unsynapsed axes, supporting the same reading.

Rong et al. 2017 (PMID:28239026, full text cached) is the sufficiency experiment. The cells
are **mouse** NIH3T3 ("The mouse embryonic fibroblast cell line NIH3T3 was obtained from
Riken Cell Bank") transfected with a mouse `Rad21l` cDNA:
[source: PMID:28239026 "indicating that ectopic expression of RAD21L is sufficient to promote homolog adjacency in somatic cells"]
[source: PMID:28239026 "Deletion of the N-terminal winged helix domain from RAD21L abolished its ability to promote homolog adjacency."]
[source: PMID:28239026 "Therefore, we assume that RAD21L probably forms a cohesin complex in somatic cells, which is required for promoting homolog adjacency."]

Marín-Gual et al. 2025 (PMID:41032613, full text cached) added Hi-C:
[source: PMID:41032613 "Our analysis revealed that in RAD21L-deficient primary spermatocytes, telomeres do not cluster in the so-called bouquet but form aberrant interactions between heterologous telomeres."]

Taniuchi et al. 2023 (PMID:36740274, full text cached) quantified the protein in mouse
spermatocytes; it bears on abundance, not on any GO claim here, and is not cited in the review.

### 4.3 Human: the only experiments on the human protein

Boukaba et al. 2022 (PMID:36179046, full text cached) expressed **human** meiotic cohesin
subunits in human cell lines, chiefly the colorectal line DLD-1. This is the only source of
direct evidence on human RAD21L1, and it is ectopic expression in a somatic cancer line, so
it speaks to what the protein can do, not to where it normally acts.

- Complex assembly in human cells: [source: PMID:36179046 "IP with anti-FLAG antibodies demonstrated that the expected complexes were indeed assembled"]
- Chromatin binding requires the rest of the complex: [source: PMID:36179046 "In contrast, a rather stable binding of RAD21L and REC8 to chromatin was achieved when two other mei-CC subunits, SMC1B and STAG3, were coexpressed (Fig. 2C)."] and [source: PMID:36179046 "This indicates that the presence of the full four-subunit core mei-CC enables it to bind chromatin specifically"]
- Nuclear and chromosomal localisation: [source: PMID:36179046 "with RAD21L forming filamentous structures along nuclear DNA (Fig. 2E)."] and [source: PMID:36179046 "The RAD21L filament-like structures assembled along chromosomes in RAD21L mei-CC cells eventually spanned the entire length of individual chromosomes, from centromeres to telomeres, notably excluding ribosomal DNA (rDNA) chromatin, well before nuclear envelope breakdown"]
- The ring matters: [source: PMID:36179046 "However, RAD21L-P2A mei-CC did not result in chromosomal or cell-cycle defects induced by the corresponding intact mei-CC (Fig."]

He et al. 2025 (PMID:41098129, full text cached) is the other human paper: overexpression of
RAD21L1 reprograms human Sertoli cells into phenotypic spermatogonial stem cells, raises
DNMT1 and changes DNA methylation. No DNA-methylation or stem-cell term is proposed from it.
RAD21L1 is not normally expressed in Sertoli cells, the construct is overexpressed, and the
enzyme that methylates DNA is DNMT1; on the participation test RAD21L1 is at most an
upstream regulator in an engineered context.

## 5. The cited GOA reference that does not fit

PMID:32409525 carries all three ComplexPortal NAS rows (dated 20251113, one cohort) and is
[source: PMID:32409525 "Cryo-EM structure of the human cohesin-NIPBL-DNA complex."] — a
structure of the **mitotic** human complex. Its abstract names the subunit that is present:
[source: PMID:32409525 "The hinge domains of cohesin adopt an open washer conformation and dock onto the STAG1 subunit."]
STAG1 is the mitotic stromalin; the meiotic complex uses STAG3, and RAD21L1 is not a
component of the complex solved. The paper is not cached in full (`full_text_available:
false`), so this is recorded as a SUSPECTED defect with `requested_change: CHECK` rather than
an assertion: ComplexPortal plausibly attached it to CPX-7441 (`DR   ComplexPortal; CPX-7441;
Nuclear meiotic cohesin complex, RAD21L1 variant.`) as the architectural reference for
cohesin ring topology, which is a documented style of complex curation, not a slip.

## 6. The IBA rows, read against the PAINT extract

`interpro/panther/PTHR12585/PTHR12585-paint.tsv` exists (19 rows over 10 distinct nodes,
counted with `cut -f2 | sort -u | wc -l`). It is the real PAINT export, not the
representative-entry subset in `PTHR12585-entries.csv` (22 lines including its header).
`data.pantherdb.org` is blocked here, so `just phylo` cannot run and there is no
`RAD21L1-phylo.yaml`; the tree topology, the node taxa and the PAINT losses on the path to
this gene could not be inspected. The `missing_tree_evidence` warning on the two overruled
IBA rows is expected and is not a gap that could be closed in this environment.

Each of the four IBA rows was compared with the extract **item by item**, and the extract's
own per-row date with the GOA DATE column:

| term | GOA node + seeds | PAINT seeds at that node | GOA DATE | PAINT date |
|---|---|---|---|---|
| GO:0007062 | PTN000286904 + 10 seeds | the same 10, in the same order | 20250903 | 20250903 |
| GO:0003682 | PTN000286904 + SGD:S000002161, SGD:S000006211 | the same 2 | 20170228 | 20170228 |
| GO:1990414 | PTN000286904 + SGD:S000002161 | the same 1 | 20200717 | 20200717 |
| GO:0030893 | PTN000286934 + MGI:MGI:3652039 | the same 1 | 20240205 | 20240205 |

So for this family the extract neither adds nor drops a seed for any of the four rows, and
does not post-date any of them. (The extract file itself was fetched later — the sibling
`PTHR12585-metadata.yaml` records `fetched_date: '2026-06-07T04:30:03.533838'` — but its
per-row dates are the PAINT assertion dates and they match.)

The extract holds one IBD the gene does not show: GO:0008278 at PTN000286904, dated 20240205,
seeded by FB:FBgn0260987, MGI:MGI:108016, MGI:MGI:1929645, MGI:MGI:3652039,
PomBase:SPBC29A10.14, PomBase:SPCC338.17c, SGD:S000002161, UniProtKB:O60216,
WB:WBGene00004737. The gene's GO:0008278 row is IEA from ARBA/InterPro instead, which is
consistent with GOA suppressing an IBA for a term whose descendant (GO:0030893) the gene
already carries by IBA; this was not verified, only inferred, since the pipeline is not
visible here.

### 6.1 Every seed resolved

Each identifier was resolved by fetching a candidate record and reading its own
cross-reference back (EBI proteins API / EBI dbfetch uniprotxml), or, for the WormBase and
FlyBase gene ids, by NCBI eutils esearch on the accession followed by esummary, checking the
organism and gene name that came back. No MGI seed was resolved by a bare eutils search on
the MGI number.

| seed | gene | organism | how resolved |
|---|---|---|---|
| AGI_LocusCode:AT5G05490 | SYN1 (Q9S7T7) | *Arabidopsis thaliana* | TAIR/Araport xref on Q9S7T7 |
| AGI_LocusCode:AT5G16270 | SYN4 (Q8W1Y0) | *Arabidopsis thaliana* | TAIR/Araport xref on Q8W1Y0 |
| FB:FBgn0260987 | vtd / verthandi, the fly Rad21/Scc1 | *Drosophila melanogaster* | eutils gene 3354896 |
| PomBase:SPBC29A10.14 | rec8 (P36626) | *S. pombe* | PomBase xref on P36626 |
| PomBase:SPCC338.17c | rad21 (P30776) | *S. pombe* | PomBase xref on P30776 (dbfetch) |
| SGD:S000002161 | MCD1/Scc1 (Q12158) | *S. cerevisiae* | SGD xref on Q12158 |
| SGD:S000006211 | REC8 (Q12188) | *S. cerevisiae* | SGD xref on Q12188 (dbfetch) |
| WB:WBGene00004333 | rec-8 | *C. elegans* | eutils gene 178295 |
| WB:WBGene00004737 | scc-1 | *C. elegans* | eutils gene 173808 |
| ZFIN:ZDB-GENE-030131-994 | rad21a (Q6TEL1) | *Danio rerio* | ZFIN xref on Q6TEL1 |
| MGI:MGI:3652039 | Rad21l1 (A2AU37) | *Mus musculus* | MGI xref on A2AU37 |
| MGI:MGI:108016 | Rad21 (Q61550) | *Mus musculus* | MGI xref on Q61550 |
| MGI:MGI:1929645 | Rec8 (Q8C5S7) | *Mus musculus* | MGI xref on Q8C5S7 |
| UniProtKB:O60216 | RAD21 | *Homo sapiens* | the entry itself |

The point that decides the GO:0007062 IBA verdict: of the ten seeds behind that row, every
one is a mitotic RAD21/Scc1 orthologue or a REC8 orthologue, and not one is a RAD21L. The
node sits at `taxon:2759` in the extract, i.e. the ancestral eukaryotic kleisin, whereas
RAD21L exists only in vertebrates. The assertion is sound where its evidence lies and
reaches this gene only by descent.

### 6.2 PAINT is already pruning GO:1990414 across this family

`awk -F'\t' '$5=="IRD" && $3=="GO:1990414"' PTHR12585-paint.tsv | wc -l` = **7**. All seven
are negated IRD rows against PANTHER:PTN000286904, all dated 20220406, at nodes
PTN000287014, PTN002289230, PTN002289234, PTN002488935, PTN002650091, PTN004370907 and
PTN008540166. They post-date the gene's 20200717 GO:1990414 row by about two years. Whether
any of them lies on the path to human RAD21L1 cannot be determined without the tree, so no
`paint_losses` entry is recorded and no claim is made either way; what the extract does show
is that PAINT curators have been actively withdrawing this term on branch after branch, which
makes the vertebrate RAD21L branch a reasonable place to ask them to look.

### 6.3 The family review, and what it does and does not cover

`interpro/panther/PTHR12585/PTHR12585-review.md` is a DRAFT markdown review dated 2026-06-07.
There is no `PTHR12585-review.yaml`, and `ci_scope.py` globs
`interpro/panther/PTHR*/PTHR*-review.yaml`, so no family/gene cross-check runs for this gene
and no FAMILY_GENE_DISAGREEMENT is possible. Running
`python -m ai_gene_review.validation.family_gene_crosscheck` on the markdown file fails in
`yaml.load`, as expected.

The draft does, however, assess the same PAINT node this review overrules, and says of
GO:1990414 at PTN000286904:
[source: file:interpro/panther/PTHR12585/PTHR12585-review.md "Cohesin contributes to DSB repair via the sister template; this is a genuine but secondary role relative to cohesion. Correctly retained as non-core."]
That verdict is explicitly scoped to the *S. pombe* anchor gene rad21, the mitotic kleisin,
not to RAD21L1, and the draft's own description of this gene's subfamily is
[source: file:interpro/panther/PTHR12585/PTHR12585-review.md "Vertebrate meiosis-specific kleisin paralog RAD21L, which cooperates with REC8 in establishing meiotic chromosome axes."]
which names axis formation and says nothing about replication-born DSB repair. So the family
review and this gene review do not conflict: the node assertion can be right for rad21 and
still over-reach the vertebrate RAD21L branch, which is what a PAINT loss is for.

## 7. The orthologue's own annotations (QuickGO, UniProtKB:A2AU37, 2027-01-01)

32 annotations in total on the mouse orthologue. What matters here:

- **No experimental annotation to GO:0007062 or to any of its is_a/part_of descendants.**
  Queried explicitly with `goId=GO:0007062&goUsage=descendants&goUsageRelationships=is_a,part_of`:
  2 hits, and both are the same two propagated rows this gene carries (IEA GO_REF:0000002
  from InterPro, IBA GO_REF:0000033 from GO_Central). The donor carries no IDA, IMP or IGI
  row for cohesion at any depth. This is an absence that was checked, not assumed.
- **GO:0007129 homologous chromosome pairing at meiosis, IMP, PMID:21743440, assigned by
  MGI** (`goUsage=exact`: 1 hit), qualifier acts_upstream_of_or_within. The assigner was read
  from QuickGO's `assignedBy` field, not assumed.
- GO:0007130 synaptonemal complex assembly, IGI ×3 (PMID:22711701 and PMID:24589552 ×2), MGI.
- GO:0000800 lateral element, IDA, PMID:21743440, MGI; GO:0000794 condensed nuclear
  chromosome, IDA, PMID:24797475, MGI; GO:0005634 and GO:0005694 by IDA/EXP several times
  (UniProt); GO:0030893 by IDA ×3 (UniProt from PMID:21242291 and PMID:21527826, MGI from
  PMID:22164254).
- GO:0006302 double-strand break repair, IMP, PMID:21743440; GO:0000724, IGI; GO:0007283
  spermatogenesis, IMP; GO:0009566 fertilization, IMP; GO:0070197 meiotic attachment of
  telomere to nuclear envelope, IMP, PMID:21743440; GO:0072520, IGI.

Curation gaps on the orthologue worth noting (curation, not knowledge: they belong here and
in `suggested_questions`, not in `knowledge_gaps`): the mouse gene has no molecular-function
annotation at all beyond the propagated GO:0003682 IBA, although its winged-helix-dependent
SMC3 binding is well documented; and it carries GO:0007062 only by the same two propagated
rows, so the contradiction between that term and PMID:21743440's own conclusion sits
unresolved on the mouse entry too.

## 8. Comparator checks for the proposed term

Run by term id, with `goUsage=exact` passed explicitly, and first confirmed capable of
returning a positive.

- GO:0007129, `taxonId=9606`, exact term: **83 annotations**. The query returns positives, so
  a negative from it would be readable. Human carriers include DMC1 (IDA, PMID:15164066,
  UniProt), SYCP1, MAJIN, MEI4, RNF212B, FBXO47 and SKP1 (ISS under GO_REF:0000024 from
  UniProt), RNF212 and MAJIN (IBA), SYCE3 and SYCP1 (NAS, PMID:27142324, ComplexPortal),
  TEX15 and SPATA22 (InterPro IEA).
- Same role, other species: **mouse Rec8 (UniProtKB:Q8C5S7) carries GO:0007129 by IMP from
  PMID:17696610, assigned by MGI** (exact term, 1 hit), and the direct orthologue mouse
  Rad21l1 carries it by IMP as above. The other meiosis-specific α-kleisin in the same role
  therefore has the term experimentally, which is the comparator that matters.
- Human cohesin subunits have it nowhere: REC8 (O95072), SMC3 (Q9UQE7), SMC1B (Q8NDV3) and
  STAG3 (Q9UJ98) all return 0 for GO:0007129, exact term. That is an artefact of how little
  the human meiotic cohesin genes are annotated at all rather than a convention — human REC8
  has 5 molecular-function annotations in total, two of them distinct — so it does not
  overturn the positive comparators above. Stated as a mixed result, not a clean one.
- Molecular function: neither human RAD21 (O60216) nor human REC8 (O95072) carries
  GO:0005198 structural molecule activity or GO:0060090 molecular adaptor activity. RAD21 has
  71 molecular-function annotation rows over 5 distinct terms (GO:0000987, GO:0003682 by IBA,
  GO:0005515 by IPI, GO:0106222 and GO:0140297); REC8 has 5 rows over 2 distinct terms
  (GO:0003682 by IBA and GO:0005515 by IPI). Both counts are aspect-filtered exact-term
  counts, not descendant-inclusive, and both queries returned every row in one page. The family convention for
  the kleisin is chromatin binding, so no new molecular-function term is proposed.

## 9. Assessment of the Affinage record

The record is about the right protein: its header gives `uniprot_accession: Q9H4I0`, which is
this entry, and its narrative, partners and complex are all RAD21L1's. Its nine dated
findings were each checked against the cited paper and each is a fair summary; the PMIDs
resolve to the titles implied, including PMID:21527826, which is Gutiérrez-Caballero et al.,
*Cell Cycle* 2011, the paper the row describes.

Two defects:

1. Its own GO grounding lists
   [source: file:human/RAD21L1/RAD21L1-deep-research-affinage.md "**molecular_activity:** GO:0005198 structural molecule activity, GO:0008092 cytoskeletal protein binding, GO:0060090 molecular adaptor activity"].
   GO:0008092 cytoskeletal protein binding is simply wrong for a nuclear cohesin kleisin:
   nothing in the record's own nine findings involves the cytoskeleton, and no member of
   PTHR12585 carries it. Filed as a WRONG_STATEMENT against AFFINAGE.
2. It attributes RAD21L1's cohesin membership to SMC1α without qualification
   ("either SMC1α or SMC1β"), which is the papers' own wording, so this is not filed; but
   Lee & Hirano's own result is that SMC1α was not co-precipitated with RAD21L and that the
   SMC1α association was inferred from the reciprocal SMC-antibody experiment.

The record is cited in the review only where it carries something the primary papers do not,
which in practice is nowhere: every claim it makes that this review relies on is in a cached
primary paper and is cited there instead. That is the correct outcome, not a gap, and it is
recorded in its `reference_review`.

## 10. Verdict summary

| rows | term | action |
|---|---|---|
| 2 (IBA, IEA) | GO:0007062 sister chromatid cohesion | MARK_AS_OVER_ANNOTATED |
| 1 (NAS) | GO:0034089 establishment of meiotic sister chromatid cohesion | MARK_AS_OVER_ANNOTATED |
| 1 (IBA) | GO:1990414 replication-born DSB repair via SCE | MARK_AS_OVER_ANNOTATED |
| 1 (IEA) | GO:0008278 cohesin complex | TOO_GENERAL |
| 3 (IBA, NAS, ISS) | GO:0030893 meiotic cohesin complex | ACCEPT |
| 1 (IBA) | GO:0003682 chromatin binding | ACCEPT |
| 4 (IEA, NAS, ISS ×2) | GO:0005634 nucleus | ACCEPT |
| 3 (IEA, ISS ×2) | GO:0005694 chromosome | ACCEPT |
| NEW | GO:0007129 homologous chromosome pairing at meiosis (ISS) | NEW |

16 reviewed rows + 1 NEW = 17 rows in `existing_annotations`, matching the 16 GOA data rows.

## 11. Open questions

- Nothing whatever is known about human RAD21L1 in a human meiotic cell. The only human
  experiments are ectopic expression in DLD-1, K562 and RPE-1 (PMID:36179046) and in Sertoli
  cells (PMID:41098129). The UniProt record's every functional statement is
  `ECO:0000250|UniProtKB:A2AU37`.
- Whether GO:0007130 synaptonemal complex assembly would be the better single term than
  GO:0007129 is a real question, answerable only by deciding whether the synapsis failure in
  the knockout is a separate role or a consequence of the pairing failure. The redundancy
  rule permits only one of the two.
- GO:0000800 lateral element and GO:0000794 condensed nuclear chromosome are both carried by
  the mouse orthologue by IDA and both are barred here by the ancestor/descendant rule. If a
  curator wants the sub-chromosomal location on the human gene, the rule has to be addressed
  first.
- GO:0098653 centromere clustering ("The process by which centromeres/kinetochores become
  localized to clusters.") is close to, but not the same as, the pericentromeric
  heterochromatin clustering PMID:27172213 attributes to RAD21L cohesins, which is about
  chromocentre organisation rather than kinetochore position. No term is proposed.
- GO:0070197 meiotic attachment of telomere to nuclear envelope is carried by the mouse
  orthologue by IMP and is supported cytologically by the 2025 Hi-C work, but Ishiguro et al.
  argue the bouquet defect is downstream:
  [source: PMID:24589552 "Importantly, however, Rad21L/Sun1 double-knockout spermatocytes, in which RAD21L is absent and the bouquets are disrupted, still show a defect in homolog pairing, suggesting that the bouquet arrest is the consequence rather than the cause of defective homolog pairing in Rad21L knockout spermatocytes"]
  On the participation test that reads as necessity, not participation, so it is not proposed.
