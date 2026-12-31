# MMP17 / MT4-MMP (Q9ULZ9) research notes

## Summary

MMP17 (MT4-MMP, MT-MMP 4) is the 603-residue precursor of a membrane-type matrix
metalloproteinase of the peptidase M10A (matrixin) family, read off the SQ line of
`MMP17-uniprot.txt` (`SEQUENCE   603 AA;  66653 MW;` — 66.65 kDa for the precursor, which
matches the 67 kDa translation product reported by PMID:10471807 and is **not** the
58 kDa mature form). Domain layout from the UniProt feature table: signal peptide 1-35,
furin-removable propeptide 36-125 carrying the cysteine switch at 108-115 (Cys110 holds
the catalytic zinc in the inhibited enzyme), catalytic domain with the active-site Glu249
and the three zinc histidines 248/252/258, four hemopexin repeats 333-523, and a
C-terminal propeptide 566-603 that is exchanged for a GPI anchor on Ser565.

Two things make this protein unlike every other MMP, and both matter for the annotations:

1. **It is GPI-anchored, not transmembrane** — the first and still essentially the only
   GPI-anchored proteinase in the MMP family (PMID:10567400). It therefore sits on the
   *outer leaflet* of the plasma membrane, is released by PI-PLC, and is shed by an
   endogenous metalloproteinase.
2. **It is not a matrix-degrading enzyme in the classical sense.** Its measured substrate
   range excludes collagens I-V, gelatin (disputed, see below), fibronectin, laminin and
   decorin, and it does not activate pro-MMP2. Its validated substrates are
   fibrinogen/fibrin, a pro-TNFα-spanning peptide, the LRP-515 ectodomain, and the two
   matricellular proteins osteopontin and periostin.

GOA (2026-12-22, 15 rows, confirmed identical to the local `MMP17-goa.tsv`) holds **no
experimental evidence code at all**: four IBA rows from two PAINT nodes, six InterPro/
UniProt-SubCell IEA rows, and five legacy TAS rows from two papers (PINC 2003 on the 1996
cloning paper, ParkinsonsUK-UCL 2016 on an MT1-MMP/LRP paper). Every paper that actually
assayed the protein is uncurated: QuickGO by reference (2026-12-22) returns **0
annotations in any species** for each of PMID:10551873, PMID:10543448, PMID:10567400,
PMID:10799478, PMID:22262494, PMID:25320013, PMID:25963716 and PMID:34795242. That is the
whole primary literature on MT4-MMP.

## Key primary literature

### Human protein, direct biochemistry

- **PMID:10551873** (Wang, Johnson, Ye & Dyer 1999, JBC; abstract only in the cache,
  `full_text_available: false`). Human MT4-MMP catalytic domain cloned from a breast
  carcinoma library, expressed in *E. coli*, refolded with Zn²⁺ and Ca²⁺. Cleaves generic
  MMP peptide substrates with modest efficiency but a pro-TNFα-convertase substrate much
  better [source: PMID:10551873 "it catalyzed with much higher efficiency the hydrolysis of a pro-tumor necrosis factor-alpha converting enzyme synthetic substrate"]. Substrate panel: [source: PMID:10551873 "MT4-MMPCD cleaved gelatin but was inactive toward type I collagen, type IV collagen, fibronectin, and laminin."] and [source: PMID:10551873 "Like all known MT-MMPs, MT4-MMPCD was also able to activate 72-kDa progelatinase A to its 68-kDa form."] Inhibited by EDTA, phenanthroline, hydroxamates,
  TIMP-1 and TIMP-2. **Both of its positive claims (gelatinolysis, progelatinase-A
  activation) are contradicted by the two papers below and are not accepted by UniProt.**
