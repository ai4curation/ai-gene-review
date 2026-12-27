# BMT6 curation notes

- Target: *Candida albicans* SC5314 UniProt Q5ABU8; gene `BMT6`;
  ordered locus `CAALFM_C603160CA`; synonyms `WRY2`, `CaO19.13045`, and
  `CaO19.5602`.
- `just fetch-gene CANAL BMT6` seeded four current GOA rows: a CGD root
  cellular-component ND placeholder, a generic InterPro mannosyltransferase
  row, a UniProt SubCell generic membrane row, and a CGD
  phospholipomannan/glycosphingolipid biosynthesis row from Mille et al. 2012.
- UniProt has no `DR   PANTHER` line for Q5ABU8, so BMT6 has no PAINT IBA
  rows.
- The 2026-12-09 BMT6 literature check read the fetched Q5ABU8 UniProt and GOA
  records, the cached abstract for PMID:22745283, the cached full text for
  PMID:24367694, the cached abstract for PMID:21414038, and the merged local
  RHD1/BMT2 and BMT3 reviews.
- The reviewed BMT6 papers support its role in phospholipomannan
  beta-1,2-mannosylation and macrophage TNF-alpha stimulation, but no checked
  primary paper directly localized native C. albicans Bmt6 or resolved whether
  it acts in the ER, Golgi, or another secretory-pathway membrane.
- Mille et al. showed that deleting BMT6 causes phospholipomannan to
  accumulate with a truncated beta-oligomannoside chain, while Devillers et al.
  confirmed by FACE that PLM purified from the bmt6 deletion strain had a
  short, truncated glycan chain.
