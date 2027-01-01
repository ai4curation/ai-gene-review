# SOS1 (human, Q07889) curation notes

## Identity and architecture

- Son of sevenless homolog 1, 1333 aa; PANTHER PTHR23113:SF168 (SON OF SEVENLESS HOMOLOG 1) in the PTHR23113 RasGEF family. Domains: N-terminal tandem histone fold (~1-198), DH (200-390), PH (444-548), REM / N-terminal Ras-GEF (597-741), CDC25-homology Ras-GEF (780-1019), C-terminal proline-rich tail (1020-1333) [file:human/SOS1/SOS1-uniprot.txt; file:human/SOS1/SOS1-deep-research-falcon.md].
- Paralog SOS2 (Q07890), reviewed in genes/human/SOS2 — term choices kept consistent (GO:0005085 for GEF, GO:0017124 for SH3-partner rows, REMOVE histone-fold heterodimerization IEA).
- GO:0005088 "Ras guanyl-nucleotide exchange factor activity" no longer resolves in the local GO build (merged into GO:0005085), so GO:0005085 is used for both Ras and Rac exchange.

## Molecular function

- Ras GEF: [source: PMID:8493579 "This hSos1 domain specifically stimulated guanine nucleotide exchange on mammalian Ras proteins in vitro."] [source: PMID:8493579 "Thus hSos1 is a guanine nucleotide exchange factor for Ras."]
- Mechanism (structure of H-Ras:Sos): [source: PMID:9690470 "the insertion into Ras of an alpha-helix from Sos results in the displacement of the Switch 1 region of Ras, opening up the nucleotide-binding site"].
- Allosteric Ras-GTP site (positive feedback): [source: PMID:12628188 "a highly conserved Ras binding site on SOS that is located distal to the active site and is specific for Ras.GTP"]; [source: PMID:15507210 "the DH-PH unit blocks the allosteric binding site for Ras and suppresses the activity of SOS"]; [source: PMID:18454158 "The activity of the SOS catalytic unit (SOS(cat)) is up to 500-fold higher when Ras is on membranes compared to rates in solution, because the allosteric Ras site anchors SOS(cat) to the membrane."]; [source: PMID:20133692 "the histone domain plays a dual role in occluding the allosteric site and in stabilizing the autoinhibitory conformation of the DH-PH unit"].
- Autoinhibition by N and C termini: [source: PMID:9447984 "both the amino and the carboxyl terminus domains of Sos are involved in the negative regulation of its catalytic activity"].
- Rac GEF (DH-PH; context dependent): [source: PMID:9438849 "the DH domain of Sos stimulated guanine nucleotide exchange on Rac but not Cdc42 in vitro and in vivo"]; [source: PMID:11777939 "Grb2 and E3b1 bind through their SH3 domains to the same binding site on Sos-1, thus determining the formation of either a Sos-1-Grb2 (S/G) or a Sos-1-E3b1-Eps8 (S/E/E8) complex, endowed with Ras- and Rac-specific GEF activities, respectively"]; [source: PMID:16520382 "p66shc, an adaptor protein that promotes oxidative stress, increases the rac1-specific GEF activity of sos1, resulting in rac1 activation"]. Deep research cautions that in vivo Rac catalysis is less secure than Ras exchange.
- SH3-ligand (proline-rich tail): [source: PMID:8493579 "This interaction was mediated by the carboxyl-terminal domain of hSos1 and the Src homology 3 (SH3) domains of GRB2."]; [source: PMID:19323566 "the Grb2-Sos1 interaction is mediated through the combinatorial binding of nSH3 and cSH3 domains of Grb2 to various sites containing PXpsiPXR motifs within Sos1"]; [source: PMID:14679214 "The proline-rich Sos peptide retrieved only SH3 domain containing proteins as specific binding partners."]. Other SH3 partners: NCK1/NCK2 [source: PMID:10206341 "We found that exclusively the third (C-terminal) SH3 domain of Nck has the ability to bind to Sos."], Tks5/SH3PXD2A [PMID:19464300], HCK, CRK, PLCG1, PIK3R1, PACSIN3, SNX9, nebulin, UBASH3A (screens).
- Multivalent condensate component with pLAT/GRB2 [source: PMID:27056844 "pLAT, Grb2, and Sos1 all colocalized within clusters, and clusters did not form if either Grb2 or Sos1 was omitted"].
- HD region binds CSN3/COPS3, regulating SOS1 stability [PMID:30631038].

## Location

