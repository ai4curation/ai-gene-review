# LHB (lutropin subunit beta, UniProtKB:P01229) review notes

## 2026-12-05 de novo review

### Sources read

- UniProt record `LHB-uniprot.txt` (reviewed entry LSHB_HUMAN, 141 aa precursor; signal peptide 1-20,
  mature chain 21-141, one N-glycan at Asn50, six disulfides of the cystine knot and seat belt).
- Cached publications cited by GOA: PMID:10484773, PMID:14557487, PMID:25280580 (full text),
  PMID:32296183 (full text), PMID:6785294 (title only; no abstract in PubMed).
- Additional publications fetched for this review (abstract only unless stated): PMID:1727547 (title
  only), PMID:15569941, PMID:15677709, PMID:17761593, PMID:24692561, PMID:27656125.
- Reactome entries R-HSA-378956, R-HSA-391377, R-HSA-379044, R-HSA-744886, R-HSA-744887, R-HSA-6786034.
- Provider deep research: an OpenScientist run was queued by the coordinator; see the dated entry at
  the end of this file for whether it arrived before the review was finalised.

### What the product is

LHB is the hormone-specific beta chain of luteinizing hormone (LH, lutropin). It has no activity as a
free subunit; the hormone is the non-covalent heterodimer with the common alpha chain CGA.

- Heterodimer and specificity: [source: PMID:24692561 "The glycoprotein hormones are all structurally related heterodimers consisting of an α-subunit and a ligand-specific β-subunit that confers their unique biological activity."]
- Assembly differs from hCG: [source: PMID:24692561 "Here, we show that the human lutropin β-subunit is not folded completely prior to its interaction with the α-subunit and show that docking of the subunits enables the α-subunit to serve as a chaperone to the β-subunit."]
- Reactome states the same subunit structure and assigns receptor contact to the beta chain:
  [source: Reactome:R-HSA-378956 "The beta subunit is responsible for lutropin's interaction with the LH receptor."]
- LH is a pituitary product: [source: PMID:25280580 "LH originates from the pituitary gland and is a heterodimeric glycoprotein with a molecular mass of 28 kDa comprising alpha (92 amino acids) and beta (120 amino acids) subunits."]. Note the review's "120 amino acids" for the beta subunit; UniProt gives
  a 121-residue mature chain (21-141).

### Molecular function: hormone activity through LHCGR

- Receptor: [source: Reactome:R-HSA-391377 "It mediates its action by binding to the LH receptor (Minegishi T et al, 1990, Jia XC et al, 1991), which is found in the ovary, testes and uterus."]
- LH and hCG share one receptor: [source: PMID:25280580 "LH and hCG possess significantly different in vitro biopotencies, despite binding to the same receptor, as shown in a study using COS-7 cells expressing the LH/hCG receptor [23]."]
- Direct binding of human LH to the human receptor was measured in a mutagenesis study of the receptor
  ectodomain: [source: PMID:15677709 "These experiments resulted in the identification of a single residue (a Ile or Ser in the C-terminal end of LRR2 of the hLHR or rLHR, respectively) that is important for hLH binding affinity."]
- The first disease allele (Weiss et al. 1992, PMID:1727547; the cached record has a title but no
  abstract) is described in UniProt as [source: file:human/LHB/LHB-uniprot.txt "Q -> R (in HH23; lack of receptor binding;"] at precursor position 74. The paper's own numbering is on the mature chain (Gln54Arg); the
  two differ by the 20-residue signal peptide.
- GO has `GO:0016913` follicle-stimulating hormone activity but no sibling term for luteinizing hormone
  (checked the children of `GO:0005179` in QuickGO on 2026-12-05), so the most specific molecular
  function available is `GO:0005179` hormone activity. Receptor engagement can be said with
  `GO:0031775` lutropin-choriogonadotropic hormone receptor binding. A "luteinizing hormone activity"
  term is recorded under `proposed_new_terms`.

### Process: luteinizing hormone signaling pathway

The process LH itself takes part in is the receptor-level signalling event (`GO:0042700`). Everything
downstream (steroidogenesis, Leydig cell maturation, ovulation, luteinisation) is what the target cells
do in response.

