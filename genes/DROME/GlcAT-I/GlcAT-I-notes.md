# Curation Notes — *Drosophila melanogaster* `GlcAT-I` (`UniProtKB:O97422`)

## 2027-01-01 — Batch 94 (`PANTHER:PTHR10896` / `PTHR10896:SF65`) Curation

### 1. Enzymatic Specificity vs *Drosophila* Paralogs (`GlcAT-P` & `GlcAT-S`)
- *Drosophila* encodes three GT43 enzymes (`PMID:12511570`): `GlcAT-I` (`CG6207`, `O97422`, 306 aa, `PTHR10896:SF65`) on the bilaterian GlcAT-I branch, and `GlcAT-P` (`DmGlcAT-BSI`, `Q9VTG7`, `SF50`) + `GlcAT-S` (`DmGlcAT-BSII`, `Q9VLA1`, `SF51`) on the bilaterian HNK-1/broad-specificity branch (`PTN000096175`).
- `O97422` conserves transmembrane anchor `12..29`, uridine-binding `Asp88`, Mn2+-coordinating `161-DDD-163`, Gal1-stacking `Trp214`, `Arg248`, catalytic base `Glu252`, and donor loop `Arg281`, and selectively glucuronylates the linkage trisaccharide `Galbeta1-3Galbeta1-4Xyl` (`PMID:12511570`).
- Unlike *C. elegans*, adult *Drosophila* synthesizes both 4-O-sulfated and unsulfated chondroitin disaccharides alongside heparan sulfate (`PMID:10644674`), so `GO:0050650`, `GO:0015012`, and `GO:0120532` are all `ACCEPT`ed.
- FlyBase's uncited gene description (`GlcAT-I-deep-research-flybase.md`) is traced to `PMID:12511570` and `PMID:10644674` with a `WRONG_STATEMENT` typo fix for `"chondoritin"`.
