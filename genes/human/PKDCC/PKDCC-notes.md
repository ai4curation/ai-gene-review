# PKDCC (human, Q504Y2) review notes

Aliases: VLK (vertebrate lonesome kinase), SGK493, ADTK1, AW548124 (mouse).
Disease: rhizomelic limb shortening with dysmorphic features (RLSDF, MIM 618821, MONDO:0032935), autosomal recessive.

## 2026-12-25 de-novo review (co-review with the dismech entry for MONDO:0032935)

### Sources and depth

- `just fetch-gene human PKDCC`: 29 GOA rows, 3 of them IBA from PANTHER node PTN001981572.
- Deep research: the default provider (falcon) and the fallback (perplexity-lite) are not available in
  this environment (`Provider 'perplexity' not available. Available: asta, openscientist, claude_code`).
  Asta ran and wrote `PKDCC-deep-research-asta.md`; it is a snippet retrieval without synthesis and was
  used only as a recall list. No falcon or perplexity file was written.
- Own PubMed search: `PKDCC OR "vertebrate lonesome kinase" OR SGK493 OR Pkdcc OR ADTK1` returned 52
  records (2026-12-25). About a third are unrelated (vitamin D analogue "ADTK1", GWAS hit lists, ALK
  fusion case reports, livestock selection scans). The 23 relevant papers were cached.
- Full text read: PMID:25171405, 27591737, 35293576, 36920550, 36896672, 26270962, 38483448, 23559552,
  27209239, 25862977. Abstract only (no open full text in the cache): PMID:19097194, 19465597, 21553379,
  23792766, 31451763, 31845979, 34329392, 35080046, 30478137, 41264708.

### What the protein is

A secreted protein kinase with a preference for tyrosine.

- Signal-peptide dependent entry into the secretory pathway, N-glycosylated, protease-protected in
  detergent-free lysates, secreted into medium; secretion blocked by brefeldin A
  [source: PMID:25171405 "VLK was not degraded by PK alone, but was completely degraded with the addition of NP40 (Figure 2B), indicating that VLK localizes to a membrane protected subcellular compartment"]
  [source: PMID:25171405 "Progressive and quantitative accumulation of endogenous VLK was detected in the CM of HepG2 cells"].
- Purified enzyme is active, with a Lys166 ATP-site mutant as the dead control
  [source: PMID:25171405 "These data establish that purified VLK has intrinsic kinase activity with a preference for tyrosine, and can phosphorylate ERP29 on the same tyrosines shown to be phosphorylated in VLK-expressing cells and in vivo."].
  Specific activity is low
  [source: PMID:25171405 "The specific activity of VLK purified from the baculoviral system, ~0.2 nmol/min/mg, was 10–100 fold lower than activities typically observed for cytoplasmic tyrosine kinases."]
  and needs both divalent cations
  [source: PMID:25171405 "Kinase activity was optimal in the presence of a combination of Mg2+ and Ca2+, and was only weakly supported by Mn2+"].
- Serine/threonine activity: weak on peptides
  [source: PMID:25171405 "VLK phosphorylated peptides in which the tyrosine residue was replaced with serine (Speptide) or threonine (Tpeptide) with reduced efficiency"]
  and no change in cellular pSer/pThr
  [source: PMID:25171405 "No changes in threonine or serine phosphorylations in K4 cell lysates were seen following VLK overexpression"].
  The description of the product as a serine/threonine kinase
  [source: PMID:21553379 "Adtk1 encodes for a serine/threonine kinase"] predates the enzyme work and is not supported.
  UniProt's "May also have serine/threonine protein kinase activity" should stay a "may".
- Human platelets store it in alpha granules and release it on stimulation; released VLK phosphorylates
  co-released proteins using ATP from dense granules
  [source: PMID:25171405 "VLK is rapidly and quantitatively secreted from platelets in response to stimuli and can tyrosine phosphorylate coreleased proteins utilizing endogenous as well as exogenous ATP sources"].
- The Pro/Gly-rich N-terminal region is needed for activity towards substrates
  [source: PMID:25171405 "Deletion of this conserved PG rich region (VLKΔPG) also eliminates the phosphorylation of co-expressed substrates"].
- Kinase-dead VLK reaches the ER/Golgi lumen but is poorly secreted
  [source: PMID:25171405 "very little VLKKM is secreted into CM (Figure 4E), suggesting that VLK kinase activity is necessary for its secretion"].
  Consequence for interpreting variants and mutants: a catalytic defect also removes the protein from
  the extracellular space, so "luminal" and "extracellular" roles cannot be separated with catalytic mutants.

