# ACT1 manual review notes

Falcon and Perplexity Lite deep research failed because only the `claude_code`
provider was available in this recreated checkout. I used the seeded GOA rows,
the ACT1 Swiss-Prot record, the cached PMID:24743229 full text, and the
PMID:21790945 abstract.

## Evidence synthesis

- `PMID:24743229` assayed P. falciparum ACT1, not P. berghei ACT1, for the
  actin I crystal structure, filament morphology, phosphate release and ADP
  oligomerization. The transfer is still strong: the paper reports that the
  P. falciparum and P. berghei actin I counterparts are 99% identical, and the
  same study directly solved P. berghei actin II as the second Plasmodium
  actin structure.
- The same paper also tested P. berghei ACT1 in the act2 locus in vivo. Wild
  type actin I was a poor ACT2 substitute during male gametogenesis, while the
  act1chi D-loop chimera partially rescued exflagellation in an act2-null
  background. That does not prove wild-type ACT1 normally participates in male
  gametogenesis, but it does show that P. berghei actin I was genetically
  tested in the paper.
- The P. berghei ACT1 IDA rows for ATP binding and ATP hydrolysis are therefore
  kept because the claims are conserved actin-family functions, but the
  P. berghei evidence is best described as near-ortholog support from
  P. falciparum rather than as a direct PbACT1 biochemical assay.
- The cached `PMID:21790945` record is abstract-only. Its abstract directly
  supports the broad nucleus and cytoplasm rows for P. berghei ACT1 in male
  gametocytes; no full-text-only localization details were used.

## PANTHER / PAINT follow-up

The PTHR11937 PAINT slice has an ancestral GO:0005200 structural constituent of
cytoskeleton IBD at PTN000940351, seeded by opisthokont and dictyostelid
actins rather than P. falciparum ACT1. The PTHR11937 PAINT slice has a
GO:0015629 actin cytoskeleton IBD at PTN002631484 seeded by P. falciparum ACT1
(UniProtKB:Q8I4X0), but Q4Z1L3 is present only in PTHR11937-entries.csv and
not as a terminal leaf in the local PAINT tree, and PLABA has no exported IBA
rows in QuickGO.

Candidate PAINT request: include the reviewed P. berghei ACT1 protein
UniProtKB:Q4Z1L3 as a terminal member of the conventional-actin branch in
PTHR11937, then inspect whether the structural constituent of cytoskeleton node
and the actin cytoskeleton node should propagate to the P. berghei and
P. vivax ACT1 orthologs once the non-falciparum Plasmodium IBA export gap is
resolved.
