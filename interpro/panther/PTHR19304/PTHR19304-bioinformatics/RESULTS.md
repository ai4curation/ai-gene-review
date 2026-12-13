# Bioinformatics Survey of `PANTHER:PTHR19304` (`CYCLIC-AMP RESPONSE ELEMENT BINDING PROTEIN` — `ATF2` / `ATF7` / `CREB5` / `SKO1` / `CST6` / `atf1` bZIP Transcription Factors)

## 1. Reproducibility & Non-Circular Data Sources

All domain architectures, motif calls, residue coordinates, and multiple-sequence-alignment projections in this survey are generated reproducibly by `survey_pthr19304.py` (emitting `member_architectures.tsv`) from sequence, domain, and phylogenetic inputs with **zero GO term input** and zero hardcoded coordinate tables:

- `.cache/panther_release/PANTHER19.0.sqlite`: PANTHER 19.0 phylogenetic tree (`108` leaves across `45` species and `9` subfamilies), NHX speciation/duplication events, family alignment (`PTHR19304.AN.fasta`), and full-length leaf sequences.
- `.cache/panther/panther-members-19.0.tsv`: `55` indexed `PTHR19304` accessions (`52` active in UniProtKB — including `16` secondary accessions that resolve to human `P15336`, *C. elegans* `Q86MD3`, or *S. pombe* `P52890` — plus `3` deleted Ensembl reference-proteome entries `E7FFR4`, `F1N177`, and `F1QIZ9` analyzed from their PANTHER 19.0 sequences).
- `.cache/uniprot_seq/*.seq` and `*.sv`: live UniProtKB sequences and sequence versions for all `23` reviewed Swiss-Prot entries and all `52` active indexed accessions (`62` unique accessions in `member_architectures.tsv`).
- `interpro/panther/PTHR19304/PTHR19304-entries.csv`: `23` reviewed UniProtKB/Swiss-Prot entries (`9` vertebrate `ATF2`/`ATF7`/`CREB5` entries, `1` nematode `atf-7` entry, and `13` fungal `SKO1`/`CST6`/`ACA1`/`atf1`/`atf21`/`atf31`/`pcr1`/`atfB`/`Atf1` entries).

To regenerate `member_architectures.tsv`:

```bash
python interpro/panther/PTHR19304/PTHR19304-bioinformatics/survey_pthr19304.py
```

---

## 2. Phylogenetic Topology & Subfamily Organization

In PANTHER 19.0, `PANTHER:PTHR19304` (`CYCLIC-AMP RESPONSE ELEMENT BINDING PROTEIN`) spans `108` tree leaves in `45` eukaryotic species across `9` formal subfamilies:

1. **Family root `PANTHER:PTN004510459` (`Eukaryota`, speciation, `108` leaves in `45` species)**: Splits a single green-algal leaf (*Chlamydomonas reinhardtii* `PTN004510482`, `UniProtKB:A0A2K3DSZ4`, `524` aa, assigned to `PTHR19304:SF5`) from `PANTHER:PTN000447646` (`Opisthokonts`, speciation, `107` leaves in `44` species).
2. **Fungal branches (`32` leaves across `5` subfamilies)**:
   - `PANTHER:PTHR19304:SF5` (`ACTIVATING TRANSCRIPTION FACTOR-2`, paraphyletic/ancestral bucket with `25` leaves total: `14` fungal leaves including *Saccharomyces cerevisiae* `SKO1` `Q02100`, *Candida albicans* `SKO1` `Q59VR1`, *Schizosaccharomyces pombe* `atf21` `P78962`, and *Aspergillus fumigatus* `atfB` `Q4WVQ7`, alongside `10` invertebrate metazoan leaves and `1` chlorophyte leaf).
   - `PANTHER:PTHR19304:SF40` (`ATF_CREB ACTIVATOR 1-RELATED`, `4` Saccharomycetaceae-Candida leaves including *S. cerevisiae* WGD ohnologs `CST6` `P40535` and `ACA1` `P39970`, plus *C. albicans* `RCA1` `Q5AB69`).
   - `PANTHER:PTHR19304:SF43` (`ATFA`, `7` Pezizomycotina leaves including *Aspergillus nidulans* `atfA` `C8VJ72`).
   - `PANTHER:PTHR19304:SF44` (`TRANSCRIPTION FACTOR ATF1-RELATED`, `5` *Schizosaccharomyces* leaves including *S. pombe* `atf1` `P52890` and `atf31` `Q09771`; out-of-tree Swiss-Prot heterodimer partner `pcr1` `Q09926` is `171` aa).
   - `PANTHER:PTHR19304:SF45` (`BZIP DOMAIN-CONTAINING PROTEIN`, `2` Dikarya leaves: *Sclerotinia sclerotiorum* `A7E6A4` and *Puccinia graminis* `E3KXV5`).
