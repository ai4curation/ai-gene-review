# BMP15 (human) — curation notes

UniProt: O95972 (BMP15_HUMAN), gene BMP15 / GDF9B, X-linked (Xp11.22). 392-aa precursor:
signal 1-18, propeptide 19-267, mature chain 268-392 (the C-terminal TGF-beta cystine-knot
domain). Secreted. Part of the review batch "BMP/GDF ligands II" (PANTHER PTHR11848,
TGF-beta superfamily). Mirrors the TGFB1 worked example and LIGANDS_IN_SIGNALING decision 4.

## What BMP15 is
Oocyte-secreted member of the TGF-beta superfamily, the paralog/partner of GDF9.
- Cloned as an X-linked oocyte-expressed BMP, closely related to GDF9
  [source: PMID:9849956 "mouse Bmp15 is expressed specifically in the oocyte beginning at the one-layer primary follicle stage and continuing through ovulation"] [source: PMID:9849956 "BMP-15 is most closely related to and shares a coincident expression pattern with the mouse growth/differentiation factor 9 (GDF-9) gene that is essential for female fertility"].
- UniProt FUNCTION: [source: file:human/BMP15/BMP15-uniprot.txt "Oocyte-specific growth/differentiation factor that stimulates folliculogenesis and granulosa cell (GC) growth"].
- UniProt SUBCELLULAR LOCATION: [source: file:human/BMP15/BMP15-uniprot.txt "SUBCELLULAR LOCATION: Secreted"].
- Unusual among the family: the mature peptide lacks the cysteine that forms the inter-chain
  covalent dimer, so BMP15 forms a non-covalent homodimer (UniProt SUBUNIT: "Homodimer. But, in
  contrast to other members of this family, cannot be disulfide-linked").

## Signaling mechanism (core)
BMP15 acts as a receptor ligand / cytokine, binding BMP type I (BMPR1B/ALK6) and type II (BMPR2)
serine/threonine-kinase receptors on granulosa cells and activating the SMAD1/5/8 branch.
- Functional cross-species oocyte/GC cocultures tie BMP15 bioactivity to BMPR1B, BMPR2 and
  SMAD1/5/8: [source: PMID:30698706 "lower Bmpr1b and Bmpr2 mRNA expression levels, and higher SMAD1/5/8 protein levels"] [source: PMID:30698706 "red deer GC proliferation is likely to be mainly regulated by BMP15 in vivo with only red deer oocytes capable of altering SMAD1/5/8 and pSMAD2/3 levels"].
- Post-translational modification of the recombinant human mature protein (basis of UniProt
  FUNCTION ECO:0000269|PubMed:18227435): pyroglutamate at Gln268, phospho-Ser273, O-glycosylation
  Thr277; migrates as P16/P17; homodimer.

## Partnership with GDF9 ("cumulin")
BMP15 and GDF9 are co-expressed oocyte factors; GDF9:BMP15 can form the heterodimer "cumulin",
and their intrafollicular ratio is species-specific and correlates with ovulation rate / litter size.
- [source: PMID:21970812 "the ratio of GDF9:BMP15 mRNA is species-specific across a wide range of ovulation-rate phenotypes"].
- [source: PMID:30698706 "the ratio of GDF9: BMP15 in the intrafollicular milieu is directly correlated with litter size"].
- Molecular-forms study incl. the human BMP15:GDF9 heterodimer cumulin:
  [source: PMID:28733348 "a human (h) BMP15:GDF9 heterodimer (cumulin)"] [source: PMID:28733348 "a model is proposed to illustrate how the monomeric forms of BMP15 and GDF9 may interact with their type II and type I cell-surface receptors to initiate the synergistic actions of these growth factors"].
Flagged to coordinator: GDF9 is reviewed in the same batch; note the cumulin partnership in
suggested_questions (done).

## Disease / physiology
- X-linked. Variants cause ovarian dysgenesis 2 (ODG2, dominant-negative Y235C) and premature
  ovarian failure 4 (POF4); many missense variants reduce production of bioactive protein
  (UniProt DISEASE + VARIANT blocks, e.g. R68W, R138H, L148P "leads to marked reduction of mature
  protein production").
- Species-specific ovulation quota is set by GDF9/BMP15 dosage (UniProt MISCELLANEOUS).

## Annotation decisions (10 GOA rows + 1 NEW)
- GO:0005125 cytokine activity (IBA) → ACCEPT. Core MF; secreted TGF-beta-superfamily receptor
  ligand (cytokine activity is a child of receptor ligand activity GO:0048018). No receptor-specific
  binding MF row exists in BMP15's GOA, so no decision-4 MODIFY applies here.
- GO:0005515 protein binding (IPI, partner Q58WW2 = DCAF6) → REMOVE. DCAF6 is an intracellular
  DDB1/CUL4-associated substrate-receptor; the interaction is from a single proteome-scale AP-MS
  screen (PMID:33961781, BioPlex). Bare protein binding with an uninformative intracellular partner
  for a secreted ligand → protein-binding policy REMOVE. Not a signalling receptor, so not decision 4;
  not a non-signalling co-receptor, so not the carve-out.
- GO:0005576 extracellular region (IBA is_active_in; IEA located_in) → ACCEPT both. Core secreted
  location.
- GO:0005737 cytoplasm (IEA, Ensembl Compara from mouse) → MARK_AS_OVER_ANNOTATED. Secreted ligand;
  propagated orthology transfer; cytoplasm reflects biosynthetic transit, not residence/function
  (eukaryote cytoplasm policy: never core; propagated row is never MODIFY).
- GO:0005788 endoplasmic reticulum lumen (TAS, Reactome FAM20C event) → MARK_AS_OVER_ANNOTATED.
  Secretory-pathway transit of a secreted protein, not ER residence (ER transit-vs-residence rule).
- GO:0007178 cell surface receptor protein serine/threonine kinase signaling pathway (IBA) → ACCEPT.
  True family-level pathway initiated by this ligand.
- GO:0030509 BMP signaling pathway (NEW, IC) → the specific pathway BMP15 initiates via
  BMPR1B/BMPR2 → SMAD1/5/8 (PMID:30698706). More specific than the accepted generic GO:0007178.
- GO:0007292 female gamete generation (IEA ARBA; TAS PMID:9849956) → ACCEPT both. Core reproductive
  role of this oocyte factor; consistent actions on the shared term.
- GO:0008083 growth factor activity (IEA, InterPro IPR001839/IPR017948) → MARK_AS_OVER_ANNOTATED.
  Generic TGF-beta-domain InterPro2GO mapping applied family-wide; per project decision BMP/GDF
  ligands enable cytokine activity (GO:0005125, asserted on its own row), and there is no
  BMP15-specific growth-factor assay. (TGFB1 keeps growth factor activity because it has IMP
  experimental evidence; BMP15 does not.)

## PubMed queries run (PubMed MCP)
- "BMP15 BMPR1B SMAD1 granulosa cell signaling" → PMID:30698706, 22294741, 37547465
- "cumulin GDF9 BMP15 heterodimer" → PMID:28733348, 35986324, 30753406, ...
According to PubMed; DOIs: PMID:30698706 10.1093/biolre/ioz011; PMID:21970812
10.1016/j.mce.2011.09.033; PMID:28733348 10.1530/REP-17-0188; PMID:9849956 10.1210/mend.12.12.0206.
