# PLABA UIS2 notes

## 2026-12-11

- `just fetch-gene PLABA UIS2` seeded the P. berghei ANKA UIS2 review for
  Swiss-Prot `A0A509AQ20` and PlasmoDB locus `PBANKA_1328000`.
- `PMID:26735921` is cached with full text in PMC4712141 and is the only PMID
  cited by the four current GOA rows.
- `just fetch-gene-pmids PLABA UIS2` found no missing PMID caches and did not
  re-fetch the existing `PMID:26735921` cache.
- `just deep-research-falcon PLABA UIS2 --fallback perplexity-lite` failed
  because only `claude_code` was registered as a deep-research provider in this
  environment. The review was therefore curated manually from the cached full
  text, the Swiss-Prot record and the local PANTHER PTHR10161 family files.
- Zhang et al. showed that the UIS2 N-terminus binds phosphorylated eIF2alpha,
  that the recombinant UIS2 phosphatase domain dephosphorylates
  PfeIF2alpha-P, and that the activity has PP2C/PPM-like inhibitor and metal
  preferences: EDTA and Cd2+ sensitive, okadaic-acid insensitive, and strongly
  Mn2+ preferring.
- The UIS2 sporozoite conditional knockout preserved salivary-gland sporozoite
  production but increased eIF2alpha phosphorylation, preserved the crescent
  sporozoite shape after host-cell entry, and blocked liver-stage development.
- P. berghei is still outside the PAINT IBA export described in the Eukaryotic
  Pathogens IXOSC report, so this review does not expect IBA rows. Candidate
  PAINT follow-up is to review whether PANTHER `PTN004128707` should propagate
  `GO:0003993` acid phosphatase activity, `GO:0008198` ferrous iron binding,
  and `GO:0008199` ferric iron binding to the Plasmodium SF14 branch that
  contains UIS2 and GAP50. UIS2 is experimentally a Mn2+-preferring
  protein-serine phosphatase, and the existing PTHR10161 family review already
  flags Plasmodium UIS2 as a reason the acid-phosphatase IBD scope is
  unresolved.
