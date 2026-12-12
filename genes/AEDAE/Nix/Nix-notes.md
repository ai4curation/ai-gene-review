# Nix notes

Perplexity deep research was unavailable in this runtime, and the only enabled
deep-research provider was `claude_code`; to respect the no-subworker limit, this
review uses a manual literature pass over cached primary papers instead.

## Literature

- Hall et al. 2015 identified the Aedes aegypti M-locus gene Nix as a distant
  transformer-2-like RRM protein. Nix was male-linked, expressed in early embryos,
  required for male development by CRISPR/Cas9 somatic knockout, and sufficient
  to partially masculinize genetic females when ectopically expressed. Nix
  knockout shifted the downstream sex-determination regulators doublesex and
  fruitless toward female splice forms, supporting a role upstream of
  sex-specific pre-mRNA splicing. PMID:25999371.
- Aryan et al. 2020 stably expressed a Nix transgene from its native promoter
  outside the M-locus and showed that Nix alone converted m/m genetic females
  into fertile phenotypic males. The same paper separated the Nix sex-conversion
  phenotype from the M-locus myosin heavy-chain gene myo-sex, whose knockout
  caused male flightlessness. PMID:32661163.

## Curation notes

- Keep the experimental male-sex-determination, male-sex-differentiation, and
  regulation-of-spliceosomal-mRNA-splicing rows on Hall et al. as the central
  Nix phenotype.
- Keep RNA binding and the broader nucleic acid binding as domain-supported
  RRM-family molecular functions, but treat RNA binding as the informative
  function.
- TreeGrafter placed Nix in a broad RRM/spliceosome PANTHER family
  (PTHR45880), but Nix is a derived mosquito M factor rather than a demonstrated
  U2 snRNP or catalytic spliceosome component. The electronic spliceosome
  cellular-component rows should therefore be removed, and the PAINT question is
  whether the M-locus Nix branch should be blocked from canonical spliceosome
  component propagation.