- **PMID:10543448** (Kolkenbrock, Essers, Ulbrich & Will 1999, Biol Chem; abstract only).
  The other human catalytic-domain preparation, from the same year. Catalytically active
  on the Mca-PLGL-Dpa-AR fluorogenic substrate [source: PMID:10543448 "proved to be catalytically active towards the fluorogenic substrate for matrix metalloproteinases"], but [source: PMID:10543448 "the catalytic domain of MT4-MMP does not activate progelatinase A, nor does it hydrolyze one of the offered extracellular matrix (ECM) proteins, such as collagen types I, II, III, IV, and V, gelatin, fibronectin, laminin or decorin"]. TIMP-1, a poor inhibitor of MT1/2/3-MMP,
  inhibits MT4-MMP effectively; TIMP-2 inhibition is biphasic.
- **PMID:10567400** (Itoh 1999, JBC; abstract only). The GPI-anchor paper. [³H]ethanolamine
  labelled the C-terminus sequence-dependently, and [source: PMID:10567400 "phosphatidylinositol-specific phospholipase C treatment released the MT4-MMP from the surface of transfected cells"],
  giving [source: PMID:10567400 "These results indicate that MT4-MMP is the first GPI-anchored proteinase in the MMP family."] Also records shedding [source: PMID:10567400 "MT4-MMP appeared to be shed from the cell surface by the action of an endogenous metalloproteinase"]. This is the direct evidence behind
  the one NEW row proposed here (GO:0009897).
- **PMID:34795242** (Martín-Alonso 2021, Nat Commun; **full text cached**). Mostly a mouse
  study, but Fig. 8c is a **human-on-human in vitro digestion**: [source: PMID:34795242 "Co-incubation of human POSTN with MMP17 led to several POSTN fragments indicating MMP17 is able to cleave POSTN"], legend [source: PMID:34795242 "In vitro digestion experiment with human recombinant proteins showing POSTN fragments when in contact with MMP17 catalytic domain."] Nine cleavage sites by
  MS, all conserved between mouse and human. In *mouse* muscle, [source: PMID:34795242 "we found a decrease in POSTN fragments in KO muscle samples, suggesting that cleavage of POSTN also occurs in vivo and it is impaired in KO intestines"]. The organoid rescue shows catalysis is
  required: [source: PMID:34795242 "these findings highlight that the enzymatic activity of MMP17 is necessary for the reparative growth of intestinal epithelium"]. The downstream claim is explicitly
  hypothetical in the authors' own words: [source: PMID:34795242 "we propose that MMP17 affects intestinal epithelial reprogramming after damage indirectly by cleaving diffusible factor(s) such as the matricellular protein PERIOSTIN"].
- **PMID:22262494** (Host 2012, Int J Cancer; abstract only). Human MT4-MMP active-site
  mutant in cancer cells: [source: PMID:22262494 "Through site directed mutagenesis MT4-MMP has been inactivated in cancer cells through Glutamic acid 249 substitution by Alanine in the active site."]
  Glu249 is exactly the `ACT_SITE` UniProt records, an independent confirmation that the
  catalytic machinery is real and used. The angiogenic switch and lung colonisation were
  abolished by the mutation [source: PMID:22262494 "All these effects were abrogated upon MT4-MMP inactivation."]
  The tumour assays themselves were xenografts in Rag1-deficient mice.

### Rodent and other species (flagged as such everywhere in the review)

- **PMID:10799478** (English 2000, JBC; abstract only). **Mouse** MT4-MMP. [source: PMID:10799478 "Mouse MT4-MMP (mMT4-MMP) expressed in COS-7 cells is located at the cell surface but does not show ability to activate pro-MMP2."] and [source: PMID:10799478 "The recombinant mMT4-MMP catalytic domain was also unable to activate pro-MMP2 and was very poor at hydrolyzing components of the extracellular matrix with the exception of fibrinogen and fibrin."] TNFα-convertase
  activity on peptide, GST-pro-TNFα fusion and in co-transfected COS-7 cells. Inhibited by
  TIMP-1, -2 and -3.
- **PMID:25963716** (Martín-Alonso 2015, Circ Res; abstract only). **Mouse** Mmp17 knockout:
  [source: PMID:25963716 "We also showed that Mmp17-mediated osteopontin cleavage regulated vascular smooth muscle cell maturation via c-Jun N-terminal kinase signaling during aorta wall development."]
  The human link is genetic, not functional: [source: PMID:25963716 "Screening of patients with inherited thoracic aortic aneurysms and dissections identified a missense mutation (R373H) in the MMP17 gene that prevented the expression of the protease in human transfected cells."]
