# GRB2 (human, P62993) curation notes

## Identity and domain architecture

- 217-aa, ~25 kDa, non-catalytic adaptor: N-SH3 - SH2 - C-SH3; GRB2/sem-5/DRK family
  [source: file:human/GRB2/GRB2-uniprot.txt "Non-enzymatic adapter protein that plays a pivotal role in precisely regulated signaling cascades from cell surface receptors to cellular responses"].
- Isoform 2 (GRB3-3) lacks part of the SH2 domain, does not bind phosphorylated EGFR and acts as a dominant negative (UniProt isoform 2 FUNCTION).

## Core molecular functions (with provenance)

1. **SH2 phosphotyrosine recognition (GO:0001784).**
   - EGFR: [source: PMID:7518560 "Grb2 binds directly to the EGFR at Y-1068, to a lesser extent at Y-1086, and indirectly at Y-1173"].
   - IRS-1 / Shc: [source: PMID:8491186 "mediated by the binding of the SH2 domain of GRB2 to phosphotyrosines on both IRS-1 and Shc"]; IRS-1 pY895 [source: PMID:7504175 "the SH2 domain in GRB2 and the amino-terminal SH2 domain in SHPTP2 (Syp) specifically bind to Tyr(P)-895 and Tyr(P)-1172, respectively"].
   - BCR pY177 [source: PMID:8112292 "the Grb2 SH2 domain bound Bcr-Abl through recognition of a tyrosine phosphorylation site within the amino-terminal bcr-encoded sequence"].
   - FAK pY925 [source: PMID:7597091 "tyrosine-phosphorylated pp125FAK directly interacts with the SH2 domain of Grb2"]; SHP2 pY584 [source: PMID:8959326 "mutation of tyrosine 584, but not tyrosine 546, to phenylalanine totally abolished the binding of Grb2 to SHP-2"].
   - Specificity pY-x-N [source: PMID:8663178 "the SH2 domain of the adapter protein Grb2 predominantly selected beads with the sequence Y*ENDP"].
2. **SOS adaptor (GO:0005091).** [source: PMID:8386805 "Cellular Grb2 appears to form a complex with a guanine-nucleotide-exchange factor for Ras, which binds to the ligand-activated EGF receptor, allowing the tyrosine kinase to modulate Ras activity"]; simultaneous SH2/SH3 occupancy [source: PMID:7527391 "Saturation of the SH2 domain of Grb2 with the EGFR phosphopeptide was found not to affect its subsequent binding to the Sos peptide"].
3. **RTK adaptor bridging other effectors (GO:0005068).** PI3K-C2beta [source: PMID:11533253 "Using immobilized, phosphorylated EGF receptor, recombinant PI3K-C2beta was only purified in the presence of Grb2"]; Cbl [source: PMID:23799367 "The ubiquitination threshold is mechanistically determined by the cooperative recruitment of the E3 ligase Cbl, in complex with Grb2, to the EGFR"]; HPK1 [source: PMID:9346925 "induced recruitment of the Grb2.HPK1 complex to the autophosphorylated EGF receptor and to the Shc docking protein"]; Tom1L1 [source: PMID:19798056 "resulting in transient interaction of Tom1L1 with the activated EGFR bridged by Grb2 and Shc"].
4. **Immune signalosome adaptor (GO:0030674; TCR signalling).** [source: PMID:25870599 "Our data demonstrate that the ability of GRB2 to facilitate protein clusters is equally important in regulating TCR-mediated functions as its capacity to recruit effector proteins"]; THEMIS/SHP1 [source: PMID:25535246 "SHP1 and THEMIS engage with the N-SH3 and C-SH3 domains of GRB2, respectively, a configuration that allows GRB2-SH2 to recruit the complex onto LAT"].
5. **SH3 proline-rich recognition (GO:0070064).** GAREM1 [source: PMID:19509291 "the proline-rich motifs of GAREM are recognized by the N- and C-terminal SH3 domains of Grb2"]; Spry2 [source: PMID:16893902 "This PXXPXR motif binds directly to the N-terminal Src homology domain 3 of Grb2"]; Dab2 [source: PMID:9569023 "These data indicate that Dab2 binds to the SH3 domains of Grb2 via its C-terminal proline-rich sequences"].

