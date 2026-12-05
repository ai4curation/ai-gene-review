# KMP-11 - Trypanosoma cruzi - curation notes

## Scope

- UniProt Q9U6Z1 is the reviewed KM11_TRYCR entry. The entry has gene name
  `KMP-11` and synonym `KMP11`.
- `just fetch-gene TRYCR Q9U6Z1 --alias KMP-11` seeded seven GOA rows from the
  exact reviewed accession and cached PMID:10668791.
- `just deep-research TRYCR KMP-11 --provider perplexity` could not run in this
  environment on 2026-12-05: the deep-research client exposed only
  `claude_code`, `perplexity` was unavailable, and `agentapi` was not installed.
  The manual fallback is in `KMP-11-deep-research-manual.md`.

## Evidence

- PMID:10668791 is abstract-only in the local cache. The abstract reports that
  western blotting and immunoelectron microscopy placed KMP-11 in the
  cytoskeleton structure.
- PMID:10668791 also reports steady-state KMP-11 transcript regulation and
  vinblastine-dependent down-regulation of de novo KMP-11 synthesis without a
  comparable drop in steady-state mRNA. The cached abstract does not show an
  assay in which KMP-11 perturbs cytoskeleton organization or parasite motility.
- PMID:11298135 is abstract-only in the local cache. The abstract maps KMP-11
  antigenic determinants and shows that a C-terminal linear determinant is
  recognized by sera from Chagas disease patients.
- PMID:42402989 is cached with full text. Its direct localization and RNAi
  experiments assay *T. brucei* KMP11. Its *T. cruzi* experiment expresses the
  p197cruzi alpha-helical domain in a *T. brucei* p197 RNAi background and
  shows that p197cruzi recruits KMP11 in the heterologous system.

## Annotation decisions

- Modify the electronic `GO:0005856` cytoskeleton row to
  `GO:0015630` microtubule cytoskeleton. The UniProt SubCell source is grounded
  in the same 2000 direct localization paper as the existing microtubule
  cytoskeleton row and the UniProt note already resolves the broad cytoskeleton
  call to microtubule association.
- Leave the IDA `GO:0007010` cytoskeleton organization row undecided. The
  abstract supports cytoskeletal localization and vinblastine-correlated
  translational regulation, but it is not enough to verify the biological
  process assertion.
- Remove the InterPro2GO `GO:0006952` defense response and `GO:0008284`
  positive regulation of cell population proliferation rows. The cached
  *T. cruzi* antigenicity paper supports host recognition of KMP-11, not direct
  execution of those host immune processes by the parasite protein.
- Accept the direct `GO:0015630` microtubule cytoskeleton row. It is supported
  by the direct 2000 immunoelectron and western-blotting evidence and by
  conserved cytoskeletal engagement in trypanosome KMP11.
- Leave the NAS `GO:0044409` symbiont entry into host and `GO:0060285`
  cilium-dependent cell motility rows undecided. UniProt frames parasite
  mobility and host attachment as "may be involved"; the cached abstract of the
  cited paper does not show direct motility or host-entry experiments.

## PANTHER

- Q9U6Z1 has Pfam PF03037 and InterPro IPR004132 KMP11 family entries, but no
  PANTHER entry. No candidate PAINT request is recorded because there is no
  current PANTHER family or PTN node to correct.
