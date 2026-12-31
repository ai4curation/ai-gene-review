# VLN1 (`UniProtKB:O81643`, *Arabidopsis thaliana* `AT2G29890`) Curation Notes

## Family & Structural Architecture (`PANTHER:PTHR11977:SF25`)
- **Sequence**: `UniProtKB:O81643` (909 aa, sequence version 2), *Arabidopsis thaliana* Villin-1 (`VLN1` / `AtVLN1`).
- **Modular architecture**: Six tandem gelsolin-homology domains (G1–G6, ~residues 27–757) connected via a Ser/Pro-rich linker to a C-terminal villin headpiece domain (VHP, residues 838–909; `InterPro:IPR003128` / `IPR036886`).
- **Divergence of Ca2+-regulatory sites (`file:ARATH/VLN1/VLN1-phylo.yaml`, `file:../../interpro/panther/PTHR11977/PTHR11977-bioinformatics/RESULTS.md`)**:
  - In `PANTHER:PTHR11977#g1_calcium_severing_triad` (anchored on human `GSN` `UniProtKB:P06396` `D93`/`E124`/`D136`, corresponding to mature plasma gelsolin `Asp66`/`Glu97`/`Asp109`), `VLN1` carries `Asn46` at `D93` (`SUBSTITUTED`, disrupting the G1 intra-domain type-II Ca2+ coordination shell; Huang et al. 2005 [PMID:15659626, "According to these criteria, VLN1 has poorly conserved type 1 and type 2 sites in domain G1, which may account for the lack of Ca 2+ regulation of its activity."]) while retaining `Asp77` (`E124`) and `Asp89` (`D136`), and further loses multiple G4/G6 Ca2+-coordinating residues conserved in group II/III *Arabidopsis* villins (`VLN2`–`VLN5`).
  - Retains the C-terminal villin headpiece basic F-actin-binding residue `Arg871` aligned to human `VIL1` `Lys789` (`PANTHER:PTHR11977#vhp_actin_bundling_patch`), consistent with functional F-actin binding by GFP–AtVLN1 headpiece in plant and mammalian cells (Klahre et al. 2000 [PMID:10631247, "Even the headpiece of AtVLN 1, which lacks many of the highly conserved residues in this domain, was able to interact with mammalian actin."]).

## Key Biochemical & Cell-Biological Evidence
1. **Klahre et al. 2000 (`PMID:10631247`)**: Cloned *Arabidopsis* `AtVLN1`–`AtVLN4`; showed ubiquitous tissue expression of `VLN1` and demonstrated that GFP fusions to full-length `AtVLN1` and its isolated C-terminal VHP decorate actin filaments in vivo (`GO:0003779`, `GO:0015629`).
2. **Huang et al. 2005 (`PMID:15659626`)**: Definitive biochemical characterization of recombinant `VLN1`:
   - Binds F-actin with high affinity (`Kd = 1.11 ± 0.27 uM`) and cross-links filaments into thick bundles independently of free `[Ca2+]` across `10 nM` to `1 mM` (`GO:0051015`, `GO:0007015`, `GO:0051017`).
   - Protects actin filaments and cables against `ADF1`-mediated depolymerization (`GO:0030835`).
   - Strictly lacks actin nucleation (`NOT GO:0045010`), barbed-end capping (`NOT GO:0051016`), actin filament severing (`NOT GO:0051014`), and stimulation of dilution-mediated actin filament depolymerization (`NOT GO:0030042`).
3. **Khurana et al. 2010 (`PMID:20807878`)**: Single-filament TIRF microscopy comparing Ca2+-insensitive `VLN1` with Ca2+-dependent `VLN3`:
   - `VLN1` bundles actin filaments by a "catch and zipper" mechanism (`Kd ~ 0.7 uM`), does not sever filaments even at `10`–`1000 uM` free Ca2+, and does not block `VLN3`-mediated severing in `VLN1 + VLN3` co-assemblies, enabling turnover of thick actin cables in vivo.

## GOA & Source-Record Audit
- All 4 `NOT` (`negated: true`) `IDA` rows from `TAIR` (`PMID:15659626`) on `GO:0030042`, `GO:0045010`, `GO:0051014`, and `GO:0051016` are textbook-accurate experimental negative annotations (`ACCEPT`).
- Crucially, PANTHER PAINT already withholds `GO:0051014`, `GO:0051016`, `GO:0008154`, and `GO:0005546` from Viridiplantae `VLN1` (restricting them to Unikonts `PTN000240164` / `PTN008531885`), so `VLN1` receives only the three Eukaryota-root `PTN002633351` IBAs (`GO:0015629`, `GO:0051015`, `GO:0007015`), all three of which are `ACCEPT`ed (`VLN1` is itself a PAINT experimental seed!).
- `GO:0005737` (`cytoplasm`, `ISM`) and `GO:0005856` (`cytoskeleton`, `IEA`) are marked `TOO_GENERAL` because `GO:0015629` (`actin cytoskeleton`) is asserted with both `is_active_in` and `located_in`.
- **UniProtKB Keyword Defect (`VLN1-uniprot.txt`)**: `UniProtKB:O81643` carries `KW   Actin capping; ... Calcium;` on line 152, directly contradicting its own curated `CC -!- FUNCTION` line (`"Binds actin and actin filament bundles in a Ca(2+)/calmodulin-insensitive manner, but is unable to sever, cap, and nucleate actin filament formation in vitro."`). Recorded as a `CONFIRMED` `UNIPROT` `source_defects` entry.
