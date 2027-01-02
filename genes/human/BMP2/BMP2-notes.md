# BMP2 notes

No deep-research provider was available for this review (no API key); these are my own notes
from UniProt P12643, the cached publications, and PubMed MCP look-ups. BMP2 is reviewed as a
TGF-beta superfamily ligand under the LIGANDS_IN_SIGNALING project (decision 4), mirroring
genes/human/TGFB1.

## Identity / processing / localization
- Bone morphogenetic protein 2 (BMP-2, BMP-2A), UniProt P12643, 396 aa precursor. Secreted
  growth factor of the TGF-beta superfamily (PANTHER PTHR11848:SF143; Pfam TGF_beta PF00019 +
  TGFb_propeptide PF00688). [source: file:human/BMP2/BMP2-uniprot.txt "Belongs to the TGF-beta family."] (CC:SIMILARITY)
- Made as a precursor: signal peptide 1-23, propeptide 24-282 (cleaved by PCSK5/PC6), mature
  chain 283-396. Disulfide-linked homodimer (cystine-knot cytokine fold). [file:human/BMP2/BMP2-uniprot.txt, FT:CHAIN]
  PC6/PCSK5 processing is required for activation during decidualization "Posttranslational activation of bone morphogenetic protein 2 is mediated by proprotein convertase 6 during decidualization for pregnancy establishment." (PMID:20555025) (title).
- Subcellular location: Secreted. [source: file:human/BMP2/BMP2-uniprot.txt "Secreted."] (CC:SUBCELLULAR LOCATION)
  It acts extracellularly / at the cell surface; it is not an intrinsic membrane or cytosolic
  protein. The single Ensembl IEA "is_active_in plasma membrane" row is an ortholog transfer and
  over-states the location for a secreted ligand (its sites of action, extracellular region and
  cell surface, are captured by their own rows). BMP-2 binds cell-surface heparan sulfate
  proteoglycans [source: PMID:22227436 "we confirmed that BMP-2 bound to endogenous HSPGs present on the cell surface"].

## Core function: secreted BMP ligand -> BMPR1A/BMPR2 -> SMAD1/5/8
- [source: file:human/BMP2/BMP2-uniprot.txt "Growth factor of the TGF-beta superfamily that plays essential roles in many developmental processes, including cardiogenesis, neurogenesis, and osteogenesis"] (CC:FUNCTION).
- [source: file:human/BMP2/BMP2-uniprot.txt "Initiates the canonical BMP signaling cascade by associating with type I receptor BMPR1A and type II receptor BMPR2"] (CC:FUNCTION).
- [source: file:human/BMP2/BMP2-uniprot.txt "Once all three components are bound together in a complex at the cell surface, BMPR2 phosphorylates and activates BMPR1A"] (CC:FUNCTION).
- [source: file:human/BMP2/BMP2-uniprot.txt "propagates signal by phosphorylating SMAD1/5/8 that travel to the nucleus and act as activators and repressors of transcription of target genes"] (CC:FUNCTION).
- A serine/threonine-kinase receptor that specifically binds BMP-2/BMP-4 was cloned by
  [source: PMID:7811286 "we describe the molecular cloning and characterization of a mammalian receptor, CFK-43a, which specifically binds BMP-2 and BMP-4. This molecule is a member of the serine/threonine kinase receptor family"].
- Structure of BMP-2 bound to BMPR-IA defined the type I receptor epitope; L51P (mature
  numbering; Leu333 in the precursor) abolishes type I receptor binding
  [source: PMID:15064755 "The BMP-2 variant L51P was deficient in type I receptor binding only"].
- Core MF is set to GO:0005125 cytokine activity, mirroring TGFB1 and the superfamily entries in
  the project (BMP7, MSTN, GDF11, etc.). GO:0008083 growth factor activity (IDA PMID:22227436, IEA
  InterPro) is equally well supported here ("Growth factor of the TGF-beta superfamily..."), and
  both are children of GO:0048018 receptor ligand activity; I ACCEPT growth factor activity rather
  than force a single ligand-activity term. Flagged to the coordinator.

## Receptors / co-receptors (decision 4 and the co-receptor carve-out)
- Signaling receptors (type I/II Ser/Thr kinases): BMPR1A/ALK3 (P36894), BMPR1B/ALK6 (O00238),
  BMPR2, ACVR2A (P27038), ACVR2B. Binding/interaction rows whose partner is one of these, and the
  receptor-specific "BMP receptor binding" (GO:0070700) and generic "signaling receptor binding"
  (GO:0005102) rows, are MODIFYed to GO:0048018 receptor ligand activity per decision 4; the
  specific child (cytokine activity) is the core.
