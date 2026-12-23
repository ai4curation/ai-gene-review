# OTUB1 review notes

## 2026-12-23 review (AI, mTORC1-linked enzymes batch)

Sources read:
- `OTUB1-uniprot.txt` (Q96FW1): two FUNCTION blocks (catalytic K48 arm; non-catalytic E2-inhibition arm, including
  RPTOR and DEPTOR), CATALYTIC ACTIVITY, ACTIVITY REGULATION (free ubiquitin as allosteric regulator), SUBUNIT,
  INTERACTION table (used only to map partner accessions to symbols), SUBCELLULAR LOCATION (cytoplasm, by similarity).
- Cached publications: PMID:19211026, PMID:22124327, PMID:23533145, PMID:23827681, PMID:26752685, PMID:31515488
  (full text); PMID:16364312, PMID:18954305, PMID:19056867, PMID:19549727, PMID:20725033, PMID:21900206,
  PMID:23524849, PMID:35927303 (abstract only); the interactome papers 25416956, 28514442, 32296183, 32814053,
  33961781. PMID:33421002 (OTUD6B methods chapter) is not cached anywhere; its title was taken from PubMed.
- Reactome R-HSA-6783238, R-HSA-5690196, R-HSA-5690843 (titles from the HEAD cache).
- PANTHER tree not reachable; both IBA rows (PTN000309332, PTN008544236) agree with direct human evidence and were
  not overruled.

Key findings:
- Two core functions: (1) K48-specific cysteine deubiquitinase (bidentate ubiquitin binding, narrow P1' site)
  [PMID:19211026, PMID:18954305, PMID:23524849]; (2) catalysis-independent inhibitor of E2 enzymes (UBC13/UBE2N,
  UBE2D/UBE2E families), switched on by free ubiquitin [PMID:20725033, PMID:22124327].
- mTORC1 link: Src/SRMS phosphorylation of OTUB1 Tyr-26 stabilizes RPTOR [PMID:35927303]; kept non-core because it is
  one substrate-specific output, conditional on a phosphosite, and UniProt also records the opposite effect via
  DEPTOR [PubMed:29382726, not cited: no cached text].

Decisions:
- 86 bare GO:0005515 rows REMOVE, grouped by partner and naming each (54 distinct partner accessions; 40 rows come
  from the PMID:32814053 neurodegeneration interactome alone). The UBE2D/UBE2E rows say where the informative claim
  now lives.
- GO:0031625 ubiquitin protein ligase binding (UBE2N) MODIFY to GO:0031624 ubiquitin conjugating enzyme binding:
  checked both definitions on QuickGO — GO:0031625 is "any of the E3 proteins", GO:0031624 "any of the E2 proteins",
  and UBE2N/UBC13 is an E2. Filed as a WRONG_TERM source defect against GOA_EBI, confidence PROBABLE, requested_change
  REPOINT (the abstract alone was read, so not CONFIRMED).
- deNEDDylase activity KEEP_AS_NON_CORE: assayed, but much weaker than the K48 activity, no cellular NEDD8 substrate
  known, and dedicated deNEDDylases exist (promiscuous-activity tiers).
- Extracellular exosome (two HDA proteomics rows) MARK_AS_OVER_ANNOTATED: cytoplasmic enzyme, vesicle-fraction
  carry-over, no function or residence shown.
- Cytoplasm rows TOO_GENERAL (cytosol kept with the same qualifier; both rows propagated, so not MODIFY);
  hydrolase activity TOO_GENERAL beside cysteine-type deubiquitinase activity.
- Nucleoplasm (Reactome TAS) KEEP_AS_NON_CORE: chromatin work implies a nuclear pool, but UniProt records only
  cytoplasm and no direct assay is cited.

Limits: several key papers abstract-only (18954305, 20725033, 35927303); PMID:29382726 (DEPTOR) has no cached text,
so the DEPTOR arm is mentioned only through the UniProt FUNCTION text; PANTHER unreachable.
