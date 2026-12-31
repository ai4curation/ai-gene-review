# DKKL1 manual notes

Provider deep research could not be generated in this checkout because the local
environment lacks `agentapi`; these notes record the manual literature synthesis
used for the review.

DKKL1, also called Soggy, is a divergent Dickkopf-like protein rather than a
canonical DKK1/2/4-style Wnt antagonist. The original human-family study
described Sgy as a secreted DKK3-related protein that lacks the characteristic
Dickkopf cysteine-rich domains [source: PMID:10570958 "Sgy is a novel secreted protein related to Dkk-3 but which lacks the cysteine-rich domains"] and reported that
Sgy did not suppress Wnt-induced secondary-axis induction in Xenopus embryos
[source: PMID:10570958 "hDkk-1 and hDkk-4, but not hDkk-2, hDkk-3 or Sgy, suppress Wnt-induced secondary axis induction in Xenopus embryos"].

The later DKKL1/Dkkl1 testis study aligns the human protein with the mammalian
acrosomal branch rather than with Wnt modulation. It notes previous mouse work
localizing Dkkl1 first to developing acrosomes and then to mature sperm
acrosomes [source: PMID:22817830 "Dkkl1 accumulates first in developing acrosomes and then in the acrosome of mature sperm"], and an anti-Dkkl1 antibody sharply
reduced the mouse in vitro fertilization rate [source: PMID:22817830 "the fertilization rate of the HTF + Dkkl1 antibody group dropped significantly to 12%"]. Human DKKL1 protein was detected mainly in spermatocytes and round
spermatids [source: PMID:22817830 "DKKL1 protein was predominantly located in spermatocytes and round spermatids in human testes"].

PANTHER now explicitly records an IRD at the eutherian DKKL1 node that blocks
the ancestral extracellular-region IBD. That supports marking the old
SubCell/ISS/TAS extracellular rows as over-annotations: heterologous secretion
or a signal peptide is not enough to call native DKKL1 an extracellular protein
when the supported mammalian site is the acrosome.

The PAINT `co-receptor binding`, `receptor antagonist activity`, and
`negative regulation of canonical Wnt signaling pathway` rows are
over-propagated from DKK1/DKK2/DKK3 seeds. DKKL1 lacks the conventional
Dickkopf cysteine-rich domains, sits far from the DKK1/2/3/4 seeds in the
PANTHER tree, and Dkkl1 was reported not to modulate WNT/beta-catenin
signaling [source: PMID:22817830 "Dkkl1 does not modulate WNT/beta-catenin canonical signalling"].
