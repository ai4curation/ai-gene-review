# B7Q2M2/RU1C review notes

## Research

- `just deep-research-falcon IXOSC B7Q2M2 --fallback perplexity-lite --timeout 900` failed because no usable API-keyed provider was available, so no provider research file was generated.
- `just fetch-gene-pmids IXOSC B7Q2M2` found no PMIDs in the seeded GOA rows.
- `just mod-description-deep-research IXOSC B7Q2M2` skipped IXOSC because no MOD provider is configured for this organism.
- I found no paper that directly assayed I. scapularis B7Q2M2/U1-C molecular activity, U1 snRNP incorporation, or role in pre-mRNA splicing.

## PANTHER / PAINT

- `just phylo IXOSC B7Q2M2` was run against the shared PANTHER 19 sqlite database. B7Q2M2 is the I. scapularis leaf PTN002031149 in PTHR31148:SF1, "U1 SMALL NUCLEAR RIBONUCLEOPROTEIN C".
- B7Q2M2 resolved as a PTHR31148 tree leaf, PTN002031149, before the PAINT-loss check, so the no-loss result is a verified negative rather than a non-leaf query artifact.
- `just paint-losses IXOSC B7Q2M2` reported no IRD or IKR loss on the B7Q2M2 lineage.
- The GO:0005685 U1 snRNP IBA is placed at the PTHR31148 root from four resolved seeds in the Opisthokonts branch that contains B7Q2M2.
- The GO:0000395 mRNA 5'-splice site recognition IBA is placed at the same PTHR31148 root from the budding-yeast YHC1 seed. The seed sits eight steps below the root but remains a one-to-one ortholog of B7Q2M2 by the tree.

## Annotation decisions

- Kept GO:0000395 mRNA 5'-splice site recognition for both the PAINT and electronic rows.
- Kept GO:0005685 U1 snRNP for both the PAINT and electronic rows.
- Kept GO:0000398 mRNA splicing, via spliceosome because U1-C directly participates in an early step in that process.
- Kept GO:0000243 commitment complex and GO:0071004 U2-type prespliceosome as non-core transient complexes that carry U1 snRNP.
- Kept GO:0005634 nucleus as the core location.
- Kept GO:0030619 U1 snRNA binding and GO:0030627 pre-mRNA 5'-splice site binding as the specific RNA contacts.
- Kept GO:0008270 zinc ion binding as a non-core structural cofactor of the N-terminal matrin-type zinc finger.
- Kept GO:0000387 spliceosomal snRNP assembly as non-core: a U1-specific protein that binds U1 snRNA plausibly contributes structure to its particle, but the stable U1 snRNP and 5'-splice-site recognition are the core assertions for B7Q2M2.
- Modified GO:0003729 mRNA binding to GO:0030627 pre-mRNA 5'-splice site binding because the UniRule evidence describes a contact with unspliced pre-mRNA.
- Marked GO:0003676 nucleic acid binding too general because this review keeps the specific U1 snRNA and pre-mRNA 5'-splice-site binding rows.
