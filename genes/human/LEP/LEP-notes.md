# LEP (leptin) curation notes

Deep research: `LEP-deep-research-falcon.md` (Falcon, second attempt; the first timed out) completed after
the review was drafted and is consistent with it; the review was written from cached publications and UniProt, with
literature located through PubMed.

## Core biology

- Leptin is a secreted four-helix-bundle cytokine-like hormone made mainly by adipocytes
  [PMID:7984236 "The ob gene product may function as part of a signalling pathway from adipose tissue that acts to regulate the size of the body fat depot."].
- It circulates in plasma and acts as an endocrine signal of fat stores; recombinant protein
  reduces food intake and raises energy expenditure in ob/ob mice
  [PMID:7624777 "The protein reduced food intake and increased energy expenditure in ob/ob mice."].
- Receptor: LEPR (OB-R), a class I cytokine receptor
  [PMID:8548812 "OB-R is a single membrane-spanning receptor most related to the gp130 signal-transducing component of the IL-6 receptor"].
  Leptin assembles 3:3 LEPR complexes
  [PMID:36959263 "Leptin induces type I cytokine receptor assemblies featuring 3:3 stoichiometry"].
- Human genetics: homozygous LEP frameshift causes severe early-onset obesity
  [PMID:9202122 "The severe obesity found in these congenitally leptin-deficient subjects provides the first genetic evidence that leptin is an important regulator of energy balance in humans."].
- Leptin replacement corrects appetite, puberty (via gonadotropins), thyroid axis and T cell defects
  [PMID:12393845 "Leptin deficiency was associated with reduced numbers of circulating CD4(+) T cells and impaired T cell proliferation and cytokine release"].

## Curation approach

- Core: hormone activity / leptin receptor binding (MF); leptin-mediated signaling pathway,
  negative regulation of appetite by leptin-mediated signaling pathway, energy homeostasis (BP);
  extracellular region (CC).
- Reproductive, immune, angiogenic, bone and other peripheral effects are kept as non-core:
  they are real consequences of LEPR activation in target cells.
- Ortholog-transferred "response to X" terms mostly describe regulation of LEP expression
  (leptin levels respond to nutrition, insulin, hormones), not leptin function; marked over-annotated.
- Cytosol and DNA binding contradict a signal-peptide secreted hormone; removed.
- "cellular response to leptin stimulus" (IDA, MCF7) describes the responding cells, not the
  ligand; modified to leptin-mediated signaling pathway.
- Two IDA annotations from PMID:17957153 (placenta development; positive regulation of
  developmental growth) cannot be reconciled with the cached abstract (cord leptin unrelated to
  neonatal feeding); left UNDECIDED rather than removed, since the full text is not cached.
- GO:0005615 extracellular space is obsolete in the current GO release; core location uses
  GO:0005576 extracellular region.

## 2026-12-29 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

LEP had 45 substantive negative verdicts resting on two premises, each repeated verbatim across many
rows. Both fail, and the second one fails in a way that is now familiar from this re-audit.

### "Leptin acts on this process only indirectly, as an extracellular ligand that acts through LEPR"

Eighteen rows. **That is how a hormone works, not a defect in the annotation**, and GO does not treat
it as one. The comparator check the project prescribes settles the practice:

- **INS** carries **41 experimental "regulation of" process rows**, including `positive regulation of
  cytokine production` (IDA), `negative regulation of gene expression` (IDA), `positive regulation of
  cell population proliferation` (IDA).
- **GH1** carries nine, including `positive regulation of receptor internalization` (IDA) and
  `positive regulation of D-glucose transmembrane transport` (IDA).

Annotating a secreted hormone to the processes its receptor signalling regulates is consistent GO
practice; the premise applied here would strip insulin of 41 annotations.

### "An ortholog-transferred (Ensembl Compara) annotation that most plausibly reflects rodent data"

Checked: **every one of the 38 terms projected from rat *Lep* (`P50596`) or mouse *Lep* (`P41160`) has
an experimental donor** — an RGD, MGI, BHF-UCL or UniProt IDA, IMP or IEP from a named study — and not
one rests on another prediction. The rodent data is there; it is the premise that was not checked.
This is the third gene in the pass (after ZC3H12A and PTN) where a blanket dismissal of Ensembl
projections turned out to sit on top of a complete set of experimental donors.

### Outcome: 29 kept, 10 repointed, 1 too general, 5 negatives surviving

