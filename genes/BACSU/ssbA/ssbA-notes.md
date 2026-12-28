# ssbA research and annotation review

## 2026-11-06

Identity: P37455, BACSU, B. subtilis strain 168, taxon 224308. Current UniProt response and untouched fetch-gene seed are archived in `.cache/module-audit-logs/chromosomal-replication-20261106/bacillus-baseline.json`. Original 9 annotation payloads and raw files remain unchanged.

SsbA is the principal single-stranded DNA-binding protein of Bacillus subtilis. It coats exposed single-stranded DNA during replication and recruits or regulates DNA-processing partners through its C-terminal region. SsbA also participates directly in recombination and repair, including activation of RecA-mediated strand exchange with DprA and stimulation of RecQ helicase.

The genuine default Falcon attempt failed with HTTP403 authentication/access failure; no provider report was authored or substituted. This document and the review are manual research. PAINT lineage check: no IRD or IKR on the resolved lineage. No donor-count argument was used.

PMID20122408 was fetched normally (abstract-only cache); the full author-hosted PDF including supplement was inspected at https://www.colorado.edu/lab/mchenry/sites/default/files/attached-files/2010_23702_mc_37_273.pdf . Its Methods explicitly specify native strain168 sequences without appended tags. The reconstitution is a PriA-dependent flapped-minicircle replication-fork assay, not oriC initiation or complete Okazaki-fragment maturation. Source-download checksum and provenance are in the shared audit cache; the publisher PDF is not redistributed in this gene directory.

Current GO was checked directly through QuickGO. GO0003896 is obsolete as equivalent to DNA-directed RNA polymerase activity; primase context therefore belongs with GO0003899 and primer synthesis. GO0003689 describes clamp loading, GO0030337 polymerase processivity. GO1990100/1990156 use E. coli protein names; in Bacillus the helicase is DnaC and the AAA+ loader is DnaI. Bacillus DnaB is an accessory loader. GO7770122 is MCM-specific and is not assigned to bacterial loaders.

## Row decisions

- 0: GO:0003697 (IBA, GO_REF:0000033): ACCEPT. SsbA is the principal single-stranded DNA-binding protein of Bacillus subtilis. It coats exposed single-stranded DNA during replication and recruits or regulates DNA-processing partners through its C-terminal region. SsbA also participates directly in recombination and repair, including activation of RecA-mediated strand exchange with DprA and stimulation of RecQ helicase. This assignment refers to this protein’s molecular action, with biochemical or curated family evidence as cited.
- 1: GO:0003697 (IEA, GO_REF:0000120): ACCEPT. SsbA is the principal single-stranded DNA-binding protein of Bacillus subtilis. It coats exposed single-stranded DNA during replication and recruits or regulates DNA-processing partners through its C-terminal region. SsbA also participates directly in recombination and repair, including activation of RecA-mediated strand exchange with DprA and stimulation of RecQ helicase. This assignment refers to this protein’s molecular action, with biochemical or curated family evidence as cited.
- 2: GO:0006260 (IBA, GO_REF:0000033): ACCEPT. SsbA is the principal single-stranded DNA-binding protein of Bacillus subtilis. It coats exposed single-stranded DNA during replication and recruits or regulates DNA-processing partners through its C-terminal region. SsbA also participates directly in recombination and repair, including activation of RecA-mediated strand exchange with DprA and stimulation of RecQ helicase. Purified-component experiments or direct DNA engagement establish a molecular role; process participation is not inferred solely from essentiality. The specific division of labor is retained in the core function.
- 3: GO:0006260 (IEA, GO_REF:0000120): ACCEPT. SsbA is the principal single-stranded DNA-binding protein of Bacillus subtilis. It coats exposed single-stranded DNA during replication and recruits or regulates DNA-processing partners through its C-terminal region. SsbA also participates directly in recombination and repair, including activation of RecA-mediated strand exchange with DprA and stimulation of RecQ helicase. Purified-component experiments or direct DNA engagement establish a molecular role; process participation is not inferred solely from essentiality. The specific division of labor is retained in the core function.
- 4: GO:0006281 (IEA, GO_REF:0000104): ACCEPT. SsbA provides the ssDNA-bound platform and stimulates processing partners; LigA seals DNA nicks. These are biochemical contributions rather than merely consequences of a knockout.
- 5: GO:0006310 (IEA, GO_REF:0000104): ACCEPT. SsbA provides the ssDNA-bound platform and stimulates processing partners; LigA seals DNA nicks. These are biochemical contributions rather than merely consequences of a knockout.
- 6: GO:0008047 (IBA, GO_REF:0000033): ACCEPT. SsbA stimulates RecQ helicase and, with DprA, supports RecA strand exchange. The broad activator term is retained because it spans multiple experimentally established partners rather than being reduced to only one.
- 7: GO:0009295 (IBA, GO_REF:0000033): ACCEPT. This location is consistent with the protein’s chromosome-associated work. SsbA coats the DNA at active chromosomal replication forks and is localized to the nucleoid.
- 8: GO:0009295 (IEA, GO_REF:0000044): ACCEPT. This location is consistent with the protein’s chromosome-associated work. SsbA coats the DNA at active chromosomal replication forks and is localized to the nucleoid.

## Evidence boundaries


## 2026-12-13 IBA propagation audit (Batch M)
- Generated `ssbA-phylo.yaml` (PANTHER 19.0, `PTHR10302`, LUCA root `PTN000033807`, 347 leaves).
- Added `propagation_review` across all four `IBA` rows (`GO:0003697`, `GO:0006260`, `GO:0008047`, `GO:0009295` — all `NO_FAILURE_CORE`). Notably, `GO:0006260` (`DNA replication`) is seeded solely by Bilateria mitochondrial SSBs (human `SSBP1` `Q04837`, 28.4% identity, and fly `mtSSB` `FBgn0010438`, 29.6% identity), while `GO:0009295` (`nucleoid`) bridges bacterial chromosomal nucleoid (`E. coli` `P0AGE0`, 35.1% identity) and mitochondrial nucleoid SSBs across endosymbiosis.
