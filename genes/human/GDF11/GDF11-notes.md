# GDF11 (human) — curation notes

UniProt: O95390 (GDF11_HUMAN). HGNC:4216. Gene also known as BMP11. PANTHER family
PTHR11848 (TGF-beta family), subfamily PTHR11848:SF166 (GDF11). Closest paralog: MSTN/GDF8.
Batch 9 of LIGANDS_IN_SIGNALING (TGF-beta superfamily ligands). Canonical worked example
mirrored: genes/human/TGFB1.

## Sources used
- Cached publications: PMID:10075854, PMID:10391213, PMID:18596030, PMID:21054789,
  PMID:24019467, PMID:26919518, PMID:28257634, PMID:31215115, PMID:33961781.
- UniProt flat file genes/human/GDF11/GDF11-uniprot.txt.
- Newly cached this session with `just fetch-pmid`: 31215115 (full text, PMC), 26919518 (abstract only).
- No deep-research file exists and no deep-research API key was available (per brief); none created.
- All primary papers needed were already cached; no extra PubMed MCP searches were required.
  Identities of GOA IPI partners confirmed from the paper titles and the UniProt record itself
  (the UniProt INTERACTION line lists `O95390; Q13705: ACVR2B`).

## What GDF11 is
GDF11 (growth/differentiation factor 11, a.k.a. BMP11) is a secreted TGF-beta-superfamily
cytokine, the closest paralog of myostatin/GDF8. It is made as a precursor (SIGNAL 1-24,
PROPEP 25-298, mature CHAIN 299-407), cleaved by furin-like proteases at Arg-298, and the
mature C-terminal domain is a disulfide-linked homodimer that remains latent bound to its
cleaved prodomain until a second cleavage by a BMP1/tolloid metalloproteinase liberates active
ligand [source: PMID:28257634 "Unlike most TGFβ ligands, mature GDF8 and GDF11 remain tightly bound to their prodomains, holding them in a latent state"] [source: PMID:28257634 "Ligand activation requires additional cleavage of the prodomain by BMP1/tolloid (TLD) metalloproteinases"]. UniProt FUNCTION:
"Signals through activin receptors type-2, ACVR2A and ACVR2B, and activin receptors type-1,
ACVR1B, ACVR1C and TGFBR1 leading to the phosphorylation of SMAD2 and SMAD3"
[file:human/GDF11/GDF11-uniprot.txt].

## Receptors / signaling (core)
GDF11 signals like activin, not like BMP: "GDF8 and GDF11 predominantly signal through the type
II receptors, activin receptor kinase IIA (ActRIIA; ACVR2A) and ActRIIB (ACVR2B) and the type I
receptors, activin-like receptor kinase 4 (ALK4; ACVR1B)" and "There is also evidence that GDF11
can signal using the type I receptor ALK7 (ACVR1C)" [PMID:28257634]. Receptor engagement drives
"phosphorylation of SMAD2 and SMAD3 (SMAD2/3) transcription factors by the type I receptor"
[PMID:28257634]. GDF11 is more potent than GDF8 in cell reporter and primary-myoblast pSMAD2/3
assays [source: PMID:28257634 "GDF11 treatment elicited a significantly greater induction of pSMAD2/3 compared to equivalent concentrations of GDF8"].

Core MF chosen for the review: **GO:0005125 cytokine activity** (TGF-beta-superfamily convention,
as TGFB1). GO:0008083 growth factor activity is also accepted as core (named a growth/differentiation
factor; TGFB1 accepts both). Receptor-specific / receptor-partner binding rows are MODIFY to
**GO:0048018 receptor ligand activity** (LIGANDS_IN_SIGNALING decision 4); the specific child
(cytokine activity) lives in the core function, not in the replacement.

## Antagonists / binding partners (the IPI rows)
- **ACVR2B (Q13705)** — signaling type II serine/threonine-kinase receptor. GOA IPI rows
  PMID:21054789 and PMID:33961781 (BioPlex interactome). Partner is a signaling receptor, so per
  decision 4 these generic protein-binding rows become receptor ligand activity (GO:0048018).
  UniProt: "Interacts directly with ACVR2B" [file:human/GDF11/GDF11-uniprot.txt].
- **WFIKKN1 (Q96NZ8) and WFIKKN2 (Q8TEU8)** — large secreted multidomain antagonists (GASP-2/GASP-1)
  that bind the mature growth factor with high affinity [source: PMID:18596030 "both WFIKKN1 and WFIKKN2 bind GDF11, the growth and differentiation factor most closely related to myostatin, with high affinity"] [source: PMID:18596030 "the follistatin domain is primarily responsible for the binding of mature growth factor"]. These are extracellular inhibitors, NOT receptors.
