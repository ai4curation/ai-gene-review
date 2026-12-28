# SLC5A8 (SMCT1 / AIT) — curation notes

UniProt: Q8N695 · HGNC: SLC5A8 · SLC5 / sodium:solute symporter family ·
PANTHER PTHR11819. Sodium-coupled monocarboxylate transporter 1 (SMCT1);
originally described as the apical iodide transporter (AIT).

## Deep research provenance

Provider deep research unavailable in this container (perplexity provider not
installed). Research below is manual, grounded in the curated UniProt record
(Q8N695, extensive ECO:0000269 experimental evidence) and the cited primary
papers. According to PubMed, PMID:15090606 title corrected from the stub's
"TODO: Fetch title" to "The human tumour suppressor gene SLC5A8 expresses a
Na+-monocarboxylate cotransporter." ([DOI](https://doi.org/10.1113/jphysiol.2004.063859)).

## Core biology — electrogenic Na+/monocarboxylate cotransporter

- "Acts as an electrogenic sodium (Na(+)) and chloride (Cl-)-dependent
  sodium-coupled solute transporter, including transport of monocarboxylates
  (short-chain fatty acids including L-lactate, D-lactate, pyruvate, acetate,
  propionate, valerate and butyrate), mocarboxylate drugs (nicotinate, benzoate,
  salicylate and 5-aminosalicylate) and ketone bodies (beta-D-hydroxybutyrate,
  acetoacetate and alpha-ketoisocaproate), with a Na(+):substrate stoichiometry of
  between 4:1 and 2:1" [file:human/SLC5A8/SLC5A8-uniprot.txt CC:FUNCTION], with
  nine ECO:0000269 PubMed references (14966140, 15090606, 16729224, 16805814,
  17178845, 17245649, 17526579, 20211600, 30604288). Also transports pyroglutamate
  (5-oxo-L-proline) and D-serine.
- Core MF **GO:0140161 monocarboxylate:sodium symporter activity** carries 9 IDA
  rows plus IEA — exceptionally well supported; ACCEPT as core.
- Catalytic: (S)-lactate + 2 Na+ symport RHEA:72935 (ECO:0000269 human).
- **Iodide:** "Catalyzes passive carrier mediated diffusion of iodide"
  (PubMed:12107270); mediates iodide transport from the thyrocyte into the colloid
  lumen through the apical membrane. This is the "apical iodide transporter (AIT)"
  function — a genuine secondary role (passive, Na+-independent), inhibited by
  perchlorate. GO:0015705 iodide transport (IDA), GO:0160081 iodide channel
  activity (TAS). KEEP_AS_NON_CORE (secondary to monocarboxylate symport).
- **Other anions:** "Can mediate the transport of chloride, bromide, iodide and
  nitrate ions when the external concentration of sodium ions is reduced"
  (PubMed:19864324) — GO:0006821 chloride transport, GO:0015706 nitrate
  transmembrane transport, KEEP_AS_NON_CORE (conditional/minor).
- **Neuronal role:** "critical role in the entry of L-lactate and ketone bodies
  into neurons" (PubMed:16805814) — energy supply.
- **Tumor suppressor:** silenced in colon, prostate and glioma cancers; pyruvate
  transport leads to HDAC inhibition and apoptosis (PubMed:17178845). This is a
  disease/physiology role, captured functionally by the transport terms, not a
  distinct GO MF.
- **Regulation:** monocarboxylate/nicotinate cotransport inhibited by probenecid
  and NSAIDs (ibuprofen, fenoprofen, ketoprofen, naproxen) Na+-dependently.
- **Location:** apical cell membrane / brush border (EXP PMID:15001644, IDA
  PMID:12107270, 17245649). Multi-pass.
- **PDZ scaffold:** PDZK1 binds the C-terminal PDZ-binding motif of SMCT1 (and
  SMCT2); "these two transporters have the PDZ-motif at their C-terminus"
  (PMID:30604288). Informative MF GO:0030165 PDZ domain binding (NEW), replacing
  the bare protein-binding row.

## Notable annotation decisions

- **GO:0000811 GINS complex (part_of, IEA GO_REF:0000107, from mouse Q8BYF6) —
  REMOVE.** Biologically impossible: GINS is a nuclear DNA-replication complex;
  SLC5A8 is a plasma-membrane monocarboxylate transporter. Spurious Ensembl
  Compara electronic ortholog transfer. Recorded as a source defect for GOA/Ensembl.
- **GO:0140161 (IDA ×9 + IEA) — ACCEPT (core MF).**
- Substrate-specific MF (GO:0015129 lactate, GO:0015552 propionate, GO:0090416
  nicotinate, GO:0015636 short-chain FA transporter activity; GO:0008028
  monocarboxylic acid transporter activity) — ACCEPT; each a genuine
  substrate-resolved facet grounded by the IDA transport data.
- Substrate transport BP (acetate GO:0006846, pyruvate GO:0006848, lactate
  GO:0015727, propanoate GO:0015730, nicotinate GO:2001142, lactate transmembrane
  transport GO:0035873) — ACCEPT (IDA/IBA).
- Iodide transport (GO:0015705), chloride (GO:0006821), nitrate (GO:0015706),
  Na+ (GO:0006814, GO:0035725), exosome (GO:0070062) — KEEP_AS_NON_CORE.
- GO:0160081 iodide channel activity (TAS) — MODIFY to GO:0015111 iodide
  transmembrane transporter activity: the evidence is carrier-mediated diffusion,
  not a channel, so the channel term is Reactome's framing; lateral correction.
- GO:1901847 nicotinate metabolic process (TAS) — MARK_AS_OVER_ANNOTATED: SMCT1
  transports nicotinate but performs none of the metabolic reactions; the specific
  role is GO:2001142 nicotinate transport.
- GO:0005343 organic acid:sodium symporter (parent of GO:0140161), GO:0016020
  membrane, GO:0022857 transmembrane transporter activity, GO:0055085 — TOO_GENERAL.
- GO:0016324 apical plasma membrane (EXP/IDA) — ACCEPT (core location); GO:0005886
  plasma membrane — ACCEPT.
- GO:0005515 protein binding (PDZK1, IPI PMID:30604288) — REMOVE; replaced by NEW
  GO:0030165 PDZ domain binding.

## Ontology checks (OLS, 2026-12-21)

- GO:0140161 monocarboxylate:sodium symporter activity — live; GO:0005343 is an
  ancestor (hence TOO_GENERAL for the organic-acid-level term).
- GO:0030165 PDZ domain binding — live.
