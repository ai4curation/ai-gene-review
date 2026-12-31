# SLC25A32 (MFT/MFTC) — review notes

UniProt: Q9H2D1 (S2532_HUMAN). Gene symbol SLC25A32; synonyms MFT, MFTC. Human, NCBI:txid9606.
315 aa, ~35.4 kDa, six-TM mitochondrial carrier with three Solcar repeats (SLC25 family, TC 2.A.29).

## Identity and family
- Member of the mitochondrial carrier (SLC25) family; three Solcar repeats and six predicted
  transmembrane helices [source: file:human/SLC25A32/SLC25A32-uniprot.txt "Belongs to the mitochondrial carrier (TC 2.A.29) family"] (TRANSMEM 1..6; REPEAT Solcar 1/2/3).
- InterPro: IPR002067 (MCP), IPR018108 (MCP_transmembrane), IPR044712 (SLC25A32-like); PANTHER PTHR45683;
  Pfam PF00153 (Mito_carr x3). TCDB 2.A.29.10.2.

## Function — the key twist (folate vs FAD)
- **Originally identified as the mitochondrial FOLATE transporter (MFT).** Cloned by complementation of the
  glyB CHO glycine-auxotroph phenotype; restored folate accumulation in mitochondria
  [source: PMID:10978331 "reinstated folate accumulation in the mitochondria of transfected cells"].
- The glyB defect is a point mutation (Gly192Glu) in a predicted TM domain of the hamster mft, abolishing
  mitochondrial folate transport and creating a glycine requirement
  [source: PMID:15140890 "a point mutation in an inner mitochondrial membrane protein required for transport of folates into mitochondria"] [source: PMID:15140890 "the glyB mft mutation identified a region of this mitochondrial folate carrier vital to its transport function"].
- **Later shown to function primarily as a mitochondrial FAD transporter.** MFT (SLC25A32) — but not the
  N111 candidate — complemented the yeast FLX1 (FAD carrier) mutant, identifying it as the human
  mitochondrial FAD transporter, with a proposed role in MADD-like disease
  [source: PMID:16165386 "only the previously described mitochondrial folate transporter (MFT) was able to functionally complement the FLX1 mutant"] [source: PMID:16165386 "we report the identification of the human mitochondrial FAD transporter"].
- Mouse genetics decisively separated the two substrates: patient-derived knock-in and knockout mice showed
  that SLC25A32 disease mutations block mitochondrial FAD uptake, NOT folate uptake
  [source: PMID:35727412 "None of the Slc25a32 mutations hindered the mitochondrial uptake of folate. Instead, the mitochondrial uptake of flavin adenine dinucleotide (FAD) was specifically blocked"].
- Reduced matrix FAD impairs flavoenzymes (fatty-acid β-oxidation, amino-acid metabolism) and damages DLD
  (dihydrolipoamide dehydrogenase) of the glycine cleavage system, causing glycine accumulation, reduced
  glycine-derived formate, and downstream disruption of folate-mediated one-carbon metabolism
  [source: PMID:35727412 "a subunit of glycine cleavage system-dihydrolipoamide dehydrogenase damaged, resulting in glycine accumulation and glycine derived-formate reduction, which further disturbed folate-mediated one-carbon metabolism, leading to 5-methyltetrahydrofolate shortage"].
- UniProt captures this reappraisal explicitly:
  [source: file:human/SLC25A32/SLC25A32-uniprot.txt "Initially postulated to transport folate based on complementation evidence, but it was latter shown to rather function as a FAD transporter indirectly affecting folate levels and folate-mediated one-carbon metabolism in mitochondria"].
- UniProt FUNCTION: FAD translocation across the IMM into the matrix, "where it acts as a redox cofactor to
  assist flavoenzyme activities ... including fatty acid beta-oxidation, amino acid and choline metabolism
  as well as mitochondrial electron transportation. In particular, provides FAD to DLD dehydrogenase of the
  glycine cleavage system" [file:human/SLC25A32/SLC25A32-uniprot.txt].
