# PEX14 notes

2026-12-06: Seeded L. donovani PEX14 with `just fetch-gene LEIDO PEX14`. This created 11 GOA rows and cached PMID:12387850, PMID:18178267, and PMID:29259081 as abstract-only PubMed records.

2026-12-06: Tried `just deep-research-falcon LEIDO PEX14 --fallback perplexity-lite`. Falcon failed because the sparse worktree did not contain `templates/gene_research_go_focused.md`; the fallback then failed because `agentapi` was unavailable and only the `claude_code` provider was visible. I recorded a manual fallback in `PEX14-deep-research-manual.md`.

2026-12-06: Reviewed all 11 existing rows. LdPEX14 is supported as a glycosomal membrane receptor-docking peroxin by the PEX5-binding study, the PEX7-binding study, and the hydrophobic-region/glycosome-mimetic-membrane study. Removed only the uninformative bare `GO:0005515` row, modified `GO:0005102` to `GO:0030674`, and modified generic peroxisomal membrane to the taxon-correct glycosome membrane. PTHR23058 already has PAINT IBDs for the core membrane, importomer, adaptor, and docking terms, so the missing L. donovani IBA rows were left as a PAINT/GO-Central coverage question rather than a biological objection to those transfers.
