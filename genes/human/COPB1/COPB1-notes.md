# COPB1 notes

## 2026-12-01 family review

- `just fetch-gene human COPB1` seeded 79 GOA rows; `COPB1-goa.tsv` has 80 lines including the header, so the QuickGO fetch was not header-only.
- `just paint-losses human COPB1` reported no IRD or IKR losses on the human COPB1 lineage.
- `interpro/panther/PTHR10635/PTHR10635-paint.tsv` has three IBD rows, all on `PANTHER:PTN000067242`: `GO:0030126`, `GO:0006888`, and `GO:0006891`. The COPI-coat and intra-Golgi rows fit human COPB1; the ER-to-Golgi process row overstates the direct role of COPI coatomer, whose accepted human core is retrograde Golgi-to-ER and intra-Golgi transport.
- `modules/golgi_copi_vesicle_coat.yaml` already grounds its `copb1` part with `PANTHER:PTHR10635`, representative `UniProtKB:P53618`, and the `PANTHER:PTN000067242` ancestral node, so no new module was needed.
- `gocams/index.tsv` has no human COPB1 activity. It has a PomBase COPI vesicle coat activity in the fission-yeast retrograde Golgi-to-ER model and a complex-level COPI vesicle coat row in the human ARFGAP2 COPI model, but no production human activity for the COPB1 gene product itself.
- PMID:33378371 is a full-text Drosophila KPC1/KPC2 sperm-localization paper with no COPB1, beta-COP or coatomer evidence. The three 2025-12-29 ComplexPortal NAS rows that cite it are true enough to retain, because COPB1 really is a COPI vesicle coat/Golgi membrane/retrograde-traffic component, but the reference should be checked upstream. The same ComplexPortal reference also sits on at least ARCN1, COPG1 and COPG2 COPI/coatomer rows, so this appears to be a stale complex-level citation rather than a COPB1-only problem.
- PMID:7929113 and PMID:8334707 were checked for the GO:0006888 PAINT dispute. Their abstracts support a requirement for yeast Sec26 and mammalian beta-COP in biosynthetic ER-to-Golgi traffic, respectively; the rows remain over-annotated because the available GO term scopes to the COPII ER-export step rather than the direct COPI coatomer role.
