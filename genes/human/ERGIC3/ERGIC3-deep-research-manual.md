# Manual deep research for ERGIC3

Automated provider-backed deep research was attempted on 2026-12-01 but could not run: the sparse checkout first
lacked `templates/gene_research_go_focused.md`, and after restoring `templates/`, the deep-research client
reported that the requested `perplexity` provider was unavailable. I did not invoke the remaining external
`claude_code` provider.

PMID:15308636 supports the experimentally tagged UniProt locations for ERGIC3: ERGIC membrane, cis-Golgi network
membrane and endoplasmic reticulum membrane. Its cached abstract describes the human Erv41/Erv46 homologs as
mainly cis-Golgi proteins, so it should not be used by itself as the supporting quote for the root ERGIC
compartment row.

PMID:31142615 is the direct human ERGIC3 cargo-receptor paper used in this review. Its abstract states that
ERGIC2 and ERGIC3 form a heteromeric complex and function as bidirectional cargo receptors, and further reports
that SERPINA1/alpha1-antitrypsin and haptoglobin specifically bind ERGIC3 and have lower secretion after ERGIC3
depletion.
