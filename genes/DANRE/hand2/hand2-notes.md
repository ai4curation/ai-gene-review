# hand2 (zebrafish, hands off) — review notes

UniProt P57102 (HAND2_DANRE), 208 aa, Swiss-Prot, PE 2 (transcript level). ZFIN:ZDB-GENE-000511-1.

## Source files

- `hand2-uniprot.txt`: fetched from the EBI Proteins API (rest.uniprot.org is blocked here),
  entry version 122 (04-NOV-2026).
- `hand2-goa.tsv`: fetched with the repo's `fetch_goa_data` against QuickGO; 44 rows
  (5 IBA, 3 IEA, the rest ZFIN IMP/IGI).
- Stub YAML seeded from every GOA row; PMIDs from both files cached under `publications/`.
- Additional papers fetched for this review with `ai-gene-review fetch-pmid`: PMID:39658721,
  PMID:39658722 (research briefing, no abstract), PMID:25038045, PMID:27805568, PMID:20724450,
  PMID:18436202, PMID:27329940 (mouse; read but not cited). PMID:23826316 was already cached.
- `just phylo` could not run (PANTHER host blocked), so no IBA row was overruled.

## Protein

bHLH domain 90-142 (PROSITE PS50888), HAND subfamily of the Twist family (PTHR23349:SF41).
UniProt: "Efficient DNA binding requires dimerization with another bHLH protein." and
"SUBCELLULAR LOCATION: Nucleus" (PROSITE-ProRule, not experimental).

## Molecular function: dimerization matters more than DNA binding early on

- Precise zebrafish alleles: a 3-bp dimerization-domain deletion (Δ3) gives the null cardia-bifida
  phenotype, while a 27-bp deletion removing the basic DNA-binding arginines and phosphorylation
  sites (Δ27) only delays heart formation [source: PMID:39658721 "Altogether, these results indicate that Hand2 dimerization, but not its DNA-binding capability, is required for early cardiac development."].
- Δ27 homozygotes die before the juvenile stage, so DNA binding is needed later
  [source: PMID:39658721 "indicating that Hand2 acts in both a DNA-binding-independent and -dependent manner"].
- CoIP-MS: Tcf3a/Tcf3b (E proteins) co-purify with the DNA-binding-deficient Hand2 EDE, not detectably with
  WT Hand2 [source: PMID:39658721 "Altogether, these results suggest that the DNA-binding-deficient variant of Hand2 (Hand2 EDE) binds to Tcf3a (and Tcf3b) more strongly than the WT Hand2."]. So a WT Hand2:Tcf3a
  heterodimer is inferred, not shown, in zebrafish; I did not add a heterodimerization NEW row.
- pdgfra is a Hand2 effector; a putative Hand2-binding enhancer region is needed for cardiac pdgfra
  expression [source: PMID:39658721 "Altogether, these data suggest that the activity of this zebrafish pdgfra enhancer in cardiac cells is modulated by Hand2, possibly through direct binding."]. No direct
  DNA-binding assay on zebrafish Hand2 was found.
- Overexpression raises cardiomyocyte number via multimeric complexes, independent of DNA binding
  [source: PMID:25038045 "Our evidence indicates that these increases are dependent on the interactions of Hand2 in multimeric complexes and are independent of direct DNA binding by Hand2."].

## Heart

- hands off (han) is hand2; mutants make too few myocardial precursors, and the cardiogenic LPM
  undergoes aberrant morphogenesis [source: PMID:10821756 "hands off mutant embryos have defects in myocardial development from an early stage"].
- Cardiac fusion requires Hand2, acting non-autonomously by limiting Fn1 [source: PMID:20724450 "The bHLH transcription factor Hand2 is essential for cardiac fusion"].
- Myocardial epithelial polarity [source: PMID:15786591 "We find that the few myocardial precursors that are present in hand2 mutants do not polarize."].
- Heart field: [source: PMID:17681136 "demonstrate that hand2 potentiates cardiac differentiation within this region"].
- Pbx genetic interaction [PMID:19607825; PMID:30355621].
- Proepicardium absent in mutants but possibly secondary [source: PMID:20413782 "it is possible that the observed absence of PE formation is secondary to the myocardial defects"].

## Pharyngeal arches / jaw

