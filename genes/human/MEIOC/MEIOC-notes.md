# MEIOC (human, UniProtKB:A2RUB1) — research notes

Reviewer notes for the GO annotation review. Written 2026-12-28. Every assertion below
carries its source; quotes are verbatim from the cached `publications/PMID_*.md` files or
from `MEIOC-uniprot.txt`.

## 1. The entry itself

From the entry's own SQ line: **952 residues, 107,559 Da**, sequence version 3, entry
version 125 (2026-11-04). Reviewed (Swiss-Prot), `PE 1: Evidence at protein level`.
Four alternative products (isoforms 1/A2RUB1-4 displayed, 2/A2RUB1-2, 3/A2RUB1-1,
4/A2RUB1-5); VAR_SEQ 1..166 missing in isoforms 2 and 3, VAR_SEQ 821..825 and 826..952
altering/removing the C-terminus in isoforms 3 and 4. **Isoforms 3 and 4 therefore delete
the C-terminal region that carries the coiled-coil domain** (see §4) — relevant to any
future isoform-specific annotation, but no paper has tested a human isoform.
Gene synonym `C17orf104`; HGNC:26670; chromosome 17; MANE-Select ENST00000409122.7.
No transmembrane segment, no signal peptide, no catalytic domain; three MobiDB-lite
disordered regions (1..23, 609..629, 933..952). Family signatures: `DR Pfam; PF15189;
MEIOC; 1.`, `DR InterPro; IPR027963; MEIOC.`, PANTHER PTHR33861 / PTHR33861:SF3.
(The `DR PROSITE; PS00012; PHOSPHOPANTETHEINE;` hit is a short low-complexity PROSITE
pattern match and carries no functional weight for a protein with no ACP domain.)

The record's FUNCTION, SUBUNIT and SUBCELLULAR LOCATION blocks are **all**
`ECO:0000250|UniProtKB:A2AG06` — i.e. inferred from mouse Meioc. Nothing in them is a
measurement on the human protein. The only `ECO:0000269` statements on the human entry are
TISSUE SPECIFICITY and DEVELOPMENTAL STAGE.

## 2. The GOA file: what is actually annotated

27 rows, none experimental, by reference:

| Reference | Source | Rows |
|---|---|---:|
| `GO_REF:0000107` | Ensembl Compara projection (IEA) | 11 |
| `GO_REF:0000024` | UniProt manual ortholog transfer (ISS) | 8 |
| `GO_REF:0000033` | PAINT / phylogenetic (IBA) | 5 |
| `GO_REF:0000120` | combined automated annotation (IEA) | 2 |
| `GO_REF:0000002` | InterPro2GO (IEA) | 1 |

(counted with `awk -F'\t' 'FNR>1 {c[$9" "$10]++} END{...}' MEIOC-goa.tsv`.)

Every one of the 11 Compara rows and all 8 ISS rows name the same donor,
**UniProtKB:A2AG06** (mouse Meioc); the Compara rows additionally carry
`ensembl:ENSMUSP00000097947`. The 5 IBA rows all sit on one PAINT node,
**PANTHER:PTN002140120**, seeded by **MGI:MGI:2686410** (mouse *Meioc*). The single
InterPro row maps from **IPR027963**, which is the MEIOC family signature itself, not a
generic domain — so that mapping asserts of every MEIOC what is known of the mouse one.

**Duplicate pairs.** `GO:0005634` located_in ISS and `GO:0005737` located_in ISS each
appear twice, identical in every column except DATE (2017-09-18 and 2023-06-15). They are
not byte-identical, and the donor has more than one source row for each term (nucleus: one
IDA plus one SubCell IEA; cytoplasm: two IDA plus one SubCell IEA), so this is plausibly
one transfer per donor row rather than a curator slip. The review covers all four rows and
collapses each pair in its reasons; one `DUPLICATE_ASSERTION` defect at SUSPECTED /
CHECK asks UniProt whether the two dates are meant to be separate rows.

