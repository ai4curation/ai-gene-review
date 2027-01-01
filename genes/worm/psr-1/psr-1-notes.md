# psr-1 notes

- Founding worm work: Wang et al. 2003 (PMID:14645848, abstract-only cache) — psr-1 important for corpse
  engulfment, in vitro phosphatidylserine binding, same pathway as CED-2/CED-5/CED-10/CED-12, possible direct
  CED-5/CED-12 interaction.
- Domain dissection: Yang et al. 2015 (PMID:25564762, full text) — extracellular lysine-rich motif binds
  phosphatidylserine, mediates oligomerization and clearance; Fe(II)/JmjC mutations do NOT abolish phagocytosis;
  also germ-cell and necrotic-cell clearance via CED-2/CED-5/CED-12; type II topology (N in, C out).
- UniProt Q9GYI4 CAUTION says some results suggest PSR is not the phosphatidylserine receptor / not involved in
  apoptotic removal (mammalian controversy). Direct worm evidence (PMID:25564762) rebuts this for C. elegans:
  motif mutations abolish binding and clearance. Enzymatic FUNCTION is by similarity (ECO:0000250) only.
- Judgement call: JmjC enzymatic rows (IBA demethylase, ISS hydroxylase/dioxygenase, IEA chromatin remodeling,
  IBA P-TEFb binding, nucleus rows) MARK_AS_OVER_ANNOTATED, not REMOVE — conserved domain capability remains
  open, worm activity unassayed, and capability is distinct from mechanism necessity (Fe site dispensable for
  engulfment). Phylo: PTHR12480 SF32; phagocytosis IBD node PTN000967831 (Eumetazoa, self-seeded), enzymatic/
  nuclear rows at deep Eukaryota node PTN000280518 seeded by human/fly/mouse JMJD6.
- Bare GO:0005515 IPI rows removed per protein-binding policy; each row names its own partner
  (CED-5, CED-12, CED-5/CED-12, CED-2).
- UniProt Q9GYI4 CAUTION and by-similarity nucleus location are recorded as source_defects on the
  UniProt reference so they reach UniProt upstream, not only in prose.
- Module: added as annoton to phagocytic_engulfment (PR #11456), parallel receptor feeding CED-2/5/12/10.