- Cytosolic when inactive; recruited by GRB2 to activated RTKs at the cytoplasmic face of the plasma membrane [source: PMID:16520382 "The translocation of the grb2–sos1 complex from the cytosol to the membrane upon RTK activation allows the presentation of sos1 to ras"].

## Process

- Core: Ras protein signal transduction downstream of RTKs (EGFR, PDGFR, FGFR, KIT, FLT3, MET, ERBB2/4, insulin/IGF1R, TRK), and immunoreceptors (TCR/LAT, BCR/BLNK, FCERI) — all Reactome events place GRB2:SOS1 as the Ras exchanger.
- Rac signalling via EPS8/ABI1 tricomplex (non-canonical, secondary).
- Disease: Noonan syndrome 4 (gain of function; mutations cluster in autoinhibitory interfaces) [source: PMID:17143282 "SOS1 mutations cluster at codons encoding residues implicated in the maintenance of SOS1 in its autoinhibited form."], [source: PMID:17143285 "Noonan syndrome-associated SOS1 mutations are hypermorphs encoding products that enhance RAS and ERK activation."]; hereditary gingival fibromatosis 1 (C-terminal frameshift) [PMID:11868160].

## Curation decisions (summary)

- 56 GO:0005515 IPI rows: SH3-domain partners -> MODIFY to GO:0017124 SH3 domain binding (as for SOS2); HRAS allosteric-site papers -> MODIFY to GO:0031267 small GTPase binding; HRAS catalytic-site papers -> MODIFY to GO:0005085; EGFR, SHC1 (indirect via GRB2) and COPS3 -> REMOVE (uninformative; interaction not disputed).
- GO:0005096 GTPase activator activity (TAS, PMID:9790532) -> MODIFY to GO:0005085: the DH domain is a Rho-family GEF, not a GAP.
- GO:0046982 heterodimerization (histone-fold InterPro2GO) -> REMOVE (intramolecular tandem histone fold).
- GO:1905360 GTPase complex (IPI, SOS1:RAS) -> MARK_AS_OVER_ANNOTATED: the SOS1:RAS complex is a transient enzyme-substrate intermediate with nucleotide-free Ras, not a complex with GTPase activity.
- EXP GEF rows citing PMID:1371879, PMID:16483568 (a review), PMID:7731718 do not assay SOS1 in their abstracts; ACCEPT on the function (well established) and flag the references.
- PMID:23027131 (Wnt4/Ras) and PMID:9054499 (oncogenic Ras senescence) abstracts do not mention SOS1; experimental annotations not removed. Transcription regulation and both proliferation rows MARK_AS_OVER_ANNOTATED (downstream outcomes of Ras-ERK signalling; not removed).
- 126 Reactome cytosol TAS rows accepted (cytosolic pool; events are GRB2:SOS1 recruitment, Ras exchange, or signalosome events that carry SOS1 as a complex member).
- PMID:19593445 (known batch miscitation) does not occur in SOS1 GOA.

## 2026-12 small-GTPase BP branch rework

- GO has not obsoleted GO:0007264, GO:0007265, GO:0035022, or GO:0051057 yet; the changes in this
  review record the project-local option-C cleanup in
  `projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION.md` to stop keeping generic family-level
  small-GTPase BP branch terms as companions to GEF molecular functions.
- SOS1 keeps a direct `GO:0070374` positive regulation of ERK1 and ERK2 cascade row for the
  Ras-ERK arm, supported by Noonan syndrome gain-of-function evidence that SOS1 mutants enhance
  RAS and ERK activation. Rows to the family-level GO:0007264/GO:0007265/GO:0051057 buckets are
  marked over-annotated rather than modified by borrowing the Noonan paper; even IDA and TAS rows
  that support SOS1 at the Ras switch still stop at the family-level Ras bucket instead of naming
  the concrete downstream process.
- The laminin/dystroglycan `GO:0035022` row is modified to `GO:0046330` positive regulation of JNK
  cascade, because the original evidence places the Grb2-Sos1-Rac1 step upstream of PAK1, JNK and
  c-Jun phosphorylation. The context-dependent Rac/actin arm stays in the core-function prose
  without a separate actin or membrane-ruffle BP assertion in this row-rework batch.

## Earlier independent review (PR #3319, Kit signaling module)

SOS1 was reviewed independently on main in PR #3319 while this review was in progress. When the MAPK_CASCADES branch was merged with main (2026-10-01), this review was kept as the canonical version because it re-types many bare protein-binding rows to informative terms where the earlier review removed them; its description and open questions were folded in where they added content. The earlier review's notes are preserved below for provenance (its deep-research file is in git history at commit 43395a519).

