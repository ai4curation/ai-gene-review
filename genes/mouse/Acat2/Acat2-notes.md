# Acat2 (mouse) review notes

UniProt Q8CAY6 (THIC_MOUSE), MGI:87871, 397 aa, cytosolic acetoacetyl-CoA thiolase.
PANTHER PTHR18919:SF107. No deep-research provider file exists (no provider keys in this
environment); these notes are my own literature work. The human ortholog review is
`genes/human/ACAT2`, and the mitochondrial paralog is `genes/human/ACAT1`.

## Nomenclature hazards

Two of them, both serious for this gene.

1. **Acat2 vs Soat2.** O88908 (SOAT2_MOUSE, sterol O-acyltransferase 2) carries `Acat2` as a
   gene synonym. Most mouse papers that say "ACAT2" - ACAT2-deficient mice, ACAT2 inhibitors,
   intestinal cholesterol esterification, hepatic cholesteryl-ester secretion - are about
   Soat2, an ER membrane enzyme with a different reaction. Every paper cited below was checked.
2. **Acat2 vs Acat3, and Tcp-1x.** Mouse has two tandem copies on chromosome 17, `Acat2`
   (MGI:87871) and `Acat3` (MGI:109182, Q80X81, also PTHR18919:SF107), 97.7% identical to each other
   (`Acat2-bioinformatics/RESULTS.md`). Acat2's older symbols include `Tcp-1x` and `Tcp1-rs1`,
   from the t-complex cDNA work [source: PMID:2055458 "Northern blotting has revealed that the Tcp-1x gene is expressed abundantly in liver where two transcripts are detectable and hybrid selection shows that the gene codes for a 37 kDa protein."], which is why UniProt lists
   PMID:2055458 as a partial sequence source. MitoCarta's human-ortholog column assigns human
   ACAT2 (GeneID 39) to Acat3 rather than Acat2; the PANTHER 19.0 tree puts the two in one
   murine duplication node (PTN000432140) below Euarchontoglires, so both are co-orthologs of
   human ACAT2 and neither is "the" ortholog. An independent recent paper reports hepatic
   overexpression and knockout of Acat3 with cholesterol and bile-acid phenotypes resembling
   those of Acat2 (PMID:42264322, abstract only), which fits redundant co-orthologs.

## Literature search (2026-12-19)

Europe PMC queries:

- `(Acat2 OR ACAT2) AND ("acetyl-CoA acetyltransferase 2" ...) AND (knockout OR deficient OR
  null)`: 409 hits; after filtering out Soat2 papers, the mouse-specific ones are hepatic Acat2
  overexpression (PMID:36378328, full text) and Acat2 in liver regeneration (PMID:41956420,
  abstract).
- `(Acat3 OR "acetyl-Coenzyme A acetyltransferase 3") AND mouse`: 76 hits; the only functional
  one is PMID:42264322 (abstract).
- `TITLE:"acetoacetyl-CoA thiolase" AND (cytosolic OR cytoplasmic)`: 23 hits; the rat enzyme
  kinetics (PMID:4156910) is the source of the ISO rows and was read.
- No Acat2 germline or conditional knockout mouse was found. The MGI GO-CAM rows that look like
  mouse Acat2 mutant phenotypes are not (see below).

## Mouse biology

- Expression. Highest in brown adipose tissue, then liver and kidney [source: PMID:36378328 "Acat2 mRNA levels were highest in brown adipose tissue (BAT), followed by lower expression levels in liver and kidney (Fig. 1a)"], and reduced in liver after 10 weeks of high-fat feeding. The
  older Tcp-1x work also found abundant liver expression (PMID:2055458).
- Hepatic overexpression. AAV9-delivered Acat2 (coding sequence from NM_009338, the Acat2 mRNA)
  under a liver-specific promoter lowered serum cholesterol, improved glucose tolerance, and
  raised the mRNA of downstream cholesterol-synthesis genes while lowering ketogenic ones
  [source: PMID:36378328 "Cholesterol biosynthesis-related genes, such as Mvk, Idi1, Fdps, Fdft1, Cyp51a1, Msmo1 and Dhcr7 were upregulated (Fig. 6a)"] [source: PMID:36378328 "These data indicate that Acat2 overexpression improves glucose tolerance and decreases serum cholesterol levels in mice."]. This is a gain-of-function transcriptional/metabolic study; it does not assay thiolase
  activity or localisation.
- Liver regeneration. Hepatocyte proliferation after partial hepatectomy requires Acat2, and the
  requirement is catalytic [source: PMID:41956420 "Supplementation with a wild type, but not a catalytically inactive, Acat2 rescued the deficiency of proliferation in hepatocytes depleted of GATA4"] [source: PMID:41956420 "liver specific Acat2 knockdown dampened liver regeneration and exacerbated liver injury in mice"]. Abstract only, and the paper does not say which residue was
  mutated; the catalytic-mutant rescue is nonetheless the best mouse evidence that the enzymatic
  activity is what matters. Treated as support for the activity being used in vivo, not as a
  separate molecular-function row (no activity assay is described in the abstract).
