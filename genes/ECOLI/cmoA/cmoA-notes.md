# cmoA (P76290, b1870, yecO) notes

## 2026-12-08 review session

Deep research providers were not run for this gene (no provider keys in this
session); the review rests on the cached primary papers and the UniProt record.

### Function
- CmoA is a member of the class I SAM-dependent methyltransferase fold that does
  not methylate. It makes carboxy-S-adenosyl-L-methionine (Cx-SAM) from SAM, with
  prephenate as the carboxyl donor and phenylpyruvate as co-product
  [source: PMID:23676670 "Mechanistic analyses showed an unprecedented role for prephenate as the carboxyl donor"].
- "We propose that prephenate is the biologically relevant substrate and the source of the carboxylate in the CmoA-catalyzed reaction." [PMID:23676670]
- The reaction runs through an S-methyl ylide of SAM, not an SN2 methyl transfer:
  "the prephenate hydroxyl is poorly positioned for an in-line SN2 attack on the S-methyl group, consistent with the lack of prephenate methylation" [PMID:23676670].
- "CmoA alone does not exhibit carboxymethyltransferase activity." [PMID:23676670]
  The transfer of the carboxymethyl group to ho5U34 in tRNA is done by CmoB.
- In vivo: "Inactivation of cmoA resulted in formation of incompletely modified tRNAs, with hydroxy uridine (ho5U) and methoxy uridine (mo5U) observed instead of cmo5U." [PMID:23676670]
- Homodimer in crystal and solution [source: PMID:23695253 "was observed to correspond to dimeric CmoA"].

### GO term gap (RHEA:51692)
- Checked go-ontology master (go-edit.obo fetched 2026-12-08): no term carries
  RHEA:51692, and no term name mentions carboxy-S-adenosyl-L-methionine, Cx-SAM or
  a prephenate-dependent carboxyl transfer. The only prephenate terms are
  chorismate mutase, prephenate dehydratase and prephenate dehydrogenases.
- Proposed: "carboxy-S-adenosyl-L-methionine synthase activity", parent
  GO:0016743 carboxyl- or carbamoyltransferase activity (EC 2.1.3.-, the EC that
  UniProt gives CmoA).

### IBA methyltransferase row
- `just phylo` (PANTHER 19.0): the GO:0008168 IBD sits at the PTHR43861 root, a
  duplication before LUCA, seeded only by the trans-aconitate methyltransferase
  Tam (P76145), a paralog across a duplication. CmoA is outside the seed clade and
  its only characterised chemistry is carboxyl transfer with no methylation.
  Removed.
