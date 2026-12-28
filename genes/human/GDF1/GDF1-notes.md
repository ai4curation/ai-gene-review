# GDF1 (human, P27539) — curation notes

Part of the LIGANDS_IN_SIGNALING project, batch 10 ("BMP/GDF ligands II"). Canonical
worked example: `genes/human/TGFB1`. No deep-research file / API key available; these notes
were written from the cached UniProt record, the cached publications, and PubMed MCP searches.

## PubMed queries run (2026-12-23, PubMed MCP)
- `GDF1 Cripto Nodal left-right axis` — 0 hits (over-constrained)
- `GDF1 growth differentiation factor 1 activin receptor signaling` — 5 hits:
  34880251, 24798330, 16564040, 17936261, 21805089
- `GDF1 Cripto Nodal heterodimer` — 0 hits (over-constrained)
Comparator check (Noctua/GOlr `search_annotations`, GO:0038092 nodal signaling pathway,
human, aspect P): returns NODAL (IDA/IBA/ISS/IEA), CFC1/Cryptic, CRIPTO/TDGF1, ACVR1B,
ACVR1C, SMAD2, SMAD3, FOXH1, DAND5, NOG — the query returns positives, and the canonical
ligand NODAL carries the term; GDF1 does not. This is a genuine ligand-in-pathway gap.

## What GDF1 is
GDF1 (Embryonic growth/differentiation factor 1) is a secreted TGF-beta-superfamily ligand,
synthesised as a precursor (signal 1-29, propeptide 30-253, mature chain 254-372), disulfide-linked
homodimer, cystine-knot cytokine fold (Pfam PF00019 TGF_beta; PANTHER PTHR11848; InterPro
IPR015615 TGF-beta-like). UniProt FUNCTION: "May mediate cell differentiation events during
embryonic development"; SUBCELLULAR LOCATION: "Secreted"; SIMILARITY: "Belongs to the TGF-beta
family". Produced by a bicistronic gene that also encodes CERS1 from a non-overlapping reading
frame (MISCELLANEOUS, UniProt).

## Nodal/Vg1-type ligand — core signaling biology
- GDF1 is the mammalian ortholog of Xenopus/chick Vg1: "phylogenetic and genomic analyses indicate
  that Gdf1 is the true Vg1 ortholog in mammals" [PMID:17936261].
- It signals as a Nodal-type (not classical BMP) ligand through **activin type I/II
  receptors and SMAD2/3**: "GDF-1, like Nodal, can signal through the type I receptors ALK4 and
  ALK7" [PMID:16564040]; in HCC "GDF1 functions through the Activin receptor-like kinase 7
  (ALK7)-Mothers against decapentaplegic homolog 2/3 (SMAD2/3) signalling cascade" [PMID:34880251].
  For the close paralog GDF3 (framed as "similar to GDF1"): "GDF3 signaling can be mediated by the
  type I receptor ALK4, type II receptors ActRIIA and ActRIIB, and the co-receptor Cripto to
  activate Smad-dependent reporter genes" [PMID:17936261].
- **Cripto/TDGF1 (and CFC1/Cryptic) co-receptor dependence** — the key point for this batch's
  carve-out. "During development, Nodal depends on growth and differentiation factor (Gdf)-1 and
  on the shared co-receptor Cryptic to specify visceral left-right axis asymmetry"; GDF1 is
  "critically required for non-autonomous signaling in cells expressing Cryptic" [PMID:24798330].
  TDGF1/Cripto is a GPI-anchored EGF-CFC co-receptor that *presents* the ligand to the activin
  receptor; it has no kinase/signalling activity of its own. In the Noctua comparator query above,
  CRIPTO (P13385) and CFC1/Cryptic (P0CG37) themselves carry nodal signaling pathway as co-receptors.
- GDF1 forms heterodimers with Nodal: Nodal and Gdf1 "copurified as a heterodimeric low molecular
  weight complex that stimulated Activin receptor (Acvr) signaling far more potently than Nodal
  alone" [PMID:24798330]; genetically "GDF-1 and Nodal converge on ALK4 in the anterior primitive
  streak to control the formation of organizing centers" [PMID:16564040].