- Transport reaction (NOT enzymatic catalysis): FAD(in) = FAD(out), Rhea:RHEA:76535
  [source: file:human/SLC25A32/SLC25A32-uniprot.txt "Reaction=FAD(in) = FAD(out); Xref=Rhea:RHEA:76535"].

## Interpretation for GO
- **Core MF = GO:0015230 FAD transmembrane transporter activity** (IMP PMID:35727412, IMP PMID:16165386,
  IBA GO_Central). This is the best-supported, most specific transporter activity.
- **Folate/folic acid transporter activity (GO:0008517, Reactome TAS)** reflects the original (now-superseded
  as *primary*) model. SLC25A32 does still influence mitochondrial folate levels — but indirectly, via FAD →
  one-carbon metabolism — and mouse data show its disease mutations do not block folate uptake itself. Keep as
  non-core (it is curator-asserted TAS; folate handling remains a real physiological association), not a REMOVE.
- **Nucleotide transport / nucleotide transmembrane transporter activity (GO:0006862, GO:0015215; IEA from
  InterPro/ARBA)** are over-general ancestors of the specific FAD (a flavin dinucleotide) activity — not the
  informative function. MARK_AS_OVER_ANNOTATED.

## Localization
- Mitochondrion inner membrane, multi-pass
  [source: file:human/SLC25A32/SLC25A32-uniprot.txt "Mitochondrion inner membrane"] [source: file:human/SLC25A32/SLC25A32-uniprot.txt "Multi-pass membrane protein"].
  Supported by IDA (PMID:29666258 mitochondrion; mutant retains mito localization), IGI (PMID:15140890),
  ISS, IBA, and Reactome TAS. Core CC = GO:0005743 mitochondrial inner membrane.
- Ubiquitous / low tissue specificity expression [source: file:human/SLC25A32/SLC25A32-uniprot.txt "Ubiquitous"].

## Disease
- **RREI — Exercise intolerance, riboflavin-responsive (MIM:616839), autosomal recessive**
  [source: file:human/SLC25A32/SLC25A32-uniprot.txt "Exercise intolerance, riboflavin-responsive (RREI)"].
  Variants (e.g. R147H, Y174C, K235R) reduce FAD transport / flavoenzyme (SDH, G3PDH) activity; riboflavin
  responsive "SLC25A32 Mutations and Riboflavin-Responsive Exercise Intolerance" (PMID:26933868) (title) (UniProt VARIANT notes).
- **NTD — Neural tube defects susceptibility (MIM:182940)** [source: file:human/SLC25A32/SLC25A32-uniprot.txt "Neural tube defects (NTD)"]. Slc25a32 knockout mice die in utero with folate-resistant cranial NTDs
  rescued by formate; a biallelic LOF human NTD case was found
  [source: PMID:29666258 "gene trap inactivation of Slc25a32 (Mft) in mice induces NTDs that are folate (5-methyltetrahydrofolate, 5-mTHF) resistant yet are preventable by formate supplementation"] [source: PMID:29666258 "identified biallelic loss of function SLC25A32 variants in a cranial NTD case"].

## Annotation-specific notes
- PMID:21956163 (chronic alcohol / liver mito folate uptake): IDA mitochondrion. Abstract concerns MFT
  expression/regulation and mitochondrial folate uptake in rat liver / HepG2; supports mitochondrial
  localization and the folate-uptake association [source: PMID:21956163 "Transport of folate from the cytoplasm into the mitochondria is via a specific carrier-mediated process involving the mitochondrial folate transporter (MFT)"].
- PMID:34800366 HTP mitochondrion: large-scale high-confidence mitochondrial proteome; supports the
  mitochondrion location as a bulk-proteomics call (does not name substrate).
- Reactome R-HSA-200680 / R-HSA-200720 model SLC25A32 as reversible THF transporter between cytosol and
  matrix (curator TAS); folic acid transporter activity + IMM location. Historical/consensus folate model —
  keep as non-core.

## 2026-12-12 — re-action of the generic nucleotide rows, and what the IEA mappings actually are

