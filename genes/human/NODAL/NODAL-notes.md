# NODAL (human, Q96S42) — curation notes

Gene: NODAL (Nodal homolog), HGNC:7865. UniProt Q96S42, 347 aa precursor. PANTHER
family PTHR11848 (TGF-BETA FAMILY), subfamily PTHR11848:SF159 (NODAL HOMOLOG).
Part of the LIGANDS_IN_SIGNALING project (batch 9, TGF-beta superfamily). Worked
example to mirror: genes/human/TGFB1.

## What NODAL is

NODAL is a secreted signalling ligand of the TGF-beta superfamily. Like other
family members it is made as a precursor (signal peptide 1-26, propeptide 27-237,
mature chain 238-347) and assembled as a disulfide-linked homodimer that signals
through serine/threonine-kinase receptors and SMAD2/3.

- UniProt FUNCTION: "Essential for mesoderm formation and axial patterning during
  embryonic development." [file:human/NODAL/NODAL-uniprot.txt CC:FUNCTION].
- UniProt SUBUNIT: "Homodimer; disulfide-linked."; SUBCELLULAR LOCATION: "Secreted".
- UniProt SIMILARITY: "Belongs to the TGF-beta family." KW: Cytokine; Growth factor;
  Developmental protein; Secreted; Signal.

## Receptors and the Cripto co-receptor (important for the project carve-out)

NODAL signals through the activin type I and type II serine/threonine-kinase
receptors, and uniquely requires the EGF-CFC co-receptor Cripto (TDGF1)/Cryptic:

- [source: PMID:21656830 "Nodal, like activins, binds as a dimer to type I (ALK4/ActRIB) and type II serine-threonine kinase receptors (ActRIIA or ActRIIB) and triggers downstream phosphorylation of Smad2 and Smad3"]. Type I receptors ALK4 (ACVR1B)
  and ALK7 (ACVR1C); type II ActRIIA/ActRIIB (ACVR2A/ACVR2B).
- [source: PMID:21656830 "Nodal is unique among the TGFβ superfamily, because it requires co-receptors from the EGF-CFC family to potentiate activin receptor signaling"]
  (Cripto-1 / Cryptic).
- [source: PMID:15150278 "ALK7 is a type I receptor for Nodal"]; and
  [source: PMID:21356369 "Nodal signals through activin receptor-like kinase 7"].

The activin type I receptors (ALK4/ALK7) are signalling Ser/Thr-kinase receptors,
so the two GO:0070698 "type I activin receptor binding" rows are receptor-specific
binding terms that fall under LIGANDS_IN_SIGNALING decision 4 → MODIFY to
GO:0048018 receptor ligand activity, with cytokine activity carried on its own rows.

NOTE for coordinator: NODAL's GOA has **no** Cripto/TDGF1-binding row and no
betaglycan/TGFBR3 (GO:0034714) row, so the proposed non-signalling co-receptor
carve-out does not apply to NODAL. Cripto is the obligate co-receptor, but it is
not currently an annotated NODAL binding partner. The only GO:0005515 protein-binding
IPI rows are high-throughput Y2H hits to keratin/keratin-associated proteins
(KRT31 Q15323, KRTAP6-3 Q3LI67; PMID:32296183) — uninformative intracellular
partners, REMOVE per the protein-binding policy.

## Core function

Core molecular function = GO:0005125 cytokine activity (secreted TGF-beta-family
ligand), mirroring TGFB1. Core location = GO:0005576 extracellular region. Core
process = GO:0038092 nodal signaling pathway and GO:0060391 positive regulation of
SMAD protein signal transduction. NODAL is also the textbook developmental
**morphogen** (concentration-gradient patterning): GO:0016015 morphogen activity is
accepted (NAS). Growth factor activity (GO:0008083, InterPro) is accepted as a
second ligand MF, as in TGFB1.

- [PMID:21116837] annotates cytokine activity (IDA) and nodal signaling pathway
  (IDA) on the gene (glioma knockdown/overexpression study).
