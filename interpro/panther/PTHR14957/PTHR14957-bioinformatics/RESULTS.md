# Non-Circular Sequence, Structural, and Phylogenetic Survey of `PANTHER:PTHR14957`

## 1. Scope and Non-Circular Evidence Policy

This survey examines **`PANTHER:PTHR14957`** (*Ubiquitin-like-conjugating enzyme ATG10*) using strictly non-circular sequence, structural, and phylogenetic evidence:

1. **All 42 leaves** of the PANTHER 19.0 `PTHR14957` phylogenetic tree (`AN0` = `PTN001029551`, `SPECIATION` at `Eukaryota`; single subfamily `PTHR14957:SF1`).
2. **All 7 reviewed Swiss-Prot entries** listed in `PTHR14957-entries.csv` (`Q9H0Y0`, `Q8R1P4`, `Q9UTD5`, `Q8VZ52`, `Q55EL2`, `A0A0E0RMV2`, `A7KAI8`).
3. **All 10 reference-proteome members** indexed for `PTHR14957` in `.cache/panther/panther-members-19.0.tsv` (`Q9H0Y0`, `Q8R1P4`, `A0A8I5Y513`, `A4FUE9`, `A0A8V0XUQ1`, `A0A1L8I1V5`, `A0A8J1IXA0`, `Q3B7E0`, `Q9UTD5`, `A0A3N7HKD5`).
4. **Five non-circular structural and evolutionary comparators** outside the 42-leaf `PTHR14957` tree: *Saccharomyces cerevisiae* `Atg10` (`Q07879`, PDB `4EBR`/`4GSL`), *Kluyveromyces marxianus* `Atg10` (`W0TH64`, PDB `2LPU`/`3VX7`), *Drosophila melanogaster* `Atg10` (`Q4V6A8`), *Caenorhabditis elegans* `atg-10` (`Q18991`), and the paralogous human E2 enzyme `ATG3` (`Q9NT62`, PDB `4NAW`).

All quantitative results are generated reproducibly by [`survey_pthr14957.py`](survey_pthr14957.py) and tabulated in [`member_architectures.tsv`](member_architectures.tsv) (51 rows total). No Gene Ontology, PAINT, or GOA annotations are used as input evidence.

---

## 2. Tree Topology and the Split Between `PTHR14957` and `PTHR12866:SF5` in PANTHER 19.0

In PANTHER 19.0 (`PANTHER19.0.sqlite`), eukaryotic `ATG10` orthologs are partitioned across two separate family trees, whereas InterPro/UniProt's updated PANTHER HMM scan (`DR PANTHER; PTHR14957:SF1;`) consolidates both sets into `PTHR14957:SF1`:

- **`PTHR14957` (`AN0` = `PTN001029551`, `SPECIATION` at `Eukaryota`, 42 leaves across 40 species, 1 subfamily `PTHR14957:SF1`)**:
  - `AN1` (`PTN001805396`, `Unikonts`, 33 leaves): spans Metazoa (`AN2` = `PTN001029552`, 26 leaves including human `Q9H0Y0` at `AN17`/`PTN002495260`, mouse `Q8R1P4` at `AN22`/`PTN000383983`, zebrafish `Q3B7E0` at `AN43`/`PTN001029561`, sea urchin `STRPU`, insects `ANOGA`/`TRICA`, cnidarian `NEMVE`, and placozoan `TRIAD`), Dikarya fungi (`AN54` = `PTN001429947`, 6 leaves including *Schizosaccharomyces pombe* `Q9UTD5` at `AN60`/`PTN001805395`, *Neurospora crassa* `Q7SE15`, *Aspergillus nidulans* `C8VFF1`, *Yarrowia lipolytica* `B5FVE9`, *Mycosarcoma maydis* `A0A0D1DS17`, and *Puccinia graminis* `E3JYE5`), and Entamoebidae Amoebozoa (*Entamoeba histolytica* `C4LU59` at `AN64`/`PTN001429950`).
  - `AN65` (`PTN002495264`, `Bikonts`, 9 leaves): spans oomycetes (*Phytophthora ramorum* `H3GKQ3`) and Viridiplantae (*Chlamydomonas reinhardtii* `A0A2K3D4Y0`, *Klebsormidium nitens* `A0A1Y1HUN8`, *Marchantia polymorpha* `A0A2R6XUU6`, *Zea mays* `B8XVR1`, *Oryza sativa* `B7F927`, *Populus trichocarpa* `A0A3N7HKD5`, and two *Juglans regia* allelic/paralogous leaves `A0A6P9EU95`/`A0A6P9EFD9`).
