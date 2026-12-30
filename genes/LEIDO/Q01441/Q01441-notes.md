# Q01441 notes

- Started a content-only review for Leishmania donovani Q01441 from
  UniProtKB:Q01441 on the fresh-main branch
  `cmungall/aigr-ros-tritryp-leido-gtr2-20261209`.
- `just fetch-gene LEIDO Q01441` seeded seven electronic GOA rows under
  `genes/LEIDO/Q01441`: UniProtKB-SubCell plasma membrane, TreeGrafter hexose
  transporter activity and monosaccharide transport, GOC logical hexose
  transport, InterPro2GO generic transmembrane transporter activity and
  transport, and a combined generic membrane row.
- `just deep-research-perplexity-lite LEIDO Q01441 --alias GTR2` could not run
  because the frozen runtime had only the `claude_code` provider, so the review
  uses `Q01441-deep-research-manual.md` rather than a provider report.
- Accepted `GO:0015149` hexose transmembrane transporter activity and
  `GO:0008645` hexose transmembrane transport as the core activity and process
  for the D2/LdGT4 MFS sugar porter. Q01441 is in PTHR23503:SF8, Swiss-Prot
  curates it as a cell-membrane MFS sugar-family transporter, Langford et al.
  cloned D2 as an L. donovani transporter similar to Pro-1, and the 1995
  Langford et al. paper assayed D2/LdGT4 as a high-Km hexose transporter.
- Accepted `GO:0005886` plasma membrane from the reviewed Swiss-Prot
  subcellular-location statement, and marked `GO:0016020` membrane,
  `GO:0022857` transmembrane transporter activity, `GO:0015749`
  monosaccharide transmembrane transport, and `GO:0055085` transmembrane
  transport as too general beside the accepted plasma-membrane and
  hexose-transport rows.
- No PAINT request is recorded: PTHR23503 has no local PAINT TSV, and
  `just paint-losses LEIDO Q01441` reported that Q01441 is not a leaf of the
  local tree and found no IRD or IKR loss.
