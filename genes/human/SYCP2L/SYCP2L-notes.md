# SYCP2L (human, UniProtKB:Q5T4T6) review notes

Journal for the de novo review of human SYCP2L. Quoted text is verbatim from the cached
publication or from `SYCP2L-uniprot.txt`.

## 2026-12-05 Sources read

- UniProt record `SYCP2L-uniprot.txt` (812 aa, two isoforms; SYCP2 family; Pfam PF18581
  SYCP2_ARLD and PF18584 SYCP2_SLD; PANTHER PTHR15607:SF14).
- Publications cited by GOA: PMID:26362258 and PMID:17374641, both abstract-only in the
  cache. The full text of PMID:26362258 could not be obtained (PubMed Central and Europe
  PMC requests failed), so everything taken from it is from the abstract.
- Additional literature fetched: PMID:32303603 (full text), PMID:19448621 (full text),
  PMID:11739789 (abstract only).
- `SYCP2L-phylo.yaml` (`just phylo human SYCP2L`); mouse Sycp2l GO annotations looked up
  in QuickGO on 2026-12-05.

## A paralog of SYCP2 with a different job

SYCP2L and SYCP2 arose by a duplication placed after Euteleostomi and before Tetrapoda
(PAINT node PTN002496325 in `SYCP2L-phylo.yaml`). SYCP2L is about half the length of SYCP2 (812
against 1530 residues) and shares the N-terminal ARLD and SLD domains. It must not be
read as a second SYCP2:

- It is not on the synaptonemal complex while the complex exists. UniProt, by similarity
  to the mouse protein: "Localized to the synaptonemal complex lateral elements in late
  diplotene oocytes, while it is absent on the synaptonemal complex of leptotene,
  zygotene, pachytene and early diplotene oocytes (By similarity)."
- Where it is found is the centromere of the arrested (dictyate) oocyte:
  [source: PMID:26362258 "SYCP2L is a paralogue of the synaptonemal complex protein SYCP2 and is expressed exclusively in oocytes. Here we report that SYCP2L localizes to centromeres of dictyate stage oocytes, which represent the limited pool of primordial oocytes that are formed perinatally and remain arrested till ovulation."]
- Its loss does not block meiosis. [source: PMID:26362258 "Female mice lacking SYCP2L undergo a significantly higher progressive loss of oocytes with age compared with wild-type females and are less fertile."] and [source: PMID:26362258 "Our results suggest that SYCP2L promotes the survival of primordial oocytes and thus provide functional evidence for its association with ANM in humans."] Compare SYCP2, whose loss prevents axial element
  formation and synapsis.
- The Xenopus ortholog was first described as NO145, a protein of the cortical skeleton
  around the amplified nucleoli of oocytes, with [source: PMID:11739789 "partial sequence homology to a synaptonemal complex protein, SCP2"], and in other vertebrates
  [source: PMID:17374641 "an orthologous protein also occurs in female germ cells of a wide range of other vertebrates, where it forms dot-like structures"].

The confusion with SYCP2 is already in the literature. The genome-wide association study
that found the SYCP2L locus for age at natural menopause describes the gene with the
phenotype of the Sycp2 mutant mouse: [source: PMID:19448621 "Mouse SYCP2L is required for synaptonemal complex assembly and chromosomal synapsis during male meiosis."] and
[source: PMID:19448621 "SYCP2L knockout mice exhibit sterility in male mice and subfertility with sharply reduced litter size in female mice26."] Male sterility with failed synapsis and
female subfertility with reduced litter size is what PMID:16717126 reports for Sycp2; the
Sycp2l knockout was first described six years later (PMID:26362258) and has a different
phenotype.

## What is known about the human protein

- Centromere localization: the human protein and human variants were tested in
  PMID:26362258 [source: PMID:26362258 "Centromere localization of SYCP2L requires its C-terminal portion, which is missing in truncated variants resulting from low-frequency nonsense mutations identified in humans."] (UniProt records the variants "Missing (abolishes
  localization to centromeres)" for residues 626-812 and 642-812 with that paper as
  evidence), and again in transfected CHO cells: [source: PMID:32303603 "As expected, immunofluorescence analysis showed that wild-type SYCP2L localised to the centromeres; however, cells transfected with the frameshift variant construct displayed cytoplasmic mislocalisation, and those transfected with the missense variant construct were not specifically localised to the centromeres, with several mutant proteins not co-localising with the centromeres (figure 2C)."]
- Expression: [source: PMID:32303603 "Panel A: human SYCP2L is expressed in the testis, ovary and oocytes (GV, MI and MII) of humans."] This differs from the oocyte-only expression
  reported for the mouse.
- Disease (POF24): [source: PMID:32303603 "We identified two homozygous variants (NM_001040274: c.150_151del (p.Ser52Profs*7), c.999A>G (p.Ile333Met)) in SYCP2L in two patients, which had co-segregated with POI in these families."] The functional evidence is
  mislocalization in CHO cells; the paper's "loss of function" is an inference from
  that. No male homozygote was found: [source: PMID:32303603 "Since no males in our study were homozygous for the SYCP2L variant, the effect of SYCP2L variants on human male infertility remains unclear."]
- Common variation: [source: PMID:19448621 "In the 6p24.2 region, rs2153157 is in intron 4 of the SYCP2L gene (Fig. 2d)."], associated with age at natural menopause; PMID:26362258
  reports that the SNP changes the splicing efficiency of a minor intron.
- Isoform 2 (Q5T4T6-2) lacks residues 292-812 and so lacks the C-terminal region needed
  for centromere localization. No experiment on it was found.

## What is not known

No molecular activity has been shown for SYCP2L in any species (MGI annotates the mouse
gene's molecular function as ND, GO_REF:0000015). What it binds at the centromere, and how
that keeps a dictyate oocyte alive, are unknown. The process row on the mouse gene
(negative regulation of programmed cell death, IMP, acts upstream of or within) records a
requirement, not a step that SYCP2L performs, so no process is asserted in
`core_functions` and no `NEW` row is proposed.

## Annotation decisions

- **Centromere rows** (GO:0000779 IDA, IBA, IEA; GO:0000775 IEA): `ACCEPT`. This is the
  one location with experimental support on the human protein, from two papers.
- **Lateral element rows** (GO:0000800 IBA and IEA): `KEEP_AS_NON_CORE`. The IBA node is
  the SYCP2/SYCP2L duplication and two of its three seeds are SYCP2 proteins; the third
  is mouse SYCP2L, whose lateral-element localization is confined to late diplotene. The
  row is true only in that narrow sense and says nothing about function, so it is not
  core. It is not challenged because the ortholog observation exists and its paper was
  not read in full.
- **Nucleus and nucleoplasm rows**: `KEEP_AS_NON_CORE`. The nucleoplasm row is Human
  Protein Atlas immunofluorescence in cultured cell lines, not oocytes.
- **No molecular function, no process**: recorded as a knowledge gap.

## Deep research

Provider deep research (`just deep-research-openscientist human SYCP2L`) was started by
the coordinator at 04:09 UTC on 2026-12-05. At 05:07 UTC, 58 minutes later and about
15 minutes after everything else for this gene was finished, the run was still in
progress and no `SYCP2L-deep-research-openscientist.md` had been written (its log had not
advanced past start-up). **This review was therefore made without provider deep
research.** It rests on the UniProt record, the GOA-cited publications, the additional
publications listed under "Sources read", the PANTHER tree extract and ontology and
annotation look-ups. If the report arrives later it should be read against this review
and any disagreement recorded here and in the reference's `reference_review`; the
report itself must not be edited.
