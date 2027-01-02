# TOR manual deep-research fallback

Automated deep research was attempted for `TRYCR` `TOR` after `just fetch-gene`
and failed because the configured CLI only exposes the `claude_code` provider
while `agentapi` is absent. This manual fallback used the newly cached PubMed
abstracts and the UniProtKB/Swiss-Prot `Q5J7P3` record.

## Functional synthesis

T. cruzi TOR/CRIT is a parasite plasma-membrane complement inhibitor. The 2008
T. cruzi paper found CRIT protein in infectious metacyclic trypomastigotes and
showed that overexpressing the Y-strain CRIT gene increased resistance to
classical- and lectin-pathway complement lysis but not alternative-pathway
lysis. Addition of excess complement C2 restored lytic activity, placing the
protective effect at a C2-dependent surface step.

The 2009 T. cruzi lectin-pathway paper identified that step more directly:
CRIT-derived peptides inhibited C2 binding to the T. cruzi surface, and the
extracellular domain 1 peptide inhibited MASP2 cleavage of C2 and thereby
impaired C3 convertase formation. This supports direct complement binding and
negative regulation of lectin-pathway complement activation.

The earlier Schistosoma TOR and human CRIT papers provide family context. The
Schistosoma TOR paper found the helminth protein at the surface tegumental
plasma membrane and predicted the same extracellular N terminus that later CRIT
work mapped as the C2-binding region. The human CRIT paper established that C2
binds N-terminal extracellular domain 1 and that this blocks C3 convertase
formation. These papers are supportive of the mechanism but do not replace the
species-specific T. cruzi experiments.

## Curation implications

The TreeGrafter `GO:0005765` lysosomal membrane row appears to come from the
lysosomal-associated side of `PTHR12479`. It is inappropriate for T. cruzi
TOR/CRIT, which is curated by UniProt as a cell-membrane protein and whose
C2-dependent function requires surface exposure to host serum complement.

The best current GO molecular-function term is `GO:0001848` complement binding.
`GO:0004875` complement receptor activity is not proposed because GO defines it
as a signaling receptor activity, and the TOR/CRIT literature supports decoy
binding and pathway inhibition rather than transmembrane signaling. GO also
lacks a C2-specific binding term.