- Non-signaling co-receptors: betaglycan/TGFBR3 (Q03167), and the RGM family BMP co-receptors
  hemojuvelin/HJV/RGMC (Q6ZVN8, mouse ortholog Q7TQ32=RGMC_MOUSE), DRAGON/RGMB (Q6NW40) and RGMA (Q96B86). These bind
  and present BMP-2 but have no signaling kinase activity, so BMP-2 does not change their activity
  in the sense of GO:0048018. Their binding rows (GO:0039706 co-receptor binding; the one GO:0070700
  row whose WITH is TGFBR3) are KEEP_AS_NON_CORE, applying the proposed co-receptor carve-out
  (TGFB1/betaglycan, #8097). This is the first RGM-family instance of the carve-out; flagged to
  the coordinator.
  - TGFBR3 binds multiple BMPs: [source: PMID:18184661 "TbetaRIII directly and specifically binds to multiple members of the BMP subfamily, including BMP-2, BMP-4, BMP-7, and GDF-5"], and "TbetaRIII also enhances ligand binding to the BMP type I receptors".
  - Hemojuvelin is an RGM-family BMP co-receptor: [source: PMID:16604073 "Hemojuvelin is a member of the repulsive guidance molecule (RGM) family, which also includes the bone morphogenetic protein (BMP) coreceptors RGMA and DRAGON (RGMB)"] and "hemojuvelin is a BMP coreceptor".
- Extracellular antagonists/modulators that appear as bare protein-binding (GO:0005515) partners
  (REMOVEd under the protein-binding policy as uninformative): noggin/NOG (Q13253), FSTL1
  (Q12841), fibrillin FBN1/FBN2 (P35555/P35556), TNFAIP6/TSG-6 (P98066), SCUBE3 (Q8IX30),
  erythroferrone/ERFE (mouse Q6PGN1), the BMP6 heterodimer partner (mouse P36895), and several
  WormBase/other entries (Q18530, G8JY02, P50488, Q8ITX8, P25304). Noggin binding, etc., is real
  but the generic GO:0005515 term is uninformative; informative co-receptor/ligand-activity claims
  are captured on their own rows.

## Iron homeostasis / hepcidin (BMP-SMAD axis)
- BMP-2 (and the BMP2/6 heterodimer) induce hepcidin (HAMP) via BMPR1A/ALK3 and hemojuvelin,
  linking BMP signaling to systemic iron homeostasis.
  [source: file:human/BMP2/BMP2-uniprot.txt "Also acts to promote expression of HAMP, via the interaction with its receptor BMPR1A/ALK3"] (CC:FUNCTION);
  [source: file:human/BMP2/BMP2-uniprot.txt "Forms heterodimers with BMP6 in vitro; the heterodimer then binds to its receptor BMPR1A /ALK3 and may induce HAMP expression"] (CC:SUBUNIT);
  "Bone morphogenetic protein signaling by hemojuvelin regulates hepcidin expression." (PMID:16604073) (title);
  "Erythroferrone lowers hepcidin by sequestering BMP2/6 heterodimer from binding to the BMP type I receptor ALK3." (PMID:31800957) (title).
  GO:0006879 intracellular iron ion homeostasis (IDA PMID:31800957) is a real downstream systemic
  role, kept non-core.

## "Phosphatase activator activity" is an ALP read-out, not a direct MF
- GO:0019211 phosphatase activator activity (IDA, PMID:9213002, MGI) rests on the classic
  osteoblast-differentiation read-out: rhBMP-2 treatment raised alkaline phosphatase (ALP) activity
  in bone-marrow stromal cells ~40-fold. [source: PMID:9213002 "upon treatment with rhBMP-2, the level of the alkaline phosphatase activity increased approximately 40-fold."]
  ALP induction is a downstream differentiation marker, not BMP-2 directly enabling a phosphatase.
  Marked as over-annotated (MARK_AS_OVER_ANNOTATED) for the MF; the paired BP row GO:0010922
  positive regulation of phosphatase activity is kept non-core.

## Disease / pharmacology (context, not GO function here)
- Haploinsufficiency causes SSFSC1 (short stature, facial dysmorphism, skeletal/cardiac anomalies)
  [PMID:29198724]; a downstream cis-regulatory duplication is linked to brachydactyly A2
  [PMID:19327734; PMID:21357617]. rhBMP-2 (Infuse) is used clinically for tibial fracture / spinal
  fusion. [file:human/BMP2/BMP2-uniprot.txt, CC:PHARMACEUTICAL]

## Pleiotropy -> most BP rows are non-core
- BMP-2 is highly pleiotropic (osteoblast/chondrocyte/odontoblast differentiation, bone
  mineralization, cardiac development and EMT, telencephalon/neuron/astrocyte differentiation,
  transcriptional regulation via SMAD, Wnt/Notch/MAPK crosstalk, adipogenesis, steroidogenesis,
  iron homeostasis). These are downstream, context-dependent outcomes of the one core activity
  (receptor binding -> SMAD1/5/8), so they are KEEP_AS_NON_CORE, exactly as for TGFB1. The core
  signaling rows GO:0030509 BMP signaling pathway and GO:0060391 positive regulation of SMAD
  protein signal transduction are ACCEPTed.

## IBA rows (phylo not needed)
- All five IBA rows (GO:0005576 extracellular region, GO:0005125 cytokine activity, GO:0001649
  osteoblast differentiation, GO:0003007 heart morphogenesis, GO:0030509 BMP signaling pathway)
  are ACCEPT or KEEP_AS_NON_CORE, so no IBA is overruled and `just phylo` was not required.

## PubMed MCP queries run
- esearch "BMP2 bone morphogenetic protein 2 receptor BMPR1A SMAD" — confirmed canonical
  BMPR1A/BMPR2 -> SMAD1/5/8 mechanism (consistent with UniProt FUNCTION and PMID:15064755/7791754).
- esearch "BMP2 hemojuvelin hepcidin iron" — confirmed BMP-SMAD-hepcidin axis (PMID:16604073,
  PMID:31800957).
- esearch "BMP2 betaglycan TGFBR3 co-receptor" — confirmed PMID:18184661 betaglycan as BMP
  co-receptor presenting ligand.
- esearch "BMP2 proprotein convertase PC6 processing" — confirmed PMID:20555025.

## Module membership (for coordinator)
- There is no bmp_signaling module yet. BMP2 is a candidate ligand step for a future pan-species
  BMP signaling module (PANTHER PTHR11848; cytokine activity GO:0005125; BMP signaling pathway
  GO:0030509), with BMPR1A/BMPR1B type I and BMPR2/ACVR2A/ACVR2B type II receptors as the receptor
  step. Not built in this batch.
