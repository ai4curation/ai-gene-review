# Non-Circular Sequence, Disulfide-Fold, and Domain-Architecture Survey of `PANTHER:PTHR11523`

## 1. Scope and Non-Circular Methodology

`PANTHER:PTHR11523` (*SODIUM/POTASSIUM-DEPENDENT ATPASE BETA SUBUNIT*) comprises eukaryotic P2C-type X+,K+-ATPase beta regulatory/chaperone subunits and their placental mammalian inner-nuclear-membrane co-opted derivative BetaM (`ATP1B4`). To audit domain topology, ectodomain disulfide architecture, transmembrane/ectodomain alpha-interaction motifs, and lineage-specific N-terminal cytoplasmic remodeling without circularity, `analyze.py` surveyed **169 proteins** strictly from primary amino-acid sequences, the PANTHER 19.0 phylogenetic tree/alignment (`.cache/panther_release/PANTHER19.0.sqlite`), and the InterPro/Swiss-Prot member index (`PTHR11523-entries.csv`), reading **zero GOA or PAINT functional annotations**:

- **152 PANTHER 19.0 reference-proteome tree leaves** spanning **34 eumetazoan species** and **11 subfamilies** (`SF10`, `SF11`, `SF12`, `SF26`, `SF28`, `SF30`, `SF31`, `SF46`, `SF47`, `SF50`, `SF52`).
- **17 additional reviewed UniProtKB/Swiss-Prot entries** outside the 152-leaf reference-proteome tree, yielding complete coverage of all **51 Swiss-Prot reviewed members** of `PTHR11523`.
- All reported coordinates and 7-mer motifs in `survey.tsv` and below are 1-based, initiator-Met1-inclusive positions extracted from native **ungapped** sequences (`0` `'-'` characters). Homologous positions were projected from human `ATP1B1` (`UniProtKB:P05026`, sequence version 1, 303 aa) via `ai_gene_review.etl.panther_release.embed_row` for tree leaves and global ungapped dynamic programming for non-tree Swiss-Prot entries.

Reproduce from the repository root with:

```bash
python interpro/panther/PTHR11523/PTHR11523-bioinformatics/analyze.py
```

---

## 2. Family-Wide Topology and Conserved Ectodomain Disulfide Fold

In high-resolution X-ray and cryo-EM structures of P2C-type alpha-beta holoenzymes — including shark/pig/human Na+,K+-ATPase (`ATP1A`/`ATP1B1`, `PMID:19458722`, `PMID:24089211`, `PMID:35803952`) and gastric H+,K+-ATPase (`ATP4A`/`ATP4B`, `PMID:29618813`) — canonical beta subunits share a **type II single-pass transmembrane architecture**:

1. **Cytoplasmic N-terminal tail** (`35 aa` in human `ATP1B1` `P05026`, `39–40 aa` in `ATP1B2` `P14415`, `ATP1B3` `P54709`, and `ATP4B` `P51164`; `51–52 aa` in *Drosophila* `nrv2` `Q24048` and *C. elegans* `nkb-1` `Q93235`).
2. **Single tilted N-terminal transmembrane alpha-helix** (`Ile36–Ile62` in `P05026`), carrying an intramembrane aromatic dyad (**`Tyr39` and `Tyr43`** in Met1-inclusive `P05026`, i.e. `ILLFY39VIFY43GCLAG`) whose side chains pack directly against alpha-subunit transmembrane helix M7 (`PMID:19458722`). Across the 152 PANTHER 19.0 tree leaves, an aromatic residue (`Tyr` or `Phe`) is conserved at the `Tyr39`-equivalent position in **146/152 (96.1%)** leaves and at the `Tyr43`-equivalent position in **142/152 (93.4%)** leaves (`100%` across `SF11`, `SF12` Eutheria, `SF26`, `SF30`, `SF31`, `SF46`, and `SF50`).
3. **Large luminal/extracellular C-terminal immunoglobulin-like ectodomain** (`~235–250 aa`), stabilized by **three conserved disulfide bridges** (`SS1`: `Cys126–Cys149`, `SS2`: `Cys159–Cys175`, and `SS3`: `Cys213–Cys276` in human `ATP1B1` `P05026`) and carrying the extracellular alpha-L7/8-contacting aromatic-proline loop (**`242-YYPYYGK-248`** in `P05026`; `YFPYYGK` in `ATP1B2`, `ATP1B3`, and `ATP4B`). Classic disulfide mutagenesis (`PMID:9092584`) demonstrated that disrupting `SS2` or `SS3` abolishes ER alpha-beta assembly and plasma-membrane delivery, whereas `SS1` contributes to holoenzyme stability without abolishing assembly on its own.