Substrates, by strength of evidence:

| Substrate | Evidence | Reference |
|---|---|---|
| ERP29 Tyr64/Tyr66 | purified enzyme on purified protein; site mutant | PMID:25171405 |
| MMP1 Tyr360 (hemopexin domain) | co-expression plus MS; peptide with purified enzyme | PMID:25171405 |
| MMP13, MMP14, MMP19, MMP27, laminin A1, FUT8, TNFSF10 | co-expression only | PMID:25171405 |
| Type I collagen, MIA3, MESD | tyrosine phosphopeptides in VLK-overexpressing fibroblasts (named in the Discussion as skeletal candidates) | PMID:25171405 |
| Osteopontin | phospho-OPN decreased in tibia of inducible knockout | PMID:35080046 (abstract) |
| RGMb | chick retinotectal system; phosphosite knock-in mouse | PMID:31451763 (abstract) |
| EphB2 ectodomain | mouse neurons, pain model | PMID:41264708 (abstract) |
| Smoothened extracellular domain | inferred from Tyr-to-Phe mutants under Vlk overexpression | PMID:31845979 (abstract) |

### Where it acts

- Secretory pathway lumen (ER and/or Golgi; the assays do not separate them)
  [source: PMID:25171405 "The abundant phosphorylation of ER resident proteins we find in VLK expressing cells indicates that VLK is either present and active in the ER or that it phosphorylates these proteins in the Golgi during cycling between these compartments."].
  Golgi enrichment was seen for overexpressed mouse Vlk
  [source: PMID:19465597 "Vlk is enriched in the Golgi apparatus and blocks VSVG transport from the Golgi to the plasma membrane"]
  and endogenous VLK in human trabecular meshwork cells is perinuclear
  [source: PMID:27591737 "VLK staining enrichment at the perinuclear and Golgi/endoplasmic reticulum regions"].
- Extracellular space, as a soluble protein
  [source: PMID:25171405 "Secreted VLK is found in the supernatant of HepG2 condition medium centrifuged at 100,000 xG, indicating that it is not associated with microvesicular or exosome particles"].
- Not cytoplasmic. The gene name ("protein kinase domain containing, cytoplasmic") is a historical
  misnomer; there is no GOA cytoplasm row, so nothing to correct in GOA.

### In vivo roles

Skeleton (the disease-relevant role):

- Three independent mouse knockouts: short limbs, cleft palate, sternal dysraphia, short intestine,
  neonatal death [source: PMID:19097194 "showed various morphological abnormalities at birth, including short limbs, cleft palate, sternal dysraphia, and shortened intestine"]
  [source: PMID:19465597 "Vlk(-/-) mice display neonatal lethality due to respiratory failure, with a suckling defect arising from a cleft palate"]
  [source: PMID:21553379 "Adtk1 null mutants are smaller and present short limbs due to decreased mineralization"].
- The cellular defect is a delay in chondrocyte maturation, not in forming cartilage
  [source: PMID:19097194 "In the long bones of the limbs, only the mineralized regions were shortened, and the cartilage length was normal"]
  [source: PMID:19097194 "Pkdcc was strongly expressed in the early FPCs, and FPC and HC formation was delayed in Pkdcc-/- mutants"]
  [source: PMID:23792766 "Whereas differentiation of limb mesenchymal progenitors into chondrocytes and the initial formation of the cartilage anlagen of the limb skeleton are not altered, Vlk and Gli3 are required for the temporally coordinated differentiation of periarticular into columnar and ultimately hypertrophic chondrocytes in long bones"].
- The requirement is in limb mesenchyme
  [source: PMID:35080046 "Deletion of Vlk with Prx1-Cre recapitulated the limb skeletal phenotype of the Vlk-/- mice"],
  and the adult conditional knockouts keep short limbs with less trabecular and cortical bone and heal
  fractures late.
- Human: biallelic truncating, splice and one missense variant (p.Leu262Arg)
  [source: PMID:30478137 "Biallelic gene disrupting variants in PKDCC in humans, just like in mice, cause dysmorphic features and rhizomelic shortening of limbs."]
  [source: PMID:36896672 "this study strengthens the link between biallelic inactivation of PKDCC and rhizomelic limb-shortening"].
  Further case reports cached: PMID:37592254, PMID:38860479 (prenatal, compound heterozygous),
  PMID:41726362 (siblings, splice acceptor c.640-2A>T). Variants are the dismech side's concern.
