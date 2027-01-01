# EPHB1 (P54762) review notes

## Search scope

No provider deep-research file was generated for this gene. Literature was gathered by hand:

- PubMed query `EphB1[Title] AND (ephrin OR ligand OR axon OR chiasm OR spine OR synapse)`
  (50 hits, 2026-12-10); titles screened and the relevant papers fetched with `just fetch-pmid`.
- Aliases checked against UniProt (ELK, EPHT2, HEK6, NET); several older papers use "ELK".
- QuickGO look-ups of the experimental annotations behind the ISS/Ensembl-ortholog rows: mouse
  Ephb1 (Q8CBF3) and rat Ephb1 (P09759).
- `EPHB1-phylo.yaml` for every IBA row; precedent reviews EPHA2, EPHA3, EPHA4.

Papers read: PMID:8798570, 9430661, 9499402, 10205170, 11532925, 11713248, 12093895,
12223469, 12925710, 12971893, 14691139, 15502157, 16723736, 17310244, 18034775, 18057206,
19025592, 19523204, 20458337, 22103419, 24305805, 27446912, 28276447, 37527777.

## Ligand class and receptor activity

- EphB1 is a receptor for transmembrane ephrin-B ligands. Ephrin-B1/Fc stimulation drives its
  ubiquitination and lysosomal degradation [source: PMID:18034775 "stimulation of EphB1 with ephrinB1/Fc led to a marked downregulation of EphB1 protein"]; ephrin-B1 oligomers switch
  its signalling [source: PMID:9499402 "Receptor tyrosine phosphorylation was stimulated by both dimeric and clustered multimeric ephrin-B1"].
- In vivo the preferred ligand at the optic chiasm is ephrin-B2 [source: PMID:22103419 "EphB1 is the preferred receptor of ephrin-B2 and, to a lesser degree, ephrin-B1 in mediating axon guidance at the optic chiasm"]; EphB1 forward signalling, not reverse signalling, is needed [source: PMID:22103419 "reverse signaling through the extracellular domain of EphB1 is not required for proper axon pathfinding of retinal axons at the optic chiasm"].
- Optic chiasm: [source: PMID:12971893 "EphB1 null mice exhibit a dramatically reduced ipsilateral projection"].

## Signalling partners (all IPI rows)

- GRB7 SH2 binds autophosphorylated Tyr-928 [source: PMID:12223469 "This interaction is mediated by the SH2 domain of Grb7 and requires tyrosine autophosphorylation of EphB1"].
- GRB2 and GRB10 SH2 domains bind ligand-activated ELK/EphB1 [source: PMID:8798570 "These findings define ligand-activated interaction between ELK and the SH2 domains of Grb2 and the newly identified Grb10 protein"].
- c-Src, p52Shc, Grb2 [PMID:12925710, full text]: c-Src is a partner and substrate; Shc binds
  through its PTB domain to Tyr-778; Grb2 may be recruited directly or via Shc.
- LMW-PTP (ACP1) [source: PMID:9499402 "The EphB1-binding site for LMW-PTP was mapped and shown to be required for tetrameric ephrin-B1 to recruit LMW-PTP and to promote attachment"].
- Cbl [source: PMID:18034775 "Cbl bound to EphB1 through its tyrosine kinase-binding domain"]; Cbl
  ubiquitinates EphB1, so EPHB1 binds a ubiquitin ligase as its substrate.
- Nck via Tyr-594 activates JNK and cell attachment [source: PMID:9430661 "activation of EphB1 (ELK) by its ligand, ephrin-B1/Fc, recruited Nck to native receptor complexes and activated c-Jun kinase (JNK/SAPK)"].
- EphB1 transphosphorylates the kinase-dead EphB6 [source: PMID:11713248 "EphB1-induced EphB6 phosphorylation was ligand-dependent and required the functional catalytic activity of EphB1"].

## Cellular responses

