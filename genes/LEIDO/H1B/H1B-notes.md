# H1B notes

## 2026-12-08

- Started a content-only review for *Leishmania donovani* H1B from
  UniProtKB:P12522 on the fresh-main branch
  `cmungall/aigr-ros-tritryp-leido-h1b-20261208`.
- `just fetch-gene LEIDO H1B` seeded seven GO_REF electronic rows: nucleotide
  binding, ATP binding, plasma membrane, P-type proton-exporting transporter
  activity, membrane, ATP hydrolysis activity, and proton export across plasma
  membrane.
- The automated Falcon/Perplexity deep-research providers were unavailable in
  this runtime, so I wrote `H1B-deep-research-manual.md` from the cached
  primary-paper abstracts and UniProt record.
- The direct H1B papers in UniProt establish ATPase 1b as the second tandem
  974 aa cation-transporting ATPase gene and the amastigote-enriched H1 isoform.
  Grigore and Meade 2006 then demonstrated LDH1B proton-pump activity in yeast,
  although LDH1B's native COOH-terminal tail makes it less active in that system
  than LDH1A.
- Candidate IBA scope query, not an asserted PAINT defect: local
  `just fetch-panther-paint PTHR42861` resolved a GO-Central IBD for P-type
  proton-exporting transporter activity on PTN000644064, a eukaryotic
  plasma-membrane H+-ATPase node seeded by Arabidopsis, Candida, PomBase, SGD,
  and dictyBase proton pumps; P12522 is a PTHR42861 Type IIIA H+-ATPase, but
  LEIDO has no GO-Central IBA rows in the seeded GOA snapshot.
