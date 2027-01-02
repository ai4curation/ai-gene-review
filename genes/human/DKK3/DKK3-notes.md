# DKK3 manual notes

Provider deep research could not be generated in this checkout because the local
environment lacks `agentapi`; these notes record the manual literature synthesis
used for the review.

DKK3 is secreted but is a divergent DKK-family member rather than a
well-supported LRP5/6 receptor antagonist. The original human Dickkopf-family
study grouped DKK3 with the secreted DKK-related proteins while explicitly
separating it from the DKK1/DKK4 Wnt-axis activity [source: PMID:10570958 "hDkk-1 and hDkk-4, but not hDkk-2, hDkk-3 or Sgy, suppress Wnt-induced secondary axis induction in Xenopus embryos"].

Direct pathway assays still support DKK3 as a negative regulator of canonical
Wnt signaling in some responsive contexts. Caricasole et al. found that WNT7A
signaling through a Frizzled-5/LRP6 receptor complex in PC12 cells could be
antagonized by Dickkopf-1 and Dickkopf-3 [source: PMID:12857724 "this activity can be antagonized by Dickkopf-1 and Dickkopf-3"]. A prostate-cancer study likewise
reported reduced Wnt/beta-catenin reporter activity after DKK3 overexpression
[source: PMID:23538390 "we showed that Dkk-3 and SMAD4 overexpression decreased the tumourigenicity of PC cells via WNT/beta-catenin signalling"].

By contrast, the PAINT `co-receptor binding` and `receptor antagonist activity`
gains are rooted too high in PTHR12113. Their evidence traces to DKK1/DKK2
seeds, while DKK3 is distant from those paralogs in the PANTHER tree and has no
direct LRP5/6-binding experiment in the cached evidence. The review therefore
removes those molecular-function transfers while keeping extracellular region
and negative canonical-Wnt regulation.

The adrenocortical rows from PMID:16981135 are kept as non-core. Adenoviral
human DKK3 inhibited aldosterone and cortisol biosynthesis in cultured human
adrenocortical cells [source: PMID:16981135 "DKK3 inhibited aldosterone and cortisol biosynthesis"], but this is a tissue-specific output rather than the general
extracellular function of DKK3.
