# P45520 notes

## Literature

- `just deep-research LEIMA P45520 --provider perplexity` failed because only
  the `claude_code` provider is exposed in this runtime. I therefore reviewed
  the seeded GOA rows, the UniProt P45520 record, the cached PTHR11937 family
  files and the Leishmania actin literature manually.
- PMID:8112581 cloned the `L. major` actin gene and reported that genomic
  Southern analysis was consistent with a single-copy gene.
- PMID:14747148 localized the close `L. donovani` actin ortholog in promastigote
  and amastigote stages and reported pools in the flagellum, flagellar pocket,
  nucleus, kinetoplast and membrane-associated compartments. That is useful
  ortholog evidence for candidate Leishmania actin locations, but it is not a
  direct assay of the `L. major` P45520 product.
- PMID:18539603 assayed His-tagged recombinant `L. donovani` actin and found
  Mg2+/ATP-dependent polymerization, filament bundles in a restricted pH range
  and elevated ATPase activity during polymerization. PMID:35705539 later showed
  with untagged `L. major` actin that LmActin forms long single filaments under
  standard actin polymerization conditions, making the direct L. major paper the
  better source for the new structural-constituent annotation.
- PMID:20147461 found that recombinant `L. donovani` actin binds and nicks kDNA
  in vitro and associated actin with the kDNA disc by ChIP, but the paper's
  bacterial topoisomerase II and DNA-nicking assays leave kDNA remodeling a
  candidate in vivo function for P45520.
- PMID:35705539 is the main direct `L. major` actin paper. Kotila et al. purified
  LmjF.04.1230 actin, showed that it polymerizes into long filaments, measured
  unusually rapid barbed- and pointed-end depolymerization, and solved
  high-resolution structures for ADP, ADP-Pi and cofilin-bound filaments.
- PMID:38340794 solved the `L. major` profilin:actin structure and showed that a
  parasite-specific WH2-like profilin motif increases LmActin binding and
  nucleotide exchange.
- PMID:41011848 is a 2025 review of Leishmania actin and actin-binding proteins.
  It is useful for knowledge gaps around nucleation, formin regulation and
  amastigote actin biology, but the GO rows in this review are supported by the
  direct L. major primary papers where possible.

## PAINT scope

Candidate PAINT/GO-Central scope lead: P45520 appears in the committed PTHR11937
member table, but `just paint-losses LEIMA P45520` reports that P45520 is not a
leaf of the cached PANTHER tree and therefore cannot check whether
conventional-actin PAINT rows would reach this accession.

The PTHR11937 PAINT snapshot carries an ancestral IBD for `GO:0005200` at
`PTN000940351`, plus downstream IRD losses against that structural-constituent
assertion in actin-related-protein clades such as ARP1, ARP2, ARP3 and ARP6/10.
It also carries a conventional-actin `GO:0015629` actin cytoskeleton IBD at
`PTN002631484`. The committed PTHR11937 review currently assesses only the ARP
structural-constituent losses, not the conventional actin clade or the P45520
leaf mismatch.

## Annotation decisions

- Mark `GO:0005856` cytoskeleton too general because P45520 is a conventional
  actin and the review adds the more informative `GO:0015629` actin
  cytoskeleton location.
- Keep `GO:0016887` ATP hydrolysis activity from the P. falciparum actin ISS
  donor.
  Actin ATP hydrolysis is conserved and directly tied to P45520 filament
  turnover.
- Add `GO:0005200` structural constituent of cytoskeleton from direct `L. major`
  filament biochemistry and structures.
- Add `GO:0015629` actin cytoskeleton from the conventional-actin PAINT node
  while recording the P45520 TreeGrafter/leaf export gap as a PAINT question.

No process annotation for endocytosis, flagellum assembly or kinetoplast DNA
remodeling is added: the direct `L. major` work is in vitro or structural, while
the cellular work tests close `L. donovani` orthologs or actin regulators.
