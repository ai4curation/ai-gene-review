# MSTN (Myostatin / GDF-8, O14793) — curation notes

Human MSTN, UniProt O14793 (GDF8_HUMAN), 375 aa precursor. HGNC: MSTN (syn. GDF8).
PANTHER family PTHR11848 (TGF-beta superfamily). Part of the LIGANDS_IN_SIGNALING
project (batch 9, TGF-beta superfamily ligands). Canonical worked example to mirror:
`genes/human/TGFB1`.

## What MSTN is

Myostatin is a secreted signalling ligand of the TGF-beta superfamily and the dominant
negative regulator of skeletal-muscle mass.

- UniProt FUNCTION: "Acts specifically as a negative regulator of skeletal muscle growth."
  [file:human/MSTN/MSTN-uniprot.txt CC:FUNCTION].
- Loss of function causes muscle overgrowth across species: double-muscled cattle
  (McPherron & Lee 1997), and a human child homozygous for a splice mutation with gross
  muscle hypertrophy "Myostatin mutation associated with gross muscle hypertrophy in a child" (PMID:15215484). This is the basis for the MSLHP disease link
  [file:human/MSTN/MSTN-uniprot.txt CC:DISEASE] and for the core BP
  negative regulation of skeletal muscle tissue growth (GO:0048632).

## Biosynthesis, propeptide and latency (matters for annotation)

MSTN is made as a precursor: signal peptide 1-23, propeptide 24-266, mature chain
267-375 [file:human/MSTN/MSTN-uniprot.txt FT]. The mature protein is a disulfide-linked
homodimer [source: file:human/MSTN/MSTN-uniprot.txt "Homodimer; disulfide-linked"] (CC:SUBUNIT).

- "Synthesized as large precursor molecule that undergoes proteolytic cleavage to generate
  an N-terminal propeptide and a disulfide linked C-terminal dimer, which is the
  biologically active molecule. The circulating form consists of a latent complex of the
  C-terminal dimer and other proteins, including its propeptide, which maintain the
  C-terminal dimer in a latent, inactive state. Ligand activation requires additional
  cleavage of the prodomain by a tolloid-like metalloproteinase."
  [file:human/MSTN/MSTN-uniprot.txt CC:PTM].
- Furin (P09958) cleaves promyostatin at the RSRR site (98-99 SITE); BMP1/tolloid (P13497)
  cleaves the propeptide to liberate the active dimer [source: PMID:23829672 "After cleavage by a furin-type protease, the propeptide and growth factor domains remain associated, forming a noncovalent complex, the latent myostatin complex. Mature myostatin is liberated from latent myostatin by bone morphogenetic protein 1/tolloid proteases."].
- The K153R polymorphism increases the rate of promyostatin activation by furin
  [PMID:25543063 title].
- Structure of the human pro-myostatin and the basis of latency: [source: PMID:29330193 "Myostatin, a key regulator of muscle mass in vertebrates, is biosynthesised as a latent precursor in muscle and is activated by sequential proteolysis of the pro-domain"]. The latency
  mechanism is distinct from pro-TGF-beta1.

The GOA GO:0005515 protein-binding IPI rows capture these processing/regulatory partners
(FURIN P09958, BMP1 P13497) and antagonists (WFIKKN2/GASP-1 Q8TEU8, WFIKKN1/GASP-2 Q96NZ8).
These are bare protein-binding rows → REMOVE per the protein-binding policy (uninformative
MF); the processing/latency biology is captured in the description, not as a GO:0005515 MF.

## Receptors and signalling

Myostatin binds the activin type II receptors (ActRIIB/ACVR2B, and ACVR2A) and then recruits
a type I receptor, ALK4 (ACVR1B) or ALK5 (TGFBR1), to phosphorylate SMAD2/3 — a TGF-beta-like
pathway.

- [PMID:14517293, full text] "Myostatin, a transforming growth factor beta (TGF-beta) family
  member, is a potent negative regulator of skeletal muscle growth"; "myostatin binds the
  type II Ser/Thr kinase receptor. ActRIIB, and then partners with a type I receptor, either
  activin receptor-like kinase 4 (ALK4 or ActRIB) or ALK5"; receptor-dependent reporter
  activation: "coexpression of either ALK4 or ALK5 resulted in myostatin-dependent activation
  of 3TP-Lux reporter activity" and "addition of myostatin yielded a ligand-dependent
  activation of the 3TP-Lux, A3-Lux and SBE4-Lux reporters". This paper is the source of the
  GO:0005102 signaling-receptor-binding IPI rows (partners P36896 ACVR1B/ALK4, P36897
  TGFBR1/ALK5, Q13705 ACVR2B/ActRIIB) and of the GO:0045893 positive-regulation-of-
  transcription IDA row.
