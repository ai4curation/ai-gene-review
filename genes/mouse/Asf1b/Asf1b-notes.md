# Curation Notes: Mouse Asf1b (`UniProtKB:Q9DAP7`)

## 1. Gene & Family Identity
- **Approved MGI Symbol**: `Asf1b` (*anti-silencing function 1B histone chaperone*; alias `Cia2`; `MGI:1914180`, `UniProtKB:Q9DAP7`, 202 aa, `SV=1`, chromosome 8).
- **PANTHER 19.0 Subfamily**: `PANTHER:PTHR12040:SF22` (`HISTONE CHAPERONE ASF1B`) within `PANTHER:PTHR12040` (`ANTI-SILENCING PROTEIN 1`).
- **Sequence & Residue Conservation**: Shares 89.6% full-length identity (and >96% globular core identity) with human `ASF1B` (`Q9NVP2`), preserving all 12 benchmark positions (`D36/D37/D54/V62/G63/P64/V94/R108/Y112/R145/T147/W153` in `file:interpro/panther/PTHR12040/PTHR12040-bioinformatics/member_architectures.tsv`).

## 2. Mouse Experimental Literature & Subfunctionalization
- **Spermatogenesis & TFIID bromodomain / nuclear localization (`PMID:12842904`)**: Umehara & Horikoshi (2003) cloned mouse `Cia-II` (`Asf1b`), showed predominant expression in testis/proliferating tissues (spermatogonia and spermatocytes), and demonstrated H3-H4 histone chaperone interaction.
- **Female reproductive capacity, oogonial proliferation, and meiotic entry (`PMID:26850882`)**: Messiaen et al. (2016) analyzed `Asf1b`-deficient mice; unlike embryonic-lethal `Asf1a-/-` mice, `Asf1b` loss is viable in somatic development but severely reduces female reproductive capacity by impairing fetal germ-cell proliferation, delaying meiotic initiation (stra8/synaptonemal progression), and depleting the primordial follicle reserve.
- **Fertilization & pre-implantation development (`PMID:34906203`)**: Wang et al. (2022) demonstrated in mouse oocytes and pre-implantation embryos (`full_text_available: true`) that `Asf1b` localizes to oocyte/zygotic nuclei, regulates S-phase DNA replication (`EdU` incorporation) and H3.3/H3K9me3/H3K27me3 reprogramming in 2-cell/4-cell embryos, and causes developmental arrest prior to blastocyst formation when depleted. Note that this full-text study directly corroborates the reproductive/gametogenic requirement reported in abstract-only `PMID:26850882`.
- **Exclusion from `HIRA`-mediated transcription-coupled H3.3 deposition (`PMID:21173268`, `PMID:16980972`)**: Yang et al. (2011) directly tested `Asf1b` alongside `Asf1a` in mouse myoblasts and showed that `HIRA` and `Asf1a`, **but not `Asf1b`**, deposit `H3.3` at `MyoD` regulatory regions during transcriptional activation.

## 3. Key Annotation Review Decisions
- **Core functions (`ACCEPT`, 20 rows across 8 terms)**: `GO:0140713` (`histone chaperone activity`), `GO:0042393` (`histone binding`), `GO:0006335` (`DNA replication-dependent chromatin assembly`), `GO:0006334` (`nucleosome assembly`), `GO:0006325` (`chromatin organization`), `GO:0000785` (`chromatin`), `GO:0005634` (`nucleus`), and `GO:0005654` (`nucleoplasm`).
- **Non-core (`KEEP_AS_NON_CORE`, 2 rows)**: `GO:0001835` (`blastocyst hatching`, `IMP` [`PMID:34906203`], downstream pre-implantation embryonic consequence of zygotic `Asf1b` cell-proliferation/chromatin function) and `GO:0005829` (`cytosol`, `IEA`, transient cytosolic histone supply pool).
- **Imprecise general term (`TOO_GENERAL`, 2 rows)**: `GO:0032991` (`protein-containing complex`, `IEA` and `ISO`).
- **Removed (`REMOVE`, 1 row)**: `GO:0140673` (`transcription elongation-coupled chromatin remodeling`, automated `UniProtKB-KW` `IEA` mapping contradicted by vertebrate `SF22` exclusion from `HIRA`/`HUCA`, matching `PTHR12040-review.yaml` and human `ASF1B`).
