# NTRK1 notes

Manual literature notes for the Trk-family review. The configured deep-research
providers were unavailable in this worker (`openai` and `perplexity` both
reported only `claude_code` as available), so these notes summarize the cached
GOA/UniProt literature directly.

- NTRK1/TrkA is the high-affinity NGF receptor. NGF binding to gp140trk/NTRK1
  is sufficient to induce receptor tyrosine phosphorylation with or without
  p75/NGFR, NGF-TrkA complexes internalize rapidly, and wild-type receptors can
  trans-phosphorylate kinase-dead receptors in a homodimeric or oligomeric
  receptor complex [source: PMID:1281417 "NGF binds to gp140trk with picomolar affinity and induces its phosphorylation on tyrosine residues"].
- The 2004 neuroblastoma study distinguishes canonical NGF-responsive TrkA-I
  from the TrkAIII splice form. TrkAIII is NGF-unresponsive, has spontaneous
  kinase activity, and shifts output toward PI3K/AKT/NF-kB rather than
  Ras/MAPK, so rows from that paper were kept as downstream or isoform-specific
  context rather than used to redefine the normal receptor function
  [source: PMID:15488758 "This NGF-unresponsive isoform is oncogenic in NIH3T3 cells"].
- NTRK1 is a plasma-membrane, single-pass type I membrane receptor that is
  internalized into signaling endosomes after NGF or NT-3 stimulation; UniProt
  summarizes early-, late- and recycling-endosome membrane localization based
  largely on rodent TrkA work [source: file:human/NTRK1/NTRK1-uniprot.txt "Internalized to endosomes upon binding of NGF or NTF3"].
- The stray `GO:0005004`/`GO:0048013` ephrin receptor pair comes from an
  electronic transfer through rat Ntrk1, not from NTRK1 ligand biology. It was
  removed rather than generalized because TrkA is a neurotrophin receptor, not
  a GPI-linked ephrin receptor.

## 2026-12-20 · The Ras assay in TrkAI and TrkAIII cells

Tacconelli et al. compared NGF-responsive TrkAI with TrkAIII and Trk-T3 in SH-SY5Y neuroblastoma cells. Figure 4C measured Ras-GTP by Ras-binding-domain pull-down. NGF increased the signal only in TrkAI cells. NGF increased ERK1/2 phosphorylation in the TrkAI transfectants in Figure 4D. In Figure 4E NGF induced neurite formation in the TrkAI transfectants. The authors describe Figure 4C with “In a Ras binding domain pull-down assay” and NGF in Figure 4D as treatment “which induced relatively high-level p44/p42 Erk phosphorylation in TrkAI transfectants”. The biochemical distinction matters for GO:0043547 because the pull-down measured the active Ras pool, whereas the molecular activity of a GTPase is hydrolysis. [Tacconelli et al., results accompanying Figure 4C–E](https://www.cell.com/article/S1535610804002715/pdf#page=6)
