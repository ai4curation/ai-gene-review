# NTRK3 notes

Manual literature notes for the Trk-family review. The configured deep-research
providers were unavailable in this worker (`openai` and `perplexity` both
reported only `claude_code` as available), so these notes summarize the cached
GOA/UniProt literature directly.

- NTRK3/TrkC is an NT-3-activated receptor tyrosine kinase. Human CHD-variant
  experiments showed that wild-type TrkC autophosphorylates in response to NT-3
  and that a T93M variant reduces ligand-induced Tyr516 phosphorylation and
  downstream AKT/MAPK activation [source: PMID:25196463 "the ability of TrkC to autophosphorylate at this site was significantly impaired by one of the variants"].
- Adenoid cystic carcinoma experiments used ectopic NTRK3 in U2OS cells to show
  NT-3-dependent phosphorylation and activation of Ras, Erk1/2 and Akt. The
  migration, chemotaxis and MAPK/AKT rows from this paper were kept as cancer
  cell readouts rather than as the central function of the receptor
  [source: PMID:23027130 "NT-3 stimulation of U2OS cells with ectopic TrkC expression triggered TrkC phosphorylation and resulted in Ras, Erk 1/2 and Akt activation"].
- NTRK3 has a second, non-catalytic synaptic adhesion role through TrkC
  isoforms that bind PTPRS/RPTP-sigma across the synapse; Reactome captures this
  in the `PTPRS binds NTRK3` event [source: Reactome:R-HSA-6798257 "non-catalytic form acts as a synaptogenic adhesion molecule by binding to axonal Protein receptor-type tyrosine-protein phosphatase sigma"].
- The GOA `cellular response to nerve growth factor stimulus` IBA has been
  removed for NTRK3. The row appears to come from the broad Trk node seeded by
  NTRK1/TrkA evidence, whereas TrkC is activated by NT-3 and should not inherit
  an NGF-specific response without direct evidence.
