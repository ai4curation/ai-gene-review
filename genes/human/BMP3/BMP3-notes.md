# BMP3 (human, P12645) — curation notes

Part of LIGANDS_IN_SIGNALING batch 10 ("BMP/GDF ligands II", PANTHER PTHR11848).
Canonical worked example followed for review actions: `genes/human/TGFB1`.

## Summary of biology

BMP3 (bone morphogenetic protein 3, originally "osteogenin", gene synonym BMP3A) is a
secreted, disulfide-linked homodimeric member of the TGF-beta superfamily. It is a
**divergent, largely antagonistic BMP**: unlike the osteogenic BMPs, recombinant BMP3 is not
osteoinductive, and BMP3 is a **negative regulator of bone density** that antagonises
osteogenic BMP signalling. It signals as a ligand through the **activin type II receptor
ACVR2B (ActRIIB)**, activating a SMAD2-dependent (and SMAD-independent TAK1/JNK) branch rather
than the SMAD1/5/8 branch used by osteogenic BMPs.

## Key references and verbatim provenance

- Cloning / original family placement. [source: PMID:3201241 "Each of the three (BMP-1, BMP-2A, and BMP-3) appears to be independently capable of inducing the formation of cartilage in vivo. Two of the encoded proteins (BMP-2A and BMP-3) are new members of the TGF-beta supergene family"] (Wozney 1988). This is the source of the old TAS rows (skeletal system development,
  signaling receptor binding, cell-cell signaling); it is a cloning/classification paper, not a
  mechanistic receptor-binding study. (The in-vivo "cartilage formation" claim here was later
  overturned: recombinant BMP3 has no osteogenic activity — see Daluiski.)

- **Negative regulator of bone density / antagonist of osteogenic BMPs.** [source: PMID:11138004 "Here we show that BMP3 is an antagonist of osteogenic BMPs: BMP3 dorsalizes Xenopus laevis embryos, inhibits BMP2-mediated induction of Msx2 and blocks BMP2-mediated differentiation of osteoprogenitor cells into osteoblasts. These effects appear to be mediated through activin receptors. Finally, Bmp3(-/-) mice have twice as much trabecular bone as wild-type littermates, indicating that BMP3, the most abundant BMP in adult bone, is a negative determinant of bone density."] (Daluiski 2001). Also: "Recombinant BMP3 (rhBMP3) has no biological activity".
  This is the defining functional paper. Grounds: core role = negative regulation of ossification
  / bone density; the antagonism of BMP signalling (NEW GO:0030514); receptor route = activin
  receptors.

- **Inhibits osteogenic-BMP-induced ossification.** [source: PMID:15269709 "BMP-3, a negative regulator of bone formation, was shown to effectively inhibit orthotopic ossification induced by BMP-2, BMP-6, and BMP-7. However, BMP-3 exerted no inhibitory effect on BMP-9-induced bone formation"] (Kang 2004). Source of the IDA GO:0030279 negative regulation of ossification row. IDA
  (adenoviral BMP3 vs BMP2/6/7 in athymic mice).

- **Receptor identity / ligand activity (structure + SPR).** [source: PMID:17924656 "BMP-3 binds Activin Receptor type II (ActRII) with Kd approximately 1.8 microM but ActRIIb with 30-fold higher affinity at Kd approximately 53 nM"] (Allendorph 2007). BMP3 is a bona fide ligand that binds
  the signalling type II receptors ACVR2A/ACVR2B; prefers ActRIIB. Grounds the receptor ligand
  activity (GO:0048018) MODIFY of the receptor-binding rows.

- **ActRIIB-dependent SMAD2 signalling (tumour suppression).** [source: PMID:31665064 "These results suggest that BMP3 may bind to ActRIIB at the CRC cell surface to initiate its signaling."] (Wen 2019) and [source: PMID:31665064 "Finally, we revealed a signaling mechanism through which BMP3 ligand bound to its receptor ActRIIB to activate SMAD-dependent and SMAD-independent TAK1/JNK pathways to suppress CRC development and progression."] Co-localisation + co-IP of BMP3 with ActRIIB (not
  BMPR2); BMP3 raises p-SMAD2 and p-TAK1/p-JNK but not p-SMAD1/5/8. UniProt FUNCTION/SUBUNIT
  (ECO:0000269|PubMed:31665064) records the ACVR2B interaction.