- ERK activation and chemotaxis via Src/Shc [source: PMID:12925710 "Expression of dominant-negative c-Src significantly reduced EphB1-dependent ERK1/2 activation and chemotaxis"]. In colorectal cancer
  cells, by contrast, wild-type EphB1 suppresses ERK1/2 signalling and migration, and
  cancer-associated mutants lose this [source: PMID:37527777 "CRC-associated mutant EphB1 receptors inhibit signal transducer and activator of transcription 3 and extracellular signal-regulated kinases 1 and 2 signaling"]. So the sign of ERK regulation is context-dependent; the IDA row
  from PMID:12925710 supports positive regulation in its own system.
- Integrin-mediated attachment: [source: PMID:10205170 "EphB1 functions as a 'ligand density sensor' to signal integrin-mediated cell-matrix attachment"].
- Adult neurogenesis (mouse): [source: PMID:18057206 "EphB1 and ephrin-B3 cooperatively regulate the proliferation and migration of neural progenitors in the hippocampus"].
- Spines and synapses (mouse, redundant with EphB2/B3): [source: PMID:14691139 "EphB receptor cell autonomous forward signaling is responsible for dendritic spine formation and synaptic maturation in hippocampal neurons"].
- Pain (mouse): [source: PMID:19025592 "the EphB1 receptor is necessary for development of neuropathic pain"]; spinal LTP at C-fibre synapses [source: PMID:19523204 "targeted mutation of EphB1 receptor prevented induction of LTP"].
- Satellite cells (mouse): expression profiling identified Ephb1 among genes induced with
  satellite cell formation [PMID:27446912].
- Caveolae: [source: PMID:16723736 "We report that EphB1 receptors are localized in caveolae, and directly interact with caveolin-1 upon ligand stimulation"].

## Sources behind Ensembl-ortholog rows that do not hold up

- Cytoplasm (mouse IDA, PMID:12093895): the abstract is about translational control of RFLAT-1
  in T lymphocytes and does not mention Ephb1. A lead only; I cannot see the full text.
- Filopodium tip (mouse IDA, PMID:24305805): a Frizzled3 endocytosis paper; abstract does not
  mention Ephb1.
- Protein-containing complex binding (mouse IPI, PMID:17310244): an ephrinB reverse-signalling
  paper (Grb4/GIT1); the partners are those of ephrin-B, not EphB1.
- Hindbrain tangential cell migration (rat IMP, PMID:28276447): the abstract is about Ascl1
  inducing Ephb2 in migrating cortical interneurons of the dorsal telencephalon.

## Reactome

Extracellular region (R-HSA-3928657, MMP2/9 cleave EPHB) and cytosol (R-HSA-3928656,
gamma-secretase cleaves EPHB2) rows come from events described from EPHB2 data; no EPHB1
cleavage study was found.

## Review round 1 (PR 8230)

- GO:0050965 (IEA, ISS): the over-annotation now quotes the positive baseline result from the cached full text [source: PMID:19025592 "Before receiving CCI treatment, the EphB1-/- and EphB1+/- and the WT mice exhibited similar thermal sensitivity."] instead of arguing from absence.
- GO:0001525 angiogenesis (IDA, PMID:9499402): the background sentence was replaced by the paper's own result [source: PMID:9499402 "only ephrin-B1 multimers (tetramers) promoted endothelial capillary-like assembly, cell attachment, and the recruitment of low-molecular-weight phosphotyrosine phosphatase (LMW-PTP) to receptor complexes"].
- Reactome GO:0005576 and GO:0005829 rows: UNDECIDED changed to MARK_AS_OVER_ANNOTATED. The Reactome entries were read; the events come from EPHB2 data and are applied to the whole EPHB set, so these are set-level over-propagation, not an access problem.
- Added `full_text_request` items for the rows blocked on unavailable full text: filopodium tip (PMID:24305805), cytoplasm (PMID:12093895), hindbrain tangential migration (PMID:28276447), protein-containing complex binding (PMID:17310244), and the second ERK row (PMID:18034775, now quoting its own abstract with a CHECK_FIGURES_TABLES request). Three of these papers have PMC ids, but a re-fetch on 2026-12-11 got abstract only (PMC returns 403 for full text).
