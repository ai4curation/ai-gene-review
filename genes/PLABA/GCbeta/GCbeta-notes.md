# PLABA GCbeta notes

## 2026-12-10

- `just fetch-gene PLABA GCbeta` seeded the P. berghei ANKA guanylate cyclase
  beta review for Swiss-Prot `A0A509APX1` and PlasmoDB locus
  `PBANKA_1136700`.
- `PMID:17030505` is cached as abstract only, so the review only uses its
  abstract. `PMID:19779564` is cached with full text from PMC2742896.
- Hirai et al. identified `PbGCbeta` as a guanylate-cyclase-domain protein with
  an N-terminal P-type-ATPase-like region; the abstract reports that disrupted
  parasites form ookinetes but lose severe motility and fail to produce oocysts
  in mosquitoes.
- Moon et al. independently disrupted `gcβ`, confirmed normal gametocyte,
  zygote and ookinete formation with sharply reduced oocyst formation, and
  found only rare slow gliding in `gcβ` mutant ookinetes. Their double-mutant
  and inhibitor data place GCbeta with PDEdelta and PKG in a cGMP-dependent
  signaling module for ookinete gliding, but do not identify the GCbeta
  membrane compartment.
- TreeGrafter propagates `GO:0005886` plasma membrane, `GO:0045332`
  phospholipid translocation and `GO:0140326` ATPase-coupled intramembrane
  lipid carrier activity from `PANTHER:PTN000642368` in the broad P4-ATPase
  phospholipid-transporter family `PTHR24092`. GCbeta has an N-terminal
  P4-ATPase-like region, but Moon et al. treated that domain as
  uncharacterized and UniProt describes it as required for guanylate cyclase
  activity; no direct lipid-flippase activity has been shown.
- P. berghei is still outside the PAINT IBA export described in the
  Eukaryotic Pathogens IXOSC report, so this review does not expect IBA rows.
  Candidate PAINT follow-up is to check whether the `PTN000642368`
  phospholipid-transporter branch should exclude apicomplexan guanylyl cyclase
  beta proteins.
