# ZP4 review notes

## Scope

ZP4 is the human ZPB-subfamily member of PTHR23343. Mouse lacks an intact Zp4,
so mouse Zp2-based PAINT rows need special care: the common PANTHER node
PTN002511490 is the deep duplication node above the ZP2, ZP4 and ZP1 lineages,
not a direct ZP4 ortholog node.

## Literature and curation notes

Provider deep research was unavailable for this pass: the Perplexity wrapper
failed before writing an output file. The review therefore uses cached primary
papers, the UniProt record, PANTHER membership, `ZP4-phylo.yaml`, and the
already-reviewed ZP1 family context.

Native human ZP4 was assayed directly for sperm effects: purified native ZP3 and
ZP4 both induced acrosome reaction and inhibited sperm-zona binding in vitro
[source: PMID:18667750 "Native human ZP3 and ZP4 were immunoaffinity-purified. They induced acrosome reaction and inhibited spermatozoa-ZP binding time- and dose-dependently to different extents."]. Those rows are kept as secondary
activities. They do not settle whether ZP4 is a physiological sperm receptor in
the intact zona, so the PAINT `binding of sperm to zona pellucida` row is left
undecided.

Recombinant human ZP4/ZPB binds proacrosin/acrosin in vitro, but more weakly
than ZP2/ZPA [source: PMID:15950651 "rec-hZPB: 42% of rec-hZPA"]. Acrosin binding is
therefore kept as a non-core molecular function, while the bare ACR
`protein binding` IPI row is removed.

Rows from the chimeric ZP3/ZP4 DNA-vaccine paper describe engineered
immunogenicity in BALB/c mice rather than evolved human ZP4 functions. The
humoral-response and T-cell-proliferation rows are marked over-annotated, and
the acrosomal-vesicle-exocytosis row is refined to `positive regulation of
acrosome reaction`.

The IBA for `prevention of polyspermy` is propagated to ZP4 from the ZP2
lineage even though the established substrate of ovastacin is ZP2. No evidence
in this pass showed that ZP4 is cleaved after fertilization or otherwise
executes the block to post-fertilization sperm binding.
