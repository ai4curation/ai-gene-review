# TGFB3 notes

No deep-research provider available (no API keys). Notes from UniProt P10600, the cached
publications in `publications/`, and PubMed. LIGANDS_IN_SIGNALING batch 8; mirrors the
TGFB1 (P01137) review.

## PubMed / tool queries run
- Read all 24 cached `publications/PMID_*.md` entries cited in the GOA stub (all abstract-only;
  `full_text_available: false`).
- Checked UniProt P10600 (TGFB3-uniprot.txt), TGFBR3 UniProt (for the betaglycan carve-out),
  and PMID:23826237 (TGFR-3/betaglycan ligand presentation).
- No new PubMed MCP searches were needed: every PMID in the GOA table was already cached.

## Identity / localization
- Transforming growth factor beta-3. Synthesized as a 412-aa proprotein with a signal peptide
  (1-23), cleaved in the Golgi into the Latency-associated peptide (LAP, 24-300) and the mature
  TGF-beta-3 chain (301-412), which remain non-covalently linked as the latent complex
  [source: file:human/TGFB3/TGFB3-uniprot.txt "precursor proprotein is cleaved in the Golgi apparatus to form Transforming growth factor beta-3 (TGF-beta-3) and Latency-associated peptide (LAP) chains, which remain non-covalently linked, rendering TGF-beta-3 inactive"].
- Secreted; LAP is "Secreted, extracellular space, extracellular matrix", mature TGF-beta-3 is
  "Secreted". Stored latent in the ECM, tethered via LTBP1 and LRRC32/GARP; released by integrins
  binding the LAP cell-attachment site (261-263).
- Mature dimer: disulfide-linked homodimer [source: file:human/TGFB3/TGFB3-uniprot.txt "Transforming growth factor beta-3: Homodimer; disulfide-linked (PubMed:8819159)"] (UniProt);
  cystine-knot cytokine fold (PDB 1TGJ, 8VSB, etc.).
- Localization conclusion: secreted cytokine, extracellular region/matrix core location; transient
  cell-surface pool at receptor engagement (plasma membrane) is non-core; platelet alpha-granule
  lumen and ECM are specific non-core storage pools.

## Function
- [source: file:human/TGFB3/TGFB3-uniprot.txt "Multifunctional protein that regulates embryogenesis and cell differentiation and is required in various processes such as secondary palate development"] (UniProt).
- Core molecular function is that of a secreted cytokine/growth factor: the active dimer binds the
  high-affinity type II receptor (TGFBR2) and recruits the type I receptor (TGFBR1/ALK5) to assemble
  the signaling heterotetramer and activate SMAD signaling
  [source: file:human/TGFB3/TGFB3-uniprot.txt "Once activated following release of LAP, TGF-beta-3 acts by binding to TGF-beta receptors (TGFBR1 and TGFBR2), which transduce signal"] (UniProt).
- Receptor-assembly structural work is largely done on TGF-beta3 itself: the TβR2 ectodomain-TGF-beta3
  crystal [source: PMID:11850637 "TGF-beta initiates receptor assembly by binding with high affinity to the type II receptor"]
  and the full type I + type II complex [source: PMID:18243111 "we report the crystal structure of TGF-beta3 in complex with the extracellular domains of both pairs of receptors"] [source: PMID:18243111 "TGF-beta complexes assemble cooperatively through recruitment of the low-affinity (type I) receptor by the ligand-bound high-affinity (type II) pair"].
  The two TβRI:TβRII heterodimers bind and signal autonomously [PMID:21423151].

## Receptors and the ligand-activity decision (decision 4 + co-receptor carve-out)
- Signaling receptors: TGFBR2 (P37173, type II Ser/Thr kinase) and TGFBR1/ALK5 (P36897, type I). Per
  LIGANDS_IN_SIGNALING decision 4, the receptor-specific binding MF terms (GO:0005160, GO:0005114,
  GO:0034713) and the bare GO:0005515 rows whose partner IS TGFBR1/TGFBR2 are MODIFYed to
  GO:0048018 receptor ligand activity; the specific child GO:0005125 cytokine activity is the core.
- Co-receptor carve-out (proposed, pending sign-off): GO:0034714 type III TGF-beta receptor
  (betaglycan/TGFBR3) binding rows are KEEP_AS_NON_CORE. Betaglycan is a co-receptor that presents
  ligand to TGFBR2 and lacks a signaling domain, so TGFB3 binding does not change a receptor's
  activity in the GO:0048018 sense. [source: PMID:23826237 "Many TGF-β family members bind to TGFR-3 first, and this interaction subsequently facilitates the formation of a ternary signaling complex between the growth factor and the receptors TGFR-1 and TGFR-2"];
  [source: file:human/TGFBR3/TGFBR3-uniprot.txt "Interacts with TGFB1, BMP2, BMP5, BMP7 or GDF5 and inhibin A via the ligand binding domains (PubMed:18184661)"].
- Endoglin (ENG, P17813) is another accessory/co-receptor that binds TGF-beta1 and -beta3 but only
  via the type II receptor and "cannot bind ligands on its own" [PMID:9872992]. The two ENG rows are
  bare GO:0005515 (no specific endoglin-binding term), so they are REMOVE under the protein-binding
  policy, not the GO:0034714 carve-out.
- Non-receptor binding partners: LTBP1 (Q14766), LTBP3 (Q9NS15) latency/storage proteins
  [source: PMID:10930463 "LTBP-1 and LTBP-3 bound efficiently all TGF-beta isoforms"]; ASPN/asporin (Q99MQ4),
  an ECM inhibitor that blocks TGF-beta binding to TGFBR2 [PMID:17827158]. All bare GO:0005515 ->
  REMOVE (informative binding captured by receptor-ligand activity and the latency partners).

## Pleiotropy / development (non-core downstream outputs)
- Palatogenesis is the signature TGFB3 role: secondary palate development (GO:0062009), face
  morphogenesis / clefting [source: PMID:12651933 "cleft palate only"] (showed association with TGFB3). These
  are developmental outputs of receptor/SMAD signaling -> KEEP_AS_NON_CORE (per batch note:
  developmental rows are non-core, not REMOVE).
- Other non-core process rows: proliferation control (bidirectional; leiomyoma vs myometrium SMC
  [PMID:11158066]), EMT and junction/secretion changes in ovarian cancer [PMID:18505915], heart
  development/EMT via ALK5 [PMID:18718461], endometrial/progesterone regulation and menstrual
  breakdown [PMID:18039789], hypoxia regulation of placental endoglin [PMID:18156205], odontogenesis
  [PMID:18078367], salivary gland [PMID:18080134], collagen biosynthesis, apoptosis, mammary/lung
  development (ISS from TGFB1 P17125).
- Disease: ARVD1 (arrhythmogenic right-ventricular dysplasia 1) and Loeys-Dietz syndrome 5 (LDS5,
  C409Y hypomorph, impaired TGF-beta signaling) — supports the heart-development and
  Loeys-Dietz-like pleiotropy framing, all downstream of the core cytokine activity.

## NOT annotation
- GO:1905005 (regulation of EMT involved in endocardial cushion formation), ISS from TGFB1/P17125,
  negated. Endocardial cushion EMT is the TGFB2-dependent step in mouse; TGFB3 does not substitute.
  ACCEPT the negation.

## Isoforms
- P10600-1 (displayed, 412 aa) and P10600-2 (VSP_056285, missing 310-412, i.e. lacks most of the
  mature cytokine chain). Annotations are on the proprotein; no isoform-specific functional split
  asserted in the review.