- **PMID:15780640** (Patwari 2005, Osteoarthritis Cartilage; abstract only). **Bovine**
  cartilage explants. [source: PMID:15780640 "IL-1 treatment caused a major increase in MT4-MMP abundance in the tissue and medium."] Mannosamine (a GPI-synthesis inhibitor) blocked aggrecanolysis,
  the MT4-MMP rise and ADAMTS4 p68→p53 conversion together, so the inference that MT4-MMP
  processes ADAMTS4 rests on a pharmacological block of GPI anchoring, not on a direct
  assay. Not strong enough to support a peptidase-activator annotation.
- **PMID:17825051** (Rikimaru 2007, Genes Cells; not fetched — read via the Affinage record
  only). Reported as showing that LPS-induced TNFα release is unchanged in MT4-MMP-null
  mouse macrophages, i.e. **against** a dominant TNFα-sheddase role in vivo. This is why no
  TNF-production process term is proposed here; the claim is recorded as provider-sourced.

### Background / not relied on

- **PMID:8640782** (Puente 1996, Cancer Res; abstract only). The cloning paper, and the
  source of three TAS rows. It is a cDNA paper with **no enzyme assay**. It supports a
  domain-level statement [source: PMID:8640782 "The predicted amino acid sequence displays a similar domain organization as the remaining MMPs, including a prodomain with the activation locus, the zinc-binding site, and the hemopexin domain."] Its only functional content is an explicit
  hypothesis: [source: PMID:8640782 "The expression of MT4-MMP in leukocytes together with its putative membrane localization suggest that this enzyme could be involved in the activation of membrane-bound precursors of growth factors or inflammatory mediators such as tumor necrosis factor-alpha."] Note also that the transcript it reported was later shown to be
  a non-productive minor transcript (PMID:10471807: [source: PMID:10471807 "The minor one corresponded to the cDNA reported by Puente et al. and failed to express protein"]); it is UniProt isoform
  Q9ULZ9-2 "Short (Puente)".
- **PMID:14645246** (Rozanov 2004, JBC; abstract only). An **MT1-MMP** paper, and the source
  of two MMP17 TAS rows. It does mention this protein: [source: PMID:14645246 "Similar to MT1-MMP, the metalloproteinases MT2-MMP, MT3-MMP and MT4-MMP also degrade LRP."] That author statement
  supports `involved_in` proteolysis. It does not support an aminopeptidase activity —
  everything the paper reports is endoproteolysis of the LRP-515 subunit.
- **PMID:25320013** (Paye 2014, Cancer Res; abstract only). MT4-MMP associates with EGFR and
  enhances EGFR phosphorylation independently of its protease activity. **A published
  Editor's Note is attached to this paper (PMID:35180309, Cancer Res 2022;82(4):734,
  "Erratum for" PMID:25320013).** Its text could not be retrieved from Europe PMC (no
  abstract supplied), so the nature of the concern is unknown. No annotation in this review
  rests on this paper, and no receptor-binding term is proposed from it.
- **PMID:10471807** (Kajita 1999, FEBS Lett; abstract only). Identifies the real major
  transcript: [source: PMID:10471807 "the other is the major transcript that has an extended open reading frame and expressed 67 and 71 kDa translation products"].

## The gelatin / progelatinase-A contradiction

| Claim | PMID:10551873 (human CD) | PMID:10543448 (human CD) | PMID:10799478 (mouse CD + cells) | UniProt verdict |
|---|---|---|---|---|
| activates progelatinase A (pro-MMP2) | yes | no | no | "Not obvious if able to proteolytically activate progelatinase A." |
| cleaves gelatin | yes | no | "very poor" except fibrinogen/fibrin | listed among substrates **not** hydrolysed |
| cleaves collagens I-V | no | no | no | not hydrolysed |

