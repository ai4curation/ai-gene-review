# SAMTOR review notes

## 2026-12-23 review (AI, mTORC1 regulators batch)

Sources read:
- `SAMTOR-uniprot.txt` (Q1RMZ1): function, subunit, SAM-binding sites, mutagenesis (R95A, F175A, D190A, D202A).
- PMID:29123071 (Gu et al. 2017, Science; full text): discovery of SAMTOR as SAM sensor; Kd about 7 uM; GATOR1/KICSTOR
  binding; methionine starvation inhibits mTORC1 in a SAMTOR-dependent way; SAH also disrupts binding.
- PMID:35776786 (Tang et al. 2022, Sci Adv; full text): Drosophila SAMTOR apo and SAM-bound structures; human SAMTOR
  mutant co-IPs in HEK293T; helical domain as switch; unlikely to be an RNA/DNA methyltransferase.
- Reactome R-HSA-9640254 (title from HEAD cache; reactome.org not reachable).
- No PubMed searches beyond the cached set; no deep-research file.

Decisions:
- SAM binding (2 IDA), response to methionine (2 IDA), protein-containing complex binding (GATOR1/KICSTOR) ACCEPT.
- Regulation of TORC1 signaling (2 IDA) MODIFY to negative regulation of TORC1 signaling (GO:1904262); positive regulation
  of TORC1 signaling (IDA) MODIFY (sign correction): SAMTOR is itself an inhibitor; SAM relieves the inhibition.
- Methyltransferase activity (IEA, UniRule) MARK_AS_OVER_ANNOTATED: no activity shown; SAH works like SAM in releasing
  GATOR1-KICSTOR; structural argument against nucleic acid substrate.
- Response to amino acid starvation KEEP_AS_NON_CORE; cytosol (Reactome TAS) KEEP_AS_NON_CORE (no direct localisation
  study).

Possible source issue (not filed as a defect): the positive regulation of TORC1 signaling IDA from PMID:29123071 reads
the paper's "methionine activates mTORC1 via SAMTOR" as positive regulation by SAMTOR; the paper calls SAMTOR an inhibitor.

Limits: no PANTHER tree (no IBA rows here anyway).