**Donor annotations (QuickGO, geneProductId=A2AG06, read 2026-12-28; 28 annotations).**
Every term transferred to the human entry is carried by the mouse donor **experimentally**:

- `GO:0006302`, `GO:0007130`, `GO:0007141`, `GO:0007144`, `GO:0007283`, `GO:0048255`,
  `GO:0048599`, `GO:0051310` — IMP, PMID:26742488, assigned by **UniProt**
- `GO:0007286`, `GO:0048599`, `GO:0051729`, `GO:0070192` — IMP, PMID:28380054, **UniProt**
- `GO:0005634` — IDA, PMID:28380054, **UniProt**; `GO:0005737` — IDA, PMID:26742488 and
  PMID:28380054, **UniProt**
- `GO:0005634`/`GO:0005737` also IEA from `GO_REF:0000044` (SubCell), UniProt
- `GO:0005515` — IPI ×5 (IntAct and UniProt), partners UniProtKB:B2RR83 (mouse Ythdc2),
  UniProtKB:Q9H6S0 (human YTHDC2), UniProtKB:P86049 (mouse Rbm46)
- the same five IBA rows as the human entry, GO_Central

So **ISO would fit every one of the eight ISS rows as well as ISS**; they are left as ISS
(settled repo convention) and this is stated on each row. The donor carries **no**
molecular-function term other than bare `GO:0005515` — a curation gap on the mouse entry,
noted here rather than asserted on the human one.

The entry's PANTHER assignment is PTHR33861, subfamily PTHR33861:SF3. Read from the
committed `interpro/panther/panther.obo`, the family's official name is "PROTEIN CBG18333"
(a *C. briggsae* member) while the subfamily is "MEIOSIS-SPECIFIC COILED-COIL
DOMAIN-CONTAINING PROTEIN MEIOC" — the usual case of a family name dominated by one member,
not a sign of a wrong id. No PANTHER label is asserted anywhere in the review.

PANTHER is unreachable in this environment (`data.pantherdb.org` blocked), there is no
`MEIOC-phylo.yaml`, and there is **no** `interpro/panther/PTHR33861/` directory in this
checkout — so no family review, no `PTHR33861-paint.tsv` and no `-entries.csv`. The PAINT
node PTN002140120 could not be inspected, and the seed list could not be compared with the
rows' WITH/FROM column or dated against their 2017-11-03 DATE. The family cross-check
(`family_gene_crosscheck`) has nothing to run against, so there is no
FAMILY_GENE_DISAGREEMENT risk. No Reactome row exists on this gene, and `reactome/` holds
no entry for the three identifiers the Affinage record names.

## 3. Biology — what MEIOC does

### 3.1 Expression

Germ-cell-specific and meiosis-restricted. In mouse, "*Meioc* was exclusively detected in
the fetal ovary and postnatal and adult testes" and is germ-cell specific
[PMID:26742488]. MEIOC protein appears at meiotic initiation and persists through most of
prophase I; critically, "MEIOC is absent in spermatogonia, in post-meiotic spermatids, and
in somatic cells" [PMID:28380054]. In females it "persists through leptotene, zygotene,
pachytene stages of meiotic prophase, and dictyate arrest in the adult" [PMID:28380054].

**Human data** exist for expression only: MEIOC transcript rises in the human fetal ovary
at the time of meiotic initiation — "This correlation was also observed in the human fetal
ovary in which MEIOC expression started at 11 weeks post fertilization" [PMID:26742488] —
and a cross-species adult tissue panel shows the human gene is testis-specific: "we
examined *Meioc* expression in adult tissue panels from human, mouse, rat, and chicken, and
found its expression to be highly testis-specific" [PMID:28380054]. UniProt's TISSUE
SPECIFICITY (`ECO:0000269`) rests on exactly these two observations, so it is correctly
attributed.

### 3.2 Loss of function (mouse)

