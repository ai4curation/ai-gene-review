# H1A notes

## 2026-12-08

- Started a content-only review for *Leishmania donovani* H1A from
  UniProtKB:P11718 on the fresh-main branch
  `cmungall/aigr-ros-tritryp-leido-h1a-20261208`.
- `just fetch-gene LEIDO H1A` seeded seven GO_REF electronic rows:
  nucleotide binding, ATP binding, plasma membrane, P-type proton-exporting
  transporter activity, membrane, ATP hydrolysis activity, and proton export
  across plasma membrane.
- The automated Falcon/Perplexity deep-research providers were unavailable in
  this runtime, so I wrote `H1A-deep-research-manual.md` from the cached
  primary-paper abstracts and UniProt record.
- The direct H1A/H1B papers in UniProt establish the two 974 aa tandem
  cation-transporting ATPase isoforms and their differential expression.
  Grigore and Meade 2006 then demonstrated LDH1A/LDH1B proton-pump activity in
  yeast, including LDH1A support of growth at pH 3 and LDH1A-driven medium
  acidification.
- The PMID:2469011 abstract says ATPase 1a/H1A RNA was present in both
  developmental forms and ATPase 1b/H1B was much more abundant in amastigotes;
  H1B's P12522 UniProt developmental-stage line agrees with that direction,
  while P11718's H1A promastigote-enrichment line is recorded as a suspected
  UniProt CC:DEVELOPMENTAL STAGE source-text discrepancy to check.
- Candidate IBA scope query, not an asserted PAINT defect: local
  `just fetch-panther-paint PTHR42861` resolved a GO-Central IBD for P-type
  proton-exporting transporter activity on PTN000644064, a eukaryotic
  plasma-membrane H+-ATPase node seeded by Arabidopsis, Candida, PomBase, SGD,
  and dictyBase proton pumps; P11718 is a PTHR42861 Type IIIA H+-ATPase, but
  LEIDO has no GO-Central IBA rows in the seeded GOA snapshot.
