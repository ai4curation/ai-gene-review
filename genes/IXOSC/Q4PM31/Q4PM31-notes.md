# RS3A/Q4PM31 review notes

## Research

- `just deep-research-falcon IXOSC Q4PM31 --fallback perplexity-lite` failed because this checkout only exposed the `claude_code` deep-research provider; the fallback Perplexity provider was unavailable too.
- `just fetch-gene-pmids IXOSC Q4PM31` found no PMIDs in the seeded GOA rows.
- I found no paper that directly assayed I. scapularis Q4PM31/RS3A molecular activity, subunit incorporation, or role in cytoplasmic translation; the only accession-specific publication in UniProt is the Ribeiro et al. salivary gland EST catalog.

## PANTHER / PAINT

- `just phylo IXOSC Q4PM31` was run against the shared PANTHER 19 sqlite database. Q4PM31 is the I. scapularis leaf PTN008527969 in PTHR11830:SF0, "SMALL RIBOSOMAL SUBUNIT PROTEIN ES1".
- `just paint-losses IXOSC Q4PM31` reported no IRD or IKR loss on the Q4PM31 lineage.
- The GO:0003735 structural constituent of ribosome IBA is placed at the PTHR11830 root, but all resolved seeds sit in the Eukaryota branch that contains Q4PM31; the closest seed is the Drosophila ortholog at the Arthropoda node.
- The GO:0005829 cytosol IBA is placed at the PTHR11830 root, with five orthologous eS1 seeds plus one distant CYLD-family paralog seed; Q4PM31 is inside the Opisthokonts branch spanned by all seeds.
- The GO:0006412 translation IBA is placed at the PTHR11830 root from a single human RPSA seed. The term is correct but should be refined for Q4PM31 to GO:0002181 cytoplasmic translation because the tick protein is a eukaryotic cytosolic small-ribosomal-subunit protein.
- PTHR11830's PAINT slice has IBD rows only for GO:0005829, GO:0003735 and GO:0006412; there is no missed GO:0022627 or GO:0002181 IBD.

## Annotation decisions

- Accepted GO:0003735 structural constituent of ribosome for both the PAINT and electronic rows.
- Accepted the GO:0005829 cytosol IBA and the GO:0022627 cytosolic small ribosomal subunit UniRule row.
- Marked the broad GO:0005737 cytoplasm row as too general because the review accepts the more specific cytosol and cytosolic small ribosomal subunit terms.
- Modified GO:0005840 ribosome to the accepted GO:0022627 cytosolic small ribosomal subunit term.
- Modified both generic GO:0006412 translation rows to GO:0002181 cytoplasmic translation and proposed that specific term as a new row.