Null mice of both sexes are infertile: "Homozygous mutant mice grew normally but were
fully infertile and contained barely detectable ovaries and small testes at adulthood"
[PMID:26742488]. Germ cells initiate but do not complete meiotic prophase I; the authors
conclude "these results indicated that *Meioc* is mandatory for MPI completion in both
males and females" [PMID:26742488]. The downstream prophase failures are broad:
discontinuous SYCP3 axes and almost no SYCP1 — "Most *Meioc*−/− spermatocytes were similar
to preleptotene and leptotene stages with partial and discontinuous SYCP3 staining along
the chromosome axes" [PMID:26742488]; persistent recombination foci — "We found that these
foci formed normally but persisted in *Meioc*−/− meiocytes indicating defective DSB repair"
[PMID:26742488]; and a persistent telomere bouquet. The authors themselves place these
downstream of a programme-wide failure rather than of a direct role: the
*Meioc*;*Spo11* double mutant phenocopies *Meioc* alone, and "This indicated that the
meiotic defects in *Meioc*−/− animals do not rely exclusively on DSB repair and reflect a
wider deregulation of the meiotic programme" [PMID:26742488].

### 3.3 The mitotic/meiotic switch — the core claim

The defining phenotype is premature, aberrant exit from prophase I into a metaphase-like
state: "A striking phenotype was observed in both male and female *Meioc*−/− meiocytes with
the occurrence of numerous abnormal metaphase cells" [PMID:26742488]. Soh *et al.*
characterised the same cells: they assemble a disorganised spindle, and "Their chromosomes
do not assemble on a metaphase plate, and are instead scattered throughout the nucleus"
[PMID:28380054]. **Wild-type germ cells are not in metaphase at that stage at all** —
"These features of metaphase are patently absent in wild-type P15 testes" [PMID:28380054].
Mutant prophase cells also mis-express the mitotic cyclin: "in *Meioc*-deficient testes,
testicular germ cells in meiotic prophase aberrantly express CCNA2" [PMID:28380054]. The
model: "We propose that *Meioc* functions continuously throughout meiotic prophase I to
prevent premature exit from prophase I, likely by promoting a meiotic (as opposed to
mitotic) cell cycle program" [PMID:28380054]. Confirmed and extended in oogenesis a decade
later: "MEIOC downregulates CCNA2 protein expression" and "MEIOC increases *Meiosin*
transcript abundance and consequently activates the STRA8-MEIOSIN transcription factor to
promote entry into meiotic S phase" [PMID:41287933].

### 3.4 Mechanism — and the reversal of the 2016 stabilisation model

This is the central curation finding of this review.

**2016 (Abby *et al.*, PMID:26742488)** reported that MEIOC *stabilises* meiotic
transcripts: meiotic mRNAs were less stable in mutant gonads — "degradation rates measured
after actinomycin D treatment confirmed that meiotic mRNAs were less stable, whereas the
stability of *Gapdh* was unchanged in *Meioc* mutants" [PMID:26742488] — and YTHDC2 was
shown to bind *Meiob*, *Spata22*, *Spo11* and *Rad21L*. `GO:0048255` mRNA stabilization on
mouse Meioc (IMP, PMID:26742488) and the human IBA and Compara rows all descend from this.

**2017 (Soh *et al.*, PMID:28380054)** tested the binding premise directly by MEIOC and
YTHDC2 RIP-seq and RIP-qPCR and found the opposite. MEIOC-bound transcripts are
cell-cycle, not meiotic: of the differentially expressed MEIOC/YTHDC2 targets, "all 27 of
these differentially expressed mRNAs were present at higher levels in the absence of MEIOC
(S5 Table), suggesting that MEIOC and YTHDC2 destabilize their target mRNAs"; and
"we found that MEIOC and YTHDC2 bind transcripts that regulate the mitotic cell cycle,
likely resulting in their destabilization". On the 2016 model they are explicit: "We find
no evidence that MEIOC interacts with transcripts of the meiotic chromosomal program, and
thus no reason to believe that it directly stabilizes such transcripts, as recently
proposed by Abby and colleagues [18]" [PMID:28380054].

