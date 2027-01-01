# SHOX2 (human, UniProtKB:O60902) — review notes

Working notes for the GO annotation review. Provenance is given inline as
`[source: PMID:nnnnnnn "<verbatim>"]`. Everything quoted here is also quoted, verbatim, in
`SHOX2-ai-review.yaml`.

## 1. The entry and the gene

- `SHOX2-uniprot.txt`, entry version 209 (04-NOV-2026), sequence version 4. The displayed
  isoform O60902-1 is **331 AA, 34,953 Da** (read off the entry's own `SQ` line, not from a
  paper). PANTHER family `PTHR46255` "SHORT STATURE HOMEOBOX" (the official name, read from
  `interpro/panther/panther.obo`), subfamily `PTHR46255:SF1`.
- Architecture: a homeobox DNA-binding domain at **140..199**
  (`DNA_BIND        140..199`, PROSITE-ProRule:PRU00108), a MobiDB-lite disordered region at
  27..140 with two basic-and-acidic compositional biases, and a 14-residue **OAR motif at
  313..326** (PRU00138). `SIMILARITY: Belongs to the paired homeobox family. Bicoid
  subfamily.`
- Three isoforms. **The numbering trap matters for this gene.** Mapping RefSeq to UniProt
  from the entry's own `DR RefSeq` lines:
  - O60902-1 = NM_006884.3 / NP_006875.2 = the paper's "SHOX2a", 331 aa (displayed).
  - O60902-2 = NM_001163678.2 = 319 aa (VSP_002288 deletes 235..246); UniProt's synonyms for
    it are `SHOX2B, SHOTB, OG12XB`. This is the **MANE-Select** transcript.
  - O60902-3 = NM_003030.4 / NP_003021.3 = 355 aa (VSP_024427 inserts 24 residues after
    Glu115, from the primate-specific exon 2); the arrhythmia literature calls *this* one
    "isoform b"/"SHOX2b".
  So "SHOX2b" means O60902-2 in UniProt and O60902-3 in the clinical papers. I checked every
  variant position against the real sequence rather than trusting the paper's label:
  - PMID:30443179 and PMID:27138930 and PMID:31354791 number on **O60902-3** (they state
    NM_003030 explicitly). p.R194X -> Arg170 of O60902-1; p.H283Q -> His259; p.A293= ->
    Ala269; p.L130F and p.L129= fall inside the 24-residue insertion and have no counterpart
    in O60902-1. p.P33R, p.G77D and p.G81E are below the insertion and keep their numbers.
  - PMID:24421874 numbers on **O60902-1** ("The full-length cDNA of SHOX2a (NM_006884.3)"):
    Leu155 and Gln234 are genuinely Leu and Gln in the displayed sequence.
  A reader who applies one paper's numbering to the other's isoform gets the wrong residue,
  which is why this review records the isoform with every residue it names.
- `MISCELLANEOUS: [Isoform 1]: May be produced at very low levels due to a premature stop
  codon in the mRNA, leading to nonsense-mediated mRNA decay.` — the *displayed* isoform is
  flagged as an NMD target, while MANE-Select is isoform 2. Noted, not acted on.

## 2. Starting point: what GOA holds

`SHOX2-goa.tsv` has **30 data rows** over **21 unique terms** (21 BP rows, 6 MF, 3 CC).
Counted in the file itself (`grep -c`), by reference:

| Class | Reference | Rows |
|---|---|---|
| IBA, PAINT node PTN002921883 | GO_REF:0000033 | 4 |
| IEA, InterPro2GO | GO_REF:0000002 | 3 |
| IEA, UniProt keyword/subcellular | GO_REF:0000044 | 1 |
| IEA, Ensembl Compara from mouse Shox2 | GO_REF:0000107 | 11 |
| ISS, BHF-UCL from mouse Shox2 | GO_REF:0000024 | 7 |
| ISA, TFClass 3.1.3 (NTNU_SB) | GO_REF:0000113 | 2 |
| TAS, PINC | PMID:9482898 | 2 |

4 + 3 + 1 + 11 + 7 + 2 + 2 = 30. QuickGO (2026-12-25) returns the same 30 rows for
UniProtKB:O60902, so the file is current. **No row carries a positive experimental code**:
the evidence-code tally is IEA 15, ISS 7, IBA 4, ISA 2, TAS 2.