- [source: PMID:21159651 "the embryonic morphogen Nodal"] — NAS basis for morphogen activity.

## Developmental and disease roles (downstream / non-core for a ligand)

- **Left-right asymmetry / mesendoderm**: GO:0003140 (determination of L/R asymmetry
  in lateral mesoderm), GO:0001704 (formation of primary germ layer), GO:0048382
  (mesendoderm development). UniProt DISEASE: HTX5 (visceral heterotaxy 5), "due to
  disruption of the normal left-right asymmetry of the thoracoabdominal organs"
  [file:human/NODAL/NODAL-uniprot.txt CC:DISEASE], caused by NODAL variants (R183Q,
  G260R, R275C, V284F all "decrease in signal transduction"). These are the signature
  developmental outcomes of nodal signalling but are downstream of the ligand's core
  MF, so KEEP_AS_NON_CORE (mirrors TGFB1's treatment of developmental programs).
- **Endoderm / pluripotency**: [source: PMID:21741376 "Endoderm commitment is controlled by the TGF-β superfamily member, Nodal, which utilizes the transcription factors, SMAD2/3, SMAD4 and FOXH1, to drive target gene expression"] → GO:0035987 endodermal
  cell differentiation, GO:0048382, GO:0060391, GO:0045944. [source: PMID:21630377 "Activin/Nodal signaling is necessary to maintain pluripotency of human embryonic stem cells (hESCs) and to induce their differentiation toward endoderm"] →
  GO:2000036 regulation of stem cell population maintenance (TAS).
- **Placenta / trophoblast**: [source: PMID:15150278 "Nodal, acting through ALK7 and Smad2/3, inhibits proliferation and induces apoptosis in human trophoblast cells"] →
  GO:0097190 apoptotic signaling pathway, GO:1901383 neg reg chorionic trophoblast
  proliferation. [source: PMID:21356369 "Overexpression of Nodal or constitutively active ALK7 decreased cell migration and invasion"] → GO:1901164 neg reg trophoblast
  migration, GO:0001890 placenta development.
- **Cancer reactivation (tumour context, non-core)**: glioma angiogenesis/VEGF
  [source: PMID:21116837 "knockdown of Nodal suppresses glioma angiogenesis by inhibition of VEGF"] → GO:0045766 pos reg angiogenesis, GO:0010575 pos reg VEGF production,
  GO:0070374 pos reg ERK1/ERK2 cascade, GO:0022409 pos reg cell-cell adhesion.
  Prostate [source: PMID:21656830 "Nodal attenuated AR signaling"] → GO:0060766 neg reg
  androgen receptor signaling, GO:0050679 pos reg epithelial cell proliferation.

## Annotation plan summary

- MODIFY (2): GO:0070698 type I activin receptor binding (IDA, IMP) → GO:0048018.
- REMOVE (2): GO:0005515 protein binding (keratin Y2H hits).
- ACCEPT core/location/pathway: cytokine activity (IBA, IDA), extracellular region
  (IBA, IDA, IEA), nodal signaling pathway (IBA, IDA, IEA, IGI, ISS), receptor
  ligand activity (IEA), growth factor activity (IEA), morphogen activity (NAS),
  pos reg SMAD signal transduction (IMP).
- KEEP_AS_NON_CORE: the developmental, tissue and tumour-context processes above.

## Phylogeny / IBA

The IBA rows (cytokine activity, extracellular region, cell differentiation, nodal
signaling pathway) are all ACCEPT or KEEP_AS_NON_CORE; none is removed or
over-annotated, so no phylo overrule is needed.

## Queries run
- PubMed MCP: "Nodal morphogen left-right asymmetry Cripto review" and
  "NODAL left-right asymmetry mesendoderm Cripto activin receptor" — both returned 0
  hits (PubMed term-translation made the AND conjunction too restrictive). Notes rest
  on the 8 cached publications (PMID:15150278, 21116837, 21159651, 21356369, 21630377,
  21656830, 21741376, 32296183) and the UniProt record.
