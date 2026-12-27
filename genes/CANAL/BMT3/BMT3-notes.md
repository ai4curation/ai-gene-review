# BMT3 curation notes

- Target: *Candida albicans* SC5314 UniProt Q5A846; gene `BMT3`;
  ordered locus `CAALFM_CR00740CA`; synonyms `WRY9`, `CaO19.10792`, and
  `CaO19.3282`.
- `just fetch-gene CANAL BMT3` on 2026-12-08 seeded eight current GOA rows: a
  CGD root cellular-component ND placeholder, generic direct and InterPro
  mannosyltransferase rows, a UniProt SubCell generic membrane row, a
  full-text Courjol et al. protein O-linked glycosylation row, two
  beta-1,2-oligomannoside biosynthesis rows, and an older Mille et al.
  beta-1,2-oligomannoside metabolic-process row.
- UniProt has no `DR   PANTHER` line for Q5A846, so BMT3 has no PAINT IBA
  rows.
- The 2026-12-08 BMT3 literature check read the fetched Q5A846 UniProt and GOA
  records, the cached abstracts for PMID:18234669 and PMID:26525402, the cached
  full text for PMID:26389126, the merged local RHD1/BMT2 review, and PubMed
  and Oxford Academic abstracts for the abstract-only Sfihi-Loualia et al.
  recombinant Bmt3 paper.
- The reviewed BMT3 papers support its beta-1,2-mannosyltransferase activity
  and glycan substrates, but no checked primary paper directly localized native
  C. albicans Bmt3 or resolved whether it acts in the ER, Golgi, or another
  secretory-pathway membrane.
- Sfihi-Loualia et al. directly assayed soluble recombinant Bmt3p produced in
  *Pichia pastoris* and found that Bmt3 adds a single terminal beta-mannosyl
  residue to alpha-1,2-linked oligomannosides capped by a beta-1,2-linked
  mannobiose motif.
