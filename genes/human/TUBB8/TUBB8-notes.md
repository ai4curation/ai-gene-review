# TUBB8 (human, UniProtKB:Q3ZCM7) review notes

## What the gene product is

TUBB8 encodes tubulin beta-8 chain, a beta-tubulin isotype of 444 residues in the
PANTHER tubulin family (PTHR11588; subfamily SF429). Like every beta-tubulin it
pairs with an alpha-tubulin to form the alpha/beta heterodimer that polymerises
into microtubules; the UniProt record carries the family description and the
by-similarity GTP and Mg(2+) binding sites
[source: file:human/TUBB8/TUBB8-uniprot.txt "Dimer of alpha and beta chains"].

What sets TUBB8 apart from the other human beta-tubulins is where it is made.

- It exists only in primates and is the beta-tubulin of the human oocyte and early
  embryo [source: PMID:26789871 "TUBB8 expression is unique to oocytes and the early embryo, in which this gene accounts for almost all the expressed β-tubulin"].
- Transcript measurement across isotypes: [source: PMID:26789871 "we found that TUBB8 is the only β-tubulin isotype expressed at a high level at different stages of human oocyte development, while it is essentially absent in mature sperm and in somatic tissues such as brain and liver"].
- The protein is in the oocyte spindle, shown with an antibody and with an
  injected FLAG-tagged cRNA [source: PMID:26789871 "confirmed that TUBB8 is indeed localized to the spindle"].
- The authors' own inference about the oocyte spindle polymer:
  [source: PMID:26789871 "It follows that human oocyte spindles consist of microtubules polymerized from heterodimers containing a single preponderant β-tubulin isotype"].

## Evidence that it is a working tubulin (assembly into heterodimers and polymers)

- In vitro folding/assembly reactions with labelled TUBB8 follow the canonical
  chaperone pathway (prefoldin, CCT, TBCA-TBCE); disease variants reduce the yield
  of heterodimer [source: PMID:26789871 "in most cases leading to a diminished yield of assembled heterodimers"].
- Wild-type TUBB8-FLAG co-assembles into the interphase microtubule network of
  HeLa cells [source: PMID:26789871 "we found co-assembly into a normal microtubule network"].
- Human TUBB8 expressed in mouse oocytes is incorporated into the meiosis I
  spindle as well as other human isotypes
  [source: PMID:37875488 "These human tubulin isotypes were equally well incorporated into the MI spindles"].

No GTP-binding or GTP-hydrolysis measurement has been made on TUBB8-containing
dimers specifically; those activities are inferred from family membership.

## Role in the meiotic spindle: human genetics

- Heterozygous missense variants (paternally inherited or de novo) cause oocyte
  meiosis I arrest with absent or abnormal spindles (oocyte/zygote/embryo
  maturation arrest 2, MIM 616780)
  [source: PMID:26789871 "Almost all oocytes harvested during these attempts were arrested at the MI stage, and none had a visible spindle"].
- Mechanism of the missense variants is dominant-negative, not simple loss:
  [source: PMID:26789871 "TUBB8 mutations have dominant-negative effects that disrupt microtubule behavior and oocyte meiotic spindle assembly and maturation, causing female infertility"].
- Injecting mutant TUBB8 RNA reproduces the defect in mouse and human oocytes
  [source: PMID:26789871 "we found severely or completely impaired spindle assembly"]; the same
  substitutions placed in TUBB5 (TUBB) do not, so the effect depends on the isotype
  [source: PMID:26789871 "demonstrating that the impaired spindle assembly phenotypes we observed are conferred by the mutations in the context of the TUBB8 isotype"].
- Male carriers are fertile [source: PMID:26789871 "The observation that males harboring mutations in TUBB8 are fertile is consistent with the finding that TUBB8 is not expressed in mature sperm"].

### What complete loss does (important for how strongly to state "required")

Biallelic variants that leave no functional TUBB8 do NOT abolish the spindle:
[source: PMID:27273344 "Surprisingly, oocytes from patients harbouring homozygous TUBB8 mutations that in either case preclude the expression of a functional TUBB8 polypeptide nonetheless contained identifiable spindles"].
The spindle that forms is abnormal
[source: PMID:27273344 "showed the spindle to be less compact, with fewer polar microtubules"],
and the authors' explanation is that other beta-tubulins made earlier supply it
[source: PMID:27273344 "It therefore seems probable that spindle microtubules in these homozygous mutant-bearing oocytes are polymerized from pre-existing non-TUBB8-containing tubulin heterodimers expressed at an earlier developmental stage"],
with the caveat that this rests on one oocyte
[source: PMID:27273344 "the latter conclusion was based on mRNA-based analysis from a single oocyte"].
A homozygous deletion of the whole gene has also been reported in an infertile
woman [source: PMID:27989988 "We also found a patient with a homozygous deletion of the whole TUBB8 gene"].

So: TUBB8 is the main structural beta-tubulin of the human oocyte spindle and is
needed for a normal one, but a spindle of some kind can be built without it. The
severe MI-arrest phenotype of most heterozygous missense carriers is a poisoning
effect of mutant subunits, which is a stronger effect than absence.

