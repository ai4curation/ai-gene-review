# DRD1 review notes

## 2026-12-23 review (AI, aminergic GPCR batch)

Sources read:
- `DRD1-uniprot.txt` (P21728): function, activity regulation, subunit, subcellular location, PTM.
- Cached publications, abstract-only unless noted: PMID:2144334, PMID:2168520 (cloning), PMID:1282671, PMID:7838121,
  PMID:7782330, PMID:11500503, PMID:15569306, PMID:17760784, PMID:18403039, PMID:27460146, PMID:32814053,
  PMID:37221270, PMID:1831904, PMID:8301582; full text PMID:33571431, PMID:33571432, PMID:33750903, PMID:34083522,
  PMID:35676276, PMID:35687690 (structures), PMID:20531939, PMID:26182404, PMID:28154160 (cilia), PMID:39083597,
  PMID:24040266 (HEAD only, materialised for validation).
- QuickGO: source annotations behind the ISS/IEA rows for mouse Drd1 (Q61616), rat Drd1 (P18901) and chicken D1A
  (Q7LZ75). PubMed abstracts (not cached, not quoted): PMID:10051231 (rat IEP behind "synapse assembly"),
  PMID:8397294 (chicken retina K+ efflux), PMID:11331877 (DRiP78/DNAJC14 ER retention).
- Reactome R-HSA-379044, R-HSA-744886, R-HSA-744887 cached at HEAD; R-HSA-390835 not cached (reactome.org blocked).

Key findings:
- Core: Gs-coupled dopamine receptor [source: PMID:2144334 "Transient or stable expression of the cloned gene in host cells established specific ligand binding and functional activity characteristic of a D1 dopamine receptor coupled to stimulation of adenylyl cyclase."]; six DRD1-Gs structures define dopamine binding and Gs selectivity
  [source: PMID:33750903 "In the dopamine-bound DRD1 structure, dopamine occupies the OBP composed of residues from TM3, TM5–7 and capped by extracellular loop 2 (ECL2)"].
- Location: plasma membrane (lipid rafts, PMID:15569306) and postsynaptic density of glutamate synapses, stabilised by
  GluN1 [PMID:24040266]; accepted postsynaptic membrane as a core location. Primary cilia kept non-core
  [PMID:20531939, PMID:26182404]; the general cilium row MODIFY to non-motile cilium, as for DRD5.
- PLC coupling and calcium release kept non-core: PLC in L cells [PMID:1282671] but no PI hydrolysis in HEK293, where
  calcium release depends on cAMP [PMID:7838121].

Decisions worth a second look:
- Two BHF-UCL IC rows citing PMID:8301582 (a D3 paper) removed: dopamine metabolic process and regulation of dopamine
  uptake; recorded as WRONG_TERM source defects (resource OTHER, record BHF-UCL; no enum value).
- PMID:1831904 (rat D1B/DRD5 cloning) behind an MGI IDA on human DRD1: row accepted, reference queried (SUSPECTED, CHECK).
- ER, ER membrane and endomembrane system rows marked over-annotated (transit/retention, ER policy); nucleus marked
  over-annotated.
- Synapse assembly (ISS from a rat IEP localisation study) and positive regulation of K+ transport (ISS from chicken
  retina pharmacology) marked over-annotated.
- Mouse knockout-derived behaviour/learning/plasticity rows kept non-core, following DRD4; response to xenobiotic
  stimulus (mouse) also kept non-core under that approach.
- G protein binding terms and the GPCR complex row kept non-core.

Limits: no deep-research file; PANTHER tree unavailable; many papers abstract-only.