## Other biology (non-core)

- Homodimer; dimeric GRB2 restrains basal FGFR2 [source: PMID:22726438 "Dimeric Grb2 binds to the C termini of two FGFR2 molecules"]; GAB1 binds GRB2 dimer [source: PMID:22536782 "whereas Grb2 exists in a monomer-dimer equilibrium"].
- Nuclear GRB2 in miRNA biogenesis [source: PMID:37328606 "The N-terminal SH3 domain of GRB2 is recruited to the PAZ domain of AGO2 forming a ternary complex containing GRB2, AGO2 and DICER1"].
- Autophagy/BECN1 association [source: PMID:38182563 "GRB2 co-immunoprecipitated with BECN1 in several breast cancer cell lines"].
- NK cytotoxicity via DAP10 [source: PMID:16582911 "For full calcium release and cytotoxicity to occur, both Grb2-Vav1 and p85 had to bind to DAP10"].
- EGFR endocytosis [source: PMID:14985334 "Thus, CALM is the second protein besides Grb2 that appears to play a specific role in EGFR endocytosis"].

## Curation decisions and rationale

### GO:0005515 protein binding (564 rows; 162 papers; 207 partners)

Partners were resolved via UniProt REST. Decision was made per (paper, partner) after reading
each cached abstract (full text where needed):

- **High-throughput studies** (HuRI, HI-II-14, BioPlex 2/3, cell maps, MAPK Y2H, liver Y2H,
  ND network, SRM GRB2 dynamics PMID:21706016, PATS SH3 peptide arrays PMID:17474147, etc.)
  -> REMOVE. No binding mode or GRB2 activity is resolved per pair. Reason text notes when the
  partner is a known phosphotyrosine or SH3 partner and where the informative MF is captured.
- **Small-scale, phosphotyrosine/SH2-dependent** (EGFR, Shc, IRS-1, LAT, LAT2, LAX, BLNK,
  Kit, Axl, EphB1, SHP2, FAK, BCR, PTPalpha, PLD2, G6f, FCRL6, magicin pY64, TSPAN2 pY124)
  -> MODIFY to GO:0001784 phosphotyrosine residue binding.
- **Small-scale, SH3/proline-rich motif mapped** (GAREM1, Spry2, Dab2, GAB1 RXXK, HD-PTP,
  srGAP3, REPS2, ADAM15, 5-LO, WASP, HCV NS5A, p66Shc CH2 PPLP, Sos peptides in NMR/ITC)
  -> MODIFY to GO:0070064 proline-rich region binding. GO:0017124 SH3 domain binding is the
  reverse direction (it describes the ligand, not GRB2) and is not used. (The mouse Grb2
  review REMOVEd its SH3-ligand rows; here, where the motif is mapped, the informative MF is
  proposed instead. GO:0070064 is used for other SH3 proteins in human GOA, e.g. ABL1, BAIAP2, ITSN1.)
- **SOS with adaptor evidence** (Grb2-Sos bridging to phosphopeptides/receptors, Ras coupling)
  -> MODIFY to GO:0005091.
- **GRB2 bridging an effector to an activated RTK** (PI3K-C2beta, Gab2, Tom1L1, Cbl, HPK1,
  EGFR-Cbl mediator) -> MODIFY to GO:0005068.
- **GRB2 bridging in LAT signalosome** (THEMIS, SHP1; PTP1B-IRS-1 complex) -> MODIFY to GO:0030674.
- Everything else (co-IP without mapping, GRB2 as comparator in papers about Nck/Grap/Gads,
  abstracts not describing the GRB2 measurement) -> REMOVE with the standard caveat that removal
  does not mean the interaction is false.
