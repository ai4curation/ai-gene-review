# Human DMRT family module notes

## Boundary

Included: DMRT1, DMRT2, DMRT3, DMRTA1/DMRT4, DMRTA2/DMRT5, DMRTB1/DMRT6 and DMRTC2/DMRT7 — the seven canonical DM-domain DMRT ortholog groups in the assigned human batch. DMRT1 uses the completed review already on main; the other six reviews are in this PR.

Explicitly excluded/deferred: DMRTC1 (alias DMRT8) and DMRTC1B. They belong to the wider HGNC DMRT family group but are tandem X-chromosome duplicates reported to lack a canonical DM DNA-binding domain, and they were outside the DMRT1-DMRT7 scope. They should be curated separately before any claim to a complete HGNC-family module.

## Interpretation

This is a family module, not a single-cell pathway. Annotons are grouped by paralog and developmental context: gonadal DMRT1, somitic DMRT2, neural DMRT3/DMRTA1/DMRTA2, spermatogonial DMRTB1 and XY-body DMRTC2. No sign is transferred between paralogs. DMRTC2 is deliberately modeled as sequence-specific DNA binding at sex chromatin, with accepted NOT Pol II transcription-factor activity.