- **Sister placement of remaining `ATG10` orthologs inside `PTHR12866` (`AN0` = `PTN000305307`, pre-Eukaryota `DUPLICATION` root, 182 leaves)**:
  - `PTN000305307` bifurcates into `AN1` (`PTN000305308`, `PTHR12866:SF2`, 128 eukaryotic `ATG3` leaves including human `ATG3` `Q9NT62` at `AN20`) and `AN244` (`PTN001767506`, `PTHR12866:SF5`, 52 leaves + 2 `SF10` leaves), which holds the remaining reference-proteome `ATG10` orthologs not captured in the 42-leaf `PTHR14957` tree — specifically core eudicots/monocots/bryophytes including *Arabidopsis thaliana* `ATG10` (`Q8VZ52`, `AN326`/`PTN000305385`), Dictyostelid Amoebozoa including *Dictyostelium discoideum* `atg10` (`Q55EL2`, `AN266`/`PTN000983738`), Ecdysozoa including *Drosophila melanogaster* `Atg10` (`Q4V6A8`, `AN261`/`PTN002292713`) and *Caenorhabditis elegans* `atg-10` (`Q18991`, `AN258`/`PTN000305383`), and *Candida albicans* (`Q5AEI2`).
  - In UniProt/InterPro's HMM library (`PTHR14957-entries.csv`), `Q8VZ52`, `Q55EL2`, `Q4V6A8`, and `Q18991` all score as `PTHR14957:SF1` rather than `PTHR12866`, whereas *Gibberella zeae* (`A0A0E0RMV2`) and *Ogataea/Pichia angusta* (`A7KAI8`) are non-reference-proteome Swiss-Prot entries matched to `PTHR14957:SF1` by HMM alone.
- **Extreme primary-sequence divergence in Saccharomycetaceae budding yeasts**:
  - Crystal structures of *S. cerevisiae* `Atg10` (`Q07879`, 167 aa; PDB `4EBR`, `4GSL`) and *K. marxianus* `Atg10` (`W0TH64`, 147 aa; PDB `2LPU`, `3VX7`, `3VX8`) demonstrate the identical non-canonical E2-like catalytic core fold (`PF03987` `Autophagy_act_C` / Gene3D `3.30.1460.50` / `IPR007135`), lacking the two C-terminal alpha-helices of canonical ubiquitin E2s (`α3`/`α4`) and instead packing two accessory β-strands (`β5`/`β6`) against the four-stranded antiparallel β-sheet (`β1`–`β4`). However, loss of N-terminal extensions and rapid sequence drift reduce pairwise identity to human `Q9H0Y0` below PANTHER HMM thresholds, leaving both `Q07879` and `W0TH64` outside `PTHR14957` and `PTHR12866` despite conserved fold and active-site geometry.

---

## 3. Domain Architecture and Structural Anomalies Across All Surveyed Proteins

Single-domain architecture is strongly conserved across `PTHR14957`:

- **Core fold**: `40/42` PANTHER 19.0 tree leaves (all active UniProt records except `A0A2K3D4Y0`, plus archived `FELCA` `A0A2I2UBL9` by sequence alignment) and `7/7` Swiss-Prot entries carry a single **`PF03987` (`Autophagy_act_C`)** / **`IPR007135` (`Atg3/Atg10`)** / **Gene3D `3.30.1460.50`** E2-like catalytic core (~180–250 aa in most metazoans, land plants, and filamentous fungi; compacted to 132–179 aa in *S. pombe* `Q9UTD5` [179 aa], *O. angusta* `A7KAI8` [149 aa], *Y. lipolytica* `B5FVE9` [142 aa], and *S. purpuratus* paralog/fragment `A0A7M7PIF6` [132 aa]). Unlike `ATG3` (`Q9NT62`, 314 aa), which inserts an ~85-aa flexible acidic/AIM region (`residues 88–178`) between `β3` and `β4` and an N-terminal amphipathic helix, `ATG10` orthologs lack the flexible `ATG8`-interacting loop and instead retain a conserved C-terminal hydrophobic segment (`191-SWLSIVGPVVGL-202` in human `Q9H0Y0`).
- **Four sequence/annotation anomalies identified from raw sequences**:
  1. **`A0A5F7ZVX1` (*Macaca mulatta*, `AN20` / `PTN000383981`, 233 aa — C-terminal splice/frameshift isoform lacking the catalytic exon)**: Residues `13–163` align with 97% identity to human `Q9H0Y0` residues `1–151` (`MEEDEFIGEK...GPWDTITQQ`, retaining `Tyr118` at `116-CSYQVPV-122`), but immediately downstream of the conserved `GPWDTITQQ` exon boundary, the canonical `EHPILGQPFFVLHPCKTNE` catalytic segment is replaced by a divergent hydrophobic tail (`164-VGEYCHFIVCILLYSFPLFIFSSSSLS...`, aligning `Ser187` against `Q9H0Y0` `Cys166`). Notably, human `Q9H0Y0` also has an annotated C-terminally truncated splice isoform 2 (`Q9H0Y0-2`, 125 aa: `VSP_013272` substituting `73–125` and `VSP_013273` deleting `126–220`, thus also lacking `Cys166`, whereas the uncatalogued 184-aa RefSeq isoform `NP_001124500.1` / `ATG10S` deletes internal exon 4 residues `116–151` upstream of `Cys166`).
  2. **`A0A2K3D4Y0` (*Chlamydomonas reinhardtii*, `AN68` / `PTN004467017`, 280 aa — intact `HPC` at `Cys56` misaligned in PANTHER 19.0 MSA due to a low-complexity insertion)**: In the PANTHER 19.0 MSA, column `176` (`Q9H0Y0` `Cys166`) aligns to `Ala240` (`237-VGPAGVR-243`). Direct inspection of the 280-aa sequence reveals that `A0A2K3D4Y0` actually retains the canonical catalytic motif near its N-terminus at **`40-QEHPLLPGPCWLALHPCNTG-59` (`Cys56`)**, followed by an ~175-aa green-algal `Ala/Gly`-rich low-complexity insertion (`61–236`) before the C-terminal `SWL` motif (`264-YMRAWLALVAPHVGL-278`), which displaced `Cys56` in the profile alignment and suppressed Pfam `PF03987` domain calling.
  3. **`A0A3N7HKD5` (*Populus trichocarpa*, `AN76` / `PTN007918863`, 1194 aa — gene-model fusion chimera)**: Automated gene prediction `POPTR_014G175350` fuses an N-terminal 970-aa `PF08631` (`SPO22`/`ZIP4` TPR-repeat domain, `PTHR40375:SF2`) onto a complete C-terminal `ATG10` polypeptide (`residues 975–1194`, containing `Tyr1083` and `1140-LHPCGTS-1146` [`Cys1143`]).
  4. **`Q8VZ52` (*Arabidopsis thaliana* `ATG10`, 225 aa — false-positive `FT TRANSMEM 200..217` feature in UniProt)**: UniProt `Q8VZ52` predicts a single-pass transmembrane helix across residues `200–217` (`IVLYLVSWFSVVGQVVGL`). Sequence alignment proves this segment (`206-SWFSVVGQVVGL-217`) is strictly orthologous to the buried C-terminal amphipathic/hydrophobic core segment conserved in soluble cytosolic `ATG10` proteins (`191-SWLSIVGPVVGL-202` in human `Q9H0Y0`; `190-SWLSLVGPVVGL-201` in mouse `Q8R1P4`; `207-SWLSIIGPMVNI-218` in *D. discoideum* `Q55EL2`; `132-RWISLYIRIFDL-143` in crystallized soluble *K. marxianus* `W0TH64`, where PDB `3VX7` shows the `RWISLYIR` helix packs directly against the E2 core hydrophobic interior rather than spanning a lipid bilayer).
  5. **`A0A2I2UBL9` (*Felis catus*, `AN31` / `PTN004467015`, 217 aa in `PANTHER19.0.sqlite`)**: Archived/obsolete in current UniProt REST, but its 217-aa sequence preserved in `PANTHER19.0.sqlite` (`ENSFCAG00000036397.3`) is a full-length mammalian `ATG10` retaining `Tyr112` (`110-CSYQVPV-116`) and `Cys172` (`169-LHPCKTD-175`).

---

## 4. Catalytic Active-Site Conservation Across Target Orthologs and Structural Comparators

Across the raw sequences, `41/42` PANTHER 19.0 tree leaves (`40/42` at MSA column `176` plus *C. reinhardtii* `A0A2K3D4Y0` at `Cys56`), `7/7` reviewed Swiss-Prot entries in `PTHR14957-entries.csv`, and `10/10` entries in `panther-members-19.0.tsv` retain the catalytic glycyl-thioester cysteine within the conserved `[LVIHF]HPC` pocket:

| Species / Clade | Accession | Length (`SV=1`) | PANTHER 19.0 Tree Placement |UniProt HMM | β-Sheet Pocket Pos (`Q9H0Y0` `Y106` col `116`) | Catalytic Loop Motif & Active-Site `Cys` (`Q9H0Y0` `C166` col `176`) |
|---|---|---:|---|---|---|---|
| *Homo sapiens* (`ATG10`) | `Q9H0Y0` | 220 aa | `PTHR14957` `AN17` (`PTN002495260`) | `PTHR14957:SF1` | `Tyr106` (`104-CSYQVPV-110`) | `163-LHPCKTN-169` (**`Cys166`**) |
| *Mus musculus* (`Atg10`) | `Q8R1P4` | 215 aa | `PTHR14957` `AN22` (`PTN000383983`) | `PTHR14957:SF1` | `Tyr105` (`103-CSYQVPV-109`) | `162-LHPCKTN-168` (**`Cys165`**; note 211-aa cDNA `BAC77060` lacking `58..61` numbers this `Cys161`) |
| *Danio rerio* (`atg10`) | `Q3B7E0` | 224 aa | `PTHR14957` `AN43` (`PTN001029561`) | `PTHR14957:SF1` | `Tyr114` (`112-CSYQIPV-118`) | `171-LHPCRTE-177` (**`Cys174`**) |
| *Schizosaccharomyces pombe* (`atg10`) | `Q9UTD5` | 179 aa | `PTHR14957` `AN60` (`PTN001805395`) | `PTHR14957:SF1` | `Phe75` (`73-PSFEVPQ-79`) | `129-IHPCRTR-135` (**`Cys132`**) |
| *Arabidopsis thaliana* (`ATG10`) | `Q8VZ52` | 225 aa | `PTHR12866:SF5` `AN326` (`PTN000305385`) | `PTHR14957:SF1` | `Tyr118` (`116-ASYKVPV-122`) | `175-LHPCGTE-181` (**`Cys178`**) |
| *Dictyostelium discoideum* (`atg10`) | `Q55EL2` | 230 aa | `PTHR12866:SF5` `AN266` (`PTN000983738`) | `PTHR14957:SF1` | `Tyr113` (`111-KSYQVPV-117`) | `171-LHPCETD-177` (**`Cys174`**) |
| *Gibberella zeae* (`ATG10`) | `A0A0E0RMV2` | 235 aa | Not in ref. tree | `PTHR14957:SF1` | `Tyr132` (`130-PTYRVPC-136`) | `193-VHPCLLG-199` (**`Cys196`**) |
| *Ogataea angusta* (`ATG10`) | `A7KAI8` | 149 aa | Not in ref. tree | `PTHR14957:SF1` | `Tyr52` (`50-QTYAAPL-56`) | `117-LHPCQSA-123` (**`Cys120`**) |
| *Saccharomyces cerevisiae* (`Atg10`, PDB `4EBR`) | `Q07879` | 167 aa | Outside PANTHER HMMs | `-` (`IPR016524`) | `Tyr73` (`71-KVYNEPL-77`) | `130-FHPCDTS-136` (**`Cys133`**) |
| *Kluyveromyces marxianus* (`Atg10`, PDB `3VX7`) | `W0TH64` | 147 aa | Outside PANTHER HMMs | `-` (`IPR007135`) | `Tyr56` (`54-HVYHVPS-60`) | `113-INNCDTD-119` (**`Cys116`**, `HP` replaced by `NN` at `Asn114-Asn115`) |
| *Homo sapiens* (`ATG3`, paralog, PDB `4NAW`) | `Q9NT62` | 314 aa | `PTHR12866:SF2` `AN20` (`PTN002489972`) | `PTHR12866:SF2` | `Tyr210` (`208-KYYQTPR-214`) | `261-VHPCRHA-267` (**`Cys264`**) |

Comparison of human `Q9H0Y0` with *K. marxianus* `W0TH64` (PDB `3VX7`) also resolves a recurring coordinate pitfall: *K. marxianus* `Tyr56` and `Asn114` correspond structurally to human **`Tyr106`** and **`His164`** (whereas human residue `56` is `Met56` and residue `114` is `Arg114`, and human `ATG5`'s acceptor lysine is `Lys130` rather than yeast `Lys145`/`Lys149`).
