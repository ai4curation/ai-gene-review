# CPB1 notes

Perplexity deep research was unavailable in this runtime, and the only enabled
deep-research provider was `claude_code`; to respect the no-subworker limit, this
review uses a manual literature pass over cached primary papers instead.

## Literature

- Tham et al. 2014 found Aedes aegypti CPB1 in a yeast two-hybrid screen for
  midgut cDNAs encoding DENV2 envelope-protein interactors, confirmed the
  CPB1-E interaction by mammalian two-hybrid and co-immunoprecipitation assays,
  localized the CPB1-E signal to the endoplasmic reticulum of primary mosquito
  midgut cells, and found that CPB1 overexpression in C6/36 mosquito cells
  increased intracellular DENV2 RNA while reducing viral release. PMID:25521592.
- Gavor et al. 2021 solved the Aedes aegypti CPBAe1-potato
  metallocarboxypeptidase inhibitor structure and measured tight PCI inhibition
  of the mosquito enzyme. The paper supports zinc-dependent M14
  metallocarboxypeptidase activity but is cached as abstract-only, so do not use
  it for claims that require the full text. PMID:34658092.
- Gavor et al. 2022 solved full-length procarboxypeptidase B1, showed that the
  activated CPBAe1 mature peptidase domain hydrolyzes both Arg- and
  Lys-substrates, and mapped full-length PCPBAe1 binding to DENV envelope
  protein, virus-like particles, and infectious virions. PMID:34750241.

## Curation notes

- Keep the metallocarboxypeptidase and zinc-ion-binding rows: two structural
  papers directly test catalysis, substrate specificity, zinc coordination, or
  inhibitor binding.
- The experimental ER row is from a DENV midgut-cell interaction assay. CPB1 is
  a signal-peptide preproenzyme, so ER residence should be kept as a directly
  observed DENV-context localization but not promoted to the core location of
  its digestive peptidase activity.
- The PANTHER/CAFA node PTN008524528 already supports CPB1's
  metallocarboxypeptidase activity and proteolysis, but Aedes receives
  TreeGrafter IEAs rather than PAINT IBAs. Record this as a candidate PAINT
  propagation to the Aedes CPB1 terminal if the family is curated.
