# KLHL22 review notes

## 2026-12-23 review (AI, mTORC1-linked enzymes batch)

Sources read:
- `KLHL22-uniprot.txt` (Q53GT1): FUNCTION (PLK1 monoubiquitination; DEPDC5 degradation), SUBUNIT, SUBCELLULAR
  LOCATION (cytosol, centrosome, spindle, nucleus on starvation, lysosome with amino acids), DISEASE, MISCELLANEOUS.
- Cached publications: PMID:19995937 and PMID:23455478 (full text, mitotic arm), PMID:29769719 (abstract only),
  PMID:33109719 (PD-1), PMID:36394357 (IRF7; materialized from HEAD), PMID:37788672 (GDH1 cryo-EM),
  PMID:39780017 / PMID:39780003 (Matters Arising and reply; title only), plus the interactome papers
  (17543862, 21145461, 22939624, 25036637, 28514442, 30190310, 32814053, 33961781, 34591642, 40205054).
- Reactome R-HSA-8952630/8952631/8955241/8955289/8956040 (CRL3 neddylation and CAND1 events; titles from the HEAD cache).
- Related reviews at HEAD: genes/human/CUL3 and genes/human/DEPDC5, both of which treat the KLHL22-DEPDC5 mechanism
  as disputed. This review follows them.
- PANTHER tree not reachable; no IBA row overruled.

Key findings:
- Core: ubiquitin-like ligase-substrate adaptor activity in the BCR(KLHL22) CUL3-RBX1 complex; PLK1 K492
  monoubiquitination (non-degradative) [PMID:23455478]; K48 polyubiquitination and proteasomal degradation of PD-1
  [PMID:33109719], IRF7 [PMID:36394357] and GDH1 [PMID:37788672].
- Mitotic arm accepted (segregation, SAC signalling, cell division, mitotic spindle, polar microtubule).
- mTORC1 arm (positive regulation of TORC1 signalling, autophagy, cell growth, amino-acid and L-leucine responses,
  lysosome) kept as KEEP_AS_NON_CORE, not ACCEPT: PMID:39780017 reports that amino acids and KLHL22 do not activate
  mTORC1 via DEPDC5 degradation and PMID:39780003 is the authors' reply. Recorded as a DISPUTED finding_review on
  PMID:29769719's finding. Not removed: the dispute is over the mechanism and reagents.

Decisions:
- Twenty bare GO:0005515 rows REMOVE, partner named each time (CUL3 x7, GLUD1 x4, NUDCD3 x4, HSP90AB1 x2,
  TARDBP x2, PLK1). The HSP90AB1/NUDCD3/TARDBP rows come from proteome-scale AP-MS datasets with no quotable
  gene-specific statement, so those rows carry no supported_by and the reason says so.
- 14-3-3 protein binding (YWHAE) KEEP_AS_NON_CORE: informative term, but it describes sequestration, not the ligase.
- Cytoplasm rows TOO_GENERAL (cytosol asserted with the same qualifiers); spindle TOO_GENERAL beside mitotic spindle;
  protein ubiquitination and ubiquitin-dependent protein catabolic process TOO_GENERAL beside their asserted children.
- Centrosome KEEP_AS_NON_CORE: KLHL22 is there before anaphase, but the paper shows PLK1's centrosomal function is
  unaffected by CUL3-KLHL22 loss.
- Intercellular bridge (IDA, GO_REF:0000052 image curation) KEEP_AS_NON_CORE; the image curation is not readable here.

Limits: PMID:29769719 and the two Nature Matters Arising items are abstract- or title-only; PANTHER unreachable.