- Special cases: PMID:9175774 (Shc peptide binds GRB2 SH2 *regardless* of phosphorylation) ->
  REMOVE rather than GO:0001784; PMID:16696976 (GRB2 N-SH3 inactive on dynamin endocytosis) -> REMOVE;
  PMID:9788432 WITH/FROM is MAP4K5/KHS, which the abstract says binds exclusively Crk proteins -> REMOVE;
  PMID:21725282 WITH/FROM is PTPRT but abstract concerns RPTPalpha -> REMOVE (noted).

### Other notable calls

- GO:0045953 negative regulation of NK cell mediated cytotoxicity (IDA PMID:25870599) -> REMOVE:
  the full text (cached) is about CD4+ T cells and contains no NK or cytotoxicity data; GRB2 is a
  positive requirement in NKG2D-DAP10 cytotoxicity (PMID:16582911).
- GO:0017124 SH3 domain binding (IDA PMID:19509291) -> MODIFY to GO:0070064 (direction reversed).
- GO:0042802 identical protein binding -> MODIFY to GO:0042803 homodimerization for PMID:22536782
  and PMID:22726438; over-annotated for the SILAC pulldown (PMID:12577067).
- GO:0008180 COP9 signalosome (IBA/IDA/IEA) -> MARK_AS_OVER_ANNOTATED, consistent with mouse Grb2.
- GO:0007165 signal transduction IBA -> MODIFY to GO:0043408 regulation of MAPK cascade, deliberately diverging from mouse Grb2 until the small-GTPase BP rework reaches that review.
- GO:0003723 RNA binding (HDA) and extracellular exosome (HDA) -> MARK_AS_OVER_ANNOTATED.
- NEW: GO:0050852 T cell receptor signaling pathway (PMID:25870599). Participation: GRB2 is the
  adaptor that cross-links pLAT to effectors. Comparator: LAT and LCP2/SLP-76 carry GO:0050852 in GOA.
- 305 Reactome cytosol TAS rows and 8 plasma membrane TAS rows -> ACCEPT (correct locations).

### 2026-12 small-GTPase BP rework

- GO:0007265 Ras protein signal transduction IEA/TAS -> MODIFY. The ARBA row rests on the conserved GRB2-SOS-Ras-MAPK module and now points to the accepted GO:0043408 regulation of MAPK cascade row; the TAS PMID:8253073 row captures Ash/GRB2 as an EGF/PDGF receptor adaptor and now points to both GO:0007173 epidermal growth factor receptor signaling pathway and GO:0048008 platelet-derived growth factor receptor signaling pathway. The existing actin-cytoskeleton row from the same paper now captures the contextual Rac/ruffle arm as GO:1900029 positive regulation of ruffle assembly.
- GO:0035022 positive regulation of Rac protein signal transduction IC -> KEEP_AS_NON_CORE. PMID:16475793 places GRB2 upstream of laminin/alpha-dystroglycan-induced Rac1 activation and PMID:12885773 connects the same DGC/Rac1/PAK1 branch to p46 JNK, but the accessible evidence does not directly perturb GRB2 and measure a concrete downstream JNK or actin output. SOS1 currently maps the same IC row to GO:0046330 and should be reconciled when SOS1 is revisited.
- `core_functions.directly_involved_in` now name EGFR, PDGFR or MAPK outputs rather than GO:0007265.

## Earlier independent review (PR #3319, Kit signaling module)

GRB2 was reviewed independently on main in PR #3319 while this review was in progress. When the MAPK_CASCADES branch was merged with main (2026-10-01), this review was kept as the canonical version because it re-types many bare protein-binding rows to informative terms where the earlier review removed them; its description and open questions were folded in where they added content. The earlier review's notes are preserved below for provenance (its deep-research file is in git history at commit 43395a519).

### GRB2 curation notes

UniProt: P62993 (GRB2_HUMAN), 217 aa, HGNC:4566. Family: GRB2/Sem-5/DRK.
Architecture: N-terminal SH3 – central SH2 – C-terminal SH3 (SH3-SH2-SH3).

#### Core biology (synthesis)

