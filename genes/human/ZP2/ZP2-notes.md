# ZP2 review notes

## Scope

ZP2 is one of the human zona pellucida glycoproteins and belongs to PTHR23343:
SF4. Human ZP1 and ZP3 had already been reviewed on `main`; this PR finishes the
two missing reviewed human members of PTHR23343, ZP2 and ZP4.

## Literature and curation notes

Provider deep research was unavailable for this pass: `just deep-research-
perplexity-lite human ZP2` failed before writing an output file because only the
`claude_code` provider was registered. The review therefore rests on cached
primary papers, the UniProt record, PANTHER membership, the ZP1 review, and
`ZP2-phylo.yaml`.

The key direct human paper for ZP2 is Dai et al. 2019. It reports biallelic ZP2
variants in infertile women whose oocytes had a thin zona pellucida, lacked
detectable ZP2 by immunostaining, and were defective for sperm binding
[source: PMID:29895852 "All oocytes carrying PV were surrounded by a thin ZP that was defective for sperm-binding. Immunostaining indicated a lack of ZP2 protein in the thin ZP."]. This is the primary receipt for accepting the
`structural constituent of egg coat`, `egg coat`, and `binding of sperm to zona
pellucida` rows.

The post-fertilization block to polyspermy is ZP2-specific in mouse: ovastacin
cleaves ZP2 in the zona after gamete fusion, and the null experiment showed that
uncleaved zonae continue to bind sperm
[source: PMID:22472438 "Recombinant ovastacin cleaved ZP2 in native zonae pellucidae, documenting that ZP2 was a direct substrate of this metalloendoprotease."]. The
ZP2 row is therefore accepted, while the same IBA on ZP4 is marked
over-annotated because it is propagated from the mouse Zp2 seed across the deep
ZP2/ZP4 duplication node.

Human ZP2/ZPA and ZP4/ZPB both bind recombinant proacrosin/acrosin in vitro, but
ZP2 was the strongest ligand in that assay [source: PMID:15950651 "Of all ZP proteins, rec-hZPA demonstrated the highest binding activity toward acrosin (Rec-30) (rec-hZPB: 42% of rec-hZPA; rec-hZPC: 39% of rec-hZPA; P<.0005)."]. The
acrosin-binding rows are kept as secondary molecular functions; the paired bare
`protein binding` IPI rows are removed under the repository protein-binding
policy.

The two NOT rows on `regulation of acrosome reaction` are left undecided. Their
PMIDs are abstract-only in cache and the abstracts foreground ZP3; the full text
could easily have included a recombinant ZP2 negative control that the curator
used, so they are not overruled from incomplete evidence.

As in ZP1, the MatrisomeDB row overreaches: ZP2 is an extracellular-matrix
protein only in the specialized egg-coat matrix, not in interstitial matrix.
