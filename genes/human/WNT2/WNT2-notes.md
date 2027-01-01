# WNT2 (P09544) curation notes

## Summary
WNT2 (Int-1-like protein 1 / IRP) is a secreted, lipid-modified (O-palmitoleoylated) Wnt-family
glycoprotein ligand. It binds Frizzled-family seven-transmembrane receptors and activates the
canonical beta-catenin/TCF-LEF Wnt signaling pathway. Like all Wnts it is a member of PANTHER
family PTHR12027 (subfamily SF86) and InterPro Wnt family (IPR005817, IPR009140 Wnt2).

## Molecular function and pathway
- UniProt FUNCTION (P09544): "Ligand for members of the frizzled family of seven transmembrane
  receptors. Functions in the canonical Wnt signaling pathway that results in activation of
  transcription factors of the TCF/LEF family (PubMed:20018874)." [file:genes/human/WNT2/WNT2-uniprot.txt]
- Purified WNT2 induces Lrp5/6 and Dvl-2/3 phosphorylation and activates beta-catenin, confirming
  canonical Wnt ligand activity [source: PMID:20018874 "We found that purified Wnt2 induces the phosphorylation of both Lrp5/6 and Dvl-2/3, and activates beta-catenin in SN4741 dopaminergic cells"].
- WNT2 cooperates with human Frizzled-1 (Hfz1) to drive TCF-dependent transcription, direct evidence
  of frizzled binding and canonical signaling [source: PMID:10557084 "Wnt-3a, -3, -1 and to a lesser extent Wnt-2 cooperated with Hfz1 in the paracrine assay for TCF dependent signaling"].
- Palmitoleoylation at Ser212 (by PORCN) is required for efficient Frizzled binding; depalmitoleoylation
  inhibits signaling [file:genes/human/WNT2/WNT2-uniprot.txt PTM].

The canonical MF is therefore GO:0005109 frizzled binding (per WNT-family convention this is the
specific Wnt receptor-binding term and is accepted as core rather than modified to GO:0048018 receptor
ligand activity). GO:0005102 signaling receptor binding is true but broader (TOO_GENERAL). GO:0005125
cytokine activity misclassifies the ligand type and is modified to GO:0048018 receptor ligand activity
(the same propagation issue flagged on WNT1/WNT3A). Existing GO:0048018 rows are accepted as equivalent
core ligand activity.

## Localization
Secreted; UniProt SUBCELLULAR LOCATION: "Secreted, extracellular space, extracellular matrix" and
"Secreted {ECO:0000269|PubMed:20018874}". Extracellular region (GO:0005576) is the core location and
is accepted. Extracellular matrix (GO:0031012) is a compatible secreted-ligand context (non-core).
Cytoplasmic IDA rows (PMID:19038973, PMID:19239325, PMID:23610556) capture biosynthetic/secretory-pathway
signal for a secreted ligand and are over-annotations (cytoplasm policy: never core in a eukaryote).

## Non-canonical and context roles
- WNT2 can also act through a noncanonical GSK-3beta / c-Jun/AP-1 pathway in tumor cell invasion
  [source: PMID:15507471 "the proinvasive activity of Wnt-2 is mediated by a noncanonical Wnt pathway using GSK-3beta and the AP-1 oncogene"]. Canonical signaling remains the dominant/core activity (UniProt).
- Developmental / physiological contexts (all downstream of ligand activity, non-core): ventral midbrain
  progenitor proliferation and dopaminergic neuron development [PMID:20018874], lung development
  (upstream regulator of FGF10; By similarity, UniProt), mammary gland epithelium development
  [PMID:8168088], response to retinoic acid and TGF-beta [PMID:15040835], lens/iris development (ISS from
  chicken Wnt2/2b expression [PMID:16258938]). WNT2 overexpressed in colorectal cancer [PMID:19239325].

## Row-level decisions
- Bare GO:0005515 protein binding IPI rows (SFRP4 Q8N474 PMID:10347172; HSPA5/BiP P11021 PMID:28514442,
  PMID:33961781) → REMOVE per protein-binding policy (uninformative).
- frizzled binding IPI rows: PMID:10557084 WITH Q9UP38 (FZD1); PMID:19038973 WITH O00144 (FZD9) and
  Q9NPG1 (FZD3) → ACCEPT (direct Frizzled interactions).
- No IBA row is removed or marked over-annotated, so no phylo tree evidence is required.

## References checked
UniProt P09544; PMID:20018874, PMID:10557084, PMID:15507471, PMID:17948129, PMID:19038973, PMID:16258938,
PMID:8168088, PMID:15040835 (abstracts in publications/ cache; most are abstract-only).
