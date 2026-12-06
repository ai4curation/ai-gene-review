# KMT5A manual review notes

## Scope

- Seed: KMT5A, UniProt Q9NQR1, reviewed human Swiss-Prot.
- PANTHER: PTHR46167, subfamily PTHR46167:SF1. The cached family member table has one human member, KMT5A.
- Deep research could not be generated in this environment because the only available provider was `claude_code`; this review was built manually from the cached UniProt, GOA, PAINT, Reactome and primary PMID records.

## Curation summary

- Core activity: KMT5A/SET8/PR-Set7 is a nucleosome-preferred histone H4 lysine 20 monomethyltransferase. Multiple experimental rows already capture the exact `GO:0140944` term. The parent H4K20 and histone H4 methyltransferase rows are therefore refined to the monomethylation term rather than treated as distinct functions.
- Non-histone protein methylation: SET8 monomethylates TP53 at K382 [PMID:17707234, "SET8 specifically monomethylates p53 at lysine 382"]. This is a real secondary protein-lysine methyltransferase activity and explains the p53 regulatory rows, but it is not the conserved core function of the family.
- Chromatin and chromosomes: the H4K20me1 reaction occurs on nucleosomal H4 and supports mitotic chromosome condensation through the H4K20me1-dependent Reactome prophase-condensation event. Broad nuclear and chromosomal location rows are retained; exact nucleoplasm rows are left undecided where the local Reactome/HPA cache did not expose text saying "nucleoplasm".
- PAINT: PTHR46167 has a single IBD node, PTN002920257. The node is well placed for H4K20 methyltransferase activity, nuclear localization, negative transcriptional regulation, and broad chromosome condensation. Its Drosophila-seeded `polytene chromosome` assertion cannot apply to human, and its Drosophila-seeded `heterochromatin formation` assertion overstates the direct human KMT5A role because KMT5A writes H4K20me1 rather than the H4K20me2/3 constitutive-heterochromatin marks.
- Protein binding: the bare `GO:0005515` rows were removed when the cached source explicitly supports the interaction and a more informative activity is already represented, or left undecided when the cached record is abstract-only or lacks the specific partner evidence.
