# PIAS2 curation notes

## Scope

Deep research through Falcon and the Perplexity fallback failed in this checkout because only
the `claude_code` provider is registered. I therefore used the existing PTHR10782 family
review, the curated PIAS1 review, UniProt, Reactome, and the cached PIAS2 GOA publications as
the recall set.

## Functional synthesis

PIAS2/PIASx is a nuclear SP-RING SUMO E3 ligase with SAP, PINIT, MIZ/SP-RING and SIM regions.
Like PIAS1, it binds UBE2I/Ubc9 and SUMO and catalyses SUMO transfer to nuclear transcription
factors and coregulators. Its best-documented substrates in the GOA set include MDM2, PARK7,
AR, SUZ12, RORA, thyroid hormone receptor, LRH-1/NR5A2, GTF2IRD1 and MDA5.

The PIAS2-alpha isoform is the androgen receptor-interacting protein ARIP3. It represses AR in
reporter assays, and DJ-1 relieves that repression by competing for PIAS2-alpha binding
[PMID:11477070]. PIAS2 also acts more generally as a PIAS-family transcriptional coregulator:
it binds many DNA-binding transcription factors or nuclear receptors directly, and Reactome
uses the beta isoform in several nuclear SUMOylation reactions.

Major row-level decisions:

- Bare `GO:0005515` protein-binding rows were removed under the repository protein-binding
  policy unless the row already had a specific replacement term such as SUMO binding or RNA
  polymerase II-specific DNA-binding transcription factor binding.
- The family-root IBA rows for chromatin, nucleoplasm, protein sumoylation and SUMO ligase
  activity follow the existing `PTHR10782-review.yaml` assessments.
- The `GO:0046426` and `GO:0140416` IBA rows are kept because PIAS2 is in the vertebrate PIAS
  clade covered by the family review's PIAS-only term assessments; the androgen-receptor
  paper provides direct human evidence that PIAS2 can inhibit a transcription regulator.
- Reactome nucleoplasm, protein-sumoylation and SUMO-transferase rows are kept as curated
  pathway steps where the cached Reactome event names PIAS2 as the SUMO E3. They are not used
  to inflate the process beyond `GO:0016925`.