Across the entire family:
- **139/152 (91.4%)** PANTHER 19.0 tree leaves and **45/51 (88.2%)** Swiss-Prot reviewed proteins retain **all 3 ectodomain disulfide pairs (`6/6` aligned cysteines)**, and **150/152 (98.7%)** tree leaves retain at least 2 disulfide pairs (`SS2` + `SS3` or `SS1` + `SS2`).
- Among the 13 tree leaves with `<3` intact pairs, 10 are truncated or incomplete unreviewed gene models (e.g. `B7QKQ1` 154 aa, `A0A287AXL4` 222 aa, `A0A8J1LMW0` 235 aa, `W5N7T0` 250 aa with `Gly119` at the `SS2` `Cys159`-equivalent position) and 3 are divergent dipteran paralogs in `SF31`/`SF28` (*Drosophila* `nrv3` `Q9VDY7` and `CG7071` `Q7KT77`, which lack `SS1` while retaining intact `SS2` `Cys140–Cys154`/`Cys697–Cys711` and `SS3` `Cys204–Cys274`/`Cys767–Cys834`, consistent with `SS1` dispensability in `PMID:9092584`; and uncharacterized `CG8668` `Q9V3Q7`, which lacks both `SS1` and `SS2`, substituting `Thr156` at `Cys175`-equivalent while retaining only `SS3` `Cys203–Cys251`).

| Clade / Subfamily | Official PANTHER Label | Tree Leaves (`n`) | Length Range (aa) | N-Tail Length (aa) | N-Tail `Glu` Count | Acidic Run (`>=6` `E/D`) | `3/3` Ectodomain Disulfides | `TM` `Tyr39`/`Tyr43` (`Y/F`) | Top Ectodomain `242..248` 7-mer |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| `PANTHER:PTHR11523:SF10` | SODIUM_POTASSIUM-TRANSPORTING ATPASE SUBUNIT BETA-1 | 25 | 247–450 | 33–180 | 1–11 | 0/25 | 25/25 | 24/25, 24/25 | `YYPYYGK` (22) |
| `SF11_Gastric_ATP4B` (`PTN002609202`) | POTASSIUM-TRANSPORTING ATPASE SUBUNIT BETA | 18 | 283–318 | 40–40 | 2–4 | 0/18 | 17/18 | 18/18, 18/18 | `YFPYYGK` (12) |
| `SF12_Eutheria_BetaM` (`PTN000162649`) | PROTEIN ATP1B4 (placental mammals) | 11 | 353–360 | 108–115 | 25–35 | 10/11 | 11/11 | 11/11, 11/11 | `YYPYYGK` (11) |
| `SF12_NonEutheria` (`PTN002609208` \ `PTN000162649`) | PROTEIN ATP1B4 (non-eutherian vertebrates) | 10 | 235–428 | 63–155 | 9–22 | 1/10 | 9/10 | 9/10, 9/10 | `YYPYYGK` (9) |
| `PANTHER:PTHR11523:SF26` | SODIUM_POTASSIUM-TRANSPORTING ATPASE SUBUNIT BETA-2 | 22 | 250–309 | 5–40 | 0–6 | 0/22 | 20/22 | 22/22, 22/22 | `YFPYYGK` (15) |
| `PANTHER:PTHR11523:SF28` | NA_K-ATPASE BETA SUBUNIT ISOFORM 4-RELATED | 25 | 154–876 | 11–562 | 0–56 | 0/25 | 20/25 | 23/25, 21/25 | `YFPYRNT` (2) |
| `PANTHER:PTHR11523:SF30` | SODIUM_POTASSIUM-TRANSPORTING ATPASE SUBUNIT BETA-1 | 2 | 319–320 | 51–52 | 3–5 | 0/2 | 2/2 | 2/2, 2/2 | `YYPYVFT` (2) |
| `PANTHER:PTHR11523:SF31` | AT04468P-RELATED | 4 | 309–353 | 47–88 | 3–4 | 0/4 | 3/4 | 4/4, 4/4 | `YYPFLNQ` (1) |
| `PANTHER:PTHR11523:SF46` | SODIUM_POTASSIUM-TRANSPORTING ATPASE SUBUNIT BETA-2 | 4 | 308–325 | 38–53 | 1–3 | 0/4 | 4/4 | 4/4, 4/4 | `FYPYQNS` (1) |
| `PANTHER:PTHR11523:SF47` | SODIUM_POTASSIUM-TRANSPORTING ATPASE SUBUNIT BETA-3 | 27 | 222–447 | 27–206 | 1–9 | 0/27 | 24/27 | 25/27, 25/27 | `YFPYYGK` (22) |
| `PANTHER:PTHR11523:SF50` | SODIUM_POTASSIUM-TRANSPORTING ATPASE SUBUNIT BETA | 2 | 264–268 | 37–38 | 3–3 | 0/2 | 2/2 | 2/2, 2/2 | `YFPYYGE` (1) |
| `PANTHER:PTHR11523:SF52` | SODIUM_POTASSIUM-TRANSPORTING ATPASE SUBUNIT BETA | 2 | 374–378 | 105–108 | 6–7 | 0/2 | 2/2 | 2/2, 0/2 | `YFPYANQ` (1) |

