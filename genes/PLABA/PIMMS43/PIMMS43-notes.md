# PIMMS43 review notes

## Scope and annotation status

- PIMMS43 is `A0A509AM61` / `PBC43_PLABA` / `PBANKA_1119200`, a reviewed
  Swiss-Prot entry with signal peptide, C-terminal helical transmembrane
  prediction, and PIMMS43-specific Pfam/InterPro domains but no PANTHER family.
- GOA currently has one UniProt-SubCell IEA row to `GO:0016020 membrane`.
  The Swiss-Prot `CC SUBCELLULAR LOCATION` statement is based on
  PMID:32165544; the `DR   GO;` line was not used as evidence.
- Because the entry has no PANTHER family, there is no PTN node to propagate a
  PAINT/IBA annotation for parasite-surface localization or mosquito complement
  evasion. A first PAINT request would be a new Plasmodium PIMMS43 family, with
  `GO:0009897 external side of plasma membrane` and `GO:0141177
  symbiont-mediated evasion of recognition by host innate immune effector` at
  the conserved Plasmodium node and no molecular-function assertion until the
  ligand or activity is known.

## PMID:32165544

Ukegbu et al. characterized PIMMS43 in P. falciparum and P. berghei. They
predicted N-terminal signal peptides and C-terminal hydrophobic domains in both
orthologs [source: PMID:32165544 "N-terminal signal peptides (amino acids 1 to 25 for PfPIMMS43 and 1 to 22 for PbPIMMS43) and C-terminal transmembrane domains (amino acids 482 to 504 for PfPIMMS43 and 327 to 350 for PbPIMMS43) are predicted for both proteins."]. In detergent fractionation of in-vitro
ookinetes, PbPIMMS43 was only in the insoluble and Triton-soluble fractions
[source: PMID:32165544 "both bands were only observed in the insoluble fraction and the fraction solubilized by triton, but not in the soluble (triton nontreated) fraction"], supporting the generic membrane location.

The same paper directly resolves the protein to the parasite surface:
PbPIMMS43 staining was detected on A. coluzzii midgut-traversing ookinetes and
salivary-gland sporozoites [source: PMID:32165544 "PbPIMMS43 localizes on the surface of A. coluzzii midgut-traversing ookinetes and salivary gland sporozoites"],
and the protein was also detected on 2-day-old oocysts and mature oocyst
sporozoites [source: PMID:32165544 "In both species, the protein was detectable on the surface of 2-d-old oocysts found on the A. coluzzii midgut cell wall and reappeared in sporozoites found in mature P. falciparum oocysts 11 dpbf and P. berghei oocysts 15 dpbf"].

The C-terminal hydrophobic segments were also predicted by PredGPI to carry GPI
lipid-anchor addition signals with high probability [source: PMID:32165544 "The transmembrane domains are predicted by PredGPI to also contain signals for attachment of a GPI lipid anchor with 99% probability."]. Western blotting
detected a 37-kDa PbPIMMS43 band and a disulfide-sensitive 75-kDa band,
consistent with either a homodimer or a heterodimer [source: PMID:32165544 "The former band matches the predicted molecular weight of PbPIMMS43 monomer and the latter band could correspond to PbPIMMS43 dimer, either a homodimer formed upon disulfide bonding of the conserved pair of cysteine residues or a heterodimer"].

The first pimms43 knockout had normal blood-stage growth, male gametocyte
activation, and macrogametocyte-to-ookinete conversion, but no oocysts were
seen in A. coluzzii midguts at 3, 5, 7 or 10 days post blood feeding
[source: PMID:32165544 "no oocysts were detected in A. coluzzii midguts at 3, 5, 7, or 10 dpbf"]. Reintroducing wild-type PbPIMMS43 into the disrupted locus fully
restored oocyst development [source: PMID:32165544 "Phenotypic characterization of the resulting Δc43::c43wt parasite line in A. coluzzii infections showed that oocyst development was fully restored"].

The knockout ookinetes successfully traversed the midgut epithelium in CTL4
knockdown mosquitoes, and the oocyst defect was largely restored by RNAi
against either complement-like component LRIM1 or TEP1 [source: PMID:32165544 "Δc43 oocyst development was largely restored in both TEP1 and LRIM1 KD mosquitoes"]. That places PIMMS43 in evasion of the mosquito complement-like
response rather than in ookinete motility or traversal.

LRIM1/TEP1 silencing rescued the transition to oocysts but not the whole
transmission cycle: the abstract reports that the rescued oocysts stayed small,
made very few sporozoites, and were not infectious [source: PMID:32165544 "oocysts remain small in size and produce a very small number of sporozoites that additionally are not infectious"], leaving a second stage or a structural role
unresolved.

Ukegbu et al. explicitly revisited earlier POS8 and PSOP25 reports and
separated PIMMS43 from the originally proposed ookinete-maturation and midgut
invasion defects [source: PMID:32165544 "Here we demonstrate that PIMMS43 has no detectable function in ookinete maturation or mosquito midgut invasion but plays a key role in ookinete evasion of the mosquito complement-like response"].
Those earlier papers could be useful for additional antibody-inhibition data,
but PMID:32165544 supersedes the specific POS8/PSOP25 developmental-function
claims.

The authors left two mechanistic hypotheses open: PIMMS43 might contribute
through Plasmodium GPI moieties, or it might structurally maintain the ookinete
sheath [source: PMID:32165544 "The mechanism by which these molecules exert their function is unclear. A general explanation may lie with their GPI constituents or with their structural role in the formation of the ookinete sheath."].

## PMID:37708854

Ukegbu et al. later used a female-donor PlasmoGEM barcode screen across the
P. berghei gametocyte-to-sporozoite interval. In the oocyst-stage sample,
`pimms43` was one of three mutants to drop out completely
[source: PMID:37708854 "Three mutants (Δhado, Δsubo, and Δpimms43) completely dropped out"], independently confirming that PIMMS43 is needed
before productive oocyst-stage development.

## Curation decisions

- `GO:0016020 membrane`: `MODIFY` to `GO:0009897 external side of plasma
  membrane`. The row's own UniProt SubCell source is backed by detergent
  fractionation, parasite-surface IFAs, and Swiss-Prot's experimentally
  supported `Extracellular side` statement. The exact mature anchor could be a
  single C-terminal helix or a GPI lipid anchor, but both models place the
  ectodomain outside the parasite plasma membrane.
- `GO:0141177 symbiont-mediated evasion of recognition by host innate immune
  effector`: `NEW`, because the knockout and LRIM1/TEP1 rescue experiments
  directly place PIMMS43 in evasion of the mosquito complement-like TEP1
  system.
- No molecular-function term. The direct PIMMS43 ligand or activity remains
  unknown, and the anti-PIMMS43 transmission-blocking data only show that the
  extracellular domain is accessible and important for infection.
- No separate biological-process term for oocyst maturation, sporozoite
  development or infectivity. Complement silencing and hemocoel injection show a
  later requirement after ookinete immune evasion, but the mechanism is still
  unknown and could be downstream of the same surface-sheath defect.