**2024 (Mikedis lab, PMID:38884383)** re-tested it against the full target set and closed
it: "We conclude that MEIOC-YTHDC2-RBM46 does not directly regulate the stability of
meiosis-associated transcripts"; "MEIOC lowers the abundance of transcripts that it
targets, presumably by promoting their degradation, beginning in mitotic spermatogonia";
and "these data demonstrate that the destabilization by MEIOC of its target mRNAs occurs
via its interaction with both YTHDC2 and RBM46" [PMID:38884383]. The meiotic genes come up
*indirectly*, by destabilisation of the repressors *E2f6* and *Mga*.

So the direction of the activity in the current literature is **destabilisation of mitotic
transcripts**, and the 2016 stabilisation of meiotic transcripts is a downstream
consequence of the programme failing, not an activity of MEIOC. The nine rows that rest on
the older reading are judged accordingly in the review (see §5).

### 3.5 The complex

MEIOC's partner is the YTH-domain RNA helicase YTHDC2, bound RNA-independently through
MEIOC's conserved C-terminal coiled-coil: "we demonstrated that this interaction involved
the conserved coiled-coil domain of MEIOC" [PMID:26742488], and "MEIOC and YTHDC2 were
co-localized in the cytoplasm of MPI spermatocytes" [PMID:26742488]. *Ythdc2* mutants
phenocopy *Meioc* mutants [PMID:29360036]. RBM46 is the third subunit and supplies the
sequence-specific RNA recognition: "MEIOC, a meiosis-specific protein that interacts with
YTHDC2, is also present in endogenous mouse YTHDC2 complexes in both P12 and P21 testis"
[PMID:36001654]. Reconstitution: "co-expression of RBM46, MEIOC and YTHDC2 promoted
degradation of reporter mRNAs" bearing *Lin28a* or *Mga* 3′UTRs [PMID:42217413] — the
abstract does not state which species' proteins were expressed.

**A paper the Affinage record misses** (found by Europe PMC search, 2026-12-28):
PMID:42291182 (*iScience* 2026) dissects the architecture. "MEIOC recruits the RNA helicase
YTHDC2 and the RNA binding protein RBM46 to form a complex, and they function together to
regulate the transition from mitotic program to meiotic program"; "we demonstrated that the
MEIOC fragment of 712–965 aa containing the coiled-coil domain is required for its
interaction with YTHDC2 and RBM46 (Figures 4B and 4C)"; and a new effector — "We did not
find XRN1 in this list, but identified another 5′-3′ exonuclease XRN2" — which MEIOC
co-immunoprecipitates and whose knockdown relieves reporter repression. The authors'
summary: "MEIOC is a core factor in this complex, which recruits RBM46 for target RNA
recognition and YTHDC2 for MEIOC stabilization, RNA recognition and unwinding."
**The constructs are mouse** (the 712–965 numbering is the 965-residue mouse protein; the
human protein is 952 aa), expressed in HEK293T — so this is rodent-protein evidence read
out in a human cell line, not human-protein evidence.

Protein-level interdependence runs both ways: MEIOC is needed for YTHDC2 protein to
accumulate in mouse testis — "the YTHDC2 protein was hardly detected in postnatal and adult
*Meioc*−/− testes, while *Ythdc2* mRNA abundance appeared mildly affected in mutant gonads"
[PMID:26742488] — and conversely "these data suggest that YTHDC2 may promote the stability
of MEIOC protein in early spermatocytes" [PMID:39378093], with PMID:42291182 attributing
that to protection from ubiquitination. This is mutual complex-subunit stabilisation, the
ordinary behaviour of an obligate complex, and is not annotated here as protein
stabilisation by either partner.

### 3.6 Localisation — and a genuine disagreement in the literature

All human rows are `nucleus` and `cytoplasm` and all trace to mouse immunofluorescence.
The two founding papers disagree:

- Abby *et al.*: "immunofluorescence staining localized the protein to the cytoplasmic
  compartment of female and male meiocytes" [PMID:26742488] — exclusively cytoplasmic.
- Soh *et al.*: "Subcellular localization of MEIOC during early to mid-prophase I was
  predominantly cytoplasmic, but by late pachytene a fraction of MEIOC was nuclear"
  [PMID:28380054], and they flag the conflict themselves: "Abby and colleagues reported an
  exclusively cytoplasmic localization, whereas we observed MEIOC attaining nuclear
  localization towards the end of meiotic prophase" [PMID:28380054].

UniProt records both, with the caveat `Note=at late pachytene a fraction is nuclear.`
Everything mechanistic is cytoplasmic: "In early spermatocytes, MEIOC localizes to the
cytoplasm and interacts with the RNA-binding proteins YTHDC2 and RBM46" [PMID:38884383].
**No nuclear activity has ever been assigned to MEIOC**, which is why the PAINT row's
`is_active_in nucleus` qualifier is queried as a defect while the location claim itself is
kept.

**Granules.** Affinage states MEIOC "co-localizes with YTHDC2 in RNA granules in late
spermatocytes". The paper says something narrower and partly the reverse: in control P18
pachytene spermatocytes MEIOC was distributed through the cytoplasm, and the granule
accumulation is a *Ythdc2*-cKO phenotype — "While MEIOC protein was detected throughout the
cytoplasm in *Ythdc2* cKO pachytene spermatocytes, it appeared strongly concentrated in
perinuclear puncta" [PMID:39378093]. In zebrafish, "Meioc colocalized with Piwil1 in
perinuclear germ granules" [PMID:40705004]. **No `NEW` granule row is proposed**: the
wild-type mammalian evidence does not place MEIOC in granules, the one clear granule
observation is in a perturbed genotype, the other is in zebrafish, and there is no human
localisation data at all. `projects/CYTOPLASM.md` permits adding a specific location "on
evidence of its own", and that condition is not met here.

### 3.7 Human relevance

Two human lines, neither of which establishes a human molecular function:

- **Gain of function in human cells.** Human MEIOC overexpression (with BCL2) drives human
  iPSCs into meiotic prophase: "DNMT1 inhibition, retinoic acid receptor activation, and
  overexpression of antiapoptosis (BCL2) and promeiosis (MEIOC, BOLL, or HOXB5) factors can
  rapidly initiate meiosis in male and female hiPSCs", and "We identified HOXB5, BOLL, and
  MEIOC as able to perform this role" [PMID:40815662]. Ectopic expression in a
  non-germ-cell line, so it shows sufficiency in that protocol, not endogenous
  participation — but it is human protein in human cells, and it is the only functional
  read-out on the human gene product.
- **Loss of the complex in patients.** In men with biallelic *YTHDC2* variants and NOA,
  "significantly decreased levels of MEIOC and RBM46, two YTHDC2-interacting proteins
  required for meiotic transcriptome reprogramming, were observed in the patient's testes",
  with CCNA2, CCND1 and WEE1 aberrantly up in meiosis-marker-positive cells
  [PMID:42249589]. This shows human MEIOC protein is present in testis and is part of the
  same YTHDC2-dependent module, and that the mitotic-silencing failure is conserved in
  humans. It is evidence about *YTHDC2*, not about MEIOC's own activity.

No pathogenic *MEIOC* variant has been reported. A Europe PMC search
(`(MEIOC OR "C17orf104") AND (human OR patient OR variant OR azoospermia OR infertility)`,
242 hits, 2026-12-28) returned no human *MEIOC* genetics paper.

## 4. Comparator checks (why there is no `NEW` row)

Two candidate `NEW` rows were worked up and both were dropped on the comparator check that
`CLAUDE.md` requires.