### SOS1 (human, Q07889) curation notes

Journal for the GO annotation review of human SOS1 (Son of sevenless homolog 1),
HGNC:11187, gene ID 6654. Provenance for every assertion is given inline as
`[source: PMID:xxxx "verbatim supporting text"]` or from the UniProt record / deep-research file.

#### Identity and architecture

- UniProt Q07889, 1333 aa, ~152 kDa multidomain guanine-nucleotide exchange factor (GEF).
  Domain order N→C (UniProt features + deep research): tandem histone folds → Dbl-homology
  (DH) domain (aa 200-390) → pleckstrin-homology (PH) domain (aa 444-548) → N-terminal
  Ras-GEF/REM domain (aa 597-741) → Ras-GEF/CDC25 catalytic domain (aa 780-1019) →
  disordered proline-rich C-terminal tail (aa ~1019-1333).
  [file:human/SOS1/SOS1-deep-research-falcon.md; not found word for word: tandem histone folds → Dbl-homology (DH) domain → pleckstrin-homology (PH) domain → Ras exchanger motif (REM) → Cdc25 catalytic domain → proline-rich C-terminal tail]
- PANTHER family PTHR23113 (GUANINE NUCLEOTIDE EXCHANGE FACTOR), subfamily PTHR23113:SF168
  (SON OF SEVENLESS HOMOLOG 1). Human paralog is SOS2. (UniProt DR lines)

#### Core molecular function: RAS guanyl-nucleotide exchange factor (GO:0005085)

- The founding paper isolated hSos1 and showed its CDC25-related domain complements yeast
  CDC25 and stimulates nucleotide exchange on Ras.
  [source: PMID:8493579 "This hSos1 domain specifically stimulated guanine nucleotide exchange on mammalian Ras proteins in vitro"]
  and [source: PMID:8493579 "Thus hSos1 is a guanine nucleotide exchange factor for Ras."]
- GRB2 links receptor tyrosine kinases to SOS1: interaction is via the SOS1 C-terminus and
  the GRB2 SH3 domains.
  [source: PMID:8493579 "This interaction was mediated by the carboxyl-terminal domain of hSos1 and the Src homology 3 (SH3) domains of GRB2"]
- Mechanism: SOS1 does not synthesize/transfer GTP; the CDC25 helical hairpin engages Ras
  switch regions, disrupts nucleotide/Mg2+ binding, accelerates GDP release, and abundant
  cytosolic GTP then binds.
  [file:human/SOS1/SOS1-deep-research-falcon.md; not found word for word: Its CDC25 helical hairpin disrupts Ras switch-region/nucleotide–Mg²⁺ interactions, accelerates GDP/Mg²⁺ release, and stabilizes nucleotide-free Ras; abundant cellular GTP then binds passively.]
- Substrates are the three canonical RAS isoforms (H-, N-, K-RAS).
  [file:human/SOS1/SOS1-deep-research-falcon.md; not found word for word: SOS1 can activate the three principal vertebrate RAS isoforms—H-RAS, N-RAS and K-RAS]
- Two Ras sites: catalytic (CDC25) and an allosteric REM–CDC25 site that binds Ras-GTP and
  gives positive feedback. Confirmed by MD/structure work.
  [source: PMID:38188543 "SOS1 facilitates the exchange of GDP to GTP thereby leading to activation of KRAS"]
  and [source: PMID:38188543 "The binding of GDP/GTP to KRAS at the REM/allosteric site of SOS1 regulates the activation of KRAS at CDC25/catalytic site by facilitating its exchange."]
- SOS1:RAS forms a defined complex targetable by small molecules and nanobodies.
  [source: PMID:25695162 "the discovery of three fragment binding sites on the Ras:SOS complex"]
  [source: PMID:39043660 "inhibit or facilitate the formation of the SOS1•RAS complex and modulate the nucleotide exchange rate on this pivotal GTPase in vitro as well as RAS signalling in cellulo"]

Decision: GO:0005085 (all evidence codes: EXP/IDA/IBA/IEA/TAS) = ACCEPT, this is the core MF.
The IBA (PANTHER:PTN000560991) sits on the RasGEF/CDC25 clade and is well grounded;
Q07889 correctly appears in its own WITH/FROM (experimental grounding on the target).

#### GO:0005096 "GTPase activator activity" (TAS:ProtInc, PMID:9790532)

- GO:0005096 is the GAP term (stimulation of GTP hydrolysis). SOS1 is a GEF, not a GAP: it
  accelerates GDP release/nucleotide exchange, the opposite regulatory chemistry.
  This is a legacy ProtInc term-choice error.
  Decision: MODIFY → GO:0005085 guanyl-nucleotide exchange factor activity.