- Edn1 effector; hand2 specifies ventral cartilage of lower jaw [source: PMID:12588851 "hand2 specifies ventral pharyngeal cartilage of the lower jaw"].
- Represses intermediate (joint) and dorsal identities: [source: PMID:20573696 "The ventrally expressed gene hand2 patterns ventral identity, in part by repressing dlx3b/4b/5a."] and [source: PMID:20573696 "Hence, we infer that joint cell identity is established by Edn1 signaling, is repressed by hand2 , and requires dlx3b/4b/5a function."]. nkx3.2 and trps1 joint expression expands in hand2 mutants.
- No joint-regulation row (e.g. GO:1902763 negative regulation of embryonic skeletal joint development)
  is proposed for hand2, although joint markers expand in its mutants. The expansion is part of a
  ventral-to-intermediate identity transformation [source: PMID:20573696 "Our expression data suggest that ventral arch cells lose their ventral identities and acquire intermediate identities in hand2 -null mutants."],
  and joint markers follow the intermediate domain, so the
  joint phenotype is a consequence of domain identity, which GO:0048703 embryonic viscerocranium
  morphogenesis and the Edn1/ventral-patterning text already capture. barx1 is different and does get
  GO:1902763: its loss and gain change joint number within each segment (ectopic joints at the expense of
  cartilage, joints removed by overexpression), i.e. the cartilage-versus-joint choice itself. ZFIN
  annotated PMID:20573696 only to GO:0048703 for hand2.
- Negative regulation of early arch outgrowth counterbalancing Edn1-driven proliferation [PMID:23826316].
  Not annotated in GOA; recorded as a possible curation gap, not proposed NEW (the effect is on size and a
  cell movement, and the term choice is unclear).

## Other lateral-mesoderm and neural-crest roles (non-core)

- Pectoral fin: [source: PMID:10821756 "A similar array of defects is observed in the differentiation of the pectoral fin mesenchyme"].
- Sympathetic neurons: [source: PMID:17008447 "These results demonstrate in vivo an essential and selective function of hand2 for the noradrenergic differentiation of sympathetic neurons"].
- Thyroid, non-autonomous [source: PMID:17611226 "Grafting experiments show that han is required in surrounding tissue, and not in a cell-autonomous manner, for thyroid development."].
- Gut looping [source: PMID:20627079 "However, gut looping is randomized in oep and sur mutants, but fails to occur in hand2 mutants."].
- ENS: [source: PMID:18436202 "We also show the zebrafish hand2 is required for the normal development of the intestinal smooth muscle and the ENS."]; crispants [PMID:40184909].
- Kidney/vein: [source: PMID:27805568 "The IM is expanded in zebrafish hand2 mutants and is diminished when hand2 is overexpressed."]; [source: PMID:27805568 "Importantly, our work provides the first evidence that hand2 restricts the size of the kidney and promotes vein development."]. Podocytes [PMID:36359386];
  tubules [PMID:39240899].

## Decisions in brief

- All five IBA rows kept (accepted); tree not readable here.
- heart contraction (PMID:17637246): UNDECIDED; abstract reports heart rate and shortening fraction were
  measured but states results only as malformation.
- NEW: GO:0060841 venous blood vessel development and GO:0035565 regulation of pronephros size, both
  IMP from PMID:27805568 (hans6 mutant loss of function plus gain of function), absent from GOA.

## Could not verify

- Full text of the abstract-only papers (PMID:10821756, 12588851, 15786591, 17008447, 17611226,
  17637246, 17681136, 27077543, 20724450); deferred to ZFIN curators on assay details.
- PANTHER tree for the IBA rows.

## Second review fixes (2026-12-13)

- NEW GO:0060841 venous blood vessel development and NEW GO:0035565 regulation of pronephros size
  (PMID:27805568): added a comparator check to each reason, verified by paging all QuickGO annotations
  to each term id. GO:0060841 (451 rows): zebrafish nr2f2, nr2f1b and meis1b and human FOXF1 carry it by
  IMP. GO:0035565 (93 rows): human HNF1B IMP and Xenopus lhx1/pax8 IGI (PMID:15355349) and Xicl IMP
  (PMID:20539739); no zebrafish gene.
- Added an explanation (Pharyngeal arches section) of why hand2 gets no joint-regulation row although joint
  markers expand in hand2 mutants: a ventral-to-intermediate identity transformation, unlike barx1's
  within-segment cartilage-versus-joint phenotype, which is why barx1 gets GO:1902763.
