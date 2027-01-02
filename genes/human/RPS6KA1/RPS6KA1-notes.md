# RPS6KA1 notes

Automated Falcon/Perplexity deep research could not run in this workspace because those providers were unavailable; this review therefore used manual literature triage from the cached UniProt, GOA, PAINT, Reactome and PMID records.

## Evidence synthesis

- PANTHER places RPS6KA1 in the p90 RSK part of PTHR24351. `GO:0004711` is on PTN001219146, below the broad AGC duplication, and is appropriate for RPS6KA1. `GO:0038202` is instead placed at the Opisthokont node PTN000682103 and seeded by p70 S6K/SCH9-like kinases, so the inherited IBA was marked over-propagated while direct UniProt evidence was used for a separate positive regulation of TORC1 signaling proposal.
- RSK1 is a growth-factor/ERK-activated protein serine/threonine kinase. Its UniProt catalytic record supports ATP-dependent phosphorylation of protein serine and threonine residues, and PMID:10679322 directly showed Rsk1 phosphorylation of BAD in a cell-survival pathway.
- The RSK1 C-terminal tail has both an ERK docking motif and a PDZ-domain-binding motif for substrates such as MAGI-1 [source: PMID:29083550 "Extracellular signal-regulated kinase 2 (ERK2) recognizes a linear-binding motif at the C-terminal tail (CTT) of ribosomal S6 kinase 1 (RSK1)"] [source: PMID:29083550 "The CTT also contains a classical PDZ domain-binding motif which binds RSK substrates"]. Those specific binding rows were kept as non-core; bare `GO:0005515` rows were removed under the protein-binding policy.
- PMID:35772404 is a p70 S6K paper: the methods identify siRNAs against `S6K1` and `S6K2`, not p90 RSK1. The RPS6KA1 row for negative TOR signaling from that paper was removed, while the true broad protein-phosphorylation row was retained with the reference error flagged as a UniProt source defect.
- The UniProt row for positive regulation of hepatic stellate-cell activation cites PMID:10679322, but that paper supports an RSK1/BAD survival mechanism. The RPS6KA1 UniProt FUNCTION block instead assigns the CEBPB/hepatic-stellate-cell survival claim to PMID:11684016, so the specialized hepatic-stellate row is unresolved with a confirmed wrong-reference repointing query.