- **Follistatin FST isoform 2 / FS-288 (P19883-2)** — secreted activin/GDF antagonist; crystallized
  in complex with GDF11 [source: file:human/GDF11/GDF11-uniprot.txt "Interacts with FST isoform 2/FS-288"] (UniProt SUBUNIT) (PMID:28257634).
  Extracellular antagonist, NOT a receptor.
- **GASP-1 / GASP-2** inhibit by "blocking the initial signaling event (namely, the binding of the
  ligand to the type II receptor)"; Gasp knockouts phenocopy GDF11/MSTN overactivity
  [PMID:24019467]. This is the basis of the GO:0032991 protein-containing complex IDA (GDF11 in a
  complex with its GASP antagonist).

The generic GO:0005515 protein-binding IPI rows whose partner is a non-receptor extracellular
antagonist (WFIKKN1, WFIKKN2, FST) are REMOVEd per the protein-binding policy (the term is
uninformative; the informative antagonist biology is captured in notes/core/questions). No
betaglycan/TGFBR3 (GO:0034714) row exists for GDF11, so the proposed co-receptor carve-out is not
invoked here.

## Biological processes
- **Axial skeletal patterning (A/P).** GDF11 was defined by its role patterning the axial skeleton;
  Gdf11-null mice show anteriorly directed homeotic transformations [source: PMID:10391213 "Gdf11 ... has an important role in establishing this skeletal pattern"]. GOA: GO:0001501 skeletal system development
  (TAS). Downstream developmental outcome of ligand signaling → KEEP_AS_NON_CORE (ligand convention,
  as TGFB1), though it is GDF11's most characteristic phenotype.
- **Mesoderm induction / nervous-system development.** BMP11/GDF11 induces axial mesoderm and (at
  higher dose) neural tissue in Xenopus animal caps and is expressed in spinal cord/DRG
  [source: PMID:10075854 "BMP-11 induced axial mesodermal tissue (muscle and notochord) ..."] [source: PMID:10075854 "BMP-11 plays a unique role in patterning both mesodermal and neural tissues"]. GOA: GO:0007498 mesoderm
  development (TAS), GO:0007399 nervous system development (TAS) → KEEP_AS_NON_CORE.
- **Negative regulation of neuron differentiation** (GO:0045665, IEA from rat ortholog). GDF11
  controls the number of olfactory/retinal neurons by limiting progenitor differentiation; a
  downstream developmental regulatory role → KEEP_AS_NON_CORE.
- **Signaling pathway / SMAD.** GO:0007179 TGF-beta receptor signaling pathway (IBA),
  GO:0032924 activin receptor signaling pathway (IMP PMID:28257634), GO:0060391 positive regulation
  of SMAD protein signal transduction (IMP PMID:28257634 + IEA) — these describe what the ligand
  directly does (bind receptor, drive SMAD2/3). ACCEPT; placed in core directly_involved_in.
- **Disease.** Heterozygous GDF11/FST variants cause vertebral hypersegmentation and orofacial
  anomalies (VHO, MIM:619122); the VHO R298Q variant abolishes furin cleavage and "markedly reduced
  function in the activation of SMAD protein signaling" [PMID:31215115; UniProt VARIANT 298].

## IBA handling
The three IBA rows (GO:0005576 extracellular region, GO:0005125 cytokine activity, GO:0007179
TGF-beta receptor signaling pathway) are all ACCEPTed — none is overruled, so `just phylo` was not
required (per brief, phylo is only needed to REMOVE/MARK_AS_OVER_ANNOTATED an IBA row).

## Action summary (19 rows)
- ACCEPT: GO:0005125 cytokine activity (IBA), GO:0008083 growth factor activity (IEA),
  GO:0005576 extracellular region (IBA + IEA), GO:0007179 TGF-beta receptor signaling pathway (IBA),
  GO:0032924 activin receptor signaling pathway (IMP), GO:0060391 pos. reg. SMAD (IMP + IEA).
- MODIFY → GO:0048018 receptor ligand activity: GO:0005102 signaling receptor binding (IEA);
  GO:0005515 protein binding × ACVR2B (PMID:21054789, PMID:33961781).
- REMOVE (protein-binding policy): GO:0005515 × WFIKKN2 (18596030), × WFIKKN1 (18596030), × FST (28257634).
- KEEP_AS_NON_CORE: GO:0001501 skeletal system development, GO:0007399 nervous system development,
  GO:0007498 mesoderm development, GO:0045665 neg. reg. neuron differentiation,
  GO:0032991 protein-containing complex (GDF11–GASP antagonist complex, IDA).
