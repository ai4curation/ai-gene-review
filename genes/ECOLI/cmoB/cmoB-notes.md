# cmoB (P76291, b1871, yecP) notes

## 2026-12-08 review session

No provider deep research was run (no keys in this session); the review rests on
the two primary papers (both full text cached) and the UniProt record.

### Function
- CmoB transfers the carboxymethyl group of Cx-SAM (made by CmoA) to
  5-hydroxyuridine at tRNA position 34, giving cmo5U (uridine 5-oxyacetic acid)
  [source: PMID:23676670 "CmoB, recognizes Cx-SAM and acts as a carboxymethyltransferase to convert 5-hydroxyuridine into 5-oxyacetyl uridine at the wobble position of multiple tRNAs"].
- It discriminates Cx-SAM from the much more abundant SAM
  [source: PMID:25855808 "Biochemical and genetic studies define the in vitro and in vivo selectivity for Cx-SAM as alkyl donor over the vastly more abundant SAM."].
- SAM-dependent methylation of ho5U to mo5U is a slow side reaction seen when
  Cx-SAM is absent (cmoA or aroC mutants)
  [source: PMID:25855808 "the predominant biological function of CmoB is the Cx-SAM-dependent carboxymethylation of wobble ho5U in tRNA, with SAM-dependent methyltransfer likely representing a side reaction"].
- Homotetramer by sedimentation velocity and crystal packing [source: PMID:25855808 "Sedimentation velocity analysis of CmoB is consistent with a tetramer that is insensitive to Cx-SAM or SAM"].
- Note: cmo5U is further methylated to mcmo5U by CmoM (formerly SmtA/CmmA) in some
  tRNAs; that is a separate gene and not reviewed here.

### GO term gap (RHEA:52848)
- go-edit.obo on master (fetched 2026-12-08): no term with RHEA:52848, no term
  name mentioning carboxymethyl transfer, Cx-SAM, ho5U or cmo5U.
- Proposed "tRNA 5-hydroxyuridine(34) carboxymethyltransferase activity", parent
  GO:0016765 transferase activity, transferring alkyl or aryl (other than methyl)
  groups (EC 2.5.1.-, as in UniProt), with GO:0140101 catalytic activity, acting on
  a tRNA as the natural second parent (as for GO:0052381 tRNA
  dimethylallyltransferase activity).

### IBA methyltransferase row
- `just phylo`: the GO:0008168 IBD is the PTHR43464 family root; CmoB is inside the
  seed clade, but the seeds are SAM methyltransferases related to CmoB only across
  two duplications and a horizontal-transfer node. CmoB's methyltransferase
  activity is real but a side reaction, so the row is marked over-annotated, not
  removed.