## Beyond meiosis I: fertilisation and early cleavage

The phenotype spectrum extends past oocyte maturation.

- [source: PMID:27273344 "Moreover, they could be fertilised, although the ensuing embryos became developmentally arrested"]
- [source: PMID:27989988 "PB1 oocytes that can be fertilized but arrest at an early embryonic stage"]
- A homozygous p.Glu108Lys variant: [source: PMID:29704226 "complete cleavage failure in all two-pronuclear (2PN) fertilized oocytes"].
- p.N347K: [source: PMID:32949002 "specifically affects the first mitosis and causes the developmental arrest of early embryos in a three-generation family"].

These fit TUBB8 being the dominant beta-tubulin of the early embryo as well, and
are the only evidence bearing on the generic "mitotic cell cycle" IBA row. No study
has imaged TUBB8 in a human zygotic or cleavage-stage mitotic spindle directly.

## Isotype-specific properties

- Ectopic human TUBB8 in mouse oocytes (mouse has no TUBB8) raises aneuploidy
  through kinetochore-microtubule attachment errors
  [source: PMID:37875488 "ectopic expression of human TUBB8 in mouse oocytes increases rates of aneuploidy by causing kinetochore-microtubule (K-MT) attachment defects"],
  and the effect maps to the C-terminal tail
  [source: PMID:37875488 "ectopic expression of TUBB8 without its C-terminal tail decreases aneuploidy rates by reducing erroneous K-MT attachments"].
  This is a heterologous gain-of-expression experiment: it shows the isotype
  changes spindle behaviour, not what TUBB8 does in a human oocyte.
- Some missense variants are proposed to act through altered binding of
  plus-end/polymerase factors
  [source: PMID:39834092 "we demonstrated that the in vivo TUBB8-D417N missense variant diminished the affinity of EB1 and microtubules"].
  The "knock-in mouse" in that paper necessarily targets a mouse beta-tubulin gene
  (there is no mouse Tubb8); treat as a model of the conserved residue.

## Post-translational modification

UniProt lists Ser-172 phosphorylation by CDK1 and C-terminal polyglutamylation for
this entry. The underlying papers studied tubulin generally
[source: PMID:16371510 "Phosphorylation occurs on Ser172 of beta-tubulin, a site that is well conserved in evolution"];
neither was shown on TUBB8 itself.

## Annotation-specific observations

- **Human Protein Atlas immunofluorescence rows (GO_REF:0000052):** cilium, ciliary
  tip, intercellular bridge, mitotic spindle, microtubule cytoskeleton, sperm
  principal piece, sperm end piece. These come from HPA antibodies HPA043640 and
  HPA046280 imaged in cultured cell lines and sperm. HPA's own RNA summary for
  ENSG00000261456 (retrieved 2026-12-05 from the HPA gene JSON) says "RNA cell line
  specificity: Not detected" and gives oocytes as the single enriched cell type.
  Human beta-tubulins are about 90% identical (the PANTHER alignment gives 90-91%
  identity between TUBB8 and TUBB/TUBB4B), so staining of mitotic spindles, primary
  cilia and midbodies in cell lines that do not express TUBB8 RNA is most simply
  explained by recognition of other beta-tubulin isotypes. I cannot inspect the
  antibody validation, so the cilium, ciliary tip, intercellular bridge and sperm
  rows are left UNDECIDED rather than removed. The microtubule cytoskeleton row is
  true of any beta-tubulin and is kept.
- **Urinary exosome proteomics (PMID:19056867, PMID:23533145):** protein lists are
  in supplementary tables not present in the cache; shotgun peptide evidence
  rarely distinguishes beta-tubulin isotypes. UNDECIDED.
- **BioPlex TAF5L interaction (PMID:28514442, PMID:33961781):** bare protein
  binding from affinity-purification mass spectrometry; uninformative about
  function (protein-binding policy).
- **IBA rows:** all six sit at PTN000172598, the root of the whole tubulin family
  (alpha, beta, gamma and others). `just paint-losses human TUBB8` reports no IRD
  or IKR on the lineage. TUBB8 is itself a seed for the microtubule cytoskeleton
  organization row.
- **GTPase activity (IEA from IPR002453):** the GTP bound at the exchangeable site
  of beta-tubulin is hydrolysed after incorporation into the lattice, with the
  alpha subunit of the next dimer completing the active site; UniProt words this
  as [source: file:human/TUBB8/TUBB8-uniprot.txt "Below the cap, tubulin dimers are in GDP-bound state, owing to GTPase activity of alpha-tubulin"].
  Kept as non-core: an assembly-coupled property of the polymer, never assayed on TUBB8.

## Provider deep research

This review was made without provider deep research. The coordinator's queued
`just deep-research-openscientist human TUBB8` run had not started when the review
was finished (no `dr_TUBB8.log` and no `TUBB8-deep-research-openscientist.md` as of
2026-12-05 05:02 UTC, after waiting beyond the agreed interval). The review rests
on the cached publications cited above, the UniProt record, the PANTHER tree
extract and QuickGO lookups. If a provider report arrives later it should be
reconciled against these notes; nothing here was taken from one.