Two independent preparations plus the curated UniProt judgement stand against one report.
The review therefore treats progelatinase-A activation as an over-annotation
(GO:0008047) and collagen catabolism as not inherited (GO:0030574), while recording
Wang's positive result verbatim as the adverse evidence and marking the finding
`DISPUTED` in `references[]`. The verdicts would need revisiting if MT4-MMP gelatinolysis
were reproduced.

## Phylogeny (PANTHER host blocked)

`data.pantherdb.org` is refused in this environment, so `just phylo` and `just
paint-losses` cannot run and no `MMP17-phylo.yaml` exists; the tree and alignment were not
inspected. What could be checked:

- The cached PAINT export `interpro/panther/PTHR10201/PTHR10201-paint.tsv` (snapshot
  2026-05-28) holds 16 IBD and 3 IRD rows. For all four IBA rows the seed list in the
  export was compared **item by item** with the GOA WITH/FROM column: after removing the
  `PANTHER:PTN…` node id the two lists are identical in every case (26, 11, 10 and 11 ids
  respectively), and the export's date (20260528) is the **same** as the GOA rows' DATE, so
  neither post-dates the other.
- Only one node carries losses: `PTN002230197` holds negated IRD rows for GO:0004222,
  GO:0030198 and GO:0030574 at taxon:40674 (Mammalia), all sourced from PTN001303987. MMP17
  still receives all three terms in the same-dated GOA snapshot, so that IRD does not lie
  on this gene's lineage. Which clade it prunes cannot be resolved (no
  `PTHR10201-tree-nodes.yaml` for this family and the host is blocked). The relevant point
  is procedural: **PAINT has already pruned exactly these three terms once inside Mammalia**,
  so the pruning requested here for the MT4-MMP branch is a mechanism the family already
  uses.
- `PTHR10201-entries.csv` is a 122-row representative-entry subset and so a lead, not
  proof. It places `Q9ULZ9,Matrix metalloproteinase-17,…,MMP17,603,PTHR10201:SF21,MATRIX
  METALLOPROTEINASE-17` beside mouse Q9R0S3 Mmp17 in the same subfamily, matching UniProt's
  own `PANTHER; PTHR10201:SF21` cross-reference. None of the GO:0030574 seeds resolvable in
  that subset sits in SF21: they are MMP2 (P08253, SF29), MMP9 (P14780, SF30) and MMP13
  (P45452, SF165), all verified through the EBI proteins API. The GO:0004222 node by
  contrast is seeded partly by other MT-MMPs (MMP14 P50281 SF24, MMP16 P51512 SF26), which
  is why the activity transfer is sound while the collagen transfer is not.
- A further negative check on the family: PAINT has GO:0005886 plasma-membrane IBDs at
  three Euteleostomi nodes and a GO:0031638 **zymogen activation** IBD at PTN002565544, and
  MMP17 receives none of them. Since an IBA follows mechanically from descent, MMP17 is not
  below the zymogen-activation node — PAINT itself already places MT4-MMP outside the
  clade that activates MMP zymogens. That is independent of the biochemistry and points the
  same way as the GO:0008047 verdict.

## Verdicts, row by row

