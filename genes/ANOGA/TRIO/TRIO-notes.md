# ANOGA TRIO review notes

`just fetch-gene ANOGA Q7PUJ5 --alias TRIO` created a stub for the reviewed
UniProt entry `Q7PUJ5` / `TRIO_ANOGA`; the entry has no PANTHER family
cross-reference, so there is no zero-IBA or candidate-PAINT issue for this
salivary protein.

Automated Falcon and Perplexity deep research were both unavailable in this
checkout, so this review uses the curated UniProt entry and the primary
AgTRIO papers directly.

## Literature synthesis

Dragovic et al. identified `AGAP001374` as the secreted A. gambiae SG1-family
protein AgTRIO and distinguished it from Drosophila Trio: "We now call it
A. gambiae TRIO (AgTRIO) to reflect that it is from A. gambiae, although
functional domains required for Rho GTPase activity are lacking."
[PMID:29649443]. They detected AgTRIO mRNA and protein in salivary glands and
showed by western blot that "AgTRIO was secreted into saliva" [PMID:29649443].
AgTRIO antiserum lowered P. berghei liver burden and parasitemia after
mosquito-borne challenge and lowered P. falciparum burden in humanized mice
challenged with infected mosquitoes [PMID:29649443].

The 2019 RNAi study reported that partial AgTRIO depletion did not reduce
P. berghei sporozoite burden in mosquito salivary glands, but isolated
sporozoites from AgTRIO-silenced mosquitoes established liver infection less
efficiently after intradermal injection. The same abstract records two
host-response assays: "AgTRIO decreased the expression of proinflammation
cytokines by splenocytes in vitro" and "AgTRIO decreased the expression of
TNF-alpha when coinjected with sporozoites into the skin" [PMID:31285253].
Those recombinant AgTRIO-addition results are the surviving basis for the
`GO:0052031` proposal. The 2019 RNAi bite-site result that AgTRIO-knockdown
mosquitoes produced more local host TNF is disputed by the 2024 complete
AgTRIO knockout paper, which found no measurable bite-site cytokine difference.
Because the cached 2019 paper is abstract-only and the endogenous TNF phenotype
is disputed, I avoided more specific TNF, immune-cell, or directional
host-defense-suppression terms.

Chuang et al. later generated CRISPR-Cas9 AgTRIO knockout A. gambiae and showed
that knockout mosquitoes probed longer and required more probing events on mice,
while membrane feeding was unchanged [PMID:39126653]. The review keeps the
probing phenotype in core_functions but does not add a probing GO row: the
mechanism is unknown, and AgTRIO is required for a mosquito behavior rather than
itself executing a GO biological process. The same complete-KO paper complicates
a simple Plasmodium-transmission annotation: isolated
sporozoites from AgTRIO KO salivary glands again gave lower liver burden after
intradermal injection, but P. berghei-infected KO mosquitoes produced higher
liver burden after mouse bites, which the authors attribute to prolonged,
repeated probing [PMID:39126653]. Until the direct AgTRIO-sporozoite
relationship is known, the review should leave this as a suggested question
rather than add `GO:0051851`.