The Ensembl Compara block and the BHF-UCL ISS block both transfer from the *same* donor,
mouse Shox2 `UniProtKB:P70390`, and they overlap on **six** terms (GO:0000122, GO:0003163,
GO:0003172, GO:0003213, GO:0060920, GO:0060931). Ensembl adds five the ISS block does not
have (GO:0043565, GO:0048743, GO:0050772, GO:0060415, GO:2000172) and the ISS block adds one
Ensembl does not (GO:0002027): 6 + 5 = 11 and 6 + 1 = 7. These are **not** byte-identical
duplicates — different evidence code, assigner and date — so following the batch-3 ruling
they are read as one transfer per donor annotation per pipeline, and **no
DUPLICATE_ASSERTION defect is filed**. The review collapses each pair into one verdict and
says so on both rows.

## 3. Ancestry (QuickGO, `relations=is_a,part_of`, 2026-12-25)

Fetched, not assumed. Among the 21 asserted terms the only ancestor/descendant pairs are:

- GO:0003677 DNA binding ⊃ GO:0043565 sequence-specific DNA binding ⊃ GO:1990837
  sequence-specific double-stranded DNA binding
- GO:0006355 regulation of DNA-templated transcription ⊃ {GO:0006357, GO:0000122, GO:0000981}
- GO:0006357 regulation of transcription by RNA polymerase II ⊃ {GO:0000122, GO:0000981}
  (GO:0000981 sits under both BP terms by `part_of`, which is why a molecular-function term
  appears in a process term's descendant list)
- GO:0003163 sinoatrial node development ⊃ GO:0060931 sinoatrial node cell development
- GO:0060920 cardiac pacemaker cell differentiation ⊃ GO:0060931 sinoatrial node cell
  development

GO:0000785 chromatin is **not** under GO:0005634 nucleus: its is_a/part_of closure runs
through GO:0005694 chromosome and GO:0005622 intracellular anatomical structure. The two CC
claims are therefore independent and both are kept.

Terms checked and found non-obsolete in QuickGO (isObsolete field, 2026-12-25): all 21
asserted terms, plus GO:0061629, GO:0140297, GO:0005667, GO:0000978, GO:0001227, GO:0001228,
GO:0045944, GO:0003170 and GO:0003209. GO:0061629, the only term this review authors, was also
checked against the repository's own drop lists: it appears in no `projects/*OBSOLETION*` page
and not in `projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/target_terms.tsv`, the only
`target_terms.tsv` in the tree.

## 4. The human-protein evidence that GOA does not have

This is the substance of the review. Four independent human-protein lines exist and none of
them is in GOA.

**(a) Direct DNA binding by the human protein, in vitro.** PMID:20858598 (Puskaric et al.,
Hum Mol Genet 2010; cached with full text) narrowed the Shox2-responsive element of the
*BMP4* promoter to a 34 bp motif and showed in EMSA that
[source: PMID:20858598 "Electrophoretic mobility shift assay (EMSA) competitive experiments showed that a SHOX2–GST fusion protein could bind to this 34 bp BMP4-sequence motif with high affinity and was competed away by an excess of the unlabeled BMP4 oligonucleotide"], with the
specificity control [source: PMID:20858598 "A non-specific random oligonucleotide sequence did not affect the binding of the SHOX2–GST to the BMP4 oligonucleotide."]. The probe is a
double-stranded oligonucleotide, so this is GO:1990837 by assay. Caveat recorded honestly:
the Methods say only "purified, bacterially expressed recombinant GST–SHOX2 protein" and do
**not** state the construct's species; the paper writes the human form in capitals
throughout (SHOX2, SHOX2a, hBMP4) and its reporter work explicitly used a human plasmid
[source: PMID:20858598 "Co-transfections of the different Bmp4 reporter-constructs together with the expression plasmids for either human or X. tropicalis Shox2 led to an approximately 3-fold upregulation in luciferase activity"].

**(b) Chromatin occupancy in human cells.** Three papers, three loci, three groups.
- *BMP4*, HEK-293: [source: PMID:20858598 "An anti-FLAG antibody was used to immunoprecipitate chromatin from HEK-293 cells transiently co-transfected with the FLAG-tagged SHOX2a expression plasmid and the hBMP4 2013-Luc reporter-construct containing the putative SHOX2-binding site of the BMP4 promoter"], with [source: PMID:20858598 "We obtained PCR products in the sample that was immunoprecipitated with the anti-FLAG antibody as well as in the input DNA, whereas the negative controls (no antibody control, transfections with empty vectors) failed to yield a product"]. **Caveat: the immunoprecipitated template is the transfected
  reporter plasmid, not the endogenous BMP4 locus.**
- *WASF3*, breast carcinoma: [source: PMID:34465361 "we carried out ChIP assays which demonstrated the specific occupancy of SHOX2 at the WASF3 promoter-binding sites in breast cancer cells"]. This one is the endogenous locus and, in MDA-MB-231, endogenous SHOX2 recovered
  with an anti-SHOX2 antibody.
- *NPHP4*, prostate carcinoma: [source: PMID:37664594 "The ChIP assay provided further confirmation that SHOX2 was present in the promoter region of NPHP4"], with the binding site shown to be
  required: [source: PMID:37664594 "The results showed that SHOX2 substantially enhanced the activity of the wild-type promoter, while it had no impact on the activity of the mutant promoters"].

**(c) Transactivation and repression by the human protein.** Activation: *BMP4* and *ISL1*
in HEK-293 [source: PMID:30443179 "Consistent with its role as a transcription factor, wild-type SHOX2 activated the promoter of its target gene BMP4, while the R194X-mutant SHOX2 failed to activate its target molecule."], quantified as [source: PMID:30443179 "the wild-type and R194X-mutant SHOX2 proteins activated the BMP4 promoter by ~16 folds and ~1 fold, respectively"];
confirmed independently in HEK293 [source: PMID:27138930 "We could show that SHOX2 harboring the p.G81E mutation has still transactivational activity similar to wild type, while the p.H283Q mutant severely affects the transactivational activity and was not able to activate its targets"] and HEK293T [source: PMID:31354791 "we found that both novel identified missense variants p.P33R and p.G77D were unable to activate the BMP4 promoter compared with wild-type SHOX2"];
and on *NPPB* in U2OS [source: PMID:24421874 "SHOX2 was able to activate NPPB expression to an even greater degree than that observed for SHOX"] with [source: PMID:24421874 "Both SHOX2 mutants failed to activate the NPPB promoter"].
Repression: the one direct statement about the **human** protein is [source: PMID:21454626 "We first showed that human SHOX and SHOX2 and mouse Shox2 possess similar transcriptional repressive activities in cell cultures, particularly the repressive effects on the Nkx2.5 promoter activity."] — cached abstract only (`full_text_available: false` checked in the file, not
assumed), so the cell type and construct cannot be read here.
So SHOX2 is a **dual-function** regulator in human assays, which is why the unsigned parent
GO:0006357 is accepted rather than called too general even though the signed child
GO:0000122 is asserted: the opposite child, GO:0045944, is not on the entry at all.

**(d) Partner binding.** Human transcription factors, by two methods in two papers:
[source: PMID:24421874 "Co-immunoprecipitation in HEK293 cells clearly demonstrated that SHOX2 interacts with both SOX5 and SOX6"] and [source: PMID:24421874 "using yeast two-hybrid assays and co-immunoprecipitation we have characterized the domains implicated in the dimerization of SHOX2 and its interaction with SHOX, SOX5 and SOX6"]; and with STAT3 [source: PMID:34465361 "The binding of SHOX2 to STAT3 was determined by IP assays in SHOX2 overexpressing T47D cells."]
plus co-occupancy [source: PMID:34465361 "the STAT3 re-ChIP assay with anti-SHOX2 immunoprecipitates led to the precipitation of the WASF3 promoter DNA fragment"]. Every named partner is itself
an RNA polymerase II sequence-specific DNA-binding transcription factor: STAT3
(UniProtKB:P40763) carries GO:0000981 by IDA and IMP, SOX5 (UniProtKB:P35711) and SOX6
(UniProtKB:P35712) by IBA and ISA, SHOX (UniProtKB:O15266) by IBA, IEA and ISA (QuickGO,
exact-term query, 2026-12-25). Accessions verified at the EBI proteins API, not guessed.
**This is the one NEW row in the review: GO:0061629.**

Human tissue context, for completeness: [source: PMID:24421874 "Immunohistochemistry of human fetal growth plates demonstrated that SHOX2 is coexpressed with SOX5, SOX6, SOX9 and SHOX."] and
[source: PMID:27138930 "Expression analysis revealed significantly reduced SHOX2 transcripts in AF patients compared to the control group"].

Human genetics, which is what makes the cardiac rows more than a rodent transfer:
[source: PMID:30443179 "all the mutation carriers in this family had severely reduced heart rates (sinus bradycardia) and significantly prolonged PR interval as well as RR and QRS lengths prior to AF occurrence"].

## 5. The donor: mouse Shox2 (UniProtKB:P70390)

QuickGO (2026-12-25) returns **42 annotation rows** for P70390 (39 distinct
term/code/reference/assigner combinations). Every one of the 11 Ensembl Compara terms and
every one of the 7 BHF-UCL ISS terms is carried by the donor:

| Term | Donor evidence | Donor reference | assignedBy |
|---|---|---|---|
| GO:0000122 | IMP | PMID:21640717 | BHF-UCL |
| GO:0003163 | IMP | PMID:19166829 | BHF-UCL |
| GO:0003172 | IMP | PMID:19166829 | BHF-UCL |
| GO:0003213 | IMP | PMID:19166829 | BHF-UCL |
| GO:0060920 | IMP | PMID:19166829 | BHF-UCL |
| GO:0060931 | IMP | PMID:21640717 | BHF-UCL |
| GO:0002027 | IMP (acts_upstream_of) | PMID:19166829 | BHF-UCL |
| GO:0043565 | **IDA** | PMID:23332764 | NTNU_SB |
| GO:0048743 | IMP | PMID:21156168 | BHF-UCL |
| GO:0050772 | IMP | PMID:21156168 | BHF-UCL |
| GO:0060415 | IMP | PMID:21156168 | BHF-UCL |
| GO:2000172 | IMP | PMID:21156168 | BHF-UCL |

The assigner was read from QuickGO's `assignedBy` field on each row, not inferred: the
cardiac and limb rows are **BHF-UCL**, not MGI, and `just export-source-defects` routes by
`resource`, so getting this wrong would file against the wrong database. MGI's own rows on
the donor are a separate, mostly `acts_upstream_of_or_within` set (GO:0001649, GO:0002053,
GO:0002062, GO:0002063, GO:0003170, GO:0003209, GO:0030326, GO:0032330, GO:0035115,
GO:0045880, GO:0048557, GO:0048598, GO:0060272, GO:0060351).

**Consequence for ISS vs ISO.** The donor *does* carry each transferred term, so ISO
(ECO:0000266) would also fit every BHF-UCL row. The review keeps ISS and says so on each
row: ISS (ECO:0000250) records a curator's inference from a similar protein's experimental
data, which is what BHF-UCL asserted, and recoding a sound row is a curation nicety, not a
defect. (The settled convention cuts the other way too — where a donor does *not* carry the
term, ISS is still correct — and batch 6's ruling is that a reviewer must check which case
applies before writing either sentence. Here it is the first case.)

**Donor evidence, read.** GO:0000122 on the donor rests on a mouse in vivo result
[source: PMID:21640717 "tissue specific ectopic expression of Shox2 in the developing mouse heart downregulates the expression of Nkx2.5 and causes cardiac malformations"] and on a reporter
experiment [source: PMID:19166829 "The reporter gene expression assays clearly demonstrated a concentration-dependent repression of the Nkx2-5 promoter activity by Shox2 in both types of cells"]. **Species precision:** that reporter assay used a mouse myc-Shox2 construct and a
mouse Nkx2-5 promoter in *rat* host cells (neonatal rat cardiomyocytes and H9c2 rat
cardiogenic cells). It is rodent, not human, and this review never presents it as human.

GO:0043565 on the donor is an **IDA** from PMID:23332764 (Jolma et al., "DNA-binding
specificities of human transcription factors", Cell 2013), assigned by NTNU_SB. The title
names human factors but the resulting GO row sits on the mouse entry; the cached record is
abstract-only and does not mention SHOX2 or Shox2, so nothing is quoted from it here and the
row is used only as donor provenance read from QuickGO.

## 6. The IBA rows and the PAINT node

Four IBA rows, all from `PANTHER:PTN002921883`, with `UniProtKB:O15266` (human SHOX, verified
at the EBI proteins API: SHOX_HUMAN, 292 aa) as the only non-PANTHER seed, except
GO:0006357, which also names `MGI:MGI:1201673`. That id resolves through NCBI eutils
(`esearch` on db=gene, then `esummary`) to **GeneID 20429, mouse Shox2** — the gene's own
one-to-one orthologue — not guessed from the numbering.

**The tree could not be read.** `data.pantherdb.org` is blocked in this environment, so
`just phylo` cannot run and there is no `SHOX2-phylo.yaml`. There is also **no offline
substitute for this family**: `interpro/panther/PTHR46255/` does not exist, so there is
neither a `PTHR46255-paint.tsv` PAINT extract nor a `PTHR46255-entries.csv`, and
`PTHR46255` appears in the repository only in `interpro/panther/panther.obo`. Nothing is
asserted here about where the IBD node sits. That is stated plainly on each IBA row, and the
`missing_tree_evidence` warning is not triggered because no IBA row is overruled.

**Family cross-check.** `interpro/panther/PTHR46255/` has no family review, so
`family_gene_crosscheck` has nothing to compare and `FAMILY_GENE_DISAGREEMENT` cannot fire.
No term is REMOVEd by this review in any case.

**Seed grounding, checked including descendants.** Human SHOX (O15266) carries, per QuickGO
(2026-12-25): GO:1990837 by **IDA** (PMID:28473536, ARUK-UCL) — so the GO:1990837 IBA has
experimental grounding on its seed; GO:0005634 by **EXP** three times (PMID:11751690,
PMID:15173249, PMID:15173321, UniProt) and GO:0005654 by IDA (HPA) — so the nucleus IBA
does too; GO:0043565 by IDA and IMP and GO:0045944 by IMP (all PMID:11751690, NTNU_SB).
For GO:0000981 the seed carries only IBA, IEA and ISA — but it carries **GO:0001228
DNA-binding transcription activator activity, RNA polymerase II-specific**, a QuickGO
is_a descendant of GO:0000981, by **IDA and IMP** from PMID:11751690. So the claim "the seed
has no experimental support for this term" would have been false, and it is not made.

## 7. The two TAS rows

Both come from PMID:9482898 (Blaschke et al., PNAS 1998), the paper that cloned human SHOT.
Cached abstract only (checked: `full_text_available: false`). What the paper actually
reports: the cloning and two isoforms [source: PMID:9482898 "Two different isoforms were isolated, SHOTa and SHOTb, which have identical homeodomains and share a C-terminal 14-amino acid residue motif characteristic for craniofacially expressed homeodomain proteins."], mapping to
3q25-q26, and an expression survey **of the mouse orthologue** [source: PMID:9482898 "In situ hybridization of the mouse equivalent, OG-12, on sections from staged mouse embryos detected highly restricted transcripts in the developing sinus venosus (aorta), female genitalia, diencephalon, mes- and myelencephalon, nasal capsula, palate, eyelid, and in the limbs."].

There is **no functional assay of SHOT/SHOX2 in this paper at all**. The author statement
that licenses the two rows is the title's own claim that the gene is "implicated in
craniofacial, brain, heart, and limb development", and the inference behind it is expression
of the *mouse* gene. A TAS needs only an author statement, so neither row is defective and
neither is faulted here; but both are expression-derived claims about the human gene from
mouse in situ data, and that is said on each row. Both are independently vindicated by later
rodent genetics (stylopod loss, PMID:17481601; cerebellar and facial-motor-nucleus
phenotypes, PMID:25528224 and PMID:26156498; mechanoreceptor specification, PMID:22103411),
which is why they are kept as non-core rather than questioned.

Neither TAS term has an asserted is_a/part_of descendant on this entry (section 3), so
neither is TOO_GENERAL; a true but unspecific term with no asserted descendant is
KEEP_AS_NON_CORE.

## 8. The four limb rows from one mouse paper

GO:0048743, GO:0050772, GO:0060415 and GO:2000172 all trace to one study, PMID:21156168
(Vickerman, Neufeld & Cobb, Dev Biol 2011), through BHF-UCL IMP rows on the donor and then
Ensembl Compara. The paper reports [source: PMID:21156168 "We report here an axonal migration defect in Shox2 mutants resulting in a profound innervation deficiency of the dorsal forelimb, including the complete absence of the radial and axillary nerves."] and concludes
[source: PMID:21156168 "These data demonstrate that Shox2 is required for normal skeletal, neural and muscular development in the forelimb at a similar early developmental stage in each tissue."].

The obvious criticism is that Shox2's established site of action in the limb is the proximal
mesenchyme, so the nerve and muscle phenotypes could be downstream of the missing humerus
rather than participation. Three things hold that criticism back from a verdict:
the authors explicitly report the three tissue defects at a *similar early stage* rather than
as a cascade; three of the four terms are "regulation of" classes, which GO does assign to a
non-cell-autonomous source of a cue; and the cached record is abstract-only, so cell
autonomy cannot be judged here and CLAUDE.md forbids overruling an experimental curation on
that basis. All four are therefore KEEP_AS_NON_CORE with the limitation stated, and the
question goes to `suggested_questions` rather than becoming a defect. GO:0060415 muscle
tissue morphogenesis is the weakest of the four, because it is not a regulation class and so
asserts participation outright; it is the one flagged in the question.

## 9. Defects recorded

1. **UNIPROT, `CC:FUNCTION`, OUTDATED_STATEMENT.** The entry still says `May be a growth
   regulator and have a role in specifying neural systems involved in processing
   somatosensory information, as well as in face and body structure formation.` — hedged
   1998-vintage text that predates every direct target. SHOX2 is now an established
   sequence-specific RNA polymerase II transcription factor with six named direct targets in
   human assays (BMP4, ISL1, NPPB, ACAN via the SOX trio, WASF3, NPHP4), identified partners
   and a defined pacemaker role. Filed as a CHECK, PROBABLE.
2. **UNIPROT, `CC:ALTERNATIVE PRODUCTS`, MISSING_STATEMENT.** The entry gives isoform
   synonyms for isoforms 1 and 2 but none for isoform 3, while the arrhythmia literature
   calls isoform 3 (NM_003030.4) "isoform b"/"SHOX2b" and numbers p.R194X and p.H283Q on it —
   colliding with UniProt's own `SHOX2B` synonym for isoform 2. A CAUTION or a synonym on
   isoform 3 would stop readers applying the wrong numbering. ADD, PROBABLE.
3. **AFFINAGE, `dated_findings`, WRONG_STATEMENT.** The PMID:21454626 row reads `Human SHOX
   and mouse Shox2 are functionally redundant for SAN formation and pacemaking: both possess
   similar transcriptional repressive activity on the Nkx2.5 promoter in cell cultures.` The
   paper's own abstract says human SHOX **and SHOX2** and mouse Shox2. Dropping SHOX2 from
   that list removes the single clearest statement of repressive activity by the human SHOX2
   protein — the most load-bearing human claim in the whole record. CHECK, CONFIRMED.
4. **AFFINAGE, `dated_findings`, WRONG_STATEMENT (years).** Two rows are dated 2014 for
   papers published in 2015: PMID:26138475 (Development 2015) and PMID:25528224 (Dev Biol
   2015); both years read off the cached records. CHECK, CONFIRMED.

Not filed as defects, deliberately: the overlap between the Ensembl Compara and BHF-UCL ISS
blocks (section 2); the TAS rows (section 7); the limb rows (section 8); Affinage's
`molecular_activity` grounding stopping at GO:0140110 and GO:0003677 when GO:0000981 and
GO:1990837 are established, and its four Reactome ids being top-level superpathways
(R-HSA-74160, R-HSA-1266738 and R-HSA-162582 are cached locally and are "Gene expression
(Transcription)", "Developmental Biology" and "Signal Transduction"; R-HSA-1643685 is not in
`reactome/`) — both of these are recorded in the Affinage `reference_review` prose instead,
because neither asserts anything false. **No Reactome row exists on this gene in GOA**, so
there is no Reactome annotation to judge against the local cache.

## 10. Curation gaps (notes, not knowledge gaps)

A curation gap is not a knowledge gap, so these live here and in `suggested_questions`:

- **Six human experimental annotations are missing from O60902.** Every term in section 4
  could carry an IDA, IMP or IPI row on the human entry today. Batch policy forbids adding a
  duplicate NEW row for a term GOA already holds under a non-experimental code, so the human
  evidence is attached to the existing rows instead; only GO:0061629, which GOA does not
  hold at all, becomes a NEW row.
- **GO:0000978 RNA polymerase II cis-regulatory region sequence-specific DNA binding** is
  exactly what the three ChIP experiments show, and it is absent from the entry. It is not
  proposed, because QuickGO puts it among the is_a descendants of GO:1990837 and GO:0043565,
  both of which the gene carries, and CLAUDE.md's bar on a NEW term that is an ancestor or
  descendant of one the gene already holds is flat.
- **GO:0045944 positive regulation of transcription by RNA polymerase II** is absent while
  GO:0000122 is present, which makes the record look like a pure repressor. Same bar:
  GO:0045944 is a descendant of GO:0006357, which the gene carries.
- **GO:0001227 / GO:0001228** (repressor and activator activity, Pol II-specific) are both
  absent; both are descendants of GO:0000981. Same bar. Note that the IBA seed SHOX carries
  GO:0001228 by IDA, so the family's activator arm is curated on the paralogue and not here.
- **GO:0005667 transcription regulator complex** is defensible from the ChIP/re-ChIP result
  but rests on one paper and on overexpressed FLAG-SHOX2 in T47D; raised as a question
  rather than asserted.
- Mouse Shox2's palate, limb and temporomandibular-joint roles (PMID:16141225,
  PMID:17481601, PMID:18514492, PMID:23038774, PMID:27287812, PMID:31649032) reach the human
  entry only through GO:0001501 skeletal system development. No craniofacial NEW row is
  proposed: these are pleiotropic developmental outcomes of one transcription factor
  activity, which is precisely what CLAUDE.md tells a reviewer not to manufacture.

## 11. Comparator check (for the one NEW term)

GO:0061629 is a binding term rather than a process term, so the participation test does not
bite, but the comparator query was run anyway and — importantly — **it returns positives**,
so its negatives would be readable. QuickGO, descendant-inclusive on the term, 2026-12-25:
NKX2-5 (UniProtKB:P52952) returns 2 annotations and TBX5 (UniProtKB:Q99593) returns 1, in
both cases GO:0061629 by IPI from BHF-UCL; SOX9 (UniProtKB:P48436) returns 1, GO:0043425
bHLH transcription factor binding by IEA; SOX6 (UniProtKB:P35712) and SHOX (UniProtKB:O15266)
return 0. Queried for the **exact** term instead, NKX2-5 and TBX5 both return 0 — they carry
the Pol II-specific child, not the parent. So the convention in this cohort is to use
GO:0061629 and not GO:0140297, and that is the term proposed. Counts above are
descendant-inclusive unless the row says "exact".

## 12. Verdict summary

Thirty rows, counted by aspect against the GOA file: 6 MF, 3 CC, 21 BP.

- **ACCEPT — 10 rows.** MF 4: GO:0000981 three times (IBA, InterPro IEA, TFClass ISA) and
  GO:1990837 once (IBA). CC 3: GO:0005634 twice (IBA, UniProt IEA) and GO:0000785 once
  (ISA). BP 3: GO:0006357 once (IBA) and GO:0000122 twice (Ensembl IEA, BHF-UCL ISS).
- **TOO_GENERAL — 3 rows**, all molecular-function or regulation parents with an asserted,
  accepted is_a descendant: GO:0003677 (InterPro IEA), GO:0043565 (Ensembl IEA) and
  GO:0006355 (InterPro IEA).
- **KEEP_AS_NON_CORE — 17 rows.** Ten cardiac-development rows, being the five terms
  GO:0003163, GO:0003172, GO:0003213, GO:0060920 and GO:0060931 in both their Ensembl
  Compara and BHF-UCL ISS copies; GO:0002027 regulation of heart rate (ISS, one copy only);
  the four limb rows GO:0048743, GO:0050772, GO:0060415 and GO:2000172 (Ensembl only); and
  the two TAS rows GO:0001501 and GO:0007399.
- 4 + 2 = 6 MF, 3 + 0 = 3 CC, 3 + 1 + 17 = 21 BP; 10 + 3 + 17 = 30.
- **NEW — 1 row**, a term GOA does not hold under any code: GO:0061629 RNA polymerase
  II-specific DNA-binding transcription factor binding, IPI, from human co-immunoprecipitation
  with STAT3, SOX5, SOX6 and SHOX.
- **REMOVE, MODIFY, MARK_AS_OVER_ANNOTATED, UNDECIDED: none.** Nothing GOA asserts about this
  gene is false. The record's defect is that it is entirely non-experimental while four
  independent lines of human-protein evidence exist, and that is what the review fixes.