---

## 3. Exact Coordinates Across All 7 Focal and Reference Orthologs

Every curated Batch 56 target protein (`ATP1B1`, `ATP1B2`, `ATP1B3`, `ATP4B`, `DROME/nrv2`, `worm/nkb-1`) and read-only fixture `ATP1B4` (`Q9UN42`) retains **all 3 ectodomain disulfide bridges (`6/6` cysteines)** and the transmembrane `Tyr` dyad:

| Accession | Gene | Organism | Clade / Subfamily | Length (aa) | N-Tail (aa) | N-Tail `Glu` | N-Cap `R/K` (`1..12`) | TM `Tyr` Dyad | `SS1` (`C126–C149` eq.) | `SS2` (`C159–C175` eq.) | `SS3` (`C213–C276` eq.) | `242..248` Loop |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- | --- | --- | --- |
| `P05026` | `ATP1B1` | *Homo sapiens* | `PTHR11523:SF10` | 303 | 35 | 4 | 3 | `Y39, Y43` | `C126–C149` | `C159–C175` | `C213–C276` | `YYPYYGK` |
| `P14415` | `ATP1B2` | *Homo sapiens* | `PTHR11523:SF26` | 290 | 40 | 4 | 3 | `Y44, Y48` | `C129–C150` | `C160–C177` | `C200–C261` | `YFPYYGK` |
| `P54709` | `ATP1B3` | *Homo sapiens* | `PTHR11523:SF47` | 279 | 39 | 3 | 3 | `Y43, Y47` | `C128–C144` | `C154–C170` | `C191–C250` | `YFPYYGK` |
| `P51164` | `ATP4B` | *Homo sapiens* | `PTHR11523:SF11` (`PTN002609202`) | 291 | 40 | 3 | 2 | `Y44, Y48` | `C131–C152` | `C162–C178` | `C201–C263` | `YFPYYGK` |
| `Q9UN42` | `ATP1B4` | *Homo sapiens* | `PTHR11523:SF12` (`PTN000162649`) | 357 | 112 | 29 | 5 | `Y116, Y120` | `C201–C220` | `C230–C246` | `C269–C329` | `YYPYYGK` |
| `Q2HZ96` | `ATP1B4` | *Gallus gallus* | `PTHR11523:SF12` (non-eutherian) | 321 | 76 | 12 | 0 | `Y80, Y84` | `C165–C184` | `C194–C210` | `C233–C293` | `YYPYYGK` |
| `Q202B1` | `atp1b4` | *Xenopus laevis* | `PTHR11523:SF12` (non-eutherian) | 314 | 71 | 9 | 0 | `Y75, Y79` | `C160–C179` | `C189–C205` | `C228–C287` | `YYPYYGK` |
| `Q24048` | `nrv2` | *Drosophila melanogaster* | `PTHR11523:SF46` | 323 | 51 | 3 | 0 | `Y55, Y59` | `C153–C165` | `C175–C189` | `C241–C298` | `FYPYQNS` |
| `Q93235` | `nkb-1` | *Caenorhabditis elegans* | `PTHR11523:SF30` | 320 | 52 | 5 | 2 | `Y56, Y60` | `C147–C165` | `C176–C190` | `C228–C285` | `YYPYVFT` |

**Notable curation discovery on *C. elegans* `nkb-1` (`UniProtKB:Q93235`)**: UniProtKB `FT DISULFID` (`ECO:0000250` from `P05026`) annotates only `SS2` (`Cys176–Cys190`) and `SS3` (`Cys228–Cys285`), omitting `SS1`, even though native ungapped alignment proves `Cys147` and `Cys165` in `Q93235` (`2/2` `SF30` leaves) align directly to the canonical `SS1` pair `Cys126–Cys149` of human `ATP1B1`.