- Physiology in women: [source: PMID:25280580 "The surge of LH at mid-cycle induces ovulation, resumption of meiosis in the oocyte [25], formation of the corpus luteum, luteinisation of the theca and granulosa cells, and early progesterone synthesis [26]."]
- Two-cell model: [source: PMID:25280580 "LH interacts with the theca cells for androgen production, the raw material for oestrogen synthesis."]
- Steroid output is a response of the gonadal cell: [source: PMID:25280580 "LH and hCG directly increase androgen and progesterone production and, thus, indirectly the production of oestrogens."]

### Genetics: what loss of LHB does

- Human, splice-site allele, both sexes: [source: PMID:17761593 "This mutation disrupts the splicing of messenger RNA (mRNA), generating a gross abnormality in the processing of the luteinizing hormone beta-subunit mRNA, which abrogates the secretion of luteinizing hormone."] and [source: PMID:17761593 "the female phenotype of this LHB mutation is characterized by normal pubertal development, secondary amenorrhea, and infertility."]
- Human, in-frame deletion that blocks secretion but not activity: [source: PMID:27656125 "Experiments in HeLa cells revealed that the mutant LH is retained intracellularly and showed diffuse cytoplasmic distribution."] and [source: PMID:27656125 "The mutated LHB heterodimerizes with the common alpha-subunit and can activate its receptor."]. hCG treatment restored puberty, testosterone and spermatogenesis in the
  affected brothers, i.e. the target cells are intact.
- Mouse knockout: [source: PMID:15569941 "LHbeta-null mice are viable but demonstrate postnatal defects in gonadal growth and function resulting in infertility."]; males [source: PMID:15569941 "Mutant males have decreased testes size, prominent Leydig cell hypoplasia, defects in expression of genes encoding steroid biosynthesis pathway enzymes, and reduced testosterone levels."]; females [source: PMID:15569941 "Ovarian histology demonstrates normal thecal layer, defects in folliculogenesis including many degenerating antral follicles, and absence of corpora lutea."]; rescue [source: PMID:15569941 "both male and female null mice can be pharmacologically rescued by exogenous human chorionic gonadotropin, indicating that LH-responsiveness of the target cells is not irreversibly lost."]

These results show LH is necessary for postnatal gonadal maturation, steroidogenesis, spermatogenesis
beyond round spermatids, ovulation and luteinisation. They do not show that the LHB polypeptide performs
any step of those processes: in every case the step is performed by the LHCGR-expressing gonadal cell,
and replacing the ligand (hCG) restores it. The developmental and steroidogenic rows are therefore kept
as non-core or marked as over-annotation, and the core function is ligand activity in the LH signalling
pathway.

### Common variant

- V-LH (precursor W28R plus I35T; "Trp8Arg/Ile15Thr" in mature numbering): [source: PMID:10484773 "The V-LH molecules have higher bioactivity in vitro, but shorter half-life in circulation"]. The paper cited by
  GOA for three TAS rows is about the promoter of this allele; its abstract does not itself describe
  receptor binding or signalling, so those rows rest on author statements in the full text, which is not
  cached.

### Location

Secreted (signal peptide 1-20; [source: file:human/LHB/LHB-uniprot.txt "-!- SUBCELLULAR LOCATION: Secreted"]).
The Golgi lumen row comes from the Reactome CHST8 sulfation step, a biosynthetic transit:
[source: Reactome:R-HSA-6786034 "This sequence is present on the pituitary hormones lutropin (LH), thyrotropin and pro-opiomelanocortin."]

### Annotation review decisions (summary)

- hormone activity (IBA, IEA), LH signaling pathway (IBA), pituitary gonadotropin complex (NAS),
  extracellular region (all eight rows): ACCEPT.
- signaling receptor binding (TAS): MODIFY to `GO:0031775`.
- signal transduction, cell-cell signaling (TAS), hormone-mediated signaling pathway (NAS): MODIFY to
  `GO:0042700`.
- cell communication, signaling (ARBA IEA): TOO_GENERAL (entailed by `GO:0042700`; the ARBA rows carry
  no evidence that would support the specific term themselves).
