# ZYX manual review notes

External deep-research providers were unavailable in this runtime on 2026-12-10:
the Falcon provider and the perplexity-lite fallback both reported that only the
unusable `claude_code` provider was available. This review was therefore grounded
in the cached GOA publications, the UniProt record, the generated
`ZYX-phylo.yaml` PAINT context, and the PTHR24212 member inventory.

## Primary-function synthesis

- ZYX is the PTHR24212:SF1 paralog. The direct human literature and the PANTHER
  lineage agree that it is an adhesion-plaque adaptor that localizes to focal
  adhesions, adhesion-associated stress fibers and the nucleus. UniProt
  summarizes the same localization as "Cytoplasm, cytoskeleton. Nucleus. Cell
  junction, focal adhesion" and notes association with the actin cytoskeleton
  near adhesion plaques.
- PMID:24036928 is the best direct human paper for the GOA process rows. It
  showed that TGF-beta/Smad signaling raises ZYX expression and that integrin
  beta 5 recruits ZYX to adhesions in ventral stress fibers. ZYX depletion
  reduced matrix adhesion, phospho-paxillin/phospho-FAK, and the ventral
  stress-fiber structures induced by TGF-beta or integrin beta 5.
- The rows that turn this downstream actin/adhesion effector role into
  `transforming growth factor beta receptor signaling pathway` are
  over-annotations. ZYX acts after Smad-dependent expression and integrin beta
  5 recruitment, not in ligand reception by the TGF-beta receptor.
- The `integrin-mediated signaling pathway` rows are kept as secondary because
  PMID:24036928 directly measured decreased phospho-paxillin and phospho-FAK
  after ZYX knockdown; they are not the core ZYX stress-fiber activity.
- PMID:8940160 is abstract-only but directly supports the original human
  molecular characterization and focal-contact localization. PMID:18297730
  concerns Xenopus Zyxin/Xanf1, so the stress-fiber claim from that row is kept
  because it is independently supported for human ZYX, not because the local
  abstract exposes a human stress-fiber assay.
- The HDA RNA-binding row and large-scale bare protein-binding IPI rows are not
  treated as core molecular functions. Most GO:0005515 rows are removed under the
  repository protein-binding policy, while the focused ENAH row is refined to
  protein-macromolecule adaptor activity.
- The Ensembl Compara phagocytic-vesicle row projects a mouse ZYX source that
  was not traced here. The direct human ZYX focal-adhesion and stress-fiber
  papers do not address phagocytic vesicles, so this review leaves the transfer
  unresolved.
- PMID:20833360 shows that ZYX rapidly accumulates at force-damaged stress
  fibers and is needed to recruit alpha-actinin and VASP for stress-fiber repair
  and traction-force recovery. The exact process term for this
  mechanotransduction/stress-fiber-repair axis remains a suggested question.