Recording two corrections to the entries above, so the earlier text is not read as current.

**GO:0006862 / GO:0015215 are now TOO_GENERAL, not MARK_AS_OVER_ANNOTATED.** The "Function" section
above still reads "MARK_AS_OVER_ANNOTATED" for these two. That was wrong, and the review now marks
both `TOO_GENERAL`: the terms are true of this gene, just uninformative once the specific activity is
asserted. The entailment is strict and stays within one aspect each, checked against the ontology
(OLS, 2026-12-12):

- biological_process: `GO:1990548` *is_a* `GO:0035350` FAD transmembrane transport *is_a* `GO:1901679`
  nucleotide transmembrane transport *is_a* `GO:0006862` nucleotide transport (and `GO:1901679` *is_a*
  `GO:0055085`, which covers the two transmembrane-transport rows).
- molecular_function: `GO:0015230` *is_a* `GO:0015215`, directly.

An earlier draft of the review claimed `GO:0015230` had `GO:0006862` among its ancestors. It cannot:
`GO:0015230` is MF and `GO:0006862` is BP, and GO's aspects are disjoint under *is_a*/*part_of*. FAD
being a flavin **di**nucleotide is what puts the FAD terms under the nucleotide terms within each
aspect; it does not link across them.

**The IEA mappings are not the ones the review first named.** Read off the `WITH/FROM` column of
`SLC25A32-goa.tsv`:

| row | actual WITH/FROM |
|---|---|
| `GO:0006862` IEA GO_REF:0000002 | `InterPro:IPR044712` only |
| `GO:0055085` IEA GO_REF:0000002 | `InterPro:IPR002067` + `InterPro:IPR044712` |
| `GO:0015215` IEA GO_REF:0000117 | `ARBA:ARBA00027812` |
| `GO:0005739` IEA GO_REF:0000120 | `ARBA:ARBA00026962` + `UniProtKB:Q8BMG8` + `ensembl:ENSMUSP00000022908` |
| `GO:0005743` IEA GO_REF:0000044 | `UniProtKB-SubCell:SL-0168` |

`IPR018108` is cited by no row for this gene at all. Two consequences worth keeping:

1. The `GO:0006862` row rests on **IPR044712, the substrate-specific SLC25A32-like signature** — not on
   a generic carrier signature. So InterPro2GO is taking a family-specific signature and emitting a
   generic *nucleotide transport* term when it had the information to be specific. That is a reportable
   InterPro2GO mapping defect rather than a limitation of the evidence on this gene.
2. The `GO:0005739` GO_REF:0000120 row rests on an **ARBA rule plus the mouse ortholog**, not on the
   UniProt Mitochondrion keyword (that is the separate GO_REF:0000044 row). Per CLAUDE.md an ARBA
   association is an unvetted prediction, so that row is kept on the gene's own IDA/HTP evidence and
   UniProt's curated location, not on the strength of its mapping.

**One line of evidence, not two, for the inner membrane by similarity.** The `GO:0005743` ISS row
(`GO_REF:0000024`) and the `GO:0005743` IGI row both carry `UniProtKB:Q6IZB5` as `WITH/FROM` and both
trace to PMID:15140890. The "Localization" section above lists IGI and ISS separately, which is right
as a list of rows but should not be read as two independent confirmations.

**Still open.** The two `GO:0008517` folate-transporter-activity TAS rows remain `KEEP_AS_NON_CORE`.
The case for `MARK_AS_OVER_ANNOTATED` under `projects/ENZYME_SPECIFICITY.md` is real — the mouse study
found mitochondrial folate uptake intact in *every* `Slc25a32` mutant [source: PMID:35727412 "None of the Slc25a32 mutations hindered the mitochondrial uptake of folate."], and UniProt's CAUTION calls the
folate effect indirect — and it is flagged in the row's `reason` for a curator rather than decided
here. Either way the UniProt CAUTION is evidence *against* a core folate role and must not be read as
support for the activity; both `GO:0008517` rows would have to flip together.
