# Curation Notes: *Danio rerio* `astn1` (`UniProtKB:A0A8M1RIG4`)

## Gene Identity & Phylogenetic Placement
- **UniProtKB**: `A0A8M1RIG4` (`SV=1`, TrEMBL, 1,319 aa; `ZFIN:ZDB-GENE-050320-140`, chromosome 13, `si:dkey-91i10.3`).
- **PANTHER 19.0**: `PANTHER:PTHR16592:SF8` (*ASTROTACTIN-1*), tree leaf `PANTHER:PTN000762013` under Euteleostomi speciation node `PANTHER:PTN002703251`.
- **Orthology & Teleost Paralog Retention**:
  - `A0A8M1RIG4` is the 1:1 zebrafish `SF8` ortholog of mouse `Astn1` (`UniProtKB:Q61137`, `MGI:MGI:1098567`, 81% sequence identity over 1,255 aligned columns spanning 95% of zebrafish `astn1` and 96% of mouse `Astn1`) and human `ASTN1` (`UniProtKB:O14525`, full-sequence BLOSUM62 score `5,662.0` vs `3,413.0` against human `ASTN2`).
  - Importantly, although PANTHER 19.0's `SF2` neopterygian branch (`PTN002703266`) includes spotted gar `W5MB90` and medaka `A0A3B3HY08` without a zebrafish leaf, *Danio rerio* also retains an intact full-length `SF2` paralog `astn2` (`UniProtKB:A0AC58JMU4`, `ZFIN:ZDB-GENE-140106-233`, 1,292 aa, `Arg1128`/`Trp1263`; `RESULTS.md`), confirming 1:1 subfunctionalized retention of both `astn1` and `astn2` in zebrafish.

## Literature Search (Negative Direct Functional Literature -> `nd_case: INFERABLE`)
- Targeted literature searches across PubMed (`"astn1" AND ("Danio" OR "zebrafish")`, `"astrotactin" AND ("Danio" OR "zebrafish")`, `"ZDB-GENE-050320-140"`, `"si:dkey-91i10.3"`, and `"A0A8M1RIG4"`) returned 0 primary experimental publications characterizing *Danio rerio* `astn1` function, localization, or molecular activity.
- Consequently, ZFIN's `GO:0003674` (`molecular_function`, `ND`, `GO_REF:0000015`) annotation accurately reflects the absence of species-specific literature on *Danio rerio* `astn1` and is `ACCEPT`ed under `nd_case: INFERABLE` (`projects/NO_DATA.md`), while its conserved neuronal surface adhesion-ligand activity (`GO:0098632` `cell-cell adhesion mediator activity`) is inferred by 1:1 orthology (`ISS`) from mouse `Astn1` (`UniProtKB:Q61137`, `PMID:8602532`).

## Structural & Residue Conservation (`PTHR16592-bioinformatics/RESULTS.md`)
- **Dual-pass transmembrane topology & ER signal-peptidase cleavage**:
  - Annotated N-terminal signal segment `1..34` (`FT   SIGNAL`) and first transmembrane helix `163..187` (`FT   TRANSMEM`, Kyte-Doolittle `168..186`, `KD = 2.89`), plus a conserved second transmembrane helix `412..430` (`KD = 2.16`) ending at the `SF8` ER signal-peptidase cleavage site `Ala427/Ser428` (orthologous to `Ser401/Ser402` in human `O14525` and mouse `Q61137`; `PMID:30696770`).
- **Surface-exposed C-terminal ectodomain cassette**:
  - Retains EGF-like repeats, the non-pore-forming MACPF domain (`FT   DOMAIN 829..1017`), EGF-4, FnIII, annexin-like domain, and C-terminal beta-hairpin (`Trp1290`), with all `8/8` (`16` cysteines) ectodomain disulfide bridges and both essential MACPF N-glycosylation sequons (`Asn747` and `Asn760`) intact (`PMID:27249642`).
  - Carries the invariant `SF8` MACPF/FnIII interface motif (`Met820/Asn822/Thr1165`) and **`Thr1155`** at aligned `O75129:Arg1175` (whereas zebrafish `astn2` `A0AC58JMU4` carries `Arg1128`), confirming that absence of inositol-polyphosphate binding is conserved in teleost `astn1`.
