# Curation Notes for Mouse `Atp5mg` (`UniProtKB:Q9CPQ8`)

## 1. Gene & Sequence Identity
- **Organism**: *Mus musculus* (`NCBITaxon:10090`)
- **Gene symbol**: `Atp5mg` (synonym `Atp5l`; `MGI:1351597`; Chromosome 9)
- **UniProtKB**: `Q9CPQ8` (`ATP5L_MOUSE`, reviewed Swiss-Prot, `PE 1`, sequence version 1, 103 aa; mature chain `2-103` after initiator `Met1` cleavage and `Ala2` N-acetylation)
- **PANTHER 19.0**: `PANTHER:PTHR12386:SF12` (*ATP SYNTHASE SUBUNIT G 2, MITOCHONDRIAL-RELATED*), leaf `PTN001391046`
- **Conserved Fo Subunit g Motifs (`RESULTS.md`)**:
  - Matrix amphipathic wedge helices `gH1` (`Pro25`) and `gH2` (`Pro43`), acetylated at `Lys11`, `Lys35`, and `Lys54` in mouse liver mitochondria ([PMID:23576753]).
  - Single tilted transmembrane helix `gH3` (`KD18 = 1.189` across `73-90`) conserving `Glu72`, `Glu82`, aromatic belt `Trp86`-`Phe87`, and the canonical `GxxxG` transmembrane dimerization motif `GEIIG` (`Gly90-Glu91-Ile92-Ile93-Gly94`).
  - Intermembrane-space C-terminal hook conserving `Lys95-Arg96` and `Gly100-Tyr101`.

## 2. Primary Literature & Proteomic Evidence
- **[PMID:10361692]** (Jeon, Kim & Baik 1999): Identified a full-length mouse mammary gland cDNA encoding F1Fo-ATP synthase subunit g sharing 86% amino-acid identity with bovine subunit g (`Q28852`), with high mRNA abundance in heart and uterus ("The clone was identified as a full-length cDNA encoding the F1F0-ATP synthase g subunit. Comparison of the deduced amino acid sequences of mouse ATP synthase g subunit with those of bovine species showed 86% identity.").
- **[PMID:12865426]** (Da Cruz et al. 2003): Organic-acid extraction and 2D-LC-MS/MS proteomic profiling of purified mouse liver mitochondrial inner membranes ("To achieve this goal we have used a novel approach combining the use of highly purified mouse liver mitochondrial inner membranes, extraction of membrane proteins with organic acid, and two-dimensional liquid chromatography coupled to tandem mass spectrometry.").
- **[PMID:14651853]** (Mootha et al. 2003) & **[PMID:18614015]** (Pagliarini et al. 2008, MitoCarta): Multi-tissue mouse mitochondrial mass-spectrometry compendia confirming mitochondrial localization across 14 mouse tissues ("Toward this goal, we performed mass spectrometry, GFP tagging, and machine learning to create a mitochondrial compendium of 1098 genes and their protein expression across 14 mouse tissues.").
- **[PMID:39935788]** (Chang et al. 2024/2025): Mouse skeletal muscle exercise multi-omics demonstrating increased `Atp5mg` protein expression and decreased lysine lactylation alongside `Mtatp8` and `Atp5po` in oxidative phosphorylation ("The lactylation levels of Mtatp8, Atp5mg, and Atp5po proteins in the exercise group were significantly decreased, while their protein levels were significantly increased."). Note: GO enrichment text in the abstract loosely says "Enrichment analysis showed that the lactylation of proteins Atp5mg, and Atp5po exhibited ATP hydrolysis activity", which reflects holoenzyme Complex V GO enrichment rather than intrinsic catalytic activity of subunit g.
- **[PMID:32900941]** (Spikes et al. 2020): High-resolution cryo-EM of mammalian dimeric Complex V showing subunit g `gH3` packing with subunit e and `bH2` in the peripheral membrane-bending wedge while proton translocation occurs exclusively via subunit a (`MT-ATP6`) half-channels and `c8`-ring `Glu58` carboxylates.

## 3. Source Defects & GOA Review Summary (23 Rows: 18 `ACCEPT`, 5 `REMOVE`)
1. **Erroneous `P-type proton-exporting transporter activity` (`GO:0008553`, `ISO` `PMID:10361692` from `UniProtKB:Q28852`) -> `REMOVE` (`MGI` `WRONG_TERM`)**:
   - Rotary mitochondrial F1Fo ATP synthase (EC 7.1.2.2) is mechanistically and evolutionarily unrelated to P-type H+-exporting ATPases (EC 7.1.2.1, catalytic Asp-phosphorylated plasma-membrane pumps of plants/fungi), subunit g is a non-catalytic/non-channel Fo wedge subunit, and `PMID:10361692` only sequenced mouse mammary cDNA.
2. **Erroneous `proton transmembrane transporter activity` (`GO:0015078`, `IEA` `InterPro:IPR006808`) & `proton transmembrane transport` (`GO:1902600`, `IEA` `GO_REF:0000120` `[GO:0008553, GO:0015078]`) -> `REMOVE`**:
   - Subunit g sits in the peripheral `b-e-g` wedge >25 A from the `MT-ATP6`/`c8` proton translocation half-channels and lacks proton-conducting carboxylate relays ([PMID:32900941]).
3. **Stale/erroneous `sperm principal piece` (`GO:0097228`, 2 `ISO` `GO_REF:0000119` rows from `UniProtKB:O75964` and `UniProtKB:Q7Z4Y8`) -> `REMOVE` (`GO_CENTRAL` `WRONG_TERM`)**:
   - Neither human donor (`O75964` or retrocopy `Q7Z4Y8`) currently carries `GO:0097228` in GOA, `Q7Z4Y8` is an unverified `G90R` retrocopy paralog rather than the true 1:1 ortholog, and mammalian sperm mitochondria are restricted exclusively to the flagellar midpiece mitochondrial sheath (`GO:0035686`), whereas the sperm principal piece (`GO:0097228`) lacks mitochondria and is enclosed by the glycolytic fibrous sheath.
4. **Mis-keyed `ISO` donor on `GO:0005739` (`GO_REF:0000119` `UniProtKB:Q7Z4Y8`) -> `ACCEPT` with `GO_CENTRAL` `WRONG_WITH_FROM` (`REPOINT` to `UniProtKB:O75964`)**:
   - Per term-level consistency, `GO:0005739` (`mitochondrion`) is genuinely true of mouse `Atp5mg` (proven by mouse MitoCarta/MIM proteomics `PMID:12865426`, `PMID:14651853`, `PMID:18614015`), so all 6 `GO:0005739` rows are `ACCEPT`, while `propagation_review` (`SOURCE_WEAK_OR_INFERRED`) and `source_defects` (`WRONG_WITH_FROM`) flag the erroneous `ISO` projection from human retrocopy `Q7Z4Y8` instead of true ortholog `O75964`.
5. **UniProt `CC:FUNCTION` Domain Typo (`file:mouse/Atp5mg/Atp5mg-uniprot.txt`)**:
   - Propagated from human `O75964`, `Q9CPQ8` `CC:FUNCTION` writes `"ATP synthase complex consist of a soluble F(1) head domain - the catalytic core - and a membrane F(1) domain - the membrane proton channel."` instead of `"a membrane F(0) domain"`; recorded as `UNIPROT` `WRONG_STATEMENT`.
