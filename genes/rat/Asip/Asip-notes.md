# Curation Notes for Rat Asip (`UniProtKB:Q99JA2`)

## 1. Provider & MOD Policy Note
- Per `AGENTS.md` and `projects/MOD_DESCRIPTIONS.md`, `mod_description_deep_research` is skipped for `rat` (RGD has no hand-written narrative gene descriptions), and Affinage deep research is run for human genes only.

## 2. Sequence Architecture, Rat Genetics & Propagation Cleanup (`PANTHER:PTHR16551:SF1`)
- **Precursor & Mature Chain**: 131 aa (`Q99JA2`, sequence version 1); signal peptide `1-22`, mature cutaneous paracrine antagonist `23-131` sharing 93% full-length identity with mouse `Asip` (`Q03288`), conserving `Asn39` N-glycosylation, all five `ICK` disulfides (`Cys92-Cys107`, `Cys99-Cys113`, `Cys106-Cys124`, `Cys110-Cys131`, `Cys115-Cys122`), `Asp108`, and the **`Arg116-Phe117-Phe118`** active-loop pharmacophore.
- **Direct Species Evidence (`STALE` ND Removal)**:
  - Kuramoto et al. (`PMID:11353396`) cloned rat `Asip` and identified the classic exon-2 19-bp deletion frameshift (`pos 36 -> stop 48`) responsible for the black nonagouti (`a`) rat coat and an intron-3 splice-donor polymorphism in `WKAH`/`BN` strains.
  - Yoshimi et al. (`PMID:24967838`) directly repaired the 19-bp `Asip` nonagouti deletion in `F344` rat embryos via CRISPR/Cas9 + ssODN knock-in, restoring Agouti-hooded coat pigmentation in vivo. Consequently, RGD's `GO:0008150` (`biological_process`, `ND`, `GO_REF:0000015`) row is `REMOVE`d with `nd_case: STALE`.
- **Upstream Mouse Error Cascade via RGD `ISO` (`GO_REF:0000121`)**:
  - RGD's automated `ISO` pipeline copied mouse `MGI:87853` errors from neomorphic `A^y` ubiquitous overexpression (`GO:0006091`, `GO:0008343`) and mouse-specific `A^vy` cis-IAP retrotransposon methylation (`GO:0040029`, `GO:0044725`) onto rat `Asip`; all four are `REMOVE`d with structured `propagation_review` (`SOURCE_BAD`) and `source_defects`, alongside root-overpropagated PAINT `GO:0005184` (`REMOVE`).

## 3. Reconciled Annotation Action Summary (`Asip-ai-review.yaml`)
- **Total reviewed entries**: `28` (`28` existing GOA rows + `0` `NEW` rows):
  - `ACCEPT`: `12` (`GO:0005576` x5, `GO:0031779` x2, `GO:0043473` x1, `GO:0048019` x1, `GO:0048022` x1, `GO:0070996` x1, `GO:0106072` x1)
  - `KEEP_AS_NON_CORE`: `2` (`GO:0031781`, `GO:0031782`)
  - `MODIFY`: `3` (`GO:0042438` x3 -> `GO:0048022`)
  - `TOO_GENERAL`: `1` (`GO:0005102`)
  - `MARK_AS_OVER_ANNOTATED`: `4` (`GO:0009755`, `GO:0032402`, `GO:0032438`, `GO:0048023`)
  - `REMOVE`: `6` (`GO:0005184` PAINT IBA; `GO:0006091` ISO; `GO:0008150` stale ND; `GO:0008343` ISO; `GO:0040029` ISO; `GO:0044725` ISO)