3. **Eumetazoan ancestor `PANTHER:PTN001062067` (`Eumetazoa`, speciation, `75` leaves in `30` species)**:
   - **Invertebrate Eumetazoa (`10` leaves in `PTHR19304:SF5`)**: Includes *Trichoplax adhaerens* (`PTN001062091`), *Caenorhabditis elegans* `atf-7` (`Q86MD3`), *Drosophila melanogaster* `Atf-2` (`Q2PE13`), and *Anopheles gambiae* (`A0A1S4GYW6`).
   - **Vertebrate 2R whole-genome triplication `PANTHER:PTN000447650` (`65` leaves)**: Splits vertebrate ohnologs into three major paralogous subfamilies:
     - `PANTHER:PTHR19304:SF8` (`CYCLIC AMP-RESPONSIVE ELEMENT-BINDING PROTEIN 5`, `23` leaves; human `CREB5` `Q02930`, mouse `Creb5` `Q8K1L0`).
     - `PANTHER:PTHR19304:SF9` (`CYCLIC AMP-DEPENDENT TRANSCRIPTION FACTOR ATF-2`, `18` leaves plus `2` hominid duplicate-model leaves in `PTHR19304:SF46`; human `ATF2` `P15336`, mouse `Atf2` `P16951`, rat `Atf2` `Q00969`, chicken `ATF2` `O93602`).
     - `PANTHER:PTHR19304:SF10` (`CYCLIC AMP-DEPENDENT TRANSCRIPTION FACTOR ATF-7`, `22` leaves; human `ATF7` `P17544`, mouse `Atf7` `Q8R0S1`; orangutan `ATF7` `Q5R9C9` in Swiss-Prot).

---

## 3. Universal Conservation of the C-Terminal CRE-Binding bZIP Domain (`PF00170` / `PS50217`)

Using human `ATF2` (`UniProtKB:P15336`, `SV=4`, `505` aa) as the sequence anchor, `survey_pthr19304.py` evaluates conservation of the five core DNA-base-contacting basic-region residues (`Asn362, Ala365, Ala366, Cys369, Arg370` in `ERNRAAASRCR`, positions `362..370`) and the five heptad leucine-zipper `d`-positions (`Leu380, Leu387, Leu394, Leu401, Leu408`):

- **Reviewed Swiss-Prot entries (`n=23`)**: **`23/23` (`100%`)** retain an intact canonical `N-x2-A-A-x2-[C/F/Y]-R` (`N-x7-R`) CRE-contacting basic motif immediately N-terminal to a five-heptad coiled-coil leucine zipper (`bZIP_Nx7R=23/23`):
  - All `9` vertebrate `ATF2`/`ATF7`/`CREB5` entries carry `NRAAASRCR` (`ATF2`/`ATF7`) or `NRAAATRCR` (`CREB5`) followed by five strict heptad leucines (`LLLLL`).
  - *C. elegans* `atf-7` (`Q86MD3`, `509` aa) carries `NKAAAVRYR` (`Asn401, Ala404, Ala405, Tyr408, Arg409`) followed by hydrophobic coiled-coil heptads (`MMLNL`).
  - All `13` fungal Swiss-Prot entries — including the compact *S. pombe* heterodimer subunits `pcr1` (`Q09926`, `171` aa: `NRIAASKFR@20`, `LALLL`) and `atf31` (`Q09771`, `209` aa: `NRQAAQKCR@131`, `LYLLL`), *Aspergillus* `atfB` (`318–328` aa: `NRLAASKCR`, `LVLLL`/`LQLLL`), *S. cerevisiae* `SKO1` (`Q02100`, `647` aa: `NRVAASKFR@439`, `IYLLS`), `CST6` (`P40535`, `587` aa: `NRIAASKCR@435`, `LILYF`), `ACA1` (`P39970`, `489` aa: `NRIAASKCR@394`, `LIMYM`), and *S. pombe* `atf1` (`P52890`, `566` aa: `NRQAALKCR@482`, `LYLLL`) — preserve `Asn`, `Ala`, `Ala`, `Cys/Phe`, and `Arg` across the `9`-residue DNA-contacting helix.
