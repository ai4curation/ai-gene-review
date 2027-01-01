# MOS (human, UniProtKB:P00540) review notes

## What the gene product is

MOS is a 346-residue serine/threonine protein kinase (c-Mos), the cellular
counterpart of the Moloney murine sarcoma virus oncogene. It is a germ-cell
MAP kinase kinase kinase: it phosphorylates and activates MEK1/2, which activate
ERK1/2. PANTHER PTHR23257 (subfamily SF706). UniProt:
[source: file:human/MOS/MOS-uniprot.txt "Highly expressed in oocytes."],
[source: file:human/MOS/MOS-uniprot.txt "Interacts with MAP2K1/MEK1."].

## Molecular function: MAP3K for the MEK-ERK module

Direct biochemistry is from Xenopus Mos:
- [source: PMID:8384311 "activated MBP-Mos fusion protein is able to phosphorylate and activate a purified, phosphatase-treated, rabbit muscle MAPKK in vitro"]
- [source: PMID:8224161 "indicating that mos can function as a MAP kinase kinase kinase"]

Human MOS (cell and oocyte assays, no purified-enzyme assay):
- wild-type human MOS raises pMEK1/2 and pERK1/2; patient variants do not
  [source: PMID:35670744 "The three MOS variants could not activate MEK1/2 and ERK1/2 in oocytes and HEK293 cells"],
  [source: PMID:34779126 "These MOS variants encoded proteins that resulted in decreased phosphorylated ERK1/2 level in cells and oocytes, and displayed attenuated rescuing effects on cortical F-actin assembly"],
  [source: PMID:34997960 "all mutations reduced the ability of MOS to phosphorylate its downstream target, extracellular signal-regulated kinase1/2"]
  (ERK is downstream, not the direct substrate; the abstract's wording is loose).
- MOS co-immunoprecipitates with MEK1 and variants weaken this
  [source: PMID:34779126 "We found MOSCys320Ter variant hardly interacted with MEK1"],
  [source: PMID:35670744 "attenuated the binding capacity with MEK1"].
- In mouse oocytes depleted of Mos, ERK activation is lost
  [source: PMID:34779126 "We found that pERK1/2 was completely undetectable in the siMos group with high knockdown efficiency"]
  and human MOS restores it (same paper).

## Physiological role: oocyte meiotic maturation, cytostatic factor arm

- Xenopus: [source: PMID:2531292 "Mos protein is the cytostatic factor CSF"].
- Mouse knockouts (two independent): eggs fail to hold metaphase II and activate
  parthenogenetically
  [source: PMID:8015609 "mutant females, have a reduced fertility because of the failure of mature eggs to arrest during meiosis"],
  [source: PMID:8015610 "Oocytes from these females matured to the second meiotic metaphase both in vivo and in vitro, but were activated without fertilization"].
  MAPK is not activated without Mos
  [source: PMID:8631259 "MAP kinase is not activated during meiosis in oocytes from mos -/- mice"],
  [source: PMID:8692939 "maturing MOS-/- oocytes fail to activate MAPK throughout meiosis"].
- Downstream phenotypes in mos-/- oocytes: spindle and chromatin relax to an
  interphase-like state between the meiotic divisions
  [source: PMID:8631259 "the microtubules and chromosomes evolve towards an interphase-like state in mos -/- oocytes"];
  spindle shape and cortical positioning are abnormal, giving large polar bodies
  [source: PMID:8692939 "the spindle shape is altered and the spindle fails to translocate to the cortex"].
- Human expression: [source: PMID:7540181 "The proto-oncogene c-mos was expressed in an oocyte-specific manner"].
- Human oocytes, antisense: [source: PMID:11438333 "injection of c-mos antisense oligonucleotide significantly inhibits the progression of meiosis in hamster (P=.0001) and human (P=.05) oocytes"].
  Note this suggests a role before MII in human, unlike the mouse knockout, where
  maturation to MII is normal; n = 12 human oocytes, antisense only.

## Human disease (OZEMA20): what the phenotype is and is not

Biallelic MOS variants cause female infertility. Reported phenotypes:
- early embryonic arrest and fragmentation
  [source: PMID:34779126 "MOS-ERK signaling pathway drives human oocyte cytoplasmic maturation to prevent EEAF"];
- preimplantation embryonic arrest; variants fail to rescue MII arrest in mouse oocytes
  [source: PMID:34997960 "the identified mutations reduced the capacity of exogenous human MOS to rescue the metaphase II exit phenotype"];
- large first polar body
  [source: PMID:35670744 "All three patients displayed a high percentage of large PB1 extrusion in the oocytes"],
  [source: PMID:36403623 "We identified a novel homozygous missense mutation c.591T > G in MOS"].

Points for a mechanism cross-check:
- Patients' oocytes are retrieved as mature (MII) oocytes and can be fertilised;
  spontaneous parthenogenetic activation, the hallmark of the mouse knockout, is
  not the reported human presentation. The "failure of MII arrest" mechanism in
  human rests on rescue experiments in mouse oocytes
  (PMID:34997960; its own limitations section says
  [source: PMID:34997960 "Owing to the lack of in vivo data from patient oocytes, the exact molecular mechanism affected by MOS mutations and leading to PREMBA is still unknown"]).
- An additional proposed mechanism is defective maternal mRNA clearance
  [source: PMID:34779126 "maternal mRNA clearance was disrupted in human mature oocytes either with MOS homozygous variant or with U0126 treatment"];
  that is ERK-dependent and downstream of MOS (one patient's oocytes).
- The large-polar-body phenotype matches the mouse spindle-positioning defect
  [source: PMID:35670744 "Microinjection of wild-type human MOS complementary RNAs (cRNAs) reversed the symmetric division of oocytes after siMos treatment"].

## Annotation-specific observations

- 78 of the 106 GOA rows are bare protein binding from IntAct: binary
  interactome maps (PMID:25416956, PMID:32296183 and related), chaperone and kinase
  interaction screens (PMID:22939624, PMID:25036637, PMID:32707033; HSP90, CDC37,
  FKBP5, STUB1) and BioPlex (PMID:28514442, PMID:33961781). None is a study of MOS
  function; the chaperone hits fit MOS being an HSP90-CDC37 client kinase. All
  removed as uninformative under the protein-binding policy, except the MEK1 row
  from the disease paper, which is substrate binding and is modified to MAP kinase
  kinase kinase activity. The MAP2K2 (MEK2) yeast two-hybrid hit is consistent with
  the substrate relationship but the screen alone shows only binding.
- No proto-oncogene-era transformation annotations are present in the current GOA
  set; nothing needed to be judged on that score.
- IBA rows: protein kinase activity, cytoplasm and signal transduction sit at the
  root of the family (PTN001148170, before Eukaryota); positive regulation of MAPK
  cascade and negative regulation of the meiotic metaphase/anaphase transition sit
  at the MOS clade (PTN001147960, Eumetazoa), with mouse Mos and pig MOS as seeds
  and human MOS itself a seed for the former. No IBA is disputed.
  `just paint-losses human MOS`: no IRD/IKR on the lineage (MOS is not a leaf of
  PTHR44329, so that tree was not checked).
- positive regulation of MAPK cascade vs MAPK cascade: by GO's definition the
  cascade starts with activation of a MAP3K, so MOS is a member of the cascade
  (MAPK cascade row accepted as core). The "positive regulation" rows describe the
  same activity from the phenotype side; kept, refined to the ERK1/2 term where the
  evidence is specifically ERK.
- chromatin organization (ISS/IEA from mouse IMP, PMID:8631259): the observation is
  chromosome decondensation when the oocyte slips out of M phase, a consequence of
  lost cell-cycle arrest, not chromatin assembly or remodelling by MOS. Marked as
  over-annotated on the human rows; the mouse experimental row is not mine to judge.
- cytoplasm: no finer location is established for human MOS (the cited IMP paper is
  abstract-only in the cache); kept as non-core per the cytoplasm policy, and no
  location is named in core_functions.

## Provider deep research

This review was made without provider deep research. The coordinator's queued
`just deep-research-openscientist human MOS` run had not started when the review
was finished (no `dr_MOS.log` and no `MOS-deep-research-openscientist.md` as of
2026-12-05 05:02 UTC, after waiting beyond the agreed interval). The review rests
on the cached publications cited above, the UniProt record, the PANTHER tree
extract and QuickGO lookups. If a provider report arrives later it should be
reconciled against these notes; nothing here was taken from one.
