# P4548 notes

## Deep research

`just deep-research-falcon PLABA P4548 --fallback perplexity-lite` did not
produce a provider research file in this checkout because the Falcon and
Perplexity Lite providers were not available; only the `claude_code` provider
was listed by the wrapper. I therefore used the cached GOA-driven abstract,
QuickGO checks and the Swiss-Prot record directly.

## Literature

`PMID:11163248` is the direct experimental source for the four GOA rows. The
AIGR cache is abstract-only, so the review quotes only the abstract. That
abstract states that Pfs48/45 and the P. berghei ortholog Pbs48/45 have a
conserved role in fertilization, that P48/45 is a malaria parasite surface
protein, and that the P. berghei null phenotype is male-specific: mutant male
gametes fail to penetrate otherwise fertile female gametes, greatly reducing
zygote formation and mosquito oocyst development.

UniProt additionally cites `PMID:20386715` for the PB45/48 FUNCTION comment,
but that later paper is not one of the GOA references for this entry. I left it
out of the review until it is cached and read; the 2001 abstract plus
Swiss-Prot record are enough to judge the four current localization rows.

The Swiss-Prot record also transfers a P48/45-P230 heterodimerization statement
from the *P. falciparum* Pfs48/45 record by sequence similarity. I treated that
as a candidate conserved complex that sharpens the MF_DARK gap rather than as
direct support for a new *P. berghei* complex annotation.

## QuickGO and PANTHER

QuickGO returned only the four localization rows seeded into
`P4548-ai-review.yaml` and no biological-process row for `UniProtKB:Q4YSU6`.
It also returned no biological-process rows for the P. falciparum P48/45 entry
`UniProtKB:Q8I6T1` in a direct accession query on 2026-12-08, so the new
fertilization row is not already mirrored on the falciparum ortholog in GOA.
As a positive comparator, the reviewed P. berghei HAP2/GCS1 ortholog
`UniProtKB:Q4YCF6` carries `GO:0009566` by IMP from `PMID:21209845` and
`PMID:29212032`, showing that the broad fertilization term is used for
Plasmodium gamete-surface proteins when the evidence supports it.

`Q4YSU6` (`PBANKA_1359600`) has InterPro cross-references for two 6-Cys
domains, but has no PANTHER family cross-reference in UniProtKB release
2026_04. `just paint-losses PLABA P4548` therefore reports no PANTHER family
in `P4548-uniprot.txt`.

A candidate PAINT request is to classify Plasmodium P48/45 proteins and related
6-Cys gamete-surface proteins in a PANTHER family that can separate the
experimentally male-fertility P48/45 branch from paralogs such as P47, whose
fertility phenotypes are female-biased.
