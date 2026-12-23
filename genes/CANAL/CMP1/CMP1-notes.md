# CMP1 notes

## Scope

- Current record: UniProt A0A1D8PCA8, CGD `CMP1`, orf19.13454.
- Literature aliases: several older C. albicans papers refer to the catalytic
  calcineurin A subunit as `CNA` or `CNA1`. Bader et al. explicitly state that
  `CMP1` encodes the calcineurin catalytic subunit, and Singh et al. deleted
  `CNA1`, the catalytic calcineurin subunit.
- CMP1 was prioritized as the next fungal antifungal target because calcineurin
  is a stress-signaling target class upstream of azole and echinocandin
  tolerance.

## Evidence read

- PMID:12753189 is abstract-only in the local cache. The abstract directly
  supports Candida calcineurin A requirements in fluconazole tolerance, other
  antifungal/metabolic inhibitors, cell-wall-perturbing agents, serum
  viability, and systemic virulence. It is not enough to verify each specific
  starvation/biotic/population filamentation term.
- PMID:12933882 is also abstract-only locally. It identifies `CMP1` as the
  calcineurin catalytic-subunit gene and reports hypersensitivity of delta cmp1
  mutants to Na(+), Li(+), Mn(2+), alkaline pH, and CaCl2, while noting that
  hyphal growth was not impaired in a variety of inducing conditions.
- PMID:16790813 has only the abstract cached. It corroborates a CMP1 role in
  stress tolerance and systemic virulence in the SC5314 background, and also
  cautions that CMP1 is not generally required for switching to filamentous
  growth in response to hypha-inducing signals.
- PMID:17604452 is full-text cached and describes the CaFT heterozygous
  deletion fitness platform, including antifungal compounds. The extracted main
  text did not mention `CMP1`, `orf19.13454`, or calcineurin; the CGD
  xenobiotic row likely depends on a supplemental CaFT table.
- PMID:19154328 is full-text cached and directly ties the calcineurin subunits
  Cmp1 and Cnb1 to a narrow serum/surface hyphal phenotype: neither mutant
  formed hyphae on 20% serum in that study.
- PMID:19649312 is full-text cached and demonstrates that genetic deletion of
  the catalytic subunit `CNA1` or regulatory subunit `CNB1` abrogates
  micafungin tolerance, that pharmacological calcineurin inhibition phenocopies
  Hsp90 inhibition, and that Cna1 and Hsp90 physically interact in C. albicans.
- PMID:23028789 is full-text cached and supports a positive calcineurin role
  downstream of Hsp90 in apoptosis after hydrogen peroxide, acetic acid, or
  amphotericin B stress.

## Review decisions

- Treat `GO:0033192`, `GO:0005955`, and `GO:0097720` as the core
  calcineurin/calcineurin-complex calls.
- Keep xenobiotic and cation stress as non-core stress outputs rather than core
  phosphatase function.
- Keep broad Candida filamentous growth as non-core because the claim is true
  in the Brand et al. serum/surface setting, but leave the narrower Sanglard
  starvation, biotic-stimulus, and population-level rows undecided because the
  cached abstract does not expose the underlying full-text assays.
- Mark the ARBA mating/pheromone IEAs as over-annotated: the Candida CMP1
  evidence reviewed here supports stress, wall, apoptotic, and drug-tolerance
  outputs, while direct CMP1 mating or pheromone assays are absent locally.