**`MODIFY`, not mark-down, for participation terms that should be regulation terms.** Ten rows state
participation in a process leptin does not itself carry out, and the row's own evidence shows it
*regulating* that process, with the direction named in the donor's title:

| row | from | to | donor evidence |
|---|---|---|---|
| #9 | cardiac muscle hypertrophy | `GO:0010613` | "Leptin induces hypertrophy through activating the peroxisome proliferator-activated…" |
| #34 | lipid metabolic process (IBA) | `GO:0019216` | regulation of body fat stores |
| #35 | phagocytosis | `GO:0050766` | "Leptin regulates proinflammatory immune responses" |
| #45 | fatty acid catabolic process | `GO:0046321` | "Leptin activates cardiac fatty acid oxidation…" |
| #74 | intracellular signal transduction | `GO:1902533` | leptin initiates the cascade; LEPR runs it |
| #75 | bone mineralization in bone maturation | `GO:1900159` | peripheral leptin raised bone length and density |
| #102 | intestinal absorption | `GO:1904479` | "Leptin inhibits glucose intestinal absorption via PKC, p38MAPK…" |
| #103 | leukocyte tethering or rolling | `GO:1903238` | "Leptin induces an inflammatory phenotype in lean Wistar rats" |
| #122, #123 | bone growth | `GO:0030279` | "Leptin inhibits bone formation through a hypothalamic relay" |

The bone rows point in opposite directions on purpose: leptin's **central** action restrains bone
formation [PMID:10660043] while **peripheral** administration increased bone length and mineral
density in an IUGR rat model [PMID:21353474]. That duality is well documented and the two sets of rows
are not in conflict.

Eleven **response-to-X** rows are kept non-core on the same convention confirmed twice earlier in this
pass (`GO:0097398` on IL1B, `GO:1904644` on LRRK2): the donors are rat IEP rows from studies in which
the named agent changes leptin expression or secretion — vitamin C inhibits leptin secretion
[PMID:20400526], retinoic acid elevates its expression [PMID:19212007], vitamin E regulates
adipocytokine expression [PMID:20404018], and so on.

### The intracellular rows are where the negatives were right — and one is a clean catch

- **`GO:0003677` DNA binding (`REMOVE`)** — the mouse donor is an MGI **IDA** from an adipocyte lncRNA
  transcriptome study. Its one DNA result: *"Direct interaction was detected between **DNA loci** of
  Lnc-leptin and Lep in mature adipocytes, which diminished upon Lnc-leptin knockdown."* That is an
  **enhancer–promoter chromatin contact between two genomic loci**, in which the *Lep* locus is one
  end; the leptin protein takes no part. Leptin is a signal-peptide-bearing secreted four-helix
  cytokine that never reaches DNA, so no unread part of the paper could support this. Recorded as a
  `CONFIRMED` `WRONG_TERM` against MGI with `requested_change: DELETE_ROW` — the row propagates to
  human and other species by Ensembl projection.
- **`GO:0005829` cytosol ×2 (`REMOVE`)** — the rat donor is an ARUK-UCL IDA from "Megalin mediates the
  transport of leptin across the blood–CSF barrier". Receptor-mediated **transcytosis** carries the
  protein through the cell in vesicles, never free in the cytosol. `PROBABLE` `WRONG_TERM` query.
- **`GO:0005737` cytoplasm** — stays marked. The mouse IDA is from a leptin transcription/secretion
  study, so what was seen intracellularly is hormone in transit through the secretory pathway. Transit
  is not residence, and the cytoplasm policy forbids accepting or repointing it.
- **`GO:0006114` glycerol biosynthetic process** — stays marked on the participation argument: the rat
  IDA is "Leptin induces nitric oxide-mediated inhibition of lipolysis and glyceroneogenesis", i.e.
  leptin *inhibits* glycerol synthesis by the adipocyte. Unlike the other nine, this one cannot be
  repointed: **GO has no regulation term for glycerol biosynthesis at this granularity** (regulation
  of gluconeogenesis and regulation of triglyceride biosynthesis name different processes). Recorded
  here as an ontology gap rather than filled with an ill-fitting id.

`GO:0051051` negative regulation of transport becomes `TOO_GENERAL`: both `GO:0070093` and
`GO:2000486`, retained here, are verified descendants of it.

### Tooling note (second occurrence)

A quote ending "activation of PPAR" failed `linkml-reference-validator` because the source reads
"PPARγ" and matching is whole-word. As with the KCNQ1 case, the scratch substring checker passed it.
Truncate quotes at a word boundary, and verify with the project validator.