| Term | Code | Verdict | One-line reason |
|---|---|---|---|
| GO:0004222 metalloendopeptidase activity | IBA, IEA, TAS | ACCEPT ×3 | Core; now with direct human catalysis (two 1999 CD papers, POSTN digestion, E249A) |
| GO:0006508 proteolysis | IEA, TAS | ACCEPT ×2 | Core process; no descendant of proteolysis is asserted anywhere here, so not TOO_GENERAL |
| GO:0008237 metallopeptidase activity | IEA | TOO_GENERAL | GO:0004222 is a strict is_a descendant and is asserted; the row's own signatures cannot reach the endo/exo distinction |
| GO:0008270 zinc ion binding | IEA, TAS | KEEP_AS_NON_CORE ×2 | True and as precise as the evidence goes; cofactor binding, not the informative activity |
| GO:0005576 extracellular region | IBA | ACCEPT | `is_active_in` is apt: the shed and matrix-bound enzyme cleaves extracellular substrates |
| GO:0005886 plasma membrane | IEA | ACCEPT | Correct and core; GPI anchor on Ser565, extracellular side |
| GO:0031012 extracellular matrix | IEA | KEEP_AS_NON_CORE | True (UniProt) but secondary to the cell-surface pool |
| GO:0030198 extracellular matrix organization | IBA | ACCEPT | Cleaves the matricellular ECM proteins periostin (human/human) and osteopontin (mouse) |
| GO:0030574 collagen catabolic process | IBA | **REMOVE** | Family role not inherited: collagens I-V not hydrolysed; gelatin disputed and rejected by UniProt |
| GO:0008047 enzyme activator activity | TAS | **MARK_AS_OVER_ANNOTATED** | Its reference states a hypothesis about shedding precursors, not enzyme activation; pro-MMP2 activation contradicted 2:1 |
| GO:0070006 metalloaminopeptidase activity | TAS | **REMOVE** | Categorically wrong: a matrixin endopeptidase; near-miss label for GO:0004222 |
| GO:0009897 external side of plasma membrane | IDA (NEW) | **NEW** | GPI anchor + PI-PLC release; adds the leaflet the SubCell mapping leaves open |

### Why GO:0070006 is the clearest defect

