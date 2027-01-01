# SYNE1 review notes

## 2026-09-27 (claude-code)

- Core function: KASH protein of the LINC complex; KASH1 binds SUN1/SUN2 [source: PMID:18396275 "the KASH domains of Nesprins 1, 2 and 3 interact promiscuously with luminal domains of Sun1 and Sun2."];
  structures of SUN2-KASH1 and SUN1-KASH1 [PMID:22632968; PMID:33393904]. N-terminal CH domains bind actin [PMID:12408964].
  -> GO:0140444 cytoskeleton-nuclear membrane anchor activity at GO:0005640 nuclear outer membrane, part of GO:0106094.
- GOA uses GO:0034993 (meiotic) for the LINC complex; evidence is somatic/structural so MODIFY -> GO:0106094 (matches module choice).
- SUN1/SUN2 protein-binding rows MODIFY -> GO:0140444; emerin, DISC1, TMEM258 rows REMOVE.
- Neuronal migration: in mouse, Syne-2 alone is essential in cortex/hippocampus; Syne-1 acts redundantly with Syne-2 in midbrain, cerebellum, hindbrain
  [source: PMID:19874786 "Syne-1 and Syne-2 act redundantly in the midbrain, the cerebellum and the hindbrain"]; Syne-1 antibody co-IPs dynein from brain,
  isoform not resolved. Nesprin-1 is a weaker nucleokinesis participant in cortex than nesprin-2.
- Isoform-specific locations (Golgi, P-body, sarcomere, nucleus, lamin binding via myne-1) kept as non-core.
- Nucleolus IDA (PMID:24862572, abstract only; abstract does not mention nucleolus) left UNDECIDED.
- Falcon deep research used for muscle nuclear-shape/spacing statements (Leong 2023 via deep research).

## 2026-11-19 ORGANELLES Golgi batch 4 (Golgi apparatus rows)

- Two GO:0005794 rows: IDA PMID:12808039 (Gough et al. 2003) and IEA GO_REF:0000044 mapped from the
  UniProt item "[Isoform GSRP-56]: Golgi apparatus" (ECO:0000269, PMID:16875688).
- PMID:12808039 (full text in cache): tagged fragments co-stain Golgi ankyrin, KDEL receptor and p58;
  specificity-controlled antibodies stain endogenous Syne-1 with p58 and beta-COP in MDBK and human LB10
  cells [source: PMID:12808039 "These immunoreactive structures costained with antibodies to two markers of the Golgi complex, p58"]; endogenous protein leaves mannosidase II-positive membranes after brefeldin A
  [source: PMID:12808039 "bSyne-1 rapidly dissociates from Golgi membranes after 10-min treatment with BFA"].
- PMID:16875688 fetched; abstract only (no PMC record). Abstract reports endogenous 56-kDa GSRP-56
  predominantly in the Golgi of cardiomyocytes and C2C12 cells.
- Verdict: root supported, both rows KEEP_AS_NON_CORE (recruited, BFA-sensitive pool; core function is
  LINC at the nuclear envelope). Earlier "isoform-specific" wording softened: Gough also saw Golgi
  staining with antibodies to an upstream peptide. Added a SUSPECTED/CHECK source defect on the IEA row
  (no gene product form although the UniProt line names isoform GSRP-56, Q8NF91-12). No NEW
  sub-compartment row (markers span cis, medial and coat; recruited protein stays at the root).

## 2026-12-12 MECHANOBIOLOGY Batch C alignment

- SYNE1 belongs in the nuclear force-transmission layer of the mechanobiology project. KASH-containing
  nesprin-1 isoforms are outer-nuclear-membrane LINC tethers that bind SUN1/SUN2 across the perinuclear
  space and bind F-actin or motor/MTOC-associated partners on the cytoplasmic side. The direct molecular
  function stays GO:0140444 cytoskeleton-nuclear membrane anchor activity at GO:0005640 nuclear outer
  membrane, with GO:0106094 LINC complex membership.
- PMID:18396275 shows KASH1/2/3 binding to SUN1/SUN2 and then uses EGFP-KASH1/2/3 constructs to
  displace endogenous LINC complexes and reduce fibroblast mechanical stiffness. That supports the LINC
  force-transmission interpretation, but the dominant-negative assay perturbs the shared nesprin/SUN
  bridge rather than demonstrating a SYNE1-only mechanical-stimulus sensor.
- No existing GO:0050982 detection of mechanical stimulus, GO:0009612 response to mechanical stimulus,
  or mechanosensitive ion-channel activity row is present for SYNE1, and none should be added from the
  current evidence. The neuronal and muscle phenotypes are consequences of KASH-mediated nuclear
  anchorage and nuclear movement, not first-step mechanical detection.

## 2026-12-18 Endothelial alignment under cyclic strain

