# PIMMS43 review notes

## Scope and annotation status

- PIMMS43 is `A0A509AM61` / `PBC43_PLABA` / `PBANKA_1119200`, a reviewed
  Swiss-Prot entry with signal peptide, C-terminal helical transmembrane
  prediction, and PIMMS43-specific Pfam/InterPro domains but no PANTHER family.
- GOA currently has one UniProt-SubCell IEA row to `GO:0016020 membrane`.
  The Swiss-Prot `CC SUBCELLULAR LOCATION` statement is based on
  PMID:32165544; the `DR   GO;` line was not used as evidence.
- Because the entry has no PANTHER family, there is no PTN node to propagate a
  PAINT/IBA annotation for cell-surface localization or mosquito complement
  evasion. A first PAINT request would be a new Plasmodium PIMMS43 family, with
  `GO:0009986 cell surface` and `GO:0141177 symbiont-mediated evasion of
  recognition by host innate immune effector` at the conserved Plasmodium node
  and no molecular-function assertion until the ligand or activity is known.

## PMID:32165544

Ukegbu et al. characterized PIMMS43 in P. falciparum and P. berghei. They
predicted N-terminal signal peptides and C-terminal hydrophobic domains in both
orthologs [PMID:32165544, "N-terminal signal peptides (amino acids 1 to 25 for
PfPIMMS43 and 1 to 22 for PbPIMMS43) and C-terminal transmembrane domains
(amino acids 482 to 504 for PfPIMMS43 and 327 to 350 for PbPIMMS43) are
predicted for both proteins."]. In detergent fractionation of in-vitro
ookinetes, PbPIMMS43 was only in the insoluble and Triton-soluble fractions
[PMID:32165544, "both bands were only observed in the insoluble fraction and
the fraction solubilized by triton, but not in the soluble (triton nontreated)
fraction"], supporting the generic membrane location.

The same paper directly resolves the protein to the parasite surface:
PbPIMMS43 staining was detected on A. coluzzii midgut-traversing ookinetes and
salivary-gland sporozoites [PMID:32165544, "PbPIMMS43 localizes on the surface
of A. coluzzii midgut-traversing ookinetes and salivary gland sporozoites"],
and the protein was also detected on 2-day-old oocysts and mature oocyst
sporozoites [PMID:32165544, "In both species, the protein was detectable on the
surface of 2-d-old oocysts found on the A. coluzzii midgut cell wall and
reappeared in sporozoites found in mature P. falciparum oocysts 11 dpbf and
P. berghei oocysts 15 dpbf"].

The first pimms43 knockout had normal blood-stage growth, male gametocyte
activation, and macrogametocyte-to-ookinete conversion, but no oocysts were
seen in A. coluzzii midguts at 3, 5, 7 or 10 days post blood feeding
[PMID:32165544, "no oocysts were detected in A. coluzzii midguts at 3, 5, 7,
or 10 dpbf"]. Reintroducing wild-type PbPIMMS43 into the disrupted locus fully
restored oocyst development [PMID:32165544, "Phenotypic characterization of the
resulting Δc43::c43wt parasite line in A. coluzzii infections showed that
oocyst development was fully restored"].

The knockout ookinetes successfully traversed the midgut epithelium in CTL4
knockdown mosquitoes, and the oocyst defect was largely restored by RNAi
against either complement-like component LRIM1 or TEP1 [PMID:32165544,
"Δc43 oocyst development was largely restored in both TEP1 and LRIM1 KD
mosquitoes"]. That places PIMMS43 in evasion of the mosquito complement-like
response rather than in ookinete motility or traversal.

LRIM1/TEP1 silencing rescued the transition to oocysts but not the whole
transmission cycle: the abstract reports that the rescued oocysts stayed small,
made very few sporozoites, and were not infectious [PMID:32165544, "oocysts
remain small in size and produce a very small number of sporozoites that
additionally are not infectious"], leaving a second stage or a structural role
unresolved.

## PMID:37708854

Ukegbu et al. later used a female-donor PlasmoGEM barcode screen across the
P. berghei gametocyte-to-sporozoite interval. In the oocyst-stage sample,
`pimms43` was one of three mutants to drop out completely
[PMID:37708854, "Three mutants (Δhado, Δsubo, and Δpimms43)
completely dropped out"], independently confirming that PIMMS43 is needed
before productive oocyst-stage development.

## Curation decisions

- `GO:0016020 membrane`: `MODIFY` to `GO:0009986 cell surface`. The row's own
  UniProt SubCell source is backed by surface IFAs and detergent
  fractionation. I did not propose `GO:0009897 external side of plasma
  membrane`: the surface antibody staining establishes exposure, but the exact
  mature topology or GPI processing state is still predicted rather than
  experimentally resolved.
- `GO:0141177 symbiont-mediated evasion of recognition by host innate immune
  effector`: `NEW`, because the knockout and LRIM1/TEP1 rescue experiments
  directly place PIMMS43 in evasion of the mosquito complement-like TEP1
  system.
- No molecular-function term. The direct PIMMS43 ligand or activity remains
  unknown, and the anti-PIMMS43 transmission-blocking data only show that the
  extracellular domain is accessible and important for infection.