ParkinsonsUK-UCL made the identical `enables GO:0070006` TAS row on **all four** MT-MMPs
named in Rozanov's sentence, on the same day: MMP14 (P50281), MMP15 (P51511), MMP16
(P51512) and MMP17 (Q9ULZ9), each dated 20160816 (QuickGO by reference, 2026-12-22;
PMID:14645246 has 15 annotations in total, the rest on LRP1, LRPAP1 and the same four
proteases' proteolysis rows). So it is a deliberate four-row cohort, not a slip — which is
how it should be fixed, once for the cohort. GO:0070006 is defined as hydrolysis of "a
single N-terminal amino acid residue from a polypeptide chain" and sits under
GO:0004177 aminopeptidase activity / GO:0008238 exopeptidase activity; GO:0004222 sits
under GO:0004175 endopeptidase activity. The two are **siblings** under GO:0008237, not
parent and child (QuickGO ancestors, 2026-12-22), so this is not a granularity question:
all four proteins are M10A endopeptidases, and the paper reports endoproteolysis of the
LRP-515 subunit. Filed `WRONG_TERM` / `LABEL_WITHOUT_DEFINITION`, REPOINT to GO:0004222,
CONFIRMED.

### Why GO:0008047 is a query and not a correction

PMID:8640782 produced exactly three annotations in all of GOA, all on MMP17, all PINC,
all dated 20030904 — so there is no cross-family practice behind *this* row. But PINC did
make the same `GO:0008047` TAS row on MMP15 and MMP16 from PMID:7559440, another MT-MMP
cloning paper, and MMP14 — the one MT-MMP whose pro-MMP2 activation is textbook — carries
no enzyme-activator row at all (QuickGO, 2026-12-22, the five MT-MMP accessions queried
against GO:0008047 with descendants). That pattern is a lead that the term was read off
the cloning papers' speculative closing sentences, not proof that any one row is wrong, and
a TAS needs only an author statement, which could sit in a part of the 1996 paper not in
this cache. Hence MARK_AS_OVER_ANNOTATED with a `CHECK` defect at `PROBABLE`, not REMOVE.
Note also that GO:0008047 is "A molecular function regulator that increases a catalytic
activity" — Puente's sentence is about proteolytic release of cytokine and growth-factor
precursors, which is proteolysis, and the gene already carries GO:0006508 for that.

## Defects filed

1. `GO:0070006` row → PARKINSONSUK_UCL, WRONG_TERM, REPOINT → GO:0004222,
   LABEL_WITHOUT_DEFINITION, CONFIRMED (four-row cohort named).
2. `GO:0008047` row → PINC, WRONG_TERM, CHECK, SPECULATION_AS_ASSERTION, PROBABLE.
3. `GO:0030574` row → GO_CENTRAL, WRONG_TERM, CHECK (requested PAINT action: an IRD for
   GO:0030574 on the MT4-MMP branch), OVER_PROPAGATION, PROBABLE.
4. UniProt `CC:FUNCTION` → UNIPROT, MISSING_STATEMENT, ADD, PROBABLE: the comment predates
   the identification of osteopontin (2015) and periostin (2021) as substrates and names
   neither, while still carrying the 1996-era "May be involved in the activation of
   membrane-bound precursors of growth factors or inflammatory mediators" hypothesis.
5. Affinage `molecular_activity` → AFFINAGE, WRONG_TERM, REPOINT → GO:0004222, OTHER,
   CONFIRMED: grounds the activity in GO:0140096 / GO:0016787 (both several levels too
   broad) plus GO:0060089 molecular transducer activity, which is a different branch of the
   ontology from anything MT4-MMP has been shown to do.
6. Affinage `citations` → AFFINAGE, MISSING_STATEMENT, ADD, CONFIRMED: omits PMID:10551873
   and PMID:10543448, the only two direct biochemical studies of the **human** enzyme and
   the source of the live contradiction about gelatin and progelatinase A.
7. Affinage `localization` → AFFINAGE, MISSING_STATEMENT, ADD, PROBABLE: the narrative
   leads with "the first GPI-anchored MMP" but the grounding stops at GO:0005886 and names
   no side-of-membrane term.
8. Mouse `Mmp17` rows → MGI, WRONG_REFERENCE, CHECK, OTHER, CONFIRMED: filed on the
   `PMID:25348153` reference entry, with `record` naming both mouse rows. See the section
   below.

## The mouse Mmp17 rows on PMID:25348153

The **mouse** orthologue Q9R0S3 carries exactly two experimental rows, both IMP from
PMID:25348153 with allele MGI:3777020, assigned by MGI: `GO:0001822` kidney development and
`GO:0042756` drinking behavior. PMID:25348153 is "GPR18 is required for a normal CD8αα
intestinal intraepithelial lymphocyte compartment" (Wang, Sumida & Cyster 2014, J Exp Med).
Its **full text is cached here**, and a case-insensitive search of it returns no occurrence
of "Mmp17", "MMP-17", "MT4" or "metalloprotein" anywhere, and no mention of kidney; the only
"drinking" in the paper is BrdU drinking water used to measure IEL turnover. Both rows look
mis-attributed, and because the full text was read the claim does not depend on anything
unseen.

**Which field is at fault.** QuickGO by reference (2026-12-22) returns **thirteen** rows for
PMID:25348153. Eleven of them are sound and are on the paper's actual subjects: `Gpr18`
(Q8K1Z6) with allele MGI:5708707 on `GO:0002300`, `GO:0002305`, `GO:0002689` and `GO:0032720`,
`Ccr9` (Q9WUT7) with allele MGI:3654108 on `GO:0002305`, and four `GO:0030595` leukocyte
chemotaxis IDA rows on `S1pr1`, `Cnr2`, `Cxcr5` and `Gpr183`. So the paper is correctly in
MGI's system and was curated competently; only the two `Mmp17` rows are out of place, and they
carry a different allele. Gene, allele and both terms form one coherent set — kidney
development and drinking behaviour are the phenotypes of an *Mmp17* mutant, not of this
paper's subject — so the likeliest single error is a **mis-keyed reference** on a genuine
Mmp17 phenotype annotation, not a curation of this paper that landed on the wrong gene. That
is why the defect is filed as `WRONG_REFERENCE` with `slot: DB:Reference`, rather than as
`WRONG_GENE_PRODUCT` with `slot: DB_Object_ID`.

Allele MGI:3777020 is the trace that would settle it, and it is **not** one of the alleles this
paper used. `informatics.jax.org` and `alliancegenome.org` are blocked in this environment, so
which gene it belongs to could not be checked here; it is offered to MGI as a candidate lead,
not as a conclusion. `requested_change` is therefore `CHECK`: repoint `DB:Reference` on both
rows if the intended publication can be identified from the allele, otherwise delete both.

**Where it is filed.** On the `PMID:25348153` reference entry, as
`references[].reference_review.source_defects`, with `record` naming both mouse rows. There is
no enclosing annotation to hang it on, because nothing on the human gene descends from these
two rows, and `docs/source_defects.md` defines `record` as the id of the defective record when
it is not the enclosing annotation. `export_source_defects.py` collects reference-level defects,
routes them by `resource` alone, and heads the report with `record` when it is set, listing
this review's own gene separately as **Subject**, so the MGI report comes out correctly. Note
that the schema's `slot_usage` for this slot describes it as being for errors in a cited
source's own curated *text* and names only the three `*_STATEMENT` defect types; that note
describes the common case rather than constraining it, and nothing in validation keys on it
(`source_statement_defects.py` fires only on `WRONG_STATEMENT` and `OUTDATED_STATEMENT`). If
the maintainers would rather keep that slot narrow, this defect needs a home of its own in the
schema for orthologue-row defects found during a review.

## Curation gaps (not knowledge gaps)

These are things a curator could close by reading and annotating, so under `CLAUDE.md`'s "A
curation gap is not a knowledge gap" they are recorded here rather than as `knowledge_gaps`
entries in the review.

- **Neither physiological substrate of MMP17 is recorded in GO, in any species.** Osteopontin
  (2015, PMID:25963716) and periostin (2021, PMID:34795242) are the best-supported facts about
  this enzyme, and QuickGO by reference returns zero annotations in any species for either
  paper, as it does for every other paper that assayed the protein. Every row GOA holds for
  this gene is either a phylogenetic or signature inference or a 1996-to-2004 author statement,
  so the curated picture is that of a generic collagenolytic MMP — close to the opposite of
  what the protein does. The enzyme itself is not in doubt: two independent human
  catalytic-domain preparations are active, the catalytic glutamate is mapped and its
  substitution abolishes function in vivo, the substrate exclusions are measured, and nine
  periostin cleavage sites are identified by mass spectrometry. **To close it:** curate
  PMID:10543448, PMID:10551873, PMID:10567400, PMID:25963716 and PMID:34795242 for human and
  mouse MMP17, and record the substrate relationships as `has_input` on a GO-CAM activity,
  since GO has no cleavage term for either substrate. Also raised as `suggested_questions` #3.

## Open questions

- Does human MT4-MMP cleave gelatin or activate progelatinase A? One of the two 1999
  catalytic-domain papers has to be wrong, and nobody has repeated the experiment in 26
  years. UniProt sides with the negative.
- Is Asn318 the single N-glycosylation site (PMID:28531887, via the Affinage record) or are
  there two? UniProt's feature table predicts `CARBOHYD` at both 137 and 318, both
  `ECO:0000255`, and GlyCosmos/GlyGen report two sites. Not filed as a defect: the
  experimental paper was not read here.
- The osteopontin and periostin substrate relationships are the two best-supported pieces
  of MT4-MMP biology and neither is in GO for any species. The GO mechanism for a substrate
  lives on the enzyme (`has input`), so a GO-CAM activity would be the right home; there is
  no GO-CAM for MMP17 (`gocams/index.tsv` holds no Q9ULZ9 row).
- UniProt cross-references Reactome `R-HSA-1592389` "Activation of Matrix
  Metalloproteinases", but GOA carries **no** Reactome row for this gene, so there is no
  Reactome-sourced annotation to judge. The cached `reactome/R-HSA-1592389.md` is a
  28-line pathway summary that does not name MMP17 or list participants; its one relevant
  sentence is generic to MT-MMPs ("Most are secreted from the cell, or in the case of
  membrane type (MT) MMPs become plasma membrane associated, as inactive proenzymes."), so
  nothing is quoted from it in the review.
- The non-proteolytic EGFR association (PMID:25320013) would be the one molecular function
  outside proteolysis, but that paper now carries an Editor's Note whose content is not
  retrievable here, and the finding has not been reproduced by another group. Deliberately
  not annotated.