- A common enhancer variant (rs6740960) lowers PKDCC expression in human cranial chondrocytes and is
  associated with jaw shape and clefting risk
  [source: PMID:38483448 "Three independent CRISPR-Cas9 heterozygous enhancer deletion hESC lines show a 40–60% decrease in PKDCC expression for the enhancer deletion allele selectively in cranial chondrocytes."].

Other tissues (kept as non-core, or not annotated in human):

- Lung: [source: PMID:36920550 "Most of the homozygous mice died shortly after birth, most likely as a consequence of their lung abnormalities and consequent respiratory failure"] (mesenchyme-specific knockout).
- Platelets: [source: PMID:34329392 "the secretory pathway tyrosine kinase VLK is critical for stimulus-dependent platelet activation and thrombus formation"]. Mouse megakaryocyte knockout; no GOA row in human and none proposed, because the human evidence is storage and release, not a platelet function test.
- Liver: hepatocyte knockout gives perivascular fibrosis with age (PMID:35293576).
- Nervous system: RGMb phosphorylation and axon guidance (PMID:31451763); EphB2-NMDAR interaction and pain (PMID:41264708).

### Contested points and my verdicts

1. **"PKDCC is a component of Hedgehog signalling"** (stated in the clinical literature, e.g.
   [source: PMID:36896672 "PKDCC encodes a component of Hedgehog signalling required for normal chondrogenesis and skeletal development"]).
   The evidence is narrower. Vlk transcription is repressed by Hedgehog signalling and Vlk interacts
   genetically with Gli3 [source: PMID:23792766 "In the absence of Hh signalling, the expression of Vlk (vertebrate lonesome kinase, also called Pkdcc) is increased"];
   overexpressed Vlk promotes Smoothened degradation in cultured cells
   [source: PMID:31845979 "Vlk can induce lysosomal degradation of Smoothened, a crucial transmembrane signal transducer of the Hedgehog pathway, through the interaction with the extracellular domain of Smoothened (Smo-ECD)"],
   and the authors' own conclusion is hedged
   [source: PMID:31845979 "these results suggest that Vlk may function as a signaling regulator in extracellular space to modulate the Hedgehog pathway"].
   No in vivo measurement of Hedgehog output in Vlk-null growth plates was found. Verdict: hypothesis.
   No `GO:0045879` (negative regulation of smoothened signaling pathway) row is proposed; recorded as a
   knowledge gap and an experiment. PMID:36896672 also describes Smoothened as "an inhibitor of Notched",
   which is a slip for Patched and the wrong way round.
2. **Negative regulation of Golgi to plasma membrane protein transport (GO:0042997)**: overexpression
   with a model cargo only; marked over-annotated.
3. **Positive regulation of bone mineralization (GO:0030501)**: the short mineralised zone follows the
   chondrocyte delay; kept as non-core. Imuta 2009 full text was not available, so the mouse curator's
   reading is not overruled.
4. **Serine/threonine kinase activity**: not established (see above). No row in GOA; none proposed.
5. **Wnt/PCP** (Xenopus Pkdcc1/Pkdcc2, PMID:26270962; PKDCC1 in gastrulation, PMID:27209239): frog
   paralog and ortholog results from morpholino and overexpression; not transferred to human.
6. **The causal substrate for the skeletal phenotype is unknown.** This is the main knowledge gap.

### PANTHER family PTHR46448 and PAINT

- `just phylo human PKDCC`, `just paint-losses human PKDCC` (no IRD/IKR on the lineage),
  `just fetch-panther-paint PTHR46448`, `just phylo-family PTHR46448`.
- 34 leaves, root at Bilateria; three IBD assertions, all at PTN001981572 (Deuterostomia, 33 leaves):
  GO:0004715, GO:0005576, GO:0001501.
- The family alignment keeps the catalytic K/E/D/D in 32 of 34 leaves (`PKDCC-bioinformatics/RESULTS.md`),
  so kinase activity at that node is sound; secretion likewise.
- GO:0001501 is placed too deep. The release tables do not resolve the zebrafish seed
  ZFIN:ZDB-GENE-130530-599; UniProt maps it to pkdccb (A0A8M6Z1S2), an SF2 leaf, so the seeds bracket
  the vertebrate duplication PTN005305477. Its evidence is morpholino knockdown
  [source: PMID:23559552 "More severe pkdcc ATG morphants lacked all but a few fragments of the viscerocranial cartilages"].
  The family review asks for MOVE_IBD to PTN005305477. The human row is unaffected.
