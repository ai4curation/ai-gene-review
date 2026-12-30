# Q4PMC9 / PNO1 review notes

## Research

- `just deep-research IXOSC Q4PMC9 --provider perplexity` failed because this
  checkout only exposed the `claude_code` deep-research provider.
- `just fetch-gene-pmids IXOSC Q4PMC9` found no PMIDs in the seeded
  `Q4PMC9-ai-review.yaml`.
- I found no paper that directly assayed I. scapularis Q4PMC9 localization, RNA
  binding, NOB1 interaction, or role in 18S pre-rRNA processing. UniProt has
  only the Ribeiro et al. salivary gland transcript catalog on the Q4PMC9 entry.
- PMIDs 12736301, 15497447, 21075849 and 32129764 were already present in the
  shared publication cache and provide primary human and yeast PNO1/Dim2
  evidence for nucleolar localization, pre-18S rRNA processing, cytoplasmic
  pre-40S particle membership and NOB1-related small-subunit maturation.

## PANTHER / PAINT

- `just phylo IXOSC Q4PMC9` was run against the shared PANTHER 19 sqlite
  database. Q4PMC9 is the I. scapularis leaf PTN008543083 in PTHR12826:SF13,
  "RNA-BINDING PROTEIN PNO1".
- `just paint-losses IXOSC Q4PMC9` reported no IRD or IKR loss on the Q4PMC9
  lineage.
- The only PAINT row is GO:0005634 nucleus, placed at PTN000302633, a
  eukaryotic node. Human Q9NRX1 is the nearest seed, and budding yeast, fission
  yeast and trypanosome PNO1-family proteins also seed the node.

## Annotation decisions

- Accepted the InterPro2GO GO:0003723 RNA binding row because Q4PMC9 carries
  conserved type-I KH domains and the PNO1 subfamily assignment.
- Accepted the PANTHER and TreeGrafter GO:0005634 nucleus rows as broad but
  correct transfers for a conserved nuclear/nucleolar PNO1-family protein.
- Accepted both GO:0005730 nucleolus rows based on the UniProt SubCell
  inference and the manually transferred human PNO1 localization.
- Kept the lone ARBA GO:0005737 cytoplasm row as non-core because cached human
  evidence supports DIM2/PNO1 transit on cytoplasmic pre-40S particles, but the
  cytoplasmic pool is transient rather than the dominant site of PNO1 activity.
- Modified ARBA GO:0042254 ribosome biogenesis to GO:0042274 ribosomal small
  subunit biogenesis, the more specific process supported by yeast
  Rrp20/Dim2-family evidence.
