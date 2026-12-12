# BMT1 curation notes

- Target: *Candida albicans* SC5314 UniProt Q5ADQ9; gene `BMT1`;
  ordered locus `CAALFM_C307180CA`; synonyms `IFQ2`, `WRY4`,
  `CaO19.14074`, and `CaO19.6782`.
- `just fetch-gene CANAL BMT1` on 2026-12-10 seeded ten current GOA rows: a
  CGD root cellular-component ND placeholder, two CGD direct
  mannosyltransferase rows, an InterPro2GO mannosyltransferase row, a UniProt
  SubCell generic membrane row, a protein O-linked glycosylation row, an older
  beta-1,2-oligomannoside metabolic-process row from Mille et al. 2008, and
  three beta-1,2-oligomannoside biosynthetic-process rows.
- UniProt has no `DR   PANTHER` line for Q5ADQ9, so BMT1 has no PAINT IBA rows.
- Fabre et al. 2014 is abstract-only in `publications/PMID_24138199.md`; its
  abstract reports that soluble recombinant Bmt1p was expressed in
  *Pichia pastoris*, preferentially used alpha-1,2-linked mannotriose and
  mannotetraose acceptors, and generated a first product with a terminal
  beta-1,2-linked mannose.
- Courjol et al. 2015 is cached with full text as `PMID_26389126`. It shows
  that the bmt1 and bmt3 single mutants are the two BMT deletion strains with
  truncated O-mannosides, that reintegration of BMT1 or BMT3 restored normal
  O-mannosides in the corresponding mutant, and that deleting BMT1 removed
  beta-Mans epitopes from purified hyphal Hwp1 and Pra1.
- Sfihi-Loualia et al. 2016 is abstract-only in `publications/PMID_26525402.md`.
  The abstract is centered on Bmt3, but it states that the previously
  identified CaBmt1 and CaBmt3 act together to generate
  Man-beta-1,2-Man-beta-1,2-[Man-alpha-1,2]n products from alpha-1,2-linked
  oligomannosides.
- Ueno et al. 2013 is abstract-only in `publications/PMID_23101887.md` and is
  cited by UniProt's BMT1 FUNCTION comment. Its abstract reports that
  `mnn4`/`bmt1` double-mutant mannan lacks N-linked beta-1,2-mannosides and
  induces higher IL-6, IL-12p40 and TNF-alpha production by mouse dendritic
  cells than wild-type mannan; this supports the host-recognition context of
  the acid-stable beta-mannan chain but not a direct BMT1 immune-response GO
  row.
- The reviewed BMT1 papers support Bmt1 beta-1,2-mannosyltransferase activity
  and roles in phosphopeptidomannan and O-mannan beta-1,2-oligomannoside
  synthesis, but no checked primary paper directly localized native
  C. albicans Bmt1 or resolved whether it acts in the ER, Golgi, or another
  secretory-pathway membrane.