GRB2 is a small, non-catalytic cytoplasmic signaling adaptor. It contains no
enzymatic activity; its function is entirely interaction-based. The central SH2
domain recognizes phosphotyrosine motifs (preference ~pY-x-N-x) on activated
receptor tyrosine kinases and phosphorylated scaffolds; the two SH3 domains bind
proline-rich motifs (PxxP / RxxK) on downstream effectors, chiefly the Ras GEF
SOS1/SOS2.

Canonical pathway: ligand activates an RTK -> RTK autophosphorylates -> GRB2 SH2
docks on receptor pTyr (directly, or indirectly via phosphorylated SHC1) -> GRB2
SH3 domains recruit SOS -> SOS placed at the plasma membrane loads GTP onto Ras
-> RAF-MEK-ERK (MAPK) cascade.

Key primary evidence:
- GRB2 links RTKs to Ras signaling; SH2 binds tyrosine-phosphorylated EGFR/PDGFR
  [source: PMID:1322798 "GRB2 associates with tyrosine-phosphorylated epidermal growth factor receptors (EGFRs) and platelet-derived growth factor receptors (PDGFRs) via its SH2 domain"].
- GRB2 couples RTKs to a Ras guanine-nucleotide-exchange factor
  [source: PMID:8386805 "Cellular Grb2 appears to form a complex with a guanine-nucleotide-exchange factor for Ras, which binds to the ligand-activated EGF receptor, allowing the tyrosine kinase to modulate Ras activity."].
- Sos1 is a Ras GEF that binds GRB2 (UniProt RN[13], PMID:8493579).
- GRB2 (Ash/Grb-2) required for EGF/PDGF mitogenesis and actin/ruffle
  reorganization [source: PMID:8253073 "The antibody abolished both S phase entry and the reorganization of actin assembly to ruffle formation upon stimulation with epidermal growth factor (EGF) and platelet-derived growth factor (PDGF)."] [source: PMID:8253073 "Ash plays a critical role in the signaling of both pathways downstream from growth factor receptors to Ras and Rac"].

Adaptor/scaffold role beyond SOS-Ras:
- GRB2 nucleates LAT microclusters in TCR signaling; its SH3-ligand binding is
  required for cluster formation, controlling PLCg1 activation and cytokine output
  [source: PMID:25870599 "GRB2 regulates signaling downstream of adaptors and receptors by both recruiting effector proteins and regulating the formation of signaling complexes."] [source: PMID:25870599 "GRB2, and its ability to bind to SH3 domain ligands, is required for establishing LAT microclusters"].
- Binds proline-rich motifs of partners via its SH3 domains, e.g. GAREM
  [source: PMID:19509291 "the proline-rich motifs of GAREM are recognized by the N- and C-terminal SH3 domains of Grb2"].
- Binds tyrosine-phosphorylated IRS1 (insulin/Ras coupling)
  [source: PMID:8388384 "fusion protein of ASH was able to bind the fusion protein of tyrosine-phosphorylated IRS-1 fragments, suggesting that ASH is able to bind tyrosine-phosphorylated IRS-1 directly"].
- Binds activated EphB1 (ephrin receptor)
  [source: PMID:12925710 "activated EphB1 recruits the adaptor proteins Grb2 and p52Shc"].
- Homodimerizes (identical protein binding); dimeric GRB2 restrains basal FGFR2
  signaling [source: PMID:22536782 "Grb2 exists in a monomer-dimer equilibrium"] [source: PMID:22726438 "Dimeric Grb2 binds to the C termini of two FGFR2 molecules."].

Receptor endocytosis / signal termination:
- GRB2 is specifically required for clathrin-mediated EGFR endocytosis
  [source: PMID:14985334 "CALM is the second protein besides Grb2 that appears to play a specific role in EGFR endocytosis"]; it recruits CBL to activated EGFR (deep-research falcon, jiang2003 = internalization via CCPs).

Localization: predominantly cytosolic under basal conditions, translocating to
the cytoplasmic face of the plasma membrane on RTK activation; also detected at
endosomes during receptor trafficking, and nuclear GRB2 has been reported (miRNA
regulation, DNA-damage foci) "Regulation of microRNA expression by the adaptor protein GRB2." (PMID:37328606) (title) (PMID:21179510 nuclear/cytoplasmic HD-PTP colocalization).

