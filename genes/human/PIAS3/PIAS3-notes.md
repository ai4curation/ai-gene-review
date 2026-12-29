# PIAS3 curation notes

## Scope

Deep research through the standard remote providers was unavailable from this checkout, so this
review relies on the existing PIAS/Siz PANTHER family review, the curated PIAS1 review, UniProt,
Reactome, and the PIAS3 GOA publication cache.

## Functional synthesis

PIAS3 is the PIAS paralog that most directly matches the family's founding STAT-inhibitor
activity. It blocks STAT3 DNA binding and STAT3-mediated transcription in the founding paper
[PMID:9388184, cited in the PTHR10782 family review], represses MITF, and retains the conserved
SAP/PINIT/SP-RING architecture that supports PIAS-family nuclear SUMO E3 ligase activity.

GOA also captures PIAS3 as an E3 for several nuclear transcriptional regulators and chromatin
proteins: RORA, MTA1, Aurora-B/CDCA8, NRIP1, MBD1, ESR1, NR5A1, PGR, RELA and MITF in
Reactome. The MTA1 abstract directly says PIAS proteins enhance SUMOylation of MTA1
[PMID:21965678], and the RORalpha abstract directly names PIAS3 as enhancing RORalpha
SUMOylation [PMID:19041634].

Major row-level decisions:

- Family-root IBA rows are harmonized with PIAS2 and PIAS4, using the existing PTHR10782
  family review as the clade-level evidence.
- Direct and Reactome SUMO transferase/protein-sumoylation rows are accepted when they place
  PIAS3 as the E3 for a named substrate; the broad protein-sumoylation term is the process
  counterpart of the enzyme activity, not a mere downstream phenotype.
- Synaptic mouse-Compara rows are kept as non-core or left undecided only where no cached
  human PIAS3 evidence connects the protein to that synaptic compartment.
- High-throughput or generic `GO:0005515` IPI rows are removed under the protein-binding
  policy unless the interaction supports a more specific term already present in the review.