- **PANTHER 19.0 tree leaves (`n=108`)**: **`107/108` (`99.1%`)** retain an intact CRE-binding bZIP domain:
  - `105/108` (`97.2%`) carry canonical `N-x2-[A/S/T]-A-x2-[C/F/Y/S]-R` (`Asn362` conserved in `105/108`, `Ala366` in `108/108`, `Arg370` in `107/108`), including the basal chlorophyte leaf *Chlamydomonas reinhardtii* `PTN004510482` (`A0A2K3DSZ4`: `NRVTAARSR@248`).
  - `2/108` Dipteran `SF5` orthologs (*Drosophila melanogaster* `Atf-2` `Q2PE13` `RRAAASRYR@291` and *Anopheles gambiae* `A0A1S4GYW6` `WKEAAKRYR@305`) substitute `Arg` or `Trp` at the `Asn362`-equivalent column and `Tyr` at `Cys369` while preserving `Ala-Ala`, `Arg`, and the leucine zipper (`LLLLH`).
  - Only `1/108` leaf — unreviewed *Sclerotinia sclerotiorum* gene model `A7ET35` (`SS1G_08490`, `PTHR19304:SF43`) — shows a 1-residue register shift (`NARAAIKRD@399`) in the basic helix.
- **Absence of Acetyltransferase Fold**: Across all `23` Swiss-Prot entries and `108` tree leaves, zero members contain an acetyl-CoA-binding GNAT, MYST, or p300/CBP catalytic domain; the region linking the N-terminal regulatory modules to the C-terminal bZIP domain is intrinsically disordered.

---

## 4. Clade-Restricted N-Terminal Regulatory Modules

Unlike the universal C-terminal bZIP domain, N-terminal stress-signaling and transactivation modules partition sharply along phylogenetic boundaries:

1. **Eumetazoan N-Terminal C2H2 Zinc Finger (`IPR013087` / `PS50157`: `Cys27, Cys32, His45, His49` in `P15336`) and Dual MAPK `DQTPTPT` Switch (`Thr69, Thr71` in `P15336`)**:
   - **Vertebrate `SF8` / `SF9` / `SF10` (`PTN000447650`, `65` tree leaves)**: `57/65` (`87.7%`) tree leaves retain the N-terminal `C-x4-C-x12-H-x3-H` zinc finger and `62/65` (`95.4%`) retain the adjacent `DQTPTPT` (`Thr-Pro-Thr-Pro`) p38/JNK/ERK phospho-activation motif (`8/9` vertebrate Swiss-Prot entries: human/mouse/rat/chicken `ATF2`, human/orangutan/mouse `ATF7`, and human `CREB5` `Q02930`). Absence within vertebrates occurs only in N-terminally shorter alternative-promoter isoforms or truncated models, notably canonical mouse Swiss-Prot `Creb5` (`Q8K1L0`, `357` aa vs. human `Q02930` `508` aa) and deleted bovine fragment `F1N177` (`299` aa).
   - **Invertebrate Eumetazoa (`10` tree leaves under `PTN001062067`)**: `7/10` retain the N-terminal `C2H2` zinc finger and `8/10` retain `DQTPTPT` (including *Drosophila* `Atf-2` `Q2PE13` `DQTPTPT@57`: `Thr59, Thr61`). By contrast, nematode *C. elegans* `atf-7` (`Q86MD3`, `509` aa) lacks both the `C2H2` zinc finger and the `DQTPTPT` motif (`direct_znf=none`, `direct_tptp=none`), coupling instead to the PMK-1 p38 MAPK via a divergent N-terminal regulatory region.
   - **Fungi (`32` tree leaves; `13` Swiss-Prot entries) and Chlorophyta (`1` leaf)**: **`0/32` (`0%`)** fungal leaves (`0/13` fungal Swiss-Prot entries) and **`0/1` (`0%`)** chlorophyte leaf carry either the N-terminal `C2H2` zinc finger or the `DQTPTPT` motif.