- Rat ortholog. The cytosolic enzyme was purified from rat liver and its mechanism worked out
  [source: PMID:4156910 "Cytoplasmic acetoacetyl-CoA thiolase was highly purified in good yield from rat liver extracts."], with the thiolysis direction about twentyfold faster than condensation
  [source: PMID:4156910 "When saturated with substrate the rate of acetoacetyl-CoA synthesis is 0.055 times the rate of acetoacetyl-CoA thiolysis."] and a role proposed in steroid biosynthesis
  [source: PMID:4156910 "The kinetic mechanism of cytoplasmic thiolase is discussed in terms of its proposed role in steroid biosynthesis."].

## The MGI GO-CAM-derived rows

Nine rows on this gene come from the three MGI GO-CAM models of mouse cholesterol and GGPP
synthesis (67c10cc400008232 cholesterol via desmosterol, 682fbcd000004876 via lathosterol,
68b0f0d000003768 GGPP). In those models the Acat2 activity is `enabled_by MGI:87871`,
`GO:0003985`, `occurs_in GO:0005829`, nested `part_of GO:0019287 -> GO:0036197 -> GO:0006695`.
The evidence on the enabling edge is the rat ISO (ECO:0000266, PMID:4156910, RGD:1359366). The
evidence on the process-to-process edges is pathway-level papers about *other* genes, and the
GPAD export turns each into an IMP or IDA row on every enzyme in the model:

| row | cited paper | what the paper actually did |
|---|---|---|
| GO:0006695 IMP | PMID:18669642 (WITH MGI:3811923) | Hsd17b7 knockout; the WITH allele is Hsd17b7 tm1Gibo |
| GO:0006695 IMP, GO:0033386 IMP | PMID:35671633 | ursolic acid inhibits HMGCS1 |
| GO:0036197 IMP | PMID:33109681 | liver-specific Hmgcr (and Dhdds) deletion |
| GO:0019287 IDA x2, GO:0036197 IDA | PMID:36378328 | hepatic Acat2 overexpression (this gene) |

Batch 1 recorded this as a cohort source defect on mouse Mvk, Pmvk and Mvd
(`genes/mouse/Mvk/Mvk-ai-review.yaml`, the PMID:18669642 row). The same cohort covers Acat2 and
Hmgcs1, so each review raises it once on its PMID:18669642 row and cross-references rather than
repeating it. For Acat2 the GO:0019287 and GO:0036197 rows cited to PMID:36378328 are different:
that paper *is* about this gene, so the IDA code is defensible even though the measurement is
overexpression plus transcript levels rather than a direct assay of the step.

## Localization

- All location rows are cytosol or cytoplasm by transfer from human ACAT2 or rat Acat2, plus one
  mitochondrion HDA from the MitoCarta discovery paper (PMID:18614015). That paper's own text is
  explicit about the limitation of the crude-mitochondria approach [source: PMID:18614015 "MS-based approaches struggle with distinguishing genuine mitochondrial proteins from co-purifying contaminants, and published reports exhibit up to 41% false positive rates"], and the published
  MitoCarta inventory it produced excludes Acat2: list value 0, MitoCarta2.0 FDR 0.224, no TargetP
  signal, no MS/MS tissue count, while Acat1 is included with FDR 0.003 and matrix sub-localisation
  (`Acat2-bioinformatics/RESULTS.md`). So the HDA row rests on a peptide detection the authors'
  own classifier rejected. Marked MARK_AS_OVER_ANNOTATED rather than REMOVE: the peptides were
  seen, and Acat2's 97.7% identity to Acat3 means shared peptides cannot be excluded either.
- Mouse Acat2 has no mitochondrial presequence (UniProt annotates none; TargetP in MitoCarta
  gives no score), and the catalytic triad positions are identical to human ACAT2.

## Annotation decisions (summary)

- GO:0003985 (IBA, IEA, ISO x3): accept, core. The rat ISO (PMID:4156910) is a transfer between
  orthologs, 96% identical, with all three catalytic residues conserved.
- Cytosol: `is_active_in` ISO accepted as the core location; the cytoplasm ISO rows are
  TOO_GENERAL beside it, matched by qualifier (`is_active_in` cytosol covers the `is_active_in`
  cytoplasm row; `located_in` cytosol covers the `located_in` cytoplasm row).
- Generic acyltransferase IEA rows (InterPro): TOO_GENERAL.
- GO:0019287 IDA x2: accept, core process.
- GO:0006695 and GO:0033386: KEEP_AS_NON_CORE (downstream outputs), as in batch 1.
- GO:0036197 zymosterol biosynthetic process: MARK_AS_OVER_ANNOTATED, as batch 1 did for Mvk,
  Pmvk and Mvd. Zymosterol is more than a dozen steps downstream and GO places its biosynthesis
  beside cholesterol biosynthesis, not inside it.
- GO:0006631 fatty acid metabolic process (UniPathway): MARK_AS_OVER_ANNOTATED, with the same
  reasoning and source defect as the human review.
- GO:0005739 mitochondrion HDA: MARK_AS_OVER_ANNOTATED (above).
