# MGMT notes

Deep research was attempted with the Perplexity Lite provider, but this runtime
only had the `claude_code` provider available. I therefore reviewed the seeded
GOA rows manually from the cached UniProt, GOA, Reactome, PANTHER phylo and
primary PMID records.

## Review summary

- `GO:0003908` is the defining MGMT molecular function. The 1990 cloning papers
  establish human O6-methylguanine-DNA methyltransferase as EC 2.1.1.63, and
  UniProt's Rhea/EC catalytic-activity block names the same 6-O-methylguanine-DNA
  to protein-cysteine reaction.
- The broad `GO:0003824` catalytic activity and `GO:0008168` methyltransferase
  activity rows should be refined to `GO:0003908`. The 1990 PMID:2405387 row
  annotated to `GO:0009008` has the reaction direction wrong: MGMT transfers an
  alkyl group from DNA to a cysteine in MGMT, rather than methylating DNA.
- `GO:0006281` DNA repair is true but broad. The core process is
  `GO:0006307` DNA alkylation repair.
- `GO:0003677` is supported by later hAGT/MGMT structures bound to DNA rather
  than by the cloning abstract used in the old TAS row.
- MGMT is a nuclear/nucleoplasmic direct-reversal enzyme. The NK-cell membrane
  proteome row is best treated as a fraction/proteomics overcall, not as a
  membrane localization.
- PMID:24147153 supports MGMT as protective against temozolomide-induced death
  after miR-221/222 knockdown, but its comet and H2AX rescue experiments do not
  establish MGMT as a positive regulator of double-strand break repair.

## Family review

`PTHR46460` has one human reviewed member in the fetched InterPro/PANTHER
reviewed-protein slice: MGMT (`PTHR46460:SF1`). Running the PANTHER 19.0
release extractor could place MGMT and the IBA PTNs in `MGMT-phylo.yaml`, but
`just phylo-family PTHR46460` reported no PAINT slice or tree for this family,
so no `PTHR46460-tree-nodes.yaml` was available for a node-by-node family
assessment. The family sidecar therefore records only family/subfamily metadata
and term-scope assessments grounded in the available MGMT phylo extract and
primary literature.