Immune / other pleiotropic roles (non-core, downstream):
- NKG2D-DAP10 NK cytotoxicity requires a DAP10-bound Grb2-Vav1 intermediate
  [source: PMID:16582911 "binding of an intermediate consisting of the DAP10 binding partner Grb2 and the effector molecule Vav1 (Grb2-Vav1) to DAP10 was sufficient to initiate tyrosine-phosphorylation events"].
- Node in a p21/ROS senescence signaling loop
  [source: PMID:20160708 "GADD45-MAPK14(p38MAPK)-GRB2-TGFBR2-TGFbeta"] -- treated as
  peripheral/indirect (GRB2 does not itself carry out ROS metabolism or the DNA
  damage response).

#### Curation decisions

- 564 x GO:0005515 protein binding (all IPI): REMOVE per CLAUDE.md policy. Generic
  protein binding is uninformative about GRB2's molecular function; removal does
  not dispute that the reported interactions occur. GRB2's actual adaptor function
  is captured by the specific MF terms (GO:0001784, GO:0005068, GO:0005091,
  GO:0030674, GO:0005154, GO:0043560, GO:0046875, GO:0019901, etc.).
- 307 x GO:0005829 cytosol (TAS Reactome + IDA/IEA): ACCEPT. Cytosol is a correct
  and well-supported basal location for this soluble adaptor; the large number of
  Reactome TAS rows is redundant provenance for the same, correct assertion.
- GO:0008180 COP9 signalosome: the IBA and IEA rows assert family-wide membership
  of the CSN (a GPS1/COPS1-8 complex) for an SH2/SH3 adaptor, which is
  biologically implausible; REMOVE those as over-propagation. The IDA (PMID:22561606)
  cites the Tespa1 paper whose abstract concerns the TCR signalosome, not the COP9
  signalosome; full text not available -> UNDECIDED (defer to curator, flag term).
- GO:0003723 RNA binding (HDA, interactome capture): KEEP_AS_NON_CORE -- real
  high-throughput identification, some corroboration from nuclear miRNA-regulation
  work, but not a core adaptor function.
- Specific RTK/partner binding (EGFR, TRKA, ephrin, IRS, kinase, phosphatase):
  ACCEPT the canonical/informative ones; KEEP_AS_NON_CORE the narrower partners.
- Pleiotropic BP (T/B/NK immune activation, myelination, Schwann cell dev,
  actin organization, Rac signaling, DNA damage/ROS/senescence, IGF pathway):
  KEEP_AS_NON_CORE.

No NEW annotations proposed: core molecular functions (phosphotyrosine binding,
RTK/GEF adaptor activity, protein-macromolecule adaptor activity) and their
processes (Ras signal transduction, MAPK cascade regulation, EGFR pathway,
receptor internalization) are all already present in the existing set.

#### Provenance for existing_annotations references
Deep research: genes/human/GRB2/GRB2-deep-research-falcon.md (Wang 2024
Biomolecules review; Malagrino 2024; Nocka 2023 eLife BTK; Qiu 2024 PNAS).

## 2026-11-18 ORGANELLES Golgi batch 3 (Golgi apparatus rows)

- Rows: GO:0005794 IEA (GO_REF:0000044, SL-0132) and ISS (GO_REF:0000024, from mouse Q60631). Both changed KEEP_AS_NON_CORE -> UNDECIDED.
- The human UniProt Golgi item is ECO:0000250 by similarity to mouse Grb2; the mouse item is curated (ECO:0000269) from PMID:11571277 (QuickGO: mouse EXP row, assigned by UniProt). That paper (PrPC yeast two-hybrid interactors) is abstract-only in the cache, Europe PMC lists no PMC copy (subscription), and doi.org/jbc.org returned 403 on 2026-11-18. The abstract does not mention the Golgi.
- PMID:17276458 (full text in cache, PMC1861842), the source the earlier reason used, shows Grb2/PLD2 in the "perinuclear Golgi region" and "Golgi-like structures" after EGF, but no Golgi marker (GM130, giantin, TGN46 etc.) or brefeldin A test appears in the text: not the Golgi by the CABP2 standard.
- Unreadable donor plus unmarked human data -> UNDECIDED (CD247 line). Either reading is non-core: GRB2 acts at activated receptors at the plasma membrane and on endosomes. No sub-compartment row.

