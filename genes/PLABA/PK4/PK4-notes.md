# PK4 notes

## Review scope

PK4 has a compact GOA profile centered on its ER-membrane eIF2alpha kinase
activity. I reviewed the direct P. berghei artemisinin-latency paper
(PMID:29241041), the cached abstract for the earlier blood-stage essentiality
paper (PMID:22355110), the Swiss-Prot A0A509AMC3 record, the existing BIP
review that covered the reciprocal PK4-BIP complex, and the local PTHR11042
PAINT snapshot.

## Main decisions

- The eIF2alpha kinase, serine kinase, serine/threonine kinase, peptidyl-serine
  and peptidyl-threonine rows are retained. Zhang et al. connect PK4 to
  artemisinin-induced eIF2alpha phosphorylation and show that a T2436A
  dominant-negative PK4 mutant ablates PK4 autophosphorylation and reduces
  downstream eIF2alpha phosphorylation. The abstract-only PMID:22355110 cache
  was used only for its abstract statement that PK4 phosphorylates the
  regulatory Ser-59 on Plasmodium eIF2alpha.
- Both ER-membrane rows are retained as the core location. The PMID:29241041
  row is flagged as a likely evidence-code issue because the cached experiment
  directly localized tagged PK4 at the BiP-marked ER rather than perturbing the
  gene product.
- The generic IPI `GO:0005515` row is refined to Hsp70 protein binding:
  the partner is the ER Hsp70 chaperone BIP, and the reciprocal BIP review
  already judged the same paper sufficient for protein kinase binding.
- `GO:0005634` nucleus is removed. PTHR11042 mixes eIF2alpha, Wee1/Myt1 and
  related kinase branches; the current local PAINT snapshot puts nucleus at
  the family root, while P. berghei PK4 is a two-pass ER-membrane protein.
- `GO:0005737` cytoplasm is too general in a eukaryote once ER membrane and the
  cytoplasmic side of the ER membrane are asserted.
- A `NEW` `GO:0098554` cytoplasmic side of endoplasmic reticulum membrane row
  records the inference from direct ER-membrane localization plus the UniProt
  model of a cytosolic C-terminal protein kinase domain.
- UniProt predicts ATP-binding features at 1880..1888 and 1905, both upstream
  of the PRU00159 `DOMAIN 2181..2532` feature. I treated the full kinase
  region as a split, cytosolic N-lobe/C-lobe cassette rather than assuming the
  `DOMAIN` feature contains the ATP loop.

## PAINT request candidate

P. berghei PK4 is not a leaf in the local PTHR11042 PAINT table, which matches
the eukaryotic-pathogens survey result that P. berghei was absent from the PAINT
reference-proteome export. PTHR11042 nevertheless has a supported
`GO:0004694` IBD in a branch seeded by P. falciparum PK4, so a candidate PAINT
request is to add A0A509AMC3 to the PK4 branch and propagate the
eIF2alpha-kinase activity while avoiding family-root cytoplasm/nucleus
localization on apicomplexan ER-membrane PK4 proteins.
