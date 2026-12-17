# fadB review notes

## 2026-11-06: complete strain168 review

Pristine seed captured before edits in bacillus-review/fadB-baseline.json. Every original annotation payload is retained; no new GO rows were necessary. Official identity and frozen UniProt agree on strain168 and the historical locus synonym. All rows, including broad molecular functions and the FadA phenylacetate/localization uncertainties, were assessed.

Default Falcon was genuinely attempted and failed with HTTP403 authentication failure; this is manual research, with no fabricated provider report. Normal PAINT loss screening reported no IRD/IKR on this lineage. Current GO reaction definitions were checked through QuickGO.

FadB (YsiB) is an enoyl-CoA hydratase in the FadR-regulated fatty-acid degradation system of Bacillus subtilis 168. Recombinant FadB hydrates crotonyl-CoA. Its modest palmitate-growth phenotype is compatible with other hydratase activities, including the hydratase-like domain in FadN; it is not the multifunctional enterobacterial FadB architecture.

PMID:17189250 cached abstract was preserved. Author-uploaded full text was inspected independently: palmitate genetics uses 168-derived pMUTIN strains and IPTG to induce downstream genes. It does not measure purified FadE-to-ETF chemistry or target chain-length kinetics. See shared BACSU/fadE/fadE-source-analysis/primary-scope.md. The 2011 FadB direct study is DOI10.1007/s13213-010-0121-5; its institutional PDF and short scoped evidence distinguish strain168 DNA from recombinant BL21 expression. No isolated FadN assay was found. Its hydratase domain is explicitly retained as an additional capability hypothesis rather than declared absent.


## 2026-12-13 IBA propagation audit (Batch M)
- Generated `fadB-phylo.yaml` (PANTHER 19.0, `PTHR11941`, LUCA root `PTN000941828`, 560 leaves).
- Added `propagation_review` on `GO:0006635` (`fatty acid beta-oxidation`, `IBA`, `NO_FAILURE_CORE`): all four seeds sit in the mammalian mitochondrial clade `PTN000234547` (nearest seed rat `Echs1` `RGD:69330`, 40.6% identity over 239 aligned residues), and *B. subtilis* FadB retains both active-site glutamates (`E111`, `E131` corresponding to `P14604` `E144`/`E164`). Backfilled `record_section` (`CC:CATALYTIC ACTIVITY`) on `GO:0018812`.
