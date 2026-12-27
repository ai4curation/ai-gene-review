# ANOGA PBAN manual notes

- VectorBase target: `ANOGA` / `Q7PTL2` / `PBAN`, the *Anopheles gambiae* PBAN-type
  neuropeptide precursor. This review belongs to the vector lane, not to the
  Plasmodium pathogen clades.
- `just fetch-gene ANOGA PBAN` created the UniProt, GOA and seeded review files.
  The Q7PTL2 Swiss-Prot record has no PANTHER cross-reference, so PBAN has no IBA
  rows and there is no PAINT request to record.
- Automated Falcon deep research was unavailable in this checkout; the provider
  command failed because only `claude_code` was configured. I therefore reviewed
  the Swiss-Prot entry, the GOA seed rows, and the cached mosquito
  PBAN/pyrokinin literature manually.
- `just fetch-gene-pmids ANOGA PBAN` found no PMIDs in the seeded GOA rows. I
  reused the existing genome publication cache for PMID:12364791 and cached three
  PBAN/pyrokinin papers without refetching existing publication files:
  PMID:24458703, PMID:23727337 and PMID:32528310.
- PMID:24458703 reports that "products of the pk/pban gene could be produced in
  the subesophageal ganglion" in mosquitoes and that mosquito PBAN/pyrokinin-like
  peptides could be released to the hemolymph via the corpora cardiaca.
- PMID:23727337 characterized *Aedes aegypti* PBAN/pyrokinin peptides and
  cognate PBAN/DH receptors, directly supporting the broad mosquito
  neuropeptide-signaling assignment.
- PMID:32528310 reinforces that PK1 and PK2 receptors prefer WFGPRL-amide and
  FXPRL-amide peptides, respectively, and cautions against transferring the old
  Bombyx myostimulatory result to mosquitoes: the authors describe
  hematophagous-arthropod PK physiology as unresolved and found that a PK2 peptide
  reduced adult *Aedes* ileum motility.