**(a) `GO:0061157` mRNA destabilization.** QuickGO ancestry (`relations=is_a,part_of`,
2026-12-28) confirms `GO:0048255` and `GO:0061157` are **siblings**, both under
`GO:0043487`/`GO:0043488` regulation of mRNA stability; neither is in the other's closure,
so the redundancy bar would not have blocked it. The query returns positives (117,434
exact-term annotations), so a negative is readable. But **none of the four complex
members** carries it or any positive mRNA-decay process term, the only annotation any of them
has in that region of the ontology being human RBM46's `GO:1902373` negative regulation of
mRNA catabolic process, an ARBA prediction that points the other way: human YTHDC2 (Q9H6S0, 41
annotations), mouse Ythdc2 (B2RR83, 51), human RBM46 (Q8TBY0, 32) and mouse Rbm46
(P86049, 26). Mouse Rbm46 in fact carries `GO:0048255` mRNA **stabilization** by IDA (MGI)
from PMID:25397698, a 2015 paper on *Cdx2* mRNA in early mouse embryos.
Curators who read PMID:36001654 — the paper
that established the complex as an mRNA-decay machine — annotated mouse Rbm46 from it to
`GO:0007140` male meiotic nuclear division and `GO:0051728` cell cycle switching, **not** to
a decay term. That is a convention, not a twenty-year oversight, and this review follows
it: the decay mechanism is recorded in `core_functions.description` and in
`suggested_questions`, and the process claim is carried by `GO:0051729`, which is the
germline-specific child of the very term GO used for RBM46.

**(b) `GO:0030674` protein-macromolecule adaptor activity.** Here the comparator check is
*positive*: PATL1 (Q86TB9), a non-catalytic scaffold of the cytoplasmic decapping/5′→3′
decay machinery, carries `GO:0030674` by IBA, and CNOT1 (A5YKK6), the CCR4-NOT scaffold,
carries the parent `GO:0060090` molecular adaptor activity by IDA and IBA. So the
convention would admit MEIOC. The term is live and not on any obsoletion list in
`projects/`. The row was nevertheless **not** asserted, because
`projects/MOLECULAR_ADAPTOR_ACTIVITY.md` sets the bar explicitly: "assert the adaptor
*activity* only where an assay shows the bridging", and warns that "a stable structural
subunit of a complex is not necessarily an adaptor". The bridging assay is missing. What
PMID:42291182 shows is that one MEIOC region (712–965, the coiled-coil) is required for
binding *each* of YTHDC2 and RBM46, and that MEIOC co-IPs XRN2 — not that losing MEIOC
abolishes any partner-to-partner or partner-to-nuclease association. The same paper reports
that the RBM46–YTHDC2 contact depends on **target RNA**, not on MEIOC. A single shared
interface is as consistent with an assembly/stability subunit as with a bridge. So the
adaptor call is recorded as the leading hypothesis in `suggested_questions`, with the
decisive experiment in `suggested_experiments`, and the molecular-function aspect of the
review is left empty — which is the honest state of the human entry.

## 5. Verdict summary (27 rows)

| Terms | Rows | Action |
|---|---:|---|
| `GO:0051729` germline cell cycle switching (IEA+ISS) | 2 | ACCEPT (core) |
| `GO:0007141` male meiosis I (IBA+IEA) | 2 | ACCEPT (core) |
| `GO:0007144` female meiosis I (IBA+IEA) | 2 | ACCEPT (core) |
| `GO:0005634` nucleus (IBA+IEA+ISS×2) | 4 | KEEP_AS_NON_CORE |
| `GO:0005737` cytoplasm (IBA+IEA+ISS×2) | 4 | KEEP_AS_NON_CORE |
| `GO:0048599` oocyte development (IEA+ISS) | 2 | KEEP_AS_NON_CORE |
| `GO:0007283` spermatogenesis (IEA) | 1 | KEEP_AS_NON_CORE |
| `GO:0051321` meiotic cell cycle (IEA, InterPro) | 1 | TOO_GENERAL |
| `GO:0048255` mRNA stabilization (IBA+IEA) | 2 | MARK_AS_OVER_ANNOTATED |
| `GO:0070192` chromosome organization in meiotic cell cycle (IEA+ISS) | 2 | MARK_AS_OVER_ANNOTATED |
| `GO:0007286` spermatid development (IEA+ISS) | 2 | MARK_AS_OVER_ANNOTATED |
| `GO:0006302` double-strand break repair (IEA) | 1 | MARK_AS_OVER_ANNOTATED |
| `GO:0007130` synaptonemal complex assembly (IEA) | 1 | MARK_AS_OVER_ANNOTATED |
| `GO:0051310` metaphase chromosome alignment (IEA) | 1 | MARK_AS_OVER_ANNOTATED |