## 2026-11-23 ORGANELLES endosome batch 1

- Two GO:0005768 rows (IDA PMID:21179510; IEA SL-0101 tagged to the same paper), both KEEP_AS_NON_CORE, unchanged.
- The cited paper is a perturbed line (co-overexpression with EGFP-HD-PTP in HeLa, endosomes defined by the partner itself; see GRAP2 notes). It would not hold the row alone.
- Unperturbed line found and cached: [source: PMID:24259669 "Endogenous Grb2 was replaced in these cells by Grb2 fused to yellow fluorescent protein (YFP). After transient residence in the plasma membrane, Rhodamine-conjugated EGF (EGF-Rh) and Grb2-YFP were rapidly internalized and accumulated in endosomes."] (HeLa, low physiological EGF; abstract only, PMC3889400 not read). Earlier overexpression work from the same group (Jiang and Sorkin 2002, PMID:12006650; Sorkin et al. 2000, PMID:11084343) agrees but was not cached or cited.
- Recruited adaptor riding on internalised EGFR: non-core; no tethering (rule 7), no stage marker, so no sub-compartment row.

## 2026-12-20 · Laminin, Rac1 and the human GRB2 annotation

The GO:0035022 IC row is now UNDECIDED under the small-GTPase curator rule. Zhou et al. found that laminin binding changes how GRB2 binds syntrophin and increases Rac1 activation. Oak et al. recovered Rac1 with a syntrophin–GRB2–SOS1 complex from rabbit muscle and observed opposite responses of p46 and p54 JNK to laminin. These observations preserve the Rac1 connection. Whether GRB2 recruitment is required for the p46 JNK response in human muscle remains open, so this row has no proposed downstream replacement. [Zhou et al., 2006](https://pubmed.ncbi.nlm.nih.gov/16475793/) · [Oak et al., 2003](https://pubmed.ncbi.nlm.nih.gov/12885773/)

## 2026-12-26 · Signal complex assembly in the laminin response

The replacement for the GO:0035022 IC is **GO:0007172 signal complex assembly**. GRB2's binding site changes when syntrophin is phosphorylated. “The C-terminal SH3 domain of Grb2 (C-SH3) binds only to nonphosphorylated syntrophin, and phosphorylation causes the Grb2 SH2 domain to bind and prevents SH3 binding.” [PMID:16475793](https://pubmed.ncbi.nlm.nih.gov/16475793/)

Oak et al. place the adaptor in the complex that recruits the switch. “Here we have shown that laminin binding causes syntrophin to recruit Rac1 from the rabbit skeletal muscle.” “The dystrophin glycoprotein complex recruits Rac1 via syntrophin through a Grb2.Sos1 complex.” [PMID:12885773](https://pubmed.ncbi.nlm.nih.gov/12885773/)

The p46 JNK question remains open for GRB2 in human muscle. The comparison reported by Oak et al. varied laminin engagement. “c-Jun NH2-terminal kinase-p46 is phosphorylated and activated only when laminin is present, and the p54 isoform is activated when laminin is depleted or binding is inhibited with heparin.” [PMID:12885773](https://pubmed.ncbi.nlm.nih.gov/12885773/)

A separate experiment in the human T-cell receptor pathway supports the assembly function at LAT. “To address the role of GRB2 in receptor-mediated signaling, the expression of GRB2 was suppressed in human CD4+ T cells and its role downstream of the T cell receptor (TCR) was examined.” “Add back of wild-type GRB2, but not a novel N-terminal SH3 domain mutant, rescued LAT microcluster formation, calcium mobilization, and cytokine release, providing the first direct evidence that GRB2, and its ability to bind to SH3 domain ligands, is required for establishing LAT microclusters.” [PMID:25870599](https://pubmed.ncbi.nlm.nih.gov/25870599/)
