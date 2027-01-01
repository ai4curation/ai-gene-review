# EPHA2 (P29317) curation notes

## Research scope (2026-12-11)

No provider deep-research file exists for this gene; no deep-research API was available. The
literature work below was done by hand:

- Read every cached publication cited by the GOA file (`publications/PMID_*.md`); full text was
  available for PMID:18794797, 18948590, 19581412, 20223987, 20228801, 20679435, 20861311,
  21423176, 22036564, 22244754, 22939624, 24002999, 25468996, 26158630, 27385333, 28065597,
  33961781, 34067457, 35384245 and 35922511. The others are abstract-only.
- Fetched PMID:23358419 (cited by GOA, missing from the cache; abstract only).
- PubMed query `EphA2 AND ephrin-B` (8 hits, titles screened) and `EphA3 AND (ephrin-B2 OR
  ephrin-B3 OR ephrinB)` (19 hits) to check for cross-class ligands; fetched PMID:27533087.
- UniProt entry P29317 (`EPHA2-uniprot.txt`) and the PANTHER placement in `EPHA2-phylo.yaml`
  (family PTHR24416, subfamily SF306).

## Ligand class

- EPHA2 is an ephrin-A receptor. Ephrin-A1 activation of endogenous EPHA2 recruits SHP2 and
  inactivates integrins [source: PMID:10655584 "Within one minute after stimulation of EphA2 with its ligand, ephrin-A1, the protein tyrosine phosphatase SHP2 is recruited to EphA2"].
- Structures with ephrin-A1 and ephrin-A5 [source: PMID:19525919 "we present the crystal structures of an A-class complex between EphA2 and ephrin-A1 and of unbound EphA2"] [source: PMID:20505120 "complexes with ephrin-A1 and A5 as the base unit of an Eph cluster"].
- Ephrin-B3 binds EPHA2 in lung cancer cells [source: PMID:27533087 "We demonstrate that Ephrin B3 directly binds the EphAs EphA2, EphA3, EphA4, and EphA5"]; the abstract does not show
  ephrin-B3-driven EPHA2 kinase activation, so no ephrin-B receptor term is proposed.
- Under the GO decision that ligand-named receptor terms are kept as `is_a` GO:0004714 (noted in
  go-ontology 33056), GO:0005004 GPI-linked ephrin receptor activity is the accurate term for
  EPHA2. The two IDA rows on GO:0005003 (PMID:10655584, PMID:19525919) identify ephrin-A1 and are
  MODIFIED to GO:0005004; the IEA row on GO:0005003 stays, because its evidence does not resolve
  the ligand class. This leaves a same-term ACCEPT/MODIFY consistency warning that is expected.

## Two signalling modes

- Ligand-dependent forward signalling inhibits adhesion, migration and ERK
  [source: PMID:20861311 "Although contact-dependent EphA2 activation was required for dampening Erk1/2-MAPK signaling after a calcium switch in primary human epidermal keratinocytes"].
- Ligand-independent, Ser897-phosphorylated EPHA2 promotes migration [source: PMID:19573808 "These data suggest that EphA2 has both ligand-independent stimulatory effects and ligand-dependent inhibitory effects on chemotactic cell migration"] (PMID:26158630 RSK phosphorylates S897; PMID:27385333 PKA phosphorylates S897).
- Migration, chemotaxis and lamellipodium rows are kept as non-core cellular outcomes.

## Row-level decisions worth flagging

- GO:0046058 cAMP metabolic process (IMP, UniProt, PMID:27385333): full text shows cAMP/PKA acting
  on EPHA2, not EPHA2 acting on cAMP [source: PMID:27385333 "The β2-adrenoceptor/cAMP/PKA axis promotes EphA2 phosphorylation on S897 and several nearby residues"]. REMOVE, with a PROBABLE WRONG_TERM
  source defect (CHECK) to UniProt.
- GO:0019838 growth factor binding (IPI, ARUK-UCL, PMID:22568954): ephrin-Fc pull-down of Eph
  receptors; ephrins are not growth factors. MODIFY to GO:0005004.
- GO:0033629 (obsolete negative regulation of cell adhesion mediated by integrin): MODIFY to its
  GO replacement GO:0007162, which the row evidence supports.
- GO:0140677 molecular function activator activity (EXP, DisProt, PMID:12467573): abstract of a
  kinase-domain structure paper does not address this; UNDECIDED.
- Protein binding rows: ephrin-A partners MODIFIED to GO:0005004; EphA partners to GO:0046875
  ephrin receptor binding (as in the merged EPHB4 review); HSP90AB1 to GO:0051087 (as in EPHB6);
  others removed under the protein-binding policy.
- Virus entry (KSHV, HCV, HCMV) is recorded in UniProt FUNCTION; only the KSHV-paper cell
  surface row touches it and it is non-core. No NEW virus receptor row was added; raised as a
  suggested question.