2. **Fungal Atf1/Aft1 N-Terminal Stress & Recombination Modules**:
   - Fission yeast `atf1` (`P52890`, `SF44`) and filamentous fungal `AtfA`/`Atf1` orthologs (`SF43`) instead carry fungal-specific N-terminal `Aft1_OSM` (`IPR020956` / `PF11784`), `Aft1_HRA` (`IPR021755` / `PF11786`), and `Aft1_OSA` (`PF11785`) domains with dispersed Pro-directed Sty1/Spc1 MAPK `Ser/Thr-Pro` sites, whereas Saccharomycetaceae `SKO1` (`Q02100`, `SF5`) uses an N-terminal Cyc8-Tup1 repression/Hog1-docking region (`Ser108, Thr113, Ser126`) and `CST6`/`ACA1` (`SF40`) lack both `C2H2` zinc fingers and `Aft1_OSA`/`HRA` domains.

---

## 5. Focal Clade-Spanning Swiss-Prot Members & Controls

| Accession | Organism | Gene | Subfamily | SV | Length (aa) | N-Terminal `C2H2` ZnF | MAPK `DQTPTPT` | `bZIP` `N-x7-R` Motif (`Asn, Ala, Ala, Cys/Phe/Tyr, Arg`) | Heptad Zipper (`d1..d5`) |
|---|---|---|---|---:|---:|---|---|---|---|
| `P15336` | *Homo sapiens* | `ATF2` | `PTHR19304:SF9` | 4 | 505 | `C27, C32, H45, H49` | `T69, T71` (`DQTPTPT@67`) | `N362, A365, A366, C369, R370` (`NRAAASRCR@362`) | `L380, L387, L394, L401, L408` |
| `P17544` | *Homo sapiens* | `ATF7` | `PTHR19304:SF10` | 3 | 483 | `C9, C14, H27, H31` | `T51, T53` (`DQTPTPT@49`) | `N342, A345, A346, C349, R350` (`NRAAASRCR@342`) | `L360, L367, L374, L381, L388` |
| `Q02930` | *Homo sapiens* | `CREB5` | `PTHR19304:SF8` | 3 | 508 | `C18, C23, H36, H40` | `T59, T61` (`DQTPTPT@57`) | `N385, A388, A389, C392, R393` (`NRAAATRCR@385`) | `L403, L410, L417, L424, L431` |
| `Q8K1L0` | *Mus musculus* | `Creb5` | `PTHR19304:SF8` | 3 | 357 | `none` (short N-terminus) | `none` (short N-terminus) | `N234, A237, A238, C241, R242` (`NRAAATRCR@234`) | `L252, L259, L266, L273, L280` |
| `Q86MD3` | *Caenorhabditis elegans* | `atf-7` | `PTHR19304:SF5` | 1 | 509 | `none` | `none` | `N401, A404, A405, Y408, R409` (`NKAAAVRYR@401`) | `M419, M426, L433, L443*, V450*` (`MMLNL` direct) |
| `Q02100` | *Saccharomyces cerevisiae* | `SKO1` | `PTHR19304:SF5` | 1 | 647 | `none` | `none` | `N439, A442, A443, F446, R447` (`NRVAASKFR@439`) | `I457, Y464, L471, L478, S485` |
| `P40535` | *Saccharomyces cerevisiae* | `CST6` | `PTHR19304:SF40` | 1 | 587 | `none` | `none` | `N435, A438, A439, C442, R443` (`NRIAASKCR@435`) | `L453, I460, L467, Y474, F481` |
| `P52890` | *Schizosaccharomyces pombe* | `atf1` | `PTHR19304:SF44` | 1 | 566 | `none` | `none` | `N482, A485, A486, C489, R490` (`NRQAALKCR@482`) | `L500, Y507, L514, L521, L528` |
| `Q09771` | *Schizosaccharomyces pombe* | `atf31` | `PTHR19304:SF44` | 1 | 209 | `none` | `none` | `N131, A134, A135, C138, R139` (`NRQAAQKCR@131`) | `L149, Y156, L163, L170, L177` |
| `Q09926` | *Schizosaccharomyces pombe* | `pcr1` | `(unassigned)` | 1 | 171 | `none` | `none` | `N20, A23, A24, F27, R28` (`NRIAASKFR@20`) | `L38, A45, L52, L59, L66` |
