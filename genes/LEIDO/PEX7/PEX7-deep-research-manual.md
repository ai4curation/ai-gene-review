# PEX7 manual deep research

Automated deep research was unavailable for this review: Falcon was missing from
the runtime and the requested Perplexity fallback was not configured. This file
records the manually checked evidence used for the L. donovani PEX7 review.

## Primary PEX7 Literature

- PMID:18178267 is the GOA-cited Leishmania PEX7 characterization paper. Its
  locally cached abstract reports that recombinant and native Leishmania PEX7
  bound the PTS2 protein fructose-1,6-bisphosphate aldolase, associated tightly
  with Leishmania PEX5 and PEX14, mapped the PEX5- and PEX14-binding sites on
  LdPEX5 and LdPEX14, and localized Leishmania PEX7 to both the cytosolic
  compartment and glycosomal lumen.
- PMID:24635481 is listed in the UniProtKB/Swiss-Prot PEX7_LEIDO SUBUNIT
  section. Its locally cached abstract reports that purified functional LPEX7
  binds LdPEX5, LdPEX14 and PTS2 cargo proteins, maps the LdPEX5- and
  LdPEX14-binding sites to the N-terminal portion of LPEX7, and finds that
  deleting the first 52 residues abolishes LdPEX14 association while retaining
  LdPEX5 interaction.

## Propagation

- UniProt places E9BKM3 in PANTHER family PTHR46027, the PEX7 family.
- The cached `PTHR46027-paint.tsv` has IBD rows at Eukaryota node
  PTN000522958 for `GO:0005782` peroxisomal matrix, `GO:0005829` cytosol,
  `GO:0000268` peroxisome signal sequence receptor activity and `GO:0016558`
  protein import into peroxisome matrix.
- The L. donovani GOA file has matching IEA/IDA coverage but no GO-Central IBA
  rows, despite the PAINT family having the relevant IBD rows.