#### Pathway position (RTK → GRB2 → SOS1 → RAS-GTP → RAF → MEK → ERK)

- SOS1 acts downstream of activated RTKs via GRB2 to load RAS with GTP.
  [file:human/SOS1/SOS1-deep-research-falcon.md; not found word for word: activated receptor tyrosine kinase (RTK) → GRB2 → SOS1 → RAS-GTP → RAF → MEK → ERK]
- EGF/insulin regulate distinct GRB2-SOS pools controlling Ras activation.
  [source: PMID:8663461 "Insulin and epidermal growth factor (EGF) stimulate a rapid but transient increase in the amount of GTP bound to Ras"]
- Decision: GO:0007173 (EGFR signaling), GO:0007265 (Ras protein signal transduction),
  GO:0007264 (small GTPase mediated signal transduction), GO:0051057 (pos reg of small
  GTPase signaling) = ACCEPT (core process / correct MF-linked processes).
- GO:0007165 "signal transduction" (NAS) is too general; a more specific term is present in
  the set. Decision: MODIFY → GO:0007265.

#### RAC GEF / cytoskeletal role (secondary function)

- SOS1 DH-PH domain and an EPS8-ABI1(E3B1)-SOS1 complex link Ras signaling to Rac activation.
  Laminin/dystroglycan → Grb2-Sos1-Rac1-PAK1-JNK cascade.
  [source: PMID:16475793 "by way of Grb2-Sos1-Rac1-PAK1-JNK ultimately results in the phosphorylation of c-jun on Ser(65)"]
- p66Shc-Sos1 promotes Rac1 activation (PMID:16520382 title "Sos-mediated activation of rac1 by p66shc").
- The autonomous DH-domain Rho-GEF activity is contested; deep research flags it as
  context-dependent/less certain than the RAS-GEF assignment.
  [file:human/SOS1/SOS1-deep-research-falcon.md; not found word for word: whether its DH domain is an autonomous physiological RAC-GEF is contested and less certain]
- Decision: GO:0035022 (positive regulation of Rac protein signal transduction, IC) = ACCEPT
  as a genuine secondary function (RAC-directed exchange via DH-PH in complex).

#### Localization

- Inactive SOS1 is cytosolic; catalysis occurs at the cytoplasmic face of the plasma membrane
  where lipid-anchored RAS resides.
  [file:human/SOS1/SOS1-deep-research-falcon.md; not found word for word: SOS1 is primarily cytosolic when inactive but performs Ras exchange at the cytosolic face of the plasma membrane]
- Decision: GO:0005737 cytoplasm (IDA), GO:0005829 cytosol (IEA + many Reactome TAS),
  GO:0005886 plasma membrane (IBA is_active_in + Reactome TAS) = ACCEPT.
- Neuronal/synaptic locations (GO:0043025 neuronal cell body, GO:0014069 postsynaptic
  density, GO:0098978 glutamatergic synapse; all IEA from rat ortholog) = KEEP_AS_NON_CORE
  (tissue-specific, not the general site of action).

#### Molecular condensate scaffold (GO:0140693, IDA PMID:27056844)

- In reconstituted TCR signaling, pLAT-Grb2-Sos1 undergo phase separation into clusters that
  promote downstream signaling.
  [source: PMID:27056844 "Upon addition of Grb2 and Sos1, submicron-sized clusters formed within 1 minute and gradually grew in size"]
- Decision: ACCEPT (documented distinct MF; DisProt IDA).

#### Adaptor / SH3-domain binding

- SOS1 proline-rich tail binds GRB2 SH3 domains (recruitment adaptor role).
  GO:0017124 SH3 domain binding (IEA) = ACCEPT (informative, mechanistically central).
- GO:0005154 EGFR binding (IEA rat ortholog): SOS1 co-precipitates with EGFR (IntAct
  Q07889;P00533); KEEP_AS_NON_CORE (real but non-core; recruitment is chiefly GRB2-mediated).
- GO:0019901 protein kinase binding (IEA mouse): SOS1 associates with kinases and is
  phosphorylated by ERK/RSK; generic but not GO:0005515; KEEP_AS_NON_CORE.

#### GO:0005515 protein binding (many IPI rows)

- Per curation policy, generic `protein binding` (GO:0005515) carries no functional
  information. The functionally meaningful interactions are captured by specific terms:
  GRB2 (SH3 domain binding), EGFR (EGFR binding), RAS (GEF activity / GTPase complex).