The December 12 assessment used a perturbation that disrupted several SUN–KASH links. A gene-specific
knockdown now supports a proposed GO:0071260 cellular response to mechanical stimulus. Chancellor et al.
observed that depleting nesprin-1 abolished endothelial reorientation during cyclic stretch
[PMID:20655839]. They later identified possible contamination of the original cell line and repeated
the alignment assay in primary human umbilical vein endothelial cells. After 18 hours of 10% uniaxial
strain at 0.5 Hz, both control groups aligned perpendicular to the strain axis. The SYNE1-siRNA group
lost that preference. The correction documents this repeat for alignment. The original traction and
focal adhesion measurements have a different evidential status. [Author correction and figure](https://pmc.ncbi.nlm.nih.gov/articles/PMC3353004/)

Anno et al. measured a different endpoint in stretched endothelial cells. Nesprin-1 depletion increased
nuclear strain measured from cross-sectional images [PMID:22728879]. This supports load transmission
through the nuclear-envelope anchor. Neither experiment measures tension on a particular splice
isoform or establishes that nesprin-1 detects the applied force. The alignment response is a
cell-specific consequence of the anchor activity and stays outside the core functions.

The EMD review proposes the same cellular-response term from loading-induced emerin phosphorylation
and nuclear stiffening [PMID:24609268]. The SUN1 mechanical-response projection instead rests on
increased abundance in loaded rat tissue [PMID:24036726]. SYNE1 has its own human loss-of-function
comparison under defined cyclic strain. The narrower claim is participation in endothelial alignment.

## Short isoforms in the nucleolus

The full text resolves the earlier abstract-only assessment of the nucleolus row.
Rajgor et al. observed pAbN4 staining over fibrillarin in U2OS cells and human
dermal fibroblasts. In U2OS cells, si-83 and si-90 depleted processing-body
foci and knocked down p31Nesp1 and p50Nesp1, yet nucleolar staining persisted. The authors explicitly raised antibody
cross-reactivity as a possible explanation. The p50 processing-body experiments
and the antibody staining therefore answer different questions.
[Rajgor et al., Figures 1 and 8](https://pubmed.ncbi.nlm.nih.gov/24862572/)

In the earlier transfection study, p31Nesp1 colocalized with fibrillarin in
human dermal fibroblasts and was diffuse in U2OS cells. Flag-p56CHNesp1 reached
nucleoli in U2OS cells and actin stress fibres and focal adhesions in fibroblasts.
Expressed p23Nesp1 and p12Nesp1 redistributed fibrillarin into caps. These
results describe expressed constructs. They do not explain the knockdown-resistant
endogenous signal. The GO:0005730 IDA is marked over-annotated and asks BHF-UCL
to check the interpretation of its original imaging evidence.
[Rajgor et al., Figures 4C–D and 5B–C](https://pubmed.ncbi.nlm.nih.gov/22768332/)

The deposited translations from JQ740783 (AFN44378.1, p56CHNesp1, 494 residues)
and JQ740785 (AFN44380.1, p31Nesp1, 380 residues) match human TrEMBL I6XKI8
and E9PEL9, respectively, over the entire sequence. Comparing them with all
12 Q8NF91 isoforms on 2026-12-30 found no identical reviewed sequence. The
two functional isoform records link the verified sequences and document the
transfection contexts. [p56CHNesp1](https://www.uniprot.org/uniprotkb/I6XKI8/entry)
· [p31Nesp1](https://www.uniprot.org/uniprotkb/E9PEL9/entry)

## Nuclear organization in striated muscle

Leong et al. found increased nuclear roundness and loss of nuclear-envelope
pericentrin after nesprin-1 depletion in differentiated C2C12 cells (Fig. 3B–C). Myotubes
from a patient with a homozygous SYNE1 nonsense variant also had rounder
nuclei than controls in the separate human comparison (Fig. 3D–E). A separate mouse experiment introduced a frameshift
in the terminal Syne1 exon that disrupted the SUN-binding end of the KASH
domain. The two nuclei of binucleate mutant cardiomyocytes were closer
together. This experiment measures nuclear spacing. In the developing mouse brain, Zhang et al. used EGFP-Histone1B to track
individual nuclei in cortical ventricular-zone slices. In the combined Syne-1−/− Syne-2−/−
KASH deletion, nuclei traveled a shorter distance toward the apical surface over
four hours (Fig. 7I–K). That comparison cannot assign the deficit to Syne-1 alone.
The evidence for redundancy in the hindbrain and cerebellum comes from laminar
phenotypes (Fig. 2). The authors inferred failed radial migration from the
missing Purkinje cell layer. They did not measure nuclear displacement there.
[Leong et al., Figures 1–3](https://pubmed.ncbi.nlm.nih.gov/35925868/) ·
[Zhang et al., Figures 2 and 7I–K](https://pubmed.ncbi.nlm.nih.gov/19874786/)