---

## 4. Clade-Level Architectural Divergences Driving Functional Boundaries

### 4.1 Gastric `ATP4B` (`PANTHER:PTHR11523:SF11`, `PTN002609202`, 18 leaves)
All **18/18** bony-vertebrate `SF11` leaves share an invariant **40-aa cytoplasmic N-terminal tail** (`ntail=40` in `18/18` leaves) containing a conserved tyrosine-based tubulovesicle retrieval/endocytosis motif (`17-FQRY20CWN-23` in human `P51164`), together with `17/18` intact `3xSS` ectodomain bridges (`F7E9J9` opossum lacks only `SS3_a` in a partial sequence segment), `18/18` TM `Tyr44`/`Tyr48`, and dense luminal `N`-glycosylation sequons (`7` `NxS/T` sites in `P51164` at `Asn99`, `Asn103`, `Asn130`, `Asn146`, `Asn161`, `Asn193`, `Asn221`) that shield the `ATP4A`/`ATP4B` gastric proton pump from luminal pepsin proteolysis at `pH 1` (`PMID:29618813`). Because `SF11` pairs exclusively with the gastric H+,K+-ATPase alpha subunit `ATP4A` rather than Na+,K+-ATPase alpha subunits, ancestral `PTN000897489` Na+-specific IBDs (`GO:0005890`, `GO:0006883`, `GO:0036376`) and systemic `GO:0030007` require `ADD_IRD` pruning at `PTN002609202`.

### 4.2 Eutherian `ATP1B4` / BetaM (`PTN000162649`, 11 leaves) vs Non-Eutherian `SF12` (`PTN002609208` \ `PTN000162649`, 10 leaves)
Sequence survey cleanly pinpoints the structural origin of `ATP1B4` gene co-option to the **Eutheria speciation stem (`PANTHER:PTN000162649`)**, NOT the Euteleostomi `SF12` root (`PANTHER:PTN002609208`):
- **Eutherian `SF12` (`PTN000162649`, `n=11`)**: **11/11 (100%)** leaves (including human `Q9UN42` 357 aa, mouse `Q99ME6` 356 aa, rat `Q9R193`, bovine `A7MB71` 355 aa) possess an expanded **108–115 aa** nucleoplasmic N-terminal domain carrying **25–35 `Glu` residues** (**10/11** with contiguous `>=6`-residue poly-acidic tracts, e.g. `SEEEEEEEEKEEEEEEEKEEEE` in `Q9UN42`) paired with an N-cap basic nuclear-targeting cluster of **5 `Arg/Lys` residues in positions 1–12** (`1-MRRQLRSRR-9` in `Q9UN42`). Strikingly, **11/11 (100%)** eutherian BetaM proteins still retain all 3 ectodomain disulfide pairs (`Cys201–Cys220`, `Cys230–Cys246`, `Cys269–Cys329` in `Q9UN42`), `Tyr116`/`Tyr120`, and `297-YYPYYGK-303` — proving that eutherian loss of Na+,K+-ATPase beta-subunit function (`PMID:17592128`) was driven by **N-terminal domain co-option and inner-nuclear-membrane retention**, not degeneration of the C-terminal disulfide fold (and explaining why `RESIDUE_DETERMINED` on ectodomain cysteines cannot separate eutherian BetaM from canonical pump subunits).
- **Non-eutherian `SF12` (`n=10` below `PTN002609208` outside `PTN000162649`)**: Amphibian (*Xenopus laevis* `Q202B1`, 314 aa, `ntail=71`, `Glu=9`, `RK12=0`), avian (*Gallus gallus* `Q2HZ96`, 321 aa, `ntail=76`, `Glu=12`, `RK12=0`), and non-eutherian fish/reptile orthologs completely lack the eutherian N-cap `Arg`-rich motif (`0–1` `R/K` in `1..12`) and lack the eutherian 25–35 `Glu` poly-acidic domain, matching direct experimental proof that fish, amphibian, and avian BetaM proteins assemble with Na+,K+-ATPase alpha subunits at the plasma membrane (`PMID:17592128`). Consequently, PAINT's placement of `IBD` gains (`GO:0005637`, `GO:0006355`) and `IRD` losses (`GO:0001671`, `GO:0005890`, `GO:0006883`, `GO:0030007`, `GO:0036376`, `GO:1990573`) at `Euteleostomi` `PTN002609208` is 5 steps too deep and must be moved down to `Eutheria` `PTN000162649`.