- Downstream in myoblasts MSTN inhibits the Akt/mTOR/p70S6K pathway and blocks differentiation
  [source: PMID:19357233 "Myostatin requires both Smad2 and Smad3 downstream of the activin receptor II (ActRII)/activin receptor-like kinase (ALK) receptor complex"] [source: PMID:19357233 "Myostatin inhibits activation of the Akt/mammalian target of rapamycin (mTOR)/p70S6 protein synthesis pathway"]. This grounds
  the GO:0045662 (neg reg myoblast differentiation), GO:0046716 (muscle cell homeostasis) and
  GO:0051898 (neg reg PI3K/Akt) IDA rows.

Decision-4 consequence: the receptor-specific binding MF rows (GO:0005102, and the GO:0005515
IPI whose partner is ACVR2B) are MODIFY → GO:0048018 receptor ligand activity; the specific
child cytokine activity (GO:0005125) is the core MF, asserted on its own rows, exactly as TGFB1.

## Core function chosen

- Core MF: **GO:0005125 cytokine activity** (TGF-beta superfamily ligand; mirror TGFB1).
  growth factor activity (GO:0008083) is also a true MF (GDF-8 = growth/differentiation
  factor 8) and is ACCEPTed on its own rows, as in TGFB1, but the single core MF term is
  cytokine activity.
- Core BP: **GO:0007179 TGF-beta receptor signaling pathway** (the pathway the ligand
  initiates) and **GO:0048632 negative regulation of skeletal muscle tissue growth** (the
  signature physiological output).
- Core location: **GO:0005576 extracellular region** (secreted ligand).

## Carve-out / receptor notes for the coordinator

- No betaglycan/TGFBR3 (GO:0034714) row and no type-III co-receptor partner is present in
  MSTN GOA, so the proposed non-signalling co-receptor carve-out is **not triggered** here.
  The antagonists WFIKKN1/2, follistatin (FST3) and the propeptide are extracellular
  binding regulators, not receptors, and their rows are bare GO:0005515 → REMOVE (not
  carve-out candidates).
- MSTN's actual signalling receptors are the type II activin receptors (ACVR2B/ACVR2A) and
  type I ALK4/ALK5 — all signalling serine/threonine kinase receptors, so every receptor-
  binding row here is a decision-4 MODIFY, with no carve-out.
- No IBA receptor-binding row exists for MSTN (the four IBA rows are cytokine activity,
  extracellular region, TGF-beta receptor signaling pathway, skeletal muscle tissue
  development), so no propagation_review / phylo step was needed, and no IBA row is
  REMOVE/MARK_AS_OVER_ANNOTATED.

## Row-action summary (see YAML for detail)

- MODIFY → GO:0048018 (5): GO:0005102 IEA + 3× GO:0005102 IPI (ACVR1B, TGFBR1, ACVR2B);
  GO:0005515 IPI whose partner is ACVR2B (PMID:23829672).
- ACCEPT (12): cytokine activity (IBA, IDA); extracellular region (IBA, IDA, IEA, ISS);
  TGF-beta receptor signaling pathway (IBA); growth factor activity (IEA, TAS); neg reg
  skeletal muscle tissue growth (IEA, IMP); neg reg myoblast differentiation (IDA).
- REMOVE (7): the seven bare GO:0005515 rows whose partner is a non-receptor
  (FURIN, BMP1, WFIKKN1, WFIKKN2).
- KEEP_AS_NON_CORE (35): downstream/developmental muscle processes, satellite-cell and
  myoblast proliferation/migration, atrophy/regeneration, identical protein binding and
  homodimerization (homodimer), heparin binding, trophoblast migration, SMAD-driven
  transcription, and the rat-ortholog "response to X" rows.

## Queries run

- PubMed MCP: `myostatin ACVR2B activin receptor signaling skeletal muscle` (22 hits;
  corroborates ACVR2B/ALK4/ALK5 receptor use — already established from cached full text
  of PMID:14517293).
- Cached publications used: PMID 14517293 (full text), 23829672 (full text), 19357233,
  29330193, 15215484, 12595574, 25543063, 27625211, 34432647, 9843994, plus UniProt O14793.
