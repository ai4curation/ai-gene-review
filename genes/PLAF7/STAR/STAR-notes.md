# PF3D7_0104200 / PFA0210c / PfSTART1 notes

Deep research could not run for `PLAF7 STAR`: Falcon and the Perplexity fallback
both failed because only the `claude_code` provider was available through
`agentapi`. I therefore used the GOA-seeded primary papers plus the UniProt-cited
2016 JBC paper and a targeted PubMed/Web search for newer `PFA0210c`,
`PF3D7_0104200` and `PfSTART1` literature.

The 2008 secretome paper identified PFA0210c as a conserved exported protein and
showed that full-length PFA0210c-GFP is exported into the infected erythrocyte,
with signal throughout the erythrocyte compartment and in the PV
[source: PMID:18551176 "Five GFP-fusions, PFA0210c, PFL0600w, PF14_0607, PFD0495c and PFC0435w, were found to be exported to the erythrocyte"]. This supports the PV
and host-cell localization rows but did not identify the direct lipid-transfer
activity.

The 2013 JBC paper is the biochemical anchor. It recognized PF3D7_0104200 as a
START-domain protein, showed that recombinant PFA0210c transfers PC, PI, PE and
sphingomyelin between vesicles, mapped PC transfer to a fragment containing the
START domain, and showed that endogenous protein associates peripherally with
infected-erythrocyte membranes [source: PMID:24043620 "recombinant PFA0210 confirmed that it can transfer phosphatidylcholine, phosphatidylinositol, phosphatidylethanolamine, and sphingomyelin between phospholipid vesicles"] [source: PMID:24043620 "PFA0210c associates with membranes in infected erythrocytes at mature stages of intracellular parasite growth"].

The 2016 follow-up showed that the unusual C-terminal extension conserved in
PFA0210c orthologs negatively regulates phospholipid transfer, and conditional
excision of the P. falciparum gene in early rings caused severe growth and ring
morphology defects [source: PMID:27694132 "the unusual C-terminal extension negatively regulates phospholipid transfer activity"] [source: PMID:27694132 "the protein is essential for growth of the parasite during the clinically relevant asexual blood stage life cycle"].

The 2024 Nat Commun paper renamed the protein PfSTART1 for a drug-target study:
M-833-selected resistant parasites carried START-domain substitutions in
PF3D7_0104200, CRISPR reconstruction of the N309K and N330K substitutions
conferred resistance, and solvent-PISA/ITC assays supported direct aryl amino
acetamide binding [source: PMID:38890312 "Introducing PfSTART1 mutations into wildtype parasites reproduces resistance to M-833"] [source: PMID:38890312 "PfSTART1 binding to the analogues is validated using organic solvent-based Proteome Integral Solubility Alteration"].
This strengthens the early-ring-development model but is pharmacological target
validation rather than a source for a new GO term.

## Curation notes

- The review keeps `gene_symbol: PF3D7_0104200` because that ORF name is the
  GOA and UniProt identifier for Q8I298; `STAR` is the UniProt mnemonic used as
  this review folder's slug.
- `GO:0008525 phosphatidylcholine intramembrane carrier activity` is now the
  wrong term shape for soluble PFA0210c. The original 2013 GOA row appears to
  capture tested PC transfer before the current intramembrane-carrier label. The
  evidence should be represented as soluble `GO:0120019 phosphatidylcholine
  transfer activity`, which QuickGO confirmed is live on 2026-11-29.
- The same substrate assay directly supports existing
  `GO:1904121 phosphatidylethanolamine transfer activity` for PE. Sphingomyelin
  is directly represented by `GO:0140338 sphingomyelin transfer activity`, which
  QuickGO confirmed is live on 2026-11-29.
- The ontology-derived `GO:0034204 lipid translocation` row inherits the same
  problem: PFA0210c moves phospholipids between membranes, not across a single
  bilayer. I corrected this to `GO:0120010 intermembrane phospholipid transfer`.
- The exact in vivo donor and acceptor membranes are still not shown. PFA0210c
  is in the PV, exported into the host erythrocyte compartment, and
  membrane-associated in schizonts, while 2024 inhibitor imaging points toward
  PVM expansion in newly invaded rings. I avoided adding a PVM-organization
  process term until lipid flux is directly connected to a named membrane.
- Q8I298 has no PANTHER family in UniProt and therefore no PTN family from which
  PAINT could propagate the characterized Plasmodium PfSTART1 activity.
