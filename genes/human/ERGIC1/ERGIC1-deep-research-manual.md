# Manual deep research for ERGIC1

Automated provider-backed deep research was attempted on 2026-12-01 but could not run: the sparse checkout first
lacked `templates/gene_research_go_focused.md`, and after restoring `templates/`, the deep-research client
reported that the requested `perplexity` provider was unavailable. I did not invoke the remaining external
`claude_code` provider.

PMID:15308636 identifies ERGIC1 as ERGIC-32 and reports ERGIC/cis-Golgi early-secretory localization, ERV46
binding, increased hErv46 turnover after ERGIC-32 silencing, and a proposed ERGIC-32 role in stabilizing hErv46.
This supports the ER, ERGIC and Golgi membrane localizations retained from UniProt and a protein-stabilization
process row for ERGIC1, but it supports no specific cargo-receptor molecular activity for ERGIC1.

PMID:31142615 supports ERGIC1 as a possible stabilizing part of the ERGIC2/ERGIC3 system rather than as the
best-studied cargo receptor: UniProt summarizes the paper as showing that ERGIC1 may form an
ERGIC1/ERGIC2/ERGIC3 heteromeric complex and directly interacts with ERGIC3.
