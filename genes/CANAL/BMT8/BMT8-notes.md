# BMT8 curation notes

- Target: *Candida albicans* SC5314 UniProt Q5AHD6; gene `BMT8`;
  ordered locus `CAALFM_C203600WA`; synonyms `WRY3`, `CaO19.8479`,
  and `CaO19.860`.
- `just fetch-gene CANAL BMT8` on 2026-12-10 seeded four current GOA rows:
  an InterPro2GO mannosyltransferase row, a CGD root cellular-component ND
  placeholder, a UniProt SubCell generic membrane row, and a CGD
  filamentous-growth row from Epp et al. 2010.
- UniProt has no `DR   PANTHER` line for Q5AHD6, so BMT8 has no PAINT IBA
  rows.
- Mille et al. 2008 identified the fungal beta-mannosyltransferase family and
  found nine *C. albicans* homologs, giving BMT8 its BMT-family membership.
- Epp et al. 2010 is abstract-only in `publications/PMID_20141603.md`; its
  abstract reports a 4700-mutant forward-genetics screen for hyphal-development
  defects. The Wiley PDF was readable off-repo on 2026-12-10. Its main text
  reports that 20 strong and consistent hypo-filamentous mutants were isolated,
  one insertion mapped to the promoter of `ORF19.860`, and Fig. 1C/S1
  summarized hypo-filamentation plate phenotypes for the ORF and promoter
  insertion hits. The paper focused follow-up deletion and complementation work
  on ARP2 and VPS52, not BMT8.
- Fox et al. 2013 is cached with full text in `publications/PMID_23951271.md`.
  BMT8 appears only in the screen table among cell-wall-associated genes from a
  haploinsufficiency screen for mutants that filament in the presence of
  bacterial lawns; the detailed follow-up experiments were on CDR4 and ALS6.
- The checked papers support Bmt8 as a BMT-family member and two filamentation
  screen phenotypes, but no checked primary paper directly assayed Bmt8
  beta-mannosyltransferase activity, identified its glycan acceptor, localized
  native C. albicans Bmt8, or resolved whether it acts in the ER, Golgi, or
  another secretory-pathway membrane.
