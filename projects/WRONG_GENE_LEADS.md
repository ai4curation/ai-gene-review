---
title: "Wrong-Gene Leads"
maturity: IN_PROGRESS
tags: [PIPELINE]
species: [human, ECOLI, ARATH, DICDI, DROME, mouse, SCHPO, rat, DANRE, ORYSJ, BACSU, IXOSC]
genes: [CSGALNACT1, ARHGDIB, traB, PAPSS1, FLNC, SOCS3, NLRP3, AURKC, POFUT1, tagC, AHK2, GLN2, SYP121, BEH2, CYP71A12, statA, PARD6B, DLG3, GNAQ, JAK1, PPP3CA, AP2M1, Rbpj, EloC, Med, Septin1, Septin2, Septin4, ADAM17, ALDOB, spz, rl, ttv__Q9V730, rad21, ABCB7, ABL1, ACVR2A, CACNB2, CHRNB1, CDK1, BDKRB1, CHD4, CDK16, CAMK2A, BAX, COQ8B, CHRNB4, CNGA1, CNGB1, CNGB3, COL1A2, EZH2, CUL1, Dusp21, ALDOA, JAK2, SRPRB, ARATH/AGO1, ARR5, CCA1, ERS1, FRK1, HSP17.7, HSP17.6A, MLO2, MYB34, RGA, tbx5a, CycA__P14785, GstO1, GstO2, Prx4, RfC4, MADS3, RXRA, IP6K1, BRCC3, PAK1, PPP3R1, ARRB2, BMP4, GSK3B, HIF1A, Ccnt1, RAC1, TNFAIP3, ROCK2, ACTN1, ARID5A, ARID5B, ATG16L2, SNAI1, ASF1B, CDC42BPB, ACTN2, ADCY6, ARRB1, APOE, ANK2, ATP10B, ATP2A2, CYTLG, ARF5, ARATH/CRY2, IAA12, divIVA]
index_group: CROSS_CUTTING
---

# Wrong-Gene Leads

**Bottom line:** UniProt lists the papers it used for each entry. When a GOA row with
experimental or author-statement evidence cites a paper that the annotated protein's
own entry does not cite, but another reviewed entry in the same species does, the
paper may have studied that other protein. A sweep of every gene folder in this
repository finds 9,963 such rows in 2,640 genes. After scoring, 473 rows in 233 genes
rank in the top tier. These are leads for review, not verdicts: a quick look at the
top tier finds a mix of plausible wrong-gene annotations and papers that legitimately
studied several related genes.

