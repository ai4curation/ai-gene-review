# AANAT (Serotonin N-acetyltransferase) — review notes

UniProt: Q16613 (SNAT_HUMAN). HGNC:19. Gene on chromosome 17. 207 aa, 23.3 kDa.
Synonym: SNAT. EC 2.3.1.87.

## Core identity / function

AANAT is **serotonin N-acetyltransferase**, also called **arylalkylamine
N-acetyltransferase (AA-NAT)** — the pineal "timezyme." It is an
**acetyl-CoA-dependent GNAT-family acetyltransferase** that catalyzes the
**penultimate and circadian rate-controlling step of melatonin biosynthesis**:
N-acetylation of serotonin (5-hydroxytryptamine) to N-acetylserotonin (NAS),
consuming acetyl-CoA and releasing CoA.

- UniProt FUNCTION: "Controls the night/day rhythm of melatonin production in the
  pineal gland. Catalyzes the N-acetylation of serotonin into N-acetylserotonin,
  the penultimate step in the synthesis of melatonin."
  [file:human/AANAT/AANAT-uniprot.txt]
- UniProt CATALYTIC ACTIVITY: "a 2-arylethylamine + acetyl-CoA = an
  N-acetyl-2-arylethylamine + CoA + H(+)"; EC=2.3.1.87; Rhea:RHEA:20497.
  [file:human/AANAT/AANAT-uniprot.txt]
- UniProt PATHWAY: "Aromatic compound metabolism; melatonin biosynthesis;
  melatonin from serotonin: step 1/2." [file:human/AANAT/AANAT-uniprot.txt]
- UniProt SIMILARITY: "Belongs to the acetyltransferase family. AANAT subfamily."
  Domain 35..194 is an N-acetyltransferase (GNAT) domain; PROSITE PS51186 GNAT;
  Pfam PF00583 Acetyltransf_1; PANTHER PTHR10908 SEROTONIN N-ACETYLTRANSFERASE.
  [file:human/AANAT/AANAT-uniprot.txt]

The GNAT (GCN5-related N-acetyltransferase) fold and acetyl-CoA binding residues
(BINDING 124..126, 132..137, 168..170 for acetyl-CoA; SITE 120/122 substrate
deprotonation) confirm classical acetyl-CoA acyltransferase chemistry, not any
role in N-terminal protein acetylation (see over-annotation note below).
[file:human/AANAT/AANAT-uniprot.txt]

## Regulation (the "timezyme" switch)

- Enzyme activity rises sharply at night in the pineal gland; the enzyme is
  rapidly degraded in light. Regulated by cAMP/PKA phosphorylation on Thr-31
  (N-terminal) and Ser-205 (C-terminal), which promote 14-3-3 binding.
  UniProt PTM: "cAMP-dependent phosphorylation on both N-terminal Thr-31 and C-
  terminal Ser-205 regulates AANAT activity by promoting interaction with 14-3-3
  proteins." [file:human/AANAT/AANAT-uniprot.txt]
- UniProt SUBUNIT: "Interacts with several 14-3-3 proteins, including YWHAB,
  YWHAE, YWHAG and YWHAZ, preferentially when phosphorylated at Thr-31 ... The
  interaction with YWHAZ considerably increases affinity for arylalkylamines and
  acetyl-CoA and protects the enzyme from dephosphorylation and proteasomal
  degradation." [file:human/AANAT/AANAT-uniprot.txt] (By similarity, ECO:0000250)
- 14-3-3 binding switch established by Ganguly et al. 2001 [source: PMID:11427721 "Results presented here describe a regulatory/binding sequence in AANAT that encodes a cAMP-operated binding switch"] (abstract); also cited in UniProt RN[5] for
  MUTAGEN Thr-31 T->A: "Loss of activation by cAMP."

## cAMP activation of intracellular AANAT (PMID:11313340)

Coon et al. 2001 [PMID:11313340] — the only cached primary paper directly on human
AANAT enzymology. full_text_available: false (abstract only). Key abstract points:
- "Arylalkylamine N-acetyltransferase (serotonin N-acetyltransferase, AANAT, EC )
  is the penultimate enzyme in melatonin synthesis." → supports MF GO:0004059 and
  BP melatonin biosynthesis GO:0030187.
- "1E7 hAANAT ... is immunocytochemically visualized in the cytoplasm." → supports
  CC cytoplasm GO:0005737.
- "treatment with forskolin, dibutyryl cAMP, isobutylmethylxanthine, or
  isoproterenol activate cellular hAANAT within intact 1E7 cells approximately
  8-fold" → supports BP cellular response to cAMP GO:0071320.
This paper is the `original_reference_id` for the UniProt EC=2.3.1.87 and Cytoplasm
subcellular-location experimental evidence.

## Location

- UniProt SUBCELLULAR LOCATION: "Cytoplasm {ECO:0000269|PubMed:11313340}."
  [file:human/AANAT/AANAT-uniprot.txt] Also cytosol (IDA:HPA, GO:0005829) and
  perinuclear region of cytoplasm (IDA:UniProtKB, GO:0048471). Consistent — a
  soluble cytosolic enzyme.

## Tissue specificity

- UniProt: "Highly expressed in pineal gland and at lower levels in the retina.
  Weak expression in several brain regions and in the pituitary gland."
  [file:human/AANAT/AANAT-uniprot.txt]

## Circadian rhythm / photoperiod / sleep phenotype

