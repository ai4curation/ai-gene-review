# PB47 review notes

## Scope and annotation status

- PB47 is `Q9BMP8` / `PFS47_PLABA` / `PBANKA_1359700`, a reviewed
  Swiss-Prot 6-cys female-gametocyte protein.
- GOA has two UniProtKB-SubCell IEA rows, `GO:0005886 plasma membrane` and
  `GO:0009986 cell surface`, both derived from Swiss-Prot's by-similarity
  `CC SUBCELLULAR LOCATION` statement. The `DR   GO;` lines were not used as
  evidence.
- `just paint-losses PLABA PB47` reported no PANTHER family in the UniProt
  record, so no PANTHER/PAINT node currently exists for a PB47 IBA annotation.

## Deep research

`just deep-research-falcon PLABA PB47 --fallback perplexity-lite` did not
produce a provider research file: the wrapper reported that `falcon` and
`perplexity` were unavailable and that only `claude_code` was available. I used
the cached UniProt record, the full-text `PMID:20386715` cache, and the existing
PLABA gamete-surface reviews directly.

## Literature

Van Dijk et al. disrupted gametocyte-stage P. berghei 6-cys genes and showed
that P47, P230 and P48/45 are all fertility factors
[source: PMID:20386715 "This analysis revealed that in addition to P48/45, two members (P230 and P47) also play an essential role in the process of parasite fertilization."]. The cross-fertilization result split PB47 from the male
P48/45/P230 branch: p47-null males remained fertile but p47-null females did
not [source: PMID:20386715 "In contrast, disruption of P47 results in a strong reduction of female fertility, while males remain unaffected."].

The phenotype is failure of male-female gamete recognition or attachment, not
known membrane fusion or catalytic activity: the study found no fertilization
events and strongly reduced gamete attachments in p47-null preparations
[source: PMID:20386715 "In preparations of gametes of both Δp230 and Δp47 not a single fertilisation event was detected and the number of male and female gamete attachments was drastically reduced"]. It also left PB47's molecular mechanism
open [source: PMID:20386715 "Whether P48/45 and P230 once on the surface of the male gamete directly interact with P47 on the surface of the female gamete is unknown."].

## Curation decisions

- `GO:0005886 plasma membrane` and `GO:0009986 cell surface`: `ACCEPT`. The
  rows map the Swiss-Prot Subcellular Location statement for a predicted
  GPI-anchored female-gametocyte surface protein. The location itself is
  transferred from the P. falciparum ortholog by similarity, so the review does
  not overstate it as directly shown in P. berghei.
- `GO:0009897 external side of plasma membrane`: `NEW`, by IC from the
  predicted GPI anchor and the by-similarity cell-surface statement.
- `GO:0009566 fertilization`: `NEW`. p47-null females are not normally
  recognized or attached by wild-type males, which places PB47 in the
  attachment/recognition phase of fertilization. No molecular-function term is
  proposed because the direct male ligand or PB47-dependent female surface
  ligand is still unknown.

## PANTHER/PAINT follow-up

PB47 has two InterPro 6-cys domain calls but no PANTHER family in UniProtKB
release 2026_05. A candidate PAINT request should ask PANTHER to classify the
Plasmodium P47 branch separately from P48/45, P230 and other 6-cys paralogs;
female fertility and external side of the plasma membrane should be seeded only
where that branching preserves the female-specific P47 biology.