This is the reference-level counterpart of the
[function requirement rules](FUNCTION_REQUIREMENT_RULES.md): those ask whether a
protein *can* do what it is annotated with, this asks whether the cited paper was
*about* that protein. It follows
[issue #5727](https://github.com/ai4curation/ai-gene-review/issues/5727).

## Motivating cases

- **human/CSGALNACT1.** Ten rows cite PMID:11514575, which cloned the 802-residue
  chromosome-15 chondroitin synthase CHSY1 (Q86X52). CSGALNACT1 is 532 residues and
  was cloned a year later. Only CHSY1's UniProt entry cites the paper. The review
  records these rows as `WRONG_GENE_PRODUCT` source defects.
- **human/ARHGDIB.** A TAS cytoplasmic-vesicle row cites PMID:9113980, the
  RhoGDIγ (ARHGDIG, Q99819) paper; only ARHGDIG's entry cites it.
- **ECOLI/traB** (a known miss). The ATP hydrolysis IDA cites PMID:20172994, on
  plasmid pKM101's TraB (Q46698). That unreviewed entry does not cite the paper, so
  this signal cannot see the case.

## Method

`just wrong-gene-leads` (`src/ai_gene_review/tools/wrong_gene_leads.py`):

1. For each gene folder, take GOA rows with evidence EXP, IDA, IPI, IMP, IGI, IEP,
   TAS or NAS that cite a PMID the gene's own `*-uniprot.txt` does not cite. NOT rows
   and bare protein binding (`GO:0005515`) are skipped, as are high-throughput codes.
2. Ask UniProt which reviewed entries cite each such PMID, in batches, cached under
   `.cache/wrong-gene-leads/`. UniProt's `lit_pubmed:` search matches only an
   entry's own references (its `RX   PubMed=` lines), not the computationally
   mapped bibliography (GeneRIF, PRO, Reactome, GAD), so both sides of the
   comparison are the same kind of list. Checked 2026-11-06: for CSGALNACT1,
   ARHGDIB and SOCS3, `lit_pubmed_id` equals the flat file's RX set, and none of
   CSGALNACT1's eight mapped papers is matched by a `lit_pubmed:` search.
3. Drop citing entries that are the same gene in the same species (symbols are
   compared ignoring case, since UniProt writes rodent symbols in title case). Papers
   still cited by more than 20 other reviewed entries are treated as large-scale and
   skipped. An unreviewed or
   secondary entry annotated while the reviewed entry for the same gene cites the
   paper is not a wrong gene; before this filter, such cases dominated the top
   scores (for example Drosophila `loqs`, X2J5X6 against Q9VJY9).
4. Score each remaining row:

   | Signal | Score |
   |---|---|
   | A citing entry is a paralog in the same species (same PANTHER family) | +3 |
   | Otherwise, a citing entry is another gene in the same species | +2 |
   | A citing entry is the same-named gene in another species | +2 |
   | Three or fewer citing entries | +1 |
   | The cached title and abstract do not name the annotated gene | +2 |
   | The cached title or abstract names the annotated gene | −3 |
   | The same term from the same paper and source is on 4 or more local gene folders | −2 |
   | Otherwise, it is on a local paralog (same PANTHER family and species) that does not cite the paper | −2 |
   | The annotated protein's own UniProt entry is unreviewed | −3 |

   The name check matters because papers often study several members of a family; a
   paper whose abstract names the annotated gene probably did study it. ARHGDIB's
   paper mentions "GDI/D4", one of its synonyms, so that lead is kept but ranks low.
   Gene names come from the whole `GN` block, and curated protein names (`DE`
   `Full=`/`Short=`) are matched as phrases. Protein names whose only evidence is an
   ARBA rule or submitter text are not used, and neither is a name shared by a citing
   entry: a family name such as "Tubulin alpha chain" does not say which paralog a
   paper studied. The check reads the cached title and abstract only, up to the next
   section heading.

   Names are normalised before matching. Diacritics are folded (Spätzle). Each part of
   a slashed or hyphenated token counts (lsd1+/fas2+, c-Abl, Cds1p-dependent). A
   protein suffix `p` after a final digit is dropped (the yeast Cds1p). Numbered ranges are expanded
   (AKR1C1-AKR1C4, AKR1C1-4). A one-word "Protein X" name also matches X when X is
   written capitalised and not at the start of a sentence (Breathless, but not prose
   "similar" for Protein similar), outside a Title-Case title; an X with a digit,
   hyphen or inner capital (jagged-1) is matched like any other name. A one-word qualifier after a comma is dropped ("…dehydrogenase,
   mitochondrial"). Fission yeast genes also take their PomBase gene name and
   synonyms (glu3 for idh1), from the PomBase identifiers snapshot under
   `projects/PROTNLM_EVALUATION/`. Protein names that a citing paralog shares after
   these short forms are expanded (MDH1 and MDH2 are both "Malate dehydrogenase"
   once ", cytoplasmic" and ", mitochondrial" are dropped) do not count as naming
   the gene.

   The last signal marks complex-wide and list annotations: ComplexPortal giving one
   term to every subunit, or a proteomics paper annotated to every protein it found.
   It counts the gene folders in the sweep (every folder in a default run), so it
   undercounts for complexes whose subunits are not reviewed here. The paralog signal
   catches the small families that fall under that threshold (the Omega GSTs). It
   ignores a paralog that cites the paper itself, because that copy is the row on the
   right gene, which is evidence for the lead (CNGA3 beside CNGB3), not against it.

   An unreviewed entry cites few papers beyond its own sequence submissions, so its
   not citing a paper says little; every unreviewed top-tier lead in the seventh batch
   was a false positive.

5. Label each lead `evidence_code` or `wrong_gene` in the `lead_kind` column. A
   direct-assay row (EXP, IDA, IPI, IMP, IGI, IEP) whose paper is cited by the same
   gene in another species most likely reports an experiment on that ortholog (a
   crystal of human SRα with mouse SRβ), so it is first a `WRONG_EVIDENCE_CODE`
   question. This is a guess to check, not a verdict: mouse Rbpj's confirmed wrong-gene
   row is labelled `evidence_code` because the human ortholog's entry cites its paper.

The report is written to `reports/wrong-gene-leads/leads.tsv`. It is generated and
git-ignored, never committed, because it aggregates every review. It joins each lead
to the existing review action and to any `WRONG_GENE_PRODUCT` source defect.

## Results (2026-11-01)

9,963 leads in 2,640 genes:

| Score | Rows | Genes | Already `WRONG_GENE_PRODUCT` | Already `REMOVE` |
|---|---|---|---|---|
| 8 | 1 | 1 | 0 | 0 |
| 7 | 6 | 4 | 0 | 0 |
| 6 | 466 | 229 | 8 | 11 |
| 5 | 3,864 | 1,416 | 7 | 58 |
| 4 | 1,396 | 658 | 5 | 20 |
| 3 | 576 | 284 | 1 | 17 |
| 2 | 100 | 59 | 0 | 1 |
| 1 | 318 | 150 | 3 | 2 |
| 0 or below | 3,236 | 1,040 | 1 | 29 |

Agreement with past reviews is low at every tier. That is expected rather than
reassuring: reviewers almost never checked whether a cited paper studied the
annotated protein, so most rows were accepted on the term alone.

The top tier (score 6 or more) is 473 rows in 233 genes, mostly human (319) and
mostly IDA, IMP, TAS and NAS rows; 57 are IPI. A random sample of 25 non-IPI rows
from that tier, judged from paper titles only (not yet checked against the papers),
splits roughly in two:

- **Look like real candidates:** FLNC "cytoplasm" (IDA) from a paper on filamin A and
  filamin B; PAPSS1 "skeletal system development" (TAS) from a PAPSS2 dysplasia
  paper; AURKC "chromosome passenger complex" (TAS) from an Aurora A review; NLRP3
  "inflammatory response" (IMP) from an NLRP4 paper; SOCS3 "protein kinase inhibitor
  activity" (IDA) from a SOCS2 paper.
- **Probably legitimate multi-gene papers:** CALM2 and CALM3 from a calmodulin-mutation
  paper about CALM1 (the three genes encode the same protein), TRIM13 from a TRIM
  screen, fibrinogen gamma from a fibrinogen Aα paper, and calcineurin isozyme papers.

The score-5 tier is large (3,864 rows) and dominated by "another gene in the same
species, few citing entries, gene not named in the abstract". Many of these are
complex or pathway papers where UniProt cited the paper only for the protein it
foregrounded.

## First lead review (2026-11-01)

The six top-tier leads that looked most plausible from paper titles were checked
against the cached abstracts. Full text could not be retrieved for any of them
(Europe PMC has none, and the JBC pages returned 403), so CLAUDE.md's rule applies:
an experimental row is not called wrong-gene unless the abstract itself says so.

| Gene | Row | Paper | Outcome |
|---|---|---|---|
| PAPSS1 | skeletal system development (TAS, PINC) | PMID:9771708, SEMD and brachymorphic mouse | **Confirmed.** The abstract names the mutated gene as ATPSK2 (PAPSS2); PAPSS1 is ATPSK1. The review had already marked the row over-annotated in prose; it now carries a `WRONG_GENE_PRODUCT` source defect (PINC, repoint to O95340). |
| FLNC | cytoplasm (IDA, MGI) | PMID:12393796, filamin A and B in neurons | **Query.** The abstract never mentions filamin C, but the row is experimental and the full text was unavailable. Recorded as a `WRONG_REFERENCE` / `CHECK` / `SUSPECTED` defect; the action (TOO_GENERAL) is unchanged. |
| SOCS3 | protein kinase inhibitor activity; cytoplasmic side of plasma membrane (IDA) | PMID:9727029, SOCS-2 and the IGF-I receptor | **Query**, as for FLNC; actions unchanged. The activity is well supported for SOCS3 by other evidence. |
| NLRP3 | inflammatory response (IMP) | PMID:12093792, PAN2 (NLRP4) | **Query**, as for FLNC; the abstract names Cryopyrin only as a protein PAN2 resembles. Action unchanged. |
| NLRP3 | NF-kappaB regulation (IPI) | PMID:15817483, PYPAF3 | **False positive.** The abstract discusses PYPAF1, an NLRP3 synonym. A parser bug missed synonyms that wrap onto a later `GN` line; it is fixed and tested. |
| AURKC | seven rows (TAS) | PMID:19774610, review on Aurora A | **False positive.** The review covers [source: PMID:19774610 "aurora kinases A, B, and C"]; the name check does not match "Aurora C" against AURKC. |

So one of six leads was confirmed, three need the full text, and two were detector
false positives. The two false-positive patterns, wrapped synonyms
and protein names written in words, are both name-matching gaps; the first is fixed.

## Protein-name matching and second lead review (2026-11-01)

The name check now also matches UniProt protein names (`DE` `Full=`/`Short=`) as
phrases in the cached title and abstract, including family enumerations such as
"aurora kinases A, B, and C" for "Aurora kinase C". This penalised papers that spell
out the protein, and the top tier fell from 466 to 390 rows.

The next 20 top-tier leads (one row per gene, IPI rows skipped, genes already checked
excluded) were then checked against the cached abstracts, and the cached full text
where available:

| Gene | Row | Outcome |
|---|---|---|
| DICDI/tagC | cell differentiation (IMP, dictyBase) | **Probable wrong gene.** The abstract of PMID:7744252 describes a tagB REMI mutant. `WRONG_GENE_PRODUCT` defect repointing to tagB (P54683); the reason, which had attributed the genetics to tagC, is corrected. Action unchanged (KEEP_AS_NON_CORE, consistent with the IEA row). |
| ARATH/AHK2 | response to toxic substance (IMP, TAIR) | **Probable wrong gene.** The abstract reports the cre1 (AHK4) mutant, not ahk2. `WRONG_GENE_PRODUCT` / `CHECK` toward AHK4 (Q9C5U0); the review had already noted this. |
| human/POFUT1 | three IDA rows (UniProt) | **Wrong evidence code, not wrong gene.** The 1996 paper assayed enzyme from CHO cells and rat liver; it is cited by the Chinese hamster and rat POFUT1 entries. `WRONG_EVIDENCE_CODE` / `CHECK` on all three rows. |
| ARATH/GLN2 | ammonia assimilation cycle (TAS, TAIR) | **Wrong reference.** The paper is about cytosolic GS1 isoenzymes; GLN2 is plastidic GS2. The claim is true; `WRONG_REFERENCE` / `CHECK`. |
| ARATH/SYP121 | plasma membrane (TAS, TIGR) | **Wrong reference.** The cached full text never mentions SYP121, SYR1, PEN1 or At3g11820. The location is true; `WRONG_REFERENCE` / `CHECK`. |
| ARATH/BEH2, ARATH/CYP71A12, DICDI/statA | TAS, IEP, IDA | **Query.** The abstracts concern BZR1, CYP71A13 and STATc respectively; full text unavailable. `WRONG_REFERENCE` / `CHECK` / `SUSPECTED`; actions unchanged. |
| rat/Dusp21, ARATH/ERS1, ARATH/FRK1, ARATH/ARR5, DANRE/tbx5a | various | **False positives.** The papers study DSP21 directly, all five ethylene receptor isoforms, the FRK1 marker gene, the ARR5 cytokinin marker, and Tbx5 DNA binding by gel-shift assay (in the full text). |
| human/ALDOA, ARATH/AGO1, ARATH/CCA1, ARATH/HSP17.7, ARATH/MLO2, ARATH/MYB34, ARATH/RGA | various | **No change.** An ortholog paper (rabbit aldolase), multi-gene papers whose abstracts do not settle it (ARATH/AGO1, CCA1, a possible HSP17.6A/17.7 nomenclature mix-up), a family-wide statement (MLO), a gene discussed in the full text (MYB34), and a row the review already removes (RGA). |

Across both batches (26 leads): 3 rows are confirmed or probable wrong-gene
annotations (PAPSS1, tagC, AHK2), 1 is a wrong evidence code (POFUT1), 2 are wrong
references for true claims (GLN2, SYP121), 6 are unresolved queries pending full
text, 7 are false positives and 7 need no change. Remaining false positives
come mostly from synonyms UniProt does not list (DSP21) and from papers that study a
gene as an assay readout or as one of a named family ("five receptor isoforms").

## Review fixes and re-sweep (2026-11-06)

Three changes from PR review, re-run over the current corpus (10,169 leads in 2,684
genes; the corpus grew since the first sweep, so the earlier tables are not directly
comparable):

- **Gene symbols are compared ignoring case.** UniProt writes mouse and rat symbols
  in title case (`Socs3`), so before this fix the same-gene-other-species signal
  could not fire for human against rodent entries. It now fires on 845 rows instead
  of 128, and the top tier grows from 406 to 448 rows.
- **Protein names shared with a citing entry for another gene are not used.** A
  family name such as "Tubulin alpha chain" does not say which paralog a paper
  studied. The guard changes the score of 13 rows and brings one back into the top
  tier: PAPSS1's skeletal-development row, the confirmed wrong-gene case above,
  which the protein-name penalty had buried. Names whose only evidence is an ARBA
  rule or submitter text are also dropped.
- **The name check reads only the title and abstract.** It stops at the next
  section heading and drops the PubMed citation line, author list (including
  bylines with "Jr" suffixes or group authors), affiliations and identifiers,
  which a symbol that is also a surname could otherwise match. 796
  abstract-only records keep their abstract under `## Content`, and those are read
  too. Of the 299 full-text `## Content` records, 242 open with the same PubMed
  block, and their abstract is read up to its `DOI:`/`PMID:` trailer. The other 57
  do not mark where the abstract ends, so only their title is used. The window
  change altered the name-check result for 19 rows, and the trailer rule for 5
  more.
- **The review join keys on isoform and skips NOT rows**, so isoform-specific rows
  no longer overwrite each other.

The top tier (score 6 or more) is now 444 rows in 225 genes; 52 of them carry the
same-gene-other-species signal. The 406, 448 and 444 here count score 6 or more on
the 2026-11-06 corpus. They are not comparable with the 466 (score 6 only) and 390
from the 2026-11-01 corpus above.

## Third lead review (2026-11-10)

A fresh sweep after the byline fixes (bylines ending in NCBI's "New Collective
Author" placeholder or a lowercase group name, and "Collaborators:" paragraphs, are
now dropped) found 10,709 leads in 2,847 genes, with 460 rows in the top tier. The
next 20 top-tier genes were checked the same way as before: one gene per lead, IPI
rows skipped, genes already checked excluded, highest score first. All of a gene's
flagged rows were read, so some outcomes below come from a row other than the
highest-scoring one.

| Gene | Row | Outcome |
|---|---|---|
| mouse/Rbpj | chromatin binding (IDA, MGI) | **Wrong gene, confirmed.** Every ChIP in PMID:23571214 (full text cached) pulls down BEND6. MGI already has the identical row on Bend6, with Rbpj as its `has_input`. `WRONG_GENE_PRODUCT` / `DELETE_ROW` / `CONFIRMED`. |
| DROME/Septin1, Septin2, Septin4 | photoreceptor cell development (NAS, ComplexPortal) | **Probable wrong gene.** PMID:8181057 identifies peanut and its genetic interaction with seven in absentia; only pnut's entry cites it, and pnut carries the same row. `WRONG_GENE_PRODUCT` / `CHECK` / `PROBABLE` toward pnut (P40797) on each. |
| human/PARD6B | four UniProt rows; tight junction (NAS, ComplexPortal) | **Wrong evidence code**, and **wrong reference.** The four UniProt rows rest on mouse Pard6b work in PMID:12545177 (`WRONG_EVIDENCE_CODE` / `PROBABLE`). The ComplexPortal row cites PMID:11257119, which cloned a 346-residue PAR-6: that is PARD6A, while PARD6B has 372 residues (`WRONG_REFERENCE` / `CONFIRMED`). |
| human/DLG3 | kinase binding (IDA, MGI) | **Wrong evidence code, confirmed.** The PMC full text used mouse SAP102 (Dlg3) and rat DGKι constructs and rodent brain. `WRONG_EVIDENCE_CODE` / `CHECK`. |
| human/GNAQ | PLC-activating GPCR pathway (IDA, UniProt) | **Wrong evidence code**, probable. The paper is cited by mouse Gnaq for its structure and mutagenesis, not by human GNAQ. |
| human/PPP3CA | two TAS rows (UniProt) | **Wrong reference.** PMID:2556704 cloned the two PPP3CB isoforms (its proline run and 18-residue insert are PPP3CB features). `WRONG_REFERENCE` / `PROBABLE`; quotes swapped to PPP3CA papers. The flagged CHP2 rows need no change. |
| human/JAK1 | protein tyrosine kinase activity (EXP, Reactome) | **Wrong reference.** PMID:1386289 identifies TYK2 and never names JAK1. `WRONG_REFERENCE` / `PROBABLE`; quote swapped. Its seven flagged rows on PMID:8272873 are false positives: that abstract names [source: PMID:8272873 "all known members of the Jak-Tyk family"]. |
| human/AP2M1, DROME/EloC, DROME/Med | IDA rows | **Query.** The abstracts image other adaptins (AP2M1), name only Slim and mammalian KLHDC10 (EloC, filed as an evidence-code query), or concern Schnurri and Mad (Med, two rows). `SUSPECTED`; actions unchanged. |
| human/AP3S2, human/JAK2, human/SRPRB, DROME/CycA, DROME/GstO1, DROME/GstO2, DROME/Prx4, DROME/RfC4 | various | **False positives or no change.** The cached full texts assay the gene itself (σ3B, cyclin A, the Omega GSTs, dPrx4), the abstract names the gene's family (JAK2), the evidence code already records mixed species (SRPRB), or the TAS rows rest on a statement about the whole complex (RfC4). |

So of 20 leads: 4 are wrong-gene annotations (Rbpj, three Septins), 3 are wrong
evidence codes (PARD6B, DLG3, GNAQ), 2 are wrong references for true claims (JAK1,
PPP3CA, plus PARD6B's second row), 3 are queries, and 8 are false positives or need
no change. A new pattern this round: a direct-evidence code on a human protein from a
paper on the rodent ortholog. The same-gene-other-species signal, which the case fix
turned on, now surfaces this pattern routinely.

Across all three batches (46 leads): 7 wrong-gene annotations, 4 wrong evidence codes,
4 wrong references, 9 queries pending full text, and 22 false positives or no change.
No review action was changed on the strength of an abstract alone.

## Fourth lead review (2026-11-12)

The sweep was re-run on current main: 10,811 leads. The next 20 genes were taken the same way
as before. These were the first score-6 genes not already checked (the score-7 and score-8
rows were all checked in earlier batches).

| Gene | Row | Outcome |
|---|---|---|
| human/ADAM17 | endopeptidase activity; membrane protein ectodomain proteolysis (IMP, UniProt) | **Probable wrong gene.** PMID:24990881's abstract names only "ADAM proteases". The authors' follow-up (PMID:28855300) summarises the paper as showing ADAM10 as "the sole sheddase of TREM2". UniProt made the identical rows on ADAM10, whose entry cites the paper. `WRONG_GENE_PRODUCT` / `CHECK` / `PROBABLE` toward ADAM10, on both rows. The claims are true of ADAM17 from other papers, so the actions are unchanged and the reasons reworded. |
| human/ALDOB | fructose-bisphosphate aldolase activity (EXP, Reactome) | **Wrong reference.** PMID:6696436 sequenced aldolase purified from skeletal muscle (ALDOA). Reactome gave the same reference to all three aldolases. `WRONG_REFERENCE` / `PROBABLE`. |
| DROME/spz | defense response to Gram-negative bacterium (IMP, UniProt) | **Wrong term, confirmed** (found while checking the lead). The open-access full text of PMID:26843333 challenges flies only with Gram-positive bacteria. UniProt's rows from the same paper on SPE, psh and modSP use the Gram-positive term. The row moves from UNDECIDED to REMOVE, with a `WRONG_TERM` / `DELETE_ROW` / `CONFIRMED` defect. The 17 flagged spz rows themselves are false positives: the papers write Spätzle, spaetzle or spatzle. |
| DROME/rl, DROME/ttv__Q9V730, SCHPO/rad21 (two rows), human/ABCB7, human/ABL1, human/ACVR2A | IDA, IMP and EXP rows | **Query.** In each case the abstract concerns another gene and the full text could not be read: DJNK/bsk (rl); DEXT3/botv (DROME/ttv__Q9V730); Rec8, and Eso1/Pds5 (rad21); ABCB6 (ABCB7); CRK and its partners (ABL1, a CAFA row given to every CRK partner); ActR-IIB (ACVR2A). Recorded as `SUSPECTED`, with no action changed. ABL1 is filed as an evidence-code query. DROME/ttv__Q9V730, ABCB7 and ACVR2A are filed as wrong-reference queries, since their claims are true for the gene on other evidence. The rule used: `WRONG_GENE_PRODUCT` when the row's specific claim belongs to another gene (the TREM2 shedding in ADAM17's paper is later described by its authors as ADAM10's), and `WRONG_REFERENCE` when the term is true of the annotated gene on other evidence and only the citation is borrowed from another gene's paper (ALDOB's aldolase row cites an ALDOA sequencing study). rad21's cohesion row also quoted an eso1 phenotype; it now quotes the Methods sentence listing the rad21-K1 mutant. |
| DROME/btl, DROME/piwi, ORYSJ/MADS3, SCHPO/cds1, SCHPO/fas2, SCHPO/idh1, human/ACADVL, human/ACTB, human/AGPAT2, human/AKR1C4, human/AP2S1 | various | **False positives.** The papers name the gene in a form the name check misses, and the cases are listed below. ACTB's 24 rows are ComplexPortal complex-wide annotations from papers listing actin as a subunit. ACADVL's nucleoid row comes from a proteomics list. MADS3's TAS row restates background ABC-model text, which AgBase applied to several MADS genes from one paper. |

So of 20 leads: 1 is a probable wrong-gene annotation (ADAM17), 1 a wrong reference
(ALDOB), 6 are queries, and 12 are false positives. One of those false positives (spz)
turned up a confirmed wrong-term row. The false-positive rate is higher than in earlier
batches. Most of the misses come from how papers write gene names:

- spelling and diacritic variants (Spätzle, spaetzle);
- the yeast protein suffix (Cds1p) and allele marks (lsd1+/fas2+);
- a prefix on the symbol (c-Abl);
- an older name (ActRII for ACVR2A, Breathless for btl);
- a range (AKR1C1-AKR1C4);
- old genetic names that only PomBase lists (glu3 for idh1);
- a gene named only through a citation of its cloning paper (AGPAT2);
- a protein name worded differently from UniProt's (very-long-chain acyl-CoA
  dehydrogenase).

Complex-wide ComplexPortal rows and proteomics lists are a second, separate source of noise.

Across all four batches (66 leads): 8 wrong-gene annotations, 4 wrong evidence codes,
5 wrong references, 15 queries pending full text, and 34 false positives or no change.
No review action was changed on the strength of an abstract alone.

## Name normalisation and shared-row signal (2026-11-14)

The fourth batch found that most false positives came from names the check did not
recognise, plus complex-wide rows. Both are now handled (see Method). A fresh sweep
finds 10,981 leads in 2,993 genes. 465 rows that were read as not naming the gene are
now read as naming it, and none moved the other way. 2,302 rows are marked as shared by
four or more local genes. The top tier (score 6 or more) shrank from 466 rows to 382,
in 193 genes.

On the genes already checked by hand:

- **False positives that drop out of the top tier:** btl, piwi, cds1, fas2, idh1,
  ACADVL, AKR1C4 and AP3S2, and spz (5 at most).
- **False positives that stay:**
  - The papers that do not name the gene in their abstract at all: GstO1, GstO2, Prx4
    and RfC4 (only their full texts show the gene), JAK2, SRPRB, and AGPAT2, which is
    named only through a citation of its cloning paper.
  - ActRII for ACVR2A, which is not a UniProt name.
  - Complex rows shared by fewer than four local genes (AP2S1, some ACTB rows), and
    MADS3.
- **Confirmed defects and queries keep their scores:** Rbpj, PARD6B, DLG3, GNAQ, PPP3CA,
  JAK1, ADAM17, ALDOB, rl, ttv__Q9V730, rad21, ABCB7, ACVR2A, AP2M1, EloC and Med.
- **The one cost:** the three Septins (probable wrong gene toward pnut) fall from 6 to 4.
  Their rows are ComplexPortal annotations given to every septin subunit, so the
  shared-row signal treats them as complex-wide. A complex-wide row on the wrong gene
  looks the same as a correct complex-wide row, so this is a trade-off, not a bug.

## Fifth lead review (2026-11-14)

This review is the first sweep with the normalised name check (11,004 leads, 382 rows in the
top tier). It took the next 20 genes the same way as before. All 20 are human: the
higher-ranked fly, plant and yeast genes had been checked already.

| Gene | Row | Outcome |
|---|---|---|
| human/CACNB2 | five IDA rows from PMID:1309651 (BHF-UCL) | **Wrong gene, toward CACNB1.** The paper's "beta 2" is the pre-1993 numbering. Its deposited cDNA (GenBank M76560) is cross-referenced from CACNB1 (Q02641), and UniProt cites the paper only there. `WRONG_GENE_PRODUCT` / `PROBABLE`, cause `LEGACY_ALIAS`. The claims hold for CACNB2 on other evidence, so the actions stay and the reasons are reworded. |
| human/CHRNB1 | nervous system process (IMP, UniProt); NMJ terms (IMP, SynGO) | **Wrong gene.** PMID:11104662 is a CHRNB2 V287M paper, which the cached full text confirms (`CONFIRMED`, toward CHRNB2). PMID:7531341 attributes the slow-channel syndrome to an epsilon-subunit mutation, and SynGO has the same IMP rows on CHRNE (`PROBABLE`, toward CHRNE). The IDA rows from the same paper are endplate recordings and are unaffected. |
| human/CDK1 | serine/threonine kinase activity, positive regulation of smoothened signaling (IDA, UniProt) | **Wrong gene, confirmed.** The full text of PMID:31279575 never mentions CDK1, Cdc2 or any cyclin; the kinases are ULK3 and STK36, and UniProt has the same row on ULK3. The Hedgehog row moves to **REMOVE**. The kinase row stays ACCEPT, now supported by a CDK1 paper. A G2/M row citing a CDK2 structure paper gets a `SUSPECTED` reference query. |
| human/BDKRB1, human/CHD4, human/CDK16 | various | **Wrong reference.** BDKRB1's receptor-activity row cites the B2-receptor cloning paper. CHD4's zinc row cites a paper that sequenced the 240-kDa Mi-2 antigen, which is CHD3. CDK16's three cyclin Y rows cite a paper on PFTK1 (CDK14). All are `PROBABLE`. Each claim is true of the gene on other evidence, so no action changes. |
| human/BAX, human/CAMK2A | IDA rows | **Query.** BAX has two rows citing a BOK paper and a screen of hypothetical genes, where BAX was probably a control. CAMK2A's angiotensin row rests on CaMKII inhibition in opossum cells, so it is filed as an evidence-code query (`WRONG_EVIDENCE_CODE` / `SUSPECTED`), and it is counted with the queries, not the wrong evidence codes. All are `SUSPECTED`. |
| human/ATP1A1, BAK1, BCL2L1, BMP4, C1QB, CA2, CA5A, CASP9, CD28, CHMP2A, CHRNA10, CHRNB2 | various | **False positives or no change.** Many name the gene in a form the check still misses: alpha1 or α1 for ATP1A1, Bcl-X(L), B-chain, α4β2, Mi2beta, HsCHD4. Others name it only in the full text (BAK1, CHMP2A, CHRNB2), or annotate a whole panel (caspases, carbonic anhydrase isozymes). |

So of 20 leads: 3 are wrong-gene annotations (CACNB2, CHRNB1, CDK1), 3 are wrong references, 2 are queries, and 12 are false positives. The fourth batch found one wrong-gene annotation in 20. The rise fits the detector fixes, though 20 leads is a small sample.

Two new patterns:
- **Legacy numbering.** CACNB2's rows come from an old subunit name ("beta 2") that now belongs to a paralog. Matching "beta 2" against CACNB2's names would have hidden this lead, so old numbering should not count as naming a gene.
- **The paper's own sequence deposit.** A deposited sequence can settle which gene a paper cloned when the abstract cannot, as it did for CACNB2 and CHD4. Checking the paper's GenBank records against the annotated protein is a cheap test for the cloning papers of the 1990s.

Across all five batches (86 leads): 11 wrong-gene annotations, 4 wrong evidence codes, 8 wrong references, 17 queries pending full text, and 46 false positives or no change. No action was changed on an abstract alone.

## Sixth lead review (2026-11-15)

A fresh sweep found 11,104 leads. The next 20 genes were taken the same way, all human. The
checkers also tried the fifth batch's sequence-deposit test on cloning papers.

| Gene | Row | Outcome |
|---|---|---|
| human/COQ8B | Purkinje layer IMP; NOT kinase activity and NOT protein phosphorylation (IDA); ubiquinone biosynthesis IMP (UniProt) | **Wrong gene (one row), wrong evidence code (two rows), wrong reference (one row).** The cached full text of PMID:27499294 reports no COQ8B experiment: its knockouts and kinase assays are Coq8a, COQ8A and yeast Coq8p. The Purkinje phenotype is the Coq8a knockout's, and COQ8A has no such row, so that row is a wrong gene and moves to **REMOVE**. COQ8A carries the same two NOT rows and the ubiquinone IMP from this paper, and the Discussion extends its conclusion to COQ8A and COQ8B, so those rows are a family-level conclusion applied to the paralog, not a mis-keyed gene. The NOT rows are `WRONG_EVIDENCE_CODE` (IDA where ISS from COQ8A is due) and still move to **REMOVE**, because COQ8B phosphorylates COQ3 in vitro. The ubiquinone row stays ACCEPT on the ADCK4 patient paper, with a `WRONG_REFERENCE` defect. |
| human/CNGB3, CNGA1, CNGB1 | visual perception IMP (UniProt) | **Wrong gene, three times.** Each row comes from a mutation paper on another subunit: CNGB3's from a CNGA3 screen (`CONFIRMED`), CNGA1's from a CNGB1 family, and CNGB1's from a CNGA1 screen (both `PROBABLE`). The CNGA1 and CNGB1 rows are reciprocal swaps. Where the right subunit already carries the identical row (CNGB3, CNGA1) the defect asks to delete the duplicate; CNGA1 has no IMP row from its own screen, so the CNGB1 row is a `CHECK` to move it. |
| human/CHRNB4 | acetylcholine-gated channel IDA (UniProt) | **Wrong gene, confirmed.** The oocyte recordings used α4β2 and α7 only, so the row does not belong on CHRNB4. UniProt has the row on CHRNB2 and CHRNA7 but not CHRNA4, so a slip for CHRNA4 is possible; that destination is not confirmed, and the defect names none. |
| human/COL1A2 | skeletal system development IMP (UniProt) | **Probable wrong gene.** The paper is a COL1A1 Sp1-site study, and UniProt cites it only on COL1A1, which has no GO row from it. |
| human/EZH2 | two TAS rows (PINC) | **Probable wrong gene.** The paper cloned EZH1, and the TAS statements are about EZH1. |
| human/CUL1 | plasma membrane IDA (UniProt) | **Query.** The abstract shows only CUL3 at membranes. The reason no longer claims the full text was read, and the action moves from KEEP_AS_NON_CORE to **UNDECIDED** until it is. |
| COL9A3, COMP, CREB1, CSF2RA, CSF2RB, CYP11B1, DLAT, DNMT3L, EGLN1, EHMT1, EYA1, FGB | various | **False positives.** Most name the gene in a form the check misses: bare "CREB", "βc", "type IX collagen", "TSPs", "PHD2" or "GLP" (full text only), "P-450(11)beta", "E2", "DNMT3B-3L". Others are complex-wide rows from complexes too small for the shared-row signal (fibrinogen, the SCF core). DNMT3L's lead came from a stale local UniProt file that did not yet cite the paper. |

So of 20 leads: 7 are wrong-gene annotations (COQ8B, CNGB3, CNGA1, CNGB1, CHRNB4, COL1A2,
EZH2), 1 is a query, and 12 are false positives. Leads are counted per gene, under the gene's
most severe outcome, so COQ8B counts once as wrong gene although two of its rows are wrong
evidence codes and one is a wrong reference.

**Disease papers.** UniProt's disease-mutation papers tend to spread to the partner subunit: one
mutation paper gives a "visual perception" IMP row to both subunits of a channel. A check for
IMP rows whose paper reports mutations only in a co-subunit would catch this class directly.

**Sequence deposits.** The deposit test settled EZH2 (the paper's cDNA is EZH1). For COQ8B and
the CNG channels the full text was enough.

Across all six batches (106 leads): 18 wrong-gene annotations, 4 wrong evidence codes, 8 wrong
references, 18 queries pending full text, and 58 false positives or no change (genes, each
counted once under its most severe outcome). No action was changed on an abstract alone.

## Seventh lead review (2026-11-17)

A fresh sweep on current main found 11,243 leads in 3,082 genes, with 394 rows in the top
tier. The next 20 genes were taken the same way. Few unchecked human genes remain in the top
tier, so this batch is mostly other organisms: 3 human, 1 rat, 9 Arabidopsis, 5 fly, 1
zebrafish and 1 rice. It is the first batch under the 2026-11-16 ruling that an annotation
pattern is a lead, never the proof: a wrong gene is asserted only when the whole paper was
read or the error is plain from the abstract or the record.

| Gene | Row | Outcome |
|---|---|---|
| human/SRPRB | SRP receptor complex EXP (ComplexPortal) | **Probable wrong evidence code.** The paper's crystal, PDB 2FH5, pairs human SRα with mouse SRβ (P47758), so on this paper the human SRPRB row is an ortholog inference. `WRONG_EVIDENCE_CODE` / `CHECK`, `PROBABLE`; the membership claim is true and stays ACCEPT. (Separately, the review's two generic membrane rows move from KEEP_AS_NON_CORE to TOO_GENERAL, matching their reason.) |
| human/ALDOA | tubulin binding TAS (BHF-UCL) | **Query.** The WASP-binding paper's abstract does not mention tubulin, but a TAS needs only an author statement, which could be in the unread full text. `WRONG_REFERENCE` / `CHECK`, `SUSPECTED`. The review's flat "does not establish" wording and its `MISCITED` reference verdict are softened to match an abstract-only check, and the action moves from MARK_AS_OVER_ANNOTATED to **UNDECIDED**, since nothing else in the row argued the term overshoots. |
| ARATH/FRK1 | defense response to bacterium IDA (TAIR) | **Query.** FRK1 is the paper's MAMP marker gene, and UniProt gave the other marker genes IEP rows, so the observation is probably induction (IEP). `WRONG_EVIDENCE_CODE` / `CHECK`, `SUSPECTED`; the review was already UNDECIDED on this argument. |
| DROME/RfC4 | three TAS rows (FlyBase) | **Query.** The abstract names no RfC4 and describes only the fly large subunit, Gnf1, which has no row from the paper; but the TAS matches the abstract's statement about the whole RF-C complex. `WRONG_GENE_PRODUCT` / `CHECK`, `SUSPECTED`, Gnf1 named as a candidate only. |
| ARATH/HSP17.7, CCA1, ERS1, ARATH/AGO1, ARR5, MLO2, MYB34, RGA; DROME/CycA, GstO1, GstO2, Prx4; rat/Dusp21; human/JAK2; DANRE/tbx5a; ORYSJ/MADS3 | various | **False positives.** Most name the gene only in the full text ("CCA1-OX", "TAP-RGA", "ATR1 / Myb34", "Tbx5", CG numbers for the GSTs, "dPrx4"), by a family name ("Jak-Tyk kinases", "aldolase", "the five receptor isoforms", "AtMLO gene family"), by a form without the U ("DSP21"), or by a historical synonym ("At-HSP17.6A"). The rest are rows a resource made deliberately across a family or a figure on one day (type-A ARRs, Omega GSTs, the four peroxiredoxins, AgBase's floral MADS genes). CCA1's quote, which was only the paper's title, now quotes the Figure 6 result. |

So of 20 leads: none is a wrong-gene annotation, 1 is a probable wrong evidence code (SRPRB),
3 are queries (ALDOA, FRK1, RfC4), and 16 are false positives.

**A side lead.** Checking HSP17.7 turned up the reverse case. The HSP17.7 paper (PMID:11576425)
defines its protein in the abstract as [source: PMID:11576425 "the cytosolic class II smHSP in Arabidopsis thaliana (At-HSP17.6A)"], and TAIR annotated it on HSP17.7 (O81822, class II), whose ENA mRNA is titled
heat shock protein 17.6A. UniProt cites the paper on Q9XIE3, a class I sHSP that UniProt named
HSP17.6A, and five UniProt rows from it sit on that protein. They now carry a
`WRONG_GENE_PRODUCT` / `CHECK` query (`PROBABLE`) in the HSP17.6A review, naming O81822 as the
likely protein; the other class II gene (P29830) is not excluded from the abstract. The
review no longer relies on the paper for any claim about Q9XIE3: those rows, its core function
and its description now rest on the family-level evidence, and the reference is marked
`MISCITED`. The osmotic stress row, whose only other support relays the same paper, moves
to UNDECIDED. This lead
is not counted in the tallies, since it was not one of the 20.

**Why the yield fell.** Outside human, the gene's own UniProt entry is often unreviewed
(Dusp21, GstO1, GstO2, Prx4) and cites no papers, so "the own entry does not cite it" says
little. And small families annotated together from one paper (three Omega GSTs, four
peroxiredoxins) fall below the four-folder shared-row threshold.

Across all seven batches (126 leads, each gene counted once under its most severe outcome): 18
wrong-gene annotations, 5 wrong evidence codes, 8 wrong references, 21 queries pending full
text, and 74 false positives or no change. No action was changed to REMOVE or MODIFY on an
abstract alone.

## Detector fixes (2026-11-23)

The three fixes the seventh batch proposed are in the scoring above: the unreviewed-entry
and local-paralog penalties, and the `lead_kind` column. They were checked against a sweep
of current main (11,078 leads present in both runs) and against every review row that
carries a `WRONG_GENE_PRODUCT` or `WRONG_EVIDENCE_CODE` source defect.

| | Before | After |
|---|---|---|
| Top-tier rows (score 6 or more) | 389 | 293 |
| Top-tier genes | 210 | 180 |
| Recorded wrong-gene or evidence-code rows leaving the top tier | | 1 of 127 |

- The one recorded row to leave is DROME/EloC's `WRONG_EVIDENCE_CODE` query (`SUSPECTED`),
  whose own entry is unreviewed. All 90 recorded `WRONG_GENE_PRODUCT` rows stay.
- Of the 96 rows that leave, 82 are on genes not yet checked. Of the other 14, 8 are on
  genes earlier batches found to be false positives (Dusp21, GstO1, GstO2, Prx4, JAK2,
  PARD6B), 1 is EloC's query, and 5 are other rows of CHRNB4 and JAK1, whose recorded
  defects sit on rows that stay.
- A first version applied the paralog penalty to any local paralog carrying the row. It
  pushed 8 recorded wrong-gene rows out of the top tier (CNGB3, CNGA1, CHRNB1, CHD4,
  ADAM17, DLG3), all cases where the right gene carries the same row and cites the
  paper. The penalty now skips a paralog that cites the paper, and counts only a carrier
  in the same species: a same-family folder in another species is an ortholog, whose
  copy of the row is the `evidence_code` case.
- 594 leads are `evidence_code`, 28 of them in the top tier. Of the recorded defects, 12
  `WRONG_EVIDENCE_CODE` rows are labelled `evidence_code` and 24 are not: those are
  mostly family-level conclusions applied to a paralog (COQ8B) or rows whose ortholog
  entry does not cite the paper, which the label cannot see.

The mixed-species structure check (citing entries that are exactly a PDB entry's chains)
was not built. The `evidence_code` label already catches SRPRB, since the mouse SRβ entry
cites the paper, without a PDB lookup.

## Evidence-code batch (2026-12-22)

The 28 top-tier `evidence_code` leads named in the detector fixes ask a different question
from the wrong-gene leads: the row's paper is cited by the same gene's UniProt entry in
another species, so the question is which species' protein the experiment used. A fresh
sweep had 44 such rows in the top tier; 10 already carried a source defect, leaving 34 rows
in 16 genes (15 human, 1 mouse).

| Gene | Row | Outcome |
|---|---|---|
| RXRA | IPI (ComplexPortal) | **Wrong evidence code** (`CONFIRMED`). The cached methods and PDB 3A9E pair human RARα with the mouse RXRα ligand-binding domain. ISS from P28700 is named as the corrected code; the request stays `CHECK`, because ComplexPortal annotated both the human and the mouse complex from this paper. |
| IP6K1 | 2 IDA rows (UniProt) | **Probable wrong evidence code.** UniProt identifies the paper's clones as mouse InsP6K1 and human InsP6K2, and records human IP6K1's catalytic activity by similarity to the mouse protein. |
| BRCC3 | 2 IDA rows (UniProt) | **Probable wrong evidence code.** The paper is a mouse NLRP3 knock-in study; the human entry gives the function by similarity, and only the mouse entry cites the paper. |
| PAK1 | EXP (Reactome) | **Probable wrong evidence code.** The abstract's "alpha- and betaPAK" are rat Pak1 and Pak3. |
| PPP3R1 | IPI (BHF-UCL) | **Probable wrong evidence code.** Calcineurin B came from a mouse cardiac library. The proteins are identical in sequence, so only the code is in question. |
| ARRB2 | 2 IDA rows (UniProt) | **Query** on the evidence code (`SUSPECTED`). The β-arrestin experiments are in hamster CHO cells and rat cardiomyocytes. |
| AP2M1, BMP4, GSK3B, HIF1A, mouse/Ccnt1 | various | **Species correct.** HIF1A's ChIP and siRNA were in human cells, and MGI split Ccnt1's rows from its paper by species. |
| RAC1 | SynGO rows | **Convention.** SynGO annotates the species studied and maps the annotation to the human ortholog, as it documents. |
| TNFAIP3 | rows from PMID:11389905 | **Already withdrawn upstream.** QuickGO no longer has any rows from the paper; the local GOA copy is stale. |
| ROCK2, PPP3CA, JAK1 | various | **Not recorded.** Their only signal is which UniProt entry cites the paper, which the 2026-11-16 ruling treats as a lead, not grounds for a query. |

So of 16 genes: 5 probable or confirmed wrong evidence codes, 1 evidence-code query, and 10
with no defect (9 rows recorded in all, every one `WRONG_EVIDENCE_CODE` / `CHECK`). No action
changed: each claim is true of the human gene on other evidence, so the reasons only note that
this row's paper used the ortholog.

## Eighth lead review (2026-12-22)

A fresh sweep on current main found 377 top-tier rows on 133 genes not yet checked. This
batch took the next 20 by score (33 rows). A reviewer pass found two of the first draft's
wrong-gene claims were ComplexPortal paralog-variant complexes, curated on purpose, and they
were withdrawn or recast before merge.

| Gene | Row | Outcome |
|---|---|---|
| ACTN1 | vinculin binding IPI (UniProt) | **Probable wrong gene.** The paper's "residues 731 to 760" peptide is ACTN4 numbering (ACTN1 carries the same 30 residues at 712–741, and its isoforms differ only from residue 761), and only ACTN4's entry cites the paper. Candidate O43707; the row stays ACCEPT because the peptide is identical in ACTN1. |
| ARID5A | sequence-specific DNA binding IDA (NTNU_SB) | **Probable wrong gene.** The paper's ARID5 representative was MRF2 (ARID5B), and its Methods list no ARID5A construct (full text read). Candidate Q14865. |
| ARID5B | negative regulation of transcription by Pol II IDA (NTNU_SB) | **Probable wrong gene.** UniProt cites the 1996 MRF paper on ARID5A (MRF-1), not on ARID5B; abstract only. Candidate Q03989. With ARID5A, this looks like a reciprocal swap of references between the paralogs, and both defects say so. |
| ATG16L2 | Atg12-Atg5-Atg16 complex IPI (ComplexPortal) | **Query on the reference** (`WRONG_REFERENCE`, `SUSPECTED`, record CPX-354). The row projects ComplexPortal's own ATG16L2 complex, so the gene is right, but the cited structure paper is of ATG16L1 and never mentions ATG16L2. |
| SNAI1 | pericentric heterochromatin IDA (UniProt) | **Query** on the evidence code (`SUSPECTED`). The abstract places the work in mouse, and UniProt made the same row on mouse Snai1. |
| ASF1B, CDC42BPB, ACTN2, ADCY6, ARRB1, APOE, ANK2, ATP10B, ATP2A2, IXOSC/CYTLG, ARATH/ARF5, ARATH/CRY2, ARATH/IAA12, BACSU/divIVA | various | **False positives.** The paper names the gene by a short name (MRCK beta, AC6, ankyrinB), studies a set the resource annotated deliberately (IntAct two-hybrid matrices, ComplexPortal paralog-variant complexes such as the ASF1A/ASF1B importin pair CPX-26612/CPX-26613, reciprocal UniProt rows), or the "paralog" is a duplicate entry for the same locus (tick sialostatin L). |
| DROME/ttv__Q9V730 | IMP | Already carries a `WRONG_REFERENCE` query; no change. |

So of 20 genes: 3 probable wrong-gene annotations, 2 queries, 14 false positives, and 1
already recorded.

**ComplexPortal paralog variants.** ComplexPortal curates a separate complex for each
paralog (CPX-354 for ATG16L2 beside CPX-200 for ATG16L1), and projects each to GO on the
same day from the same paper. A same-day row on the paralog is then the signature of that
practice, not a slip. The gene's own `DR ComplexPortal` line shows this before any paper is
read, so the detector could down-weight leads whose row comes from a complex that names the
gene.

Across all nine batches (158 leads, each gene counted once under its most severe outcome; the
three evidence-code genes already checked in earlier batches and the eighth batch's
already-recorded DROME/ttv__Q9V730 are not counted again): 21
wrong-gene annotations, 10 wrong evidence codes, 8 wrong references, 24 queries pending full
text, and 95 false positives or no change. No action was changed to REMOVE or MODIFY on an
abstract alone.

## Limitations

- **UniProt citation is incomplete.** An entry not citing a paper does not mean the
  paper is irrelevant, and unreviewed entries (like pKM101 TraB) rarely cite papers at
  all, so cases like traB are invisible.
- **The name check misses names UniProt does not list.** An abstract that uses an
  unlisted synonym (DSP21 for rat Dusp21) is read as not naming the gene, which leaves
  some multi-gene papers ranked too high.
- **Gene synonyms that are ordinary words match prose.** A lowercase synonym such as
  "tube" (fly *tub*) is matched as a token, so "the polar tube" reads as naming the
  gene. Protein short names are guarded against this; gene names are not yet.
- **IPI rows are noisy.** An interaction paper is often cited by UniProt for only one
  partner.
- **Uncached papers** get no name-check adjustment.

## Next steps

- Flag IMP and TAS rows from mutation papers whose abstract names a different subunit of the same complex as the mutated gene, the pattern of the sixth batch's CNG channel rows.
- Refresh the local UniProt files before a sweep; a stale file (DNMT3L) produced a lead that the current entry would not.

- Use each paper's GenBank deposits (the `RX` link from ENA to PubMed) to check which protein a cloning paper sequenced, as was done by hand for CACNB2 and CHD4.
- Add the name forms the fifth batch still misses: Greek subunit letters (α1, α4β2), UniProt isoform names (Bcl-X(L)), chain letters (B-chain) and species prefixes (HsCHD4). Do not let legacy numbering ("beta 2") count as naming a gene.

- Count shared rows from QuickGO by reference rather than from local gene folders,
  so complexes whose subunits are not reviewed here are caught too.
- Take synonyms for other model organisms from their databases (FlyBase, WormBase,
  SGD), as is now done for PomBase.
- Review the top tier, starting with the non-IPI human rows, and record confirmed
  cases as `WRONG_GENE_PRODUCT` source defects in the gene reviews.
- Consider scoring IPI rows separately, or requiring that the abstract names a citing
  entry's gene.
- Down-weight leads whose row comes from a ComplexPortal complex that names the gene in
  its own `DR ComplexPortal` line (see the eighth batch).