- UniProt CC FUNCTION [source: file:human/BMP3/BMP3-uniprot.txt "Growth factor of the TGF-beta superfamily that plays an essential role in developmental process by inducing and patterning early skeletal formation and by negatively regulating bone density."] and [source: file:human/BMP3/BMP3-uniprot.txt "Initiates signaling cascades by associating with type II receptor ACVR2B to activate SMAD2-dependent and SMAD-independent signaling cascades including TAK1 and JNK pathways"]. SUBCELLULAR LOCATION:
  Secreted. TISSUE SPECIFICITY: adult and fetal cartilage. Homodimer, disulfide-linked
  (PMID:17924656 disulfide bonds).

## Receptor classification for decision 4 / carve-out
- ACVR2B (ActRIIB), ACVR2A (ActRII): signalling type II Ser/Thr kinase receptors → decision 4
  (MODIFY receptor-binding to GO:0048018 receptor ligand activity).
- BMP type I receptor "CFK-43a" (= BMPR1B/ALK6) in PMID:7811286: signalling type I receptor →
  decision 4. No non-signalling co-receptor (betaglycan / RGM / endoglin / Cripto) partner
  appears on any BMP3 row, so the proposed co-receptor carve-out does NOT apply to BMP3.

## Review action rationale (decision 4 / TGFB1 pattern)
- Core MF: **GO:0005125 cytokine activity** (family-consensus core, as TGFB1 and the batch).
- Receptor-binding MF rows → **MODIFY to GO:0048018 receptor ligand activity** (GO:0070700 BMP
  receptor binding IDA; GO:0005102 signaling receptor binding TAS). The specific child is the
  core cytokine activity on its own row.
- **GO:0030279 negative regulation of ossification** (IDA PMID:15269709 + IEA): ACCEPT — this is
  the documented core BP.
- **NEW GO:0030514 negative regulation of BMP signaling pathway** (IDA, PMID:11138004): BMP3
  directly antagonises BMP2 signalling (Msx2 inhibition, Xenopus dorsalisation). Comparator check:
  other BMP antagonists (e.g. NOGGIN) carry GO:0030514, and the participation test is met — BMP3
  itself does the antagonising by engaging activin receptors. Conservative, well-grounded.
- **GO:0001649 osteoblast differentiation** (IEA, InterPro IPR017197 BMP3/BMP3B) →
  MARK_AS_OVER_ANNOTATED: electronic family mapping reflecting the osteogenic-BMP consensus; BMP3
  *blocks* osteoblast differentiation (Daluiski), so directionless involvement over-annotates. The
  real role is negative regulation of ossification.
- **GO:0008083 growth factor activity** (IEA, InterPro) → MARK_AS_OVER_ANNOTATED: electronic
  TGF-beta-superfamily signature mapping; per project rule do not assert growth factor activity for
  a BMP/GDF without specific evidence, and BMP3 is a non-mitogenic antagonist (recombinant BMP3 has
  no biological activity). Core MF captured by GO:0005125.
- Skeletal system development (TAS + IEA) and cell-cell signaling (TAS): KEEP_AS_NON_CORE
  (downstream developmental / broad terms; as precise as these rows warrant).
- Extracellular region (IBA is_active_in; IEA located_in): ACCEPT (secreted ligand).
- GO:0007178 cell surface receptor protein Ser/Thr kinase signaling pathway (IBA, involved_in):
  ACCEPT — the ligand is part of the receptor Ser/Thr kinase signalling pathway it initiates.
- GO:0070062 extracellular exosome (HDA, PMID:19199708 parotid MudPIT): KEEP_AS_NON_CORE — a
  detected location from HT proteomics, peripheral, consistent with secretion.

All IBA rows are ACCEPT, so no `just phylo` overrule is required.

## PubMed MCP / tool queries run
- Reviewed cached publications: PMID 3201241, 11138004, 15269709, 17924656, 31665064, 19199708,
  7811286.
- `just fetch-pmid 11138004` to cache the Daluiski "negative regulator of bone density" paper
  (abstract-only; no PMC).
- OLS `search` to confirm GO:0030514 "negative regulation of BMP signaling pathway" is current
  (not obsolete) before using it as a NEW/author-supplied term.