Total 27. The nine over-annotated rows share one shape: a mouse loss-of-function arrest
read as participation in the processes that fail downstream of it, in a protein that is
predominantly cytoplasmic, has no catalytic or nucleic-acid-binding domain, and acts on mRNA
abundance.
`GO:0051310` additionally inverts the sign — MEIOC *prevents* the metaphase-like state, and
in its absence the chromosomes explicitly fail to align.

Two distinctions worth stating because they look inconsistent and are not:

- `GO:0048599` oocyte development is kept while `GO:0007286` spermatid development is not.
  MEIOC protein is present in female germ cells from meiotic entry "through to dictyate
  arrest in the adult" [PMID:28380054], so it is present in developing oocytes; it is
  explicitly "absent ... in post-meiotic spermatids" [PMID:28380054], so it cannot take part
  in their development.
- `GO:0007283` spermatogenesis is kept while its descendant `GO:0007286` is not. The parent
  names the whole programme, which runs through the spermatocyte stages where MEIOC is
  present and acting; the child names a stage it never reaches.

## 6. Open questions / curation gaps

- Does MEIOC hold the complex together, or is it a stability subunit? See §4(b). Nothing in
  GOA records a molecular function for MEIOC in any species.
- Mouse Meioc (A2AG06) has no molecular-function annotation beyond bare `GO:0005515`, even
  though PMID:26742488 and PMID:42291182 map the coiled-coil interaction surface. A
  curation gap on the donor entry, recorded here rather than asserted on the human one.
- The `GO:0048255` row on mouse Meioc has not been revisited since 2016 although the
  direction has been reversed twice in the literature. Filed as a source defect.
- Which compartment the human protein occupies is unknown: there is no human localisation
  experiment at all, and the two mouse papers disagree about the nuclear pool.
- Whether XRN2 (PMID:42291182) or XRN1 is the nuclease recruited in germ cells is
  unresolved. PMID:36001654's introduction states that YTHDC2 associates with XRN1, citing
  earlier work rather than reporting it; PMID:42291182 found no XRN1 in its MEIOC
  immunoprecipitate. Both nuclease assignments rest on overexpression or testis co-IP.
- The human isoforms 3 and 4 lack the C-terminal coiled-coil region (§1) and would be
  predicted not to assemble the complex; untested.

## 7. Tool/environment notes

- QuickGO was the source for every ancestry and annotation-count statement above
  (`ontology/go/terms/{id}/ancestors?relations=is_a,part_of`, and
  `annotation/search?geneProductId=...`), per the batch instruction to prefer QuickGO to
  OLS. Annotation counts given here are **exact-term**, not descendant-inclusive, and are
  per gene product, not paginated beyond the first 200-row page (none of the four
  comparators exceeds one page).
- `rest.uniprot.org`, `current.geneontology.org`, `data.pantherdb.org`, `reactome.org` and
  `semanticsql.berkeleybop.io` are blocked here; nothing was routed around them.
- Obsoletion of every authored term (`GO:0051729`, `GO:0007141`, `GO:0007144`,
  `GO:0030674` as a considered-and-dropped candidate, `GO:0061157` likewise,
  `GO:1990904` as a proposed parent) was checked live in QuickGO on 2026-12-28, not against
  the stale `cache/go/terms.csv`.
