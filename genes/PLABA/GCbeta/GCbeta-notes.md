# PLABA GCbeta notes

## 2026-12-10

- `just fetch-gene PLABA GCbeta` seeded the P. berghei ANKA guanylate cyclase
  beta review for Swiss-Prot `A0A509APX1` and PlasmoDB locus
  `PBANKA_1136700`.
- `PMID:17030505` and `PMID:30146157` are cached as abstract only, so the
  review only uses their abstracts. `PMID:19779564` and `PMID:24594931` are
  cached with full text.
- Hirai et al. identified `PbGCbeta` as a guanylate-cyclase-domain protein with
  an N-terminal P-type-ATPase-like region; the abstract reports that disrupted
  parasites form ookinetes but have a severe motility defect and fail to
  produce oocysts in mosquitoes.
- Moon et al. independently disrupted `gcβ`, confirmed normal gametocyte,
  zygote and ookinete formation with sharply reduced oocyst formation, and
  found only rare slow gliding in `gcβ` mutant ookinetes. Their double-mutant
  and inhibitor data place GCbeta with PDEdelta and PKG in a cGMP-dependent
  signaling module for ookinete gliding.
- Brochet et al. found that rapid PKG inhibition in P. berghei ookinetes
  reduced phosphorylation of GCbeta S2072 and increased phosphorylation of
  PDEdelta S310, supporting the same GCbeta/PDEdelta/PKG module.
- Gao et al.'s P. yoelii abstract reports that GCbeta translocates to the
  parasite plasma membrane at the ookinete extrados site, that CDC50A binds and
  stabilizes GCbeta, and that ISP1 anchors the GCbeta/CDC50A complex there.
- TreeGrafter propagates `GO:0045332` phospholipid translocation and
  `GO:0140326` ATPase-coupled intramembrane lipid carrier activity from
  `PANTHER:PTN000642368` in the broad P4-ATPase phospholipid-transporter family
  `PTHR24092`. GCbeta has an N-terminal P4-ATPase-like region and a CDC50A
  partner in P. yoelii, but Moon et al. treated that domain as uncharacterized,
  UniProt describes it as required for guanylate cyclase activity, and no
  direct lipid-flippase activity has been shown.
- P. berghei is still outside the PAINT IBA export described in the
  Eukaryotic Pathogens IXOSC report, so this review does not expect IBA rows.
  Candidate PAINT follow-up is to check whether the `PTN000642368`
  phospholipid-transporter branch should still propagate lipid-translocation
  and ATPase-coupled lipid-carrier activity to apicomplexan guanylyl cyclase
  beta proteins.