- ovarian follicle development (IBA), male gonad development (TAS), Golgi lumen (Reactome TAS):
  KEEP_AS_NON_CORE.
- progesterone biosynthetic process (TAS): MARK_AS_OVER_ANNOTATED (LH regulates steroidogenic cells; it
  takes no part in the biosynthetic pathway). Same decision as the FSHB review made for the same paper.
- three HuRI protein-binding rows (FHL3, SGTB, NTM): REMOVE under the protein-binding policy. All three
  partners are intracellular or GPI-anchored neuronal proteins with no known relation to a secreted
  pituitary hormone subunit; the yeast two-hybrid pairs are not evidence of a function.
- `just phylo human LHB` (PANTHER 19.0) and `just paint-losses human LHB` were run. No IRD or IKR loss
  lies on the LHB lineage. The ovarian follicle development IBA is placed at a Euteleostomi speciation
  node (PTN002609050) covering both gonadotropin beta clades with mouse Fshb, a paralog of LHB, as its
  only seed; the LH signaling pathway IBA is placed at a Tetrapoda speciation node (PTN008972000) with
  mouse Lhb, an ortholog across the later primate CGB duplications, as its seed; hormone activity and
  extracellular region sit at the Bilateria family root. No IBA row is disputed.

### Consistency with other records in this repository

- `genes/human/FSHB` and `genes/human/CGA` use `GO:0005576` extracellular region as the location and the
  hormone-specific signalling pathway as the process; this review follows the same pattern, with
  `GO:0061696` pituitary gonadotropin complex as the complex because GO has no LH-specific complex term.
  The CGA review already proposes `GO:0042700` as a NEW row for CGA.
- `modules/kndy_gnrh_pulse_generator.yaml` names LHB only in its notes, as an unreviewed participant
  "on the downstream side", and asserts nothing about it; pulsatile LH secretion is the module's
  readout. This review agrees: LHB is the secreted output of the gonadotrope, outside that module's
  boundary. The module can now drop LHB from its list of unreviewed participants.

### Open biological questions

- Why LH and hCG, which bind one receptor, produce different cAMP kinetics and receptor down-regulation
  (PMID:25280580), and whether this reflects different receptor contacts of the two beta chains.
- Why women with biallelic LHB loss go through normal puberty and menarche while men do not virilise
  (PMID:17761593): how much follicular development and estradiol production proceeds without any LH.

## 2026-12-05 05:29 UTC: provider deep research did not arrive

This review was made without provider deep research. No `LHB-deep-research-openscientist.md` exists in
this folder, and no run log for LHB was written to the coordinator's log directory. The OpenScientist runs
that were started for other genes in the same campaign ended at "agentapi not found in PATH" without
writing a report, so the provider could not be run in this environment. I waited a further 15 minutes after
finishing the review (to 05:28 UTC) and no report or log appeared. The review rests on the UniProt record,
the cached publications listed above, Reactome entries, the PANTHER tree extract and live ontology and
annotation lookups. If a provider report is added later, it should be read against the open questions
above and recorded as a reference with a `reference_review`; nothing in this review quotes one.

## 2026-12-05 05:32 UTC: term-choice check against the related GO-CAM reviews

LHB (UniProtKB:P01229) is in no cached GO-CAM (`gocams/index.tsv` has no row for it). The three related
GO-CAM reviews were read for term choice only:

- `gocams/59dc728000000351` and `gocams/69b3372b00003343` type the FSH ligand with `GO:0016913`
  follicle-stimulating hormone activity in `GO:0005576` extracellular region; the second draws the ligand as
  the FSH complex (`GO:0016914`) and the first as FSHB alone, which its review flags as a subunit
  representation problem. GO has no luteinizing hormone activity term, so this review uses `GO:0005179`
  hormone activity for the core function and proposes "luteinizing hormone activity" as a new term; the
  location and the complex-level framing (`GO:0061696` pituitary gonadotropin complex) match those reviews.
- `gocams/68d5ebd600001111` (KISS1/KISS1R in GnRH neurons) is upstream of LH release and does not contain
  LHB; nothing in it bears on an LHB term.

No disagreement was found.
