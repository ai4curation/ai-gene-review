# TAB1 (Q15750) curation notes

Research done manually (no deep-research provider keys) with PubMed and the cached
`publications/` files. `just phylo` was unavailable, so IBA rows were judged from literature
and structure only.

## Identity and domains

- 504 aa. N-terminal PP2C (PPM)-like fold (28-365) that is a pseudophosphatase; C-terminal
  Ser/Thr-rich region and the extreme C-terminal TAK1-binding helix. Isoform 2 (TAB1beta)
  lacks the TAK1-binding C-terminus.
- Pseudophosphatase: [source: PMID:16879102 "we were unable to detect any phosphatase activity for TAB1 using a phosphopeptide or p-nitrophenyl phosphate as substrate"] and [source: PMID:16879102 "several key residues required for dual metal-binding and catalysis are not present in TAB1"].

## Core function: activator of TAK1 (MAP3K7)

- Discovery [source: PMID:8638164 "TAB1 may function as an activator of the TAK1 MAPKKK in TGF-beta signal transduction."]; [source: PMID:8638164 "Overproduction of TAB1 enhanced activity of the plasminogen activator inhibitor 1 gene promoter, which is regulated by TGF-beta, and increased the kinase activity of TAK1."]
- Mechanism: C-terminal TAB1 binds the TAK1 kinase domain and triggers activation-loop
  autophosphorylation [source: PMID:10838074 "These results demonstrated that the association between the kinase domain of TAK1 and the C-terminal TAB1 triggered the phosphorylation-dependent TAK1 activation mechanism."]; structure of the TAK1-TAB1 interface [source: PMID:16289117 "Our results reveal a novel binding pocket on the TAK1 kinase domain whose shape complements that of a unique alpha-helix in the TAK1 binding domain of TAB1"].
- TAB1 is needed for measurable TAK1 catalytic activity in MEFs, although IKK/MAPK activation is
  preserved (compensation) [source: PMID:18021073 "TAB1 is also required to induce TAK1 catalytic activity, since neither IL-1 nor TNFalpha was able to stimulate detectable TAK1 activity in TAB1(-/-) MEFs."]; [source: PMID:16260493 "they are normal in Tab1(-/-) and Tab2(-/-) cells"].
- TRIKA2 = TAK1-TAB1-TAB2 [source: PMID:11460167 "Here we report the purification and identification of TRIKA2, which is composed of TAK1, TAB1 and TAB2"].
- Knockout: [source: PMID:12464436 "Homozygous Tab1 mutant mice died, exhibiting a bloated appearance with extensive edema and hemorrhage at the late stages of gestation."]; [source: PMID:12464436 "Tab1 mutant embryonic fibroblast cells displayed drastically reduced TAK1 kinase activities and decreased sensitivity to TGF-beta stimulation."]

## TAK1-independent activation of p38alpha

- [source: PMID:11847341 "Rather it depends on interaction of p38alpha with TAB1 [transforming growth factor-beta-activated protein kinase 1 (TAK1)-binding protein 1] leading to autophosphorylation and activation of p38alpha."]

## Feedback and other regulation

- p38alpha phosphorylates TAB1 Ser423/Thr431/Ser438 to damp TAK1 [source: PMID:14592977 "Our results suggest that TAB1 participates in a SAPK2a/p38alpha-mediated feedback control of TAK1"].
- TAB1 recruits p38alpha to the TAK1 complex [source: PMID:18021073 "Studies using TAB1(-/-) MEFs indicate important roles for TAB1 in recruiting p38alpha MAPK to the TAK1 complex"].
- MEKK1 PHD K63-ubiquitinates TAB1 (TGF-beta/EGF) [PMID:25260751]; TRIM26 K11-ubiquitinates TAB1
  [source: PMID:34017102 "TRIM26 catalyzes the K11-linked polyubiquitination of TAB1 at Lys294, Lys319, and Lys335 to enhance the activation of TAK1"].
- STING/ER: [source: PMID:37832545 "Here, we found that STING induces the activation of transforming growth factor beta-activated kinase 1 (TAK1) prior to STING trafficking in a TAK1 binding protein 1 (TAB1)-dependent manner."] TAB1 recruitment to the ER is STING-dependent (regulated), so under
  the ORGANELLES rule 7 the ER root is kept and the ER membrane sub-compartment is not.
- XIAP binds TAB1 and cooperates with TAK1 in JNK activation [source: PMID:11865055 "a strong activation of JNK1 was observed when TAK1 and TAB1 were coexpressed"].
- TNF: [source: PMID:16260783 "TAB1 is required for TAK1 activation and subsequent MEKK3 phosphorylation."]
  This is canonical (TNF-induced IKK) NF-kB; the GOA non-canonical NF-kB term from this paper is
  corrected laterally.

## Annotation decisions (summary)

- Phosphatase activity (IBA, InterPro IEA): REMOVE, pseudophosphatase (structure + assay).
- Bare protein binding: REMOVE, except E3 ligase partners from a targeted study (TRAF6, XIAP,
  ML-IAP) -> MODIFY to ubiquitin protein ligase binding.
- molecular adaptor activity (16260783) -> MODIFY to protein serine/threonine kinase activator
  activity.
- cytoplasm -> TOO_GENERAL (ER and cytosol kept); ER membrane -> MARK_AS_OVER_ANNOTATED (regulated
  STING-dependent recruitment).
- NEW: part_of GO:0097076; positive regulation of p38MAPK cascade (TAB1-induced p38alpha
  autophosphorylation).
