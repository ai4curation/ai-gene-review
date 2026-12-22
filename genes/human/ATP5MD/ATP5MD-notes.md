# ATP5MD / ATP5MK (DAPIT / USMG5) Curation Notes

## Nomenclature and Repository Path Preservation
- **UniProtKB**: `Q96IX5` (`ATPMK_HUMAN`, 58 aa, sequence version 1; mature polypeptide residues 2–58 after initiator Met1 cleavage per mitochondrial N-terminomics `PMID:25944712`).
- **HGNC**: `HGNC:30889`, current approved symbol **`ATP5MK`** (formerly `USMG5`, then `ATP5MD`; synonyms `DAPIT`, `HCVFTP2`).
- **Repository path rule**: This review is intentionally retained at `genes/human/ATP5MD/ATP5MD-ai-review.yaml` with `gene_symbol: ATP5MD` and `aliases: [ATP5MK, DAPIT, USMG5, HCVFTP2]` because `modules/mitochondrial_complex_v.yaml` cites `source_id: file:human/ATP5MD/ATP5MD-ai-review.yaml`.

## Family and Structural Synthesis (`PANTHER:PTHR34038`)
- `Q96IX5` is the reference anchor protein of **`PANTHER:PTHR34038`** (sole subfamily `PANTHER:PTHR34038:SF1`, 30 PANTHER 19.0 leaves across 19 bilaterian species in Euteleostomi and Arthropoda; absent from fungi, plants, nematodes, and prokaryotes).
- Tripartite sequence-structure organization (Met1-inclusive numbering; subtract 1 for mature cryo-EM numbering):
  1. **Matrix/juxtamembrane N-terminal segment (residues 2–25)**: contains conserved `Phe19`/`Asn20` (`30/30` and `28/30` leaves) and dibasic `Lys16`/`Lys17` (conserved reversible `SIRT3`-regulated acetylation sites mapped in mouse liver mitochondria, `PMID:23576753`).
  2. **Juxtamembrane `Gly26-Arg27` N-cap and `Ala33-Thr34-Tyr35-Gly36` single-pass Fo transmembrane helix (`Ala33–Phe45`)**: `Gly26` (`30/30`), `Arg27` (`28/30` leaves, `22/22` live UniProtKB), `Thr34` (`30/30` leaves), aromatic `Tyr35` (`29/30` leaves), small-sidechain `Gly36` (`Gly`/`Ala` in `28/30` leaves), and central nonpolar `Ile41` (`29/30` leaves) pack at the peripheral edge of the Fo membrane wedge alongside subunits `e`, `g`, and `a` (`PMID:32900941`, `PMID:37244256`).
  3. **Intermembrane-space (IMS) polybasic stop-transfer tail (`Lys46–Thr58`)**: carries four basic residues (`Lys46`, `Arg48`, `Lys50`, `Lys51`) anchoring the C-terminus at the IMS leaflet and Complex V dimer-oligomer interface. Exon 3 of human `ATP5MK` encodes all residues downstream of `Asn29`, so pathogenic splice-donor mutations (`c.87+1G>C` in `PMID:29917077`; `c.87+1G>A` in `PMID:40014158`) skip exon 3, abolish detectable protein, and selectively deplete dimeric Complex V and mitochondrial ATP synthesis while sparing monomeric Complex V.

## Audit of External Provider Deep Research (`ATP5MD-deep-research-affinage.md`)
- Generated verbatim from `https://affinage.wi.mit.edu/api/gene/ATP5MD` (`2026-06-09T22:02:44`, 8 citations).
- **Strengths**: Accurately synthesizes HeLa RNAi knockdown (`PMID:21345788`), Ashkenazi founder splice variant `c.87+1G>C` and cDNA rescue (`PMID:29917077`), second MC5DN6 splice-donor variant `c.87+1G>A` (`PMID:40014158`), rat β-cell glucose responsiveness (`PMID:32664368`), and `GO:0005198` (`structural molecule activity`).
- **Defects & Omissions**:
  1. **Uncorroborated lysosomal localization (`GO:0005764 lysosome`)**: Affinage imports `GO:0005764 lysosome` into its mechanism profile (`- **localization:** GO:0005739 mitochondrion, GO:0005764 lysosome`) based on Kontro et al. 2012 (`PMID:22688299`), which used a single custom polyclonal anti-DAPIT antibody for immunofluorescence in HUVEC/HEK293T cells without knockdown/knockout specificity controls. Native Complex V purifications (`PMID:17570365`, `PMID:17575325`), quantitative human mitochondrial proteomics (`PMID:34800366`), and cryo-EM reconstructions of human and mammalian F1Fo ATP synthase (`PMID:37244256`, `PMID:32900941`) establish ATP5MK exclusively as inner-mitochondrial-membrane Fo subunit `k`, not a V-ATPase subunit. Recorded as `WRONG_STATEMENT` on `ATP5MD-deep-research-affinage.md`.
  2. **Omission of structural cryo-EM and human Fo assembly genetics**: Affinage misses all mammalian/human Complex V cryo-EM structures (`PMID:37244256`, `PMID:32900941`) and human Fo knockout assembly genetics (`PMID:29440398`), and maps pathway only to root Reactome `R-HSA-1430728` (`Metabolism`).

## Granularity Decisions on the 17 GOA Rows + Proposed `NEW` Annotations
- `GO:0045259` (`proton-transporting ATP synthase complex`, `IBA`, `NAS`, `ISS`, `IMP`): `ACCEPT`.
- `GO:0005743` (`mitochondrial inner membrane`, `NAS`, `TAS` x4): `ACCEPT`.
- `GO:0005739` (`mitochondrion`, `IEA`, `IDA`, `HTP`, `IMP`): `ACCEPT` alongside `GO:0005743` per Root Organelle Policy (`projects/ORGANELLES.md`).
- `GO:0031966` (`mitochondrial membrane`):
  - `EXP` `PMID:29917077` -> `MODIFY` to `GO:0005743` (`mitochondrial inner membrane`), as Barca et al. 2018 explicitly characterizes USMG5/ATP5MK within inner-mitochondrial-membrane Complex V dimers.
  - `IEA` `GO_REF:0000044` (`SL-0171`) and `EXP` `PMID:21345788` -> `TOO_GENERAL`, because their own evidence stops at `mitochondrial membrane` / whole-mitochondria assays while `GO:0005743` is asserted in this review.
- `GO:0015986` (`proton motive force-driven ATP synthesis`, `NAS` `PMID:26297831`): `ACCEPT`.
- `NEW` annotations: `GO:0005198` (`structural molecule activity`, `enables`, `IMP` `PMID:29917077`), `GO:0046933` (`proton-transporting ATP synthase activity, rotational mechanism`, `contributes_to`, `IMP` `PMID:29917077`), and `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`, `involved_in`, `IMP` `PMID:29917077`). Note: `GO:0033615` (`mitochondrial proton-transporting ATP synthase complex assembly`) from the prior `INITIALIZED` stub is removed rather than proposed as `NEW`, because `GO:0033615` in GOA is reserved for dedicated trans-acting assembly chaperones (`ATPAF1`, `ATPAF2`, `FMC1`, `TMEM70`, `TMEM242`) rather than stoichiometric Fo structural subunits, and loss of `ATP5MK` leaves monomeric Complex V assembled (`PMID:29917077`).