- AA-NAT is "a rate-limiting enzyme in melatonin hormone synthesis and
  participates in daily oscillations of the melatonin level" [PMID:12736803
  abstract]. Hohjoh et al. 2003 report a significant association of the A129T
  (Ala->Thr, position 129) variant with delayed sleep phase syndrome (DSPS)
  [PMID:12736803; UniProt VARIANT 129 A->T, VAR_055086]. Supports involvement in
  circadian rhythm (IMP GO:0007623).
- IBA (PAN-GO) supports circadian rhythm and photoperiodism from the AANAT
  ortholog family. Response to light stimulus is retained as non-core context:
  Lewy et al. established acute suppression of nocturnal melatonin secretion by
  bright light in humans [PMID:7434030 abstract]. Photoperiodism is retained on
  the PAINT inference rather than the Lewy acute-light assay, which does not
  measure a day-length response.

## Interactions (large-scale binary screens)

Bare "protein binding" (GO:0005515) IPI annotations come from high-throughput
binary interactome screens, mapping AANAT (Q16613 / bait EBI-7451846) to partners
such as BHLHE40 (O14503), MDFI (Q99750), GRB10 (Q13322-4), KRTAP8-1 (Q8IUC2),
EIF4E3 (Q8N5X7-2):
- PMID:25416956 (Rolland et al., human interactome map) — full_text_available: true
  but AANAT-specific partners only in supplementary data.
- PMID:25910212 (Sahni et al., interaction perturbations in genetic disorders).
- PMID:32296183 (Luck et al., HuRI reference interactome).
These do not identify a specific molecular function; removed under the bare
protein-binding policy. The biologically
meaningful interaction is with 14-3-3 (YWHAB/E/G/Z), captured separately by the
14-3-3 protein binding annotation (GO:0071889).

## Over-annotation flags

- **GO:0006474 N-terminal protein amino acid acetylation (IDA, PMID:11313340)**:
  AANAT acetylates the primary amine of small-molecule arylalkylamines (serotonin),
  NOT the alpha-amino group of protein N-termini. The cited paper is about
  intracellular activation of serotonin N-acetyltransferase activity, not
  N-terminal protein acetylation. This is a wrong-term misclassification of
  "N-acetylation" activity; the review removes it and records a PROBABLE UniProt
  source defect.
- **GO:0004060 arylamine N-acetyltransferase activity (IEA:Ensembl, in UniProt DR
  but not in the current goa.tsv)**: this is a different NAT (NAT1/NAT2-type,
  aromatic amine acetylation) and would be a wrong-branch over-annotation; it is
  not present in the seeded goa.tsv so not reviewed here.
- The Ensembl orthology-transfer (GO_REF:0000107) BP terms — response to zinc/
  copper/calcium ion, insulin, cytokine, prostaglandin E, corticosterone, cAMP,
  peptide — are transferred from rat AANAT (Q64666). These describe stimuli that
  modulate pineal AANAT in rodent physiology; cAMP is retained as too general
  beside the direct cellular response to cAMP row, while the zinc, copper, calcium,
  insulin, cytokine, prostaglandin E, corticosterone and peptide rows are marked
  over-annotated because the transferred stimulus terms act upstream of AANAT
  activity in rat pineal cells; the enzyme is the assay readout rather than the
  gene product directly carrying out those responses.

## Core function summary (for core_functions)

1. MF: aralkylamine N-acetyltransferase activity (GO:0004059) — serotonin
   N-acetyltransferase, acetyl-CoA-dependent (EC 2.3.1.87).
2. BP: melatonin biosynthetic process (GO:0030187) — penultimate step,
   serotonin -> N-acetylserotonin.
3. BP: circadian rhythm (GO:0007623) — rate-controlling, night-elevated,
   couples melatonin output to the clock/photoperiod.
4. CC: cytosol (GO:0005829) / cytoplasm — soluble cytosolic enzyme.

14-3-3 protein binding (GO:0071889) is a genuine, functionally important
regulatory interaction (stabilization/activation) but is regulatory, not the
catalytic core; noted but not listed as a core MF, and bare "protein binding"
is excluded from core functions.

## 2026-11-30 AI re-review follow-up

- Restored cytosol as the specific supported cellular component: HPA reports a
  supported cytosol main location, and the Reactome cytosol row is concordant
  with that independent IDA call plus UniProt's cytoplasmic placement.
- Reconciled the rat-transferred stimulus block: response to light stimulus and
  photoperiodism now have positive support from human light suppression and PAINT;
  the pharmacological response-to-zinc/copper/calcium/insulin/cytokine/
  prostaglandin/corticosterone/peptide terms are marked over-annotated.
- Added the cached Ganguly et al. 14-3-3 switch paper (PMID:11427721) to the
  14-3-3 protein-binding row and to the publication checklist.
- Kept the GO:0006474 row as REMOVE, but grounded the wrong-term defect in
  UniProt's PMID:11313340-backed kinetic parameters and acetyl-CoA/substrate
  features as well as the abstract's melatonin-pathway statement.
- Promoted the HPA cytosol IDA row to ACCEPT so `core_functions.locations` is
  backed by an accepted cellular-component row.
- Added the root PTHR10908 acetyltransferase PAINT node to the family review,
  recorded the cytoplasm granularity issue, and added yeast PAA1 as an SF0
  representative member.
- Recorded two queryable residual gaps: the UniProt PMID:11313340 perinuclear
  IDA row left undecided from abstract-only evidence, and whether human AANAT has
  a day-length photoperiodism role separable from acute light suppression of
  melatonin output.