- Naming trap: Xenopus "Pkdcc2" is in the PKDCC group proper (SF3) and "Pkdcc1" in the paralog group
  (SF2); zebrafish pkdcca (vlk) is SF3 and pkdccb is SF2.

### GO-CAMs

`gocams/index.tsv` has no row for Q504Y2, PKDCC, or mouse Q5RJI4, and no cached `*-src.yaml` contains
either accession (checked 2026-12-25). There is nothing to review. No GO-CAM was created or edited.

### Module

No module created or changed. Existing modules were searched for PKDCC, VLK, secretory-pathway kinases
and FAM20; `modules/hedgehog_signaling.yaml` does not include PKDCC and, given point 1 above, it should
not be added on current evidence. PKDCC is a single enzyme with no established pathway partners or
complex, so there is no reusable mechanism to model yet. A "secretory pathway kinases" grouping
(PKDCC, FAM20A/B/C, FAM198, FJX1, POMK) would be a protein class, not a mechanism.

### OpenScientist

Not run. The open questions (which substrate mediates the chondrocyte phenotype; whether Hedgehog output
changes in vivo) need wet-lab data and are not computable hypotheses about molecular function, which is
established by direct assay.

### Bioinformatics

`PKDCC-bioinformatics/`: `feature_map.py` (UniProt features, hydropathy, sequons, AlphaFold pLDDT,
active-site geometry, predicted disulfides, PDB coverage), `family_conservation.py` (catalytic columns
across PTHR46448), `seed_placement.py` (zebrafish PAINT seed), `make_results.py` (renders RESULTS.md).
No experimental structure exists; AlphaFold AF-Q504Y2-F1 covers 1-493 with a confident kinase core
(128-399, 407-492) and a low-confidence Pro/Gly-rich N-terminal region apart from a helix at 52-72.

### Agreement with the disease (dismech) session

See the dated entries below.

- 2026-12-25. Function brief sent to the dismech session before its pathograph arrived; the two were
  written independently and agree on: secreted/luminal location (name is a misnomer), tyrosine kinase as
  the molecular function, Hedgehog as hypothesis only, Golgi-export row as an overexpression artefact,
  mineralisation as a downstream readout, Ser/Thr activity as unestablished, lung/palate/gut as
  mouse-only so far.
- Changed here because of the pathograph: (1) added type I collagen, MIA3 and MESD as candidate
  substrates, which I had omitted
  [source: PMID:25171405 "The phosphorylation site in Type I collagen occurs 2 amino acids N-terminal to the C-propeptide maturation site (Kessler et al., 1996), pointing to a role for tyrosine phosphorylation in collagen maturation."];
  (2) added to the Hedgehog gap that the Smoothened result and the Vlk;Gli3 result predict opposite
  signs for a null
  [source: PMID:23792766 "these morphological alterations are reflected by delayed activation and lowered expression of Ihh, Pth1r and Col10a1 in long bone rudiments of double mutant limbs"].
- Asked of the dismech side: correct the attribution of PMID:19465597 (Kinoshita, not Imuta); give both
  bases for the Ser/Thr claim; do not locate the disease-relevant phosphorylation in the extracellular
  matrix (lumen versus extracellular is unresolved); tier the substrates by evidence; note the confident
  helix at 52-72 inside the Pro/Gly-rich region.
- Left different by agreement: dismech binds GO:0004713, this review keeps its child GO:0004715 as core
  (definitionally true, used by UniProt IDA and PAINT). Parent and child, not a conflict. Dismech uses
  GO:0003418 growth plate cartilage chondrocyte differentiation for the cellular node; this review keeps
  the annotated regulation term GO:0032332. GO:0048701 (cranial skeleton) is not added here because it is
  a descendant of GO:0001501, which the gene already carries.
- From the dismech session's red-team pass, verified in the full text: the VSVG export slowdown is
  kinase-independent
  [source: PMID:25171405 "this effect was seen equally with expression of wt VLK and VLKKM, the latter of which we have found to be inactive as a protein kinase"],
  now quoted on the GO:0042997 rows. Dismech also binds ER lumen (GO:0005788); no ER lumen row is added
  here because the protein is secreted, not retained, and no ER-specific assay exists (ORGANELLES rule 7).
  In PMID:38483448 reduced Pkdcc dosage elongates the mouse mandible, the opposite of patient
  micrognathia; this review cites that paper only for enhancer control of PKDCC in cranial chondrocytes.