- Processing caveat: native GDF1 precursor is poorly processed/secreted as an active ligand in
  heterologous cells — co-expression with Furin or Nodal is needed, "indicating poor processing of
  the native GDF1 and GDF3 precursors" [PMID:17936261]. So much of GDF1's in vivo activity is as a
  Nodal potentiator / heterodimer partner, though receptor-reconstitution shows it can engage
  ALK4/ALK7 directly.
- GDF1 is a differentiation/patterning factor, **not** a classical proliferation-promoting growth
  factor: "Overexpression of GDF1 suppresses cell proliferation but strongly enhances tumour
  dissemination and metastasis" [PMID:34880251].

## Developmental / disease role
- Left-right axis determination and heart/visceral laterality. Human GDF1 loss of function causes
  congenital heart disease, often laterality-related: "heterozygous loss-of-function mutations in
  the human GDF1 gene contribute to cardiac defects ranging from tetralogy of Fallot to
  transposition of the great arteries" [PMID:17924340]; recessive right atrial isomerism
  [PMID:20413652]; further CHD/RAI variants [PMID:28991257]. UniProt DISEASE: CTHM, CHTD6, TOF, RAI.
  These establish GDF1 is *necessary* for L-R patterning; as the activating ligand it also
  *participates* (does the ligand step), so nodal-pathway membership is warranted (unlike a pure
  substrate — contrast the AGT caution in CLAUDE.md).

## GOA review decisions (6 rows)
1. GO:0005125 cytokine activity (IBA, enables) — ACCEPT, core MF (TGF-beta family ligand; mirrors
   TGFB1 and the batch cytokine-activity rule).
2. GO:0005576 extracellular region (IBA, is_active_in) — ACCEPT, core secreted location.
3. GO:0005576 extracellular region (IEA located_in, UniProtKB-SubCell) — ACCEPT, same.
4. GO:0008083 growth factor activity (IEA, InterPro2GO IPR001839/IPR017948) — MODIFY to
   GO:0005125 cytokine activity. Lateral correction: the generic TGF-beta C-domain signature maps
   to growth factor activity, but GDF1 is a nodal-like differentiation factor that suppresses
   proliferation; cytokine activity (already carried) is the apt family MF. "Do not invent growth
   factor activity for a BMP/GDF" (batch rule).
5. GO:0030509 BMP signaling pathway (IBA, involved_in) — KEEP_AS_NON_CORE. GDF1 is nodal-like
   (SMAD2/3), so BMP (SMAD1/5/8) scope is questionable, but the IBA rests on the shared BMP/GDF
   PAINT node (PTN008983382) and `just phylo` is unavailable (PANTHER 19.0 release not fetched),
   so per the batch rule I do NOT overrule the IBA. Non-core because the characteristic pathway is
   nodal signaling (NEW row).
6. GO:0090092 regulation of transmembrane receptor protein serine/threonine kinase signaling
   pathway (IEA, ARBA) — KEEP_AS_NON_CORE. True but general; a propagated/ARBA row stops at the
   general term by construction (never MODIFY); specific pathway captured by the NEW nodal row.

NEW: GO:0038092 nodal signaling pathway (involved_in) — GDF1 is a Nodal/Vg1-type ligand enabling
the pathway's ligand step (ALK4/ALK7-ActRII-Cripto-SMAD2/3; Nodal·Gdf1 heterodimer; Reactome
R-HSA-1181150 "Signaling by NODAL"). Comparator positive (NODAL carries it, incl. IDA). Fills the
ligand-in-pathway gap that is this project's target.

## Co-receptor carve-out (flag to coordinator)
GDF1's GOA has **no** receptor-binding or protein-binding (IPI) row, so there is no existing row to
MODIFY (decision 4) or to carve out. The Cripto carve-out therefore applies here only in
principle: IF a GDF1–TDGF1/Cripto (or CFC1/Cryptic) binding row existed, it would be
KEEP_AS_NON_CORE (not MODIFY), because TDGF1/Cripto is a GPI-anchored non-signalling co-receptor
that presents the ligand to the activin receptor — exactly analogous to betaglycan/TGFBR3 for
TGFB1 (GO:0034714). This keys on the partner being a non-signalling presenter, a new axis beside
decision 4. Recorded as a suggested_question.