- Decision: REMOVE all GO:0005515 rows as uninformative (removal does NOT assert the
  interactions are false; interactors include GRB2 P62993, HRAS P01112, EGFR P00533, NCK1
  P16333, CRK P46108, SHC1 P29353, PLCG1 P19174, PIK3R1 P27986, HCK P08631, etc.).
  Many are high-throughput interactome screens (PMID:28514442, 32296183, 33961781, 40205054,
  21988832, 34591642).

#### GO:0006357 regulation of transcription by RNA Pol II (IDA PMID:23027131)

- PMID:23027131 is "Wnt4 inhibits cell motility induced by oncogenic Ras" — a study of
  Ras/Wnt4/miR-24 in transformed cells, not of SOS1 acting on RNA Pol II.
  [source: PMID:23027131 "we identified Wnt4 as an early target of Ras oncogenic signaling"]
- SOS1 is a cytoplasmic RasGEF; it performs no step of RNA Pol II transcription. Any
  transcriptional effect is indirect (Ras→MAPK→transcription factors).
- Decision: MARK_AS_OVER_ANNOTATED (indirect downstream effect; fails the participation test).

#### GO:0046982 protein heterodimerization activity (IEA GO_REF:0000002, InterPro IPR009072)

- Mapped from the histone-fold InterPro signature. SOS1's histone folds are an intramolecular
  TANDEM pair (autoinhibitory regulatory module), not a heterodimerization interface with a
  partner protein. This InterPro2GO transfer is inappropriate for SOS1.
  "Structural analysis of autoinhibition in the Ras activator Son of sevenless" (PMID:15507210) (title)
- Decision: REMOVE (demonstrably wrong IEA mapping for this protein).

#### Downstream / pleiotropic processes (KEEP_AS_NON_CORE)

Real but context-specific or downstream of RAS activation, not SOS1's core function:
- GO:0008286 insulin receptor signaling; GO:0048009 IGF receptor signaling; GO:0048011 NTRK
  signaling; GO:0050853 BCR signaling; GO:0038095 FcεRI signaling; GO:0019221 cytokine
  signaling; GO:0007411 axon guidance; GO:0050900 leukocyte migration — SOS1 participates
  as the GRB2-recruited RasGEF node in each receptor pathway (Reactome/IEA). KEEP_AS_NON_CORE.
- GO:0042110 T cell activation (IDA PMID:7737275): CD28 binds GRB2/SOS.
  "T cell antigen CD28 binds to the GRB-2/SOS complex, regulators of p21ras" (PMID:7737275) KEEP_AS_NON_CORE.
- GO:0042127 regulation of cell population proliferation (IDA PMID:9054499 oncogenic-Ras
  senescence; NAS PMID:38188543): downstream Ras-MAPK output. KEEP_AS_NON_CORE.
- GO:0002931 response to ischemia; GO:0042552 myelination; GO:0014044 Schwann cell
  development; GO:0045742 positive regulation of EGFR signaling (all IEA rat/mouse ortholog):
  developmental/pleiotropic. KEEP_AS_NON_CORE.

#### GTPase complex (GO:1905360, part_of, IPI PMID:25695162 & PMID:39043660)

- SOS1 is a subunit of the RAS:SOS1 GTPase complex (ComplexPortal CPX-395/CPX-26660).
  [source: PMID:25695162 "the discovery of three fragment binding sites on the Ras:SOS complex"]
- Decision: ACCEPT.

#### Disease (context, not core GO function)

- Germline gain-of-function SOS1 variants cause Noonan syndrome 4 (NS4) and, via a truncating
  gain-of-function, hereditary gingival fibromatosis type 1 (GINGF1). (UniProt DISEASE;
  PMID:17143282, PMID:17143285, PMID:11868160). RASopathy phenotypes are disease consequences
  of dysregulated RAS-MAPK signaling, not separate molecular functions — handled via
  KEEP_AS_NON_CORE where a matching process term exists, otherwise noted here only.

#### Core functions (synthesis)

1. RAS guanyl-nucleotide exchange factor activity (GO:0005085) acting downstream of
   RTK/GRB2 in the Ras-ERK MAPK cascade (GO:0007265 / GO:0007173), at the plasma membrane.
2. RAC1 guanine-nucleotide exchange / positive regulation of Rac signaling (GO:0035022) via
   the DH-PH module in cytoskeletal/JNK signaling (secondary, context-dependent).
3. Adaptor / membrane-recruitment role: SH3-domain binding (GO:0017124) of GRB2, and
   molecular condensate scaffold activity (GO:0140693) in receptor signalosomes.
