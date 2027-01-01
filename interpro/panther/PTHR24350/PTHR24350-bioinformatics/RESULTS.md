# PANTHER PTHR24350 Bioinformatics Survey Results

## 1. Scope and Non-Circular Methodology

`analyze.py` audits all **319 leaves** across **14 subfamilies** (`101` species; root `AN0` / `PTN008614432`) directly from `.cache/panther_release/PANTHER19.0.sqlite` (`FamilyTree`, aligned match-state FASTA, and full-length leaf sequences mapped to 1-based protein coordinates via `embed_row`). No repository GO/PAINT tables (`PTHR24350-paint.tsv`, `PTHR24350-entries.csv`) or `*-ai-review.yaml` files are read by `analyze.py`. Per-leaf coordinates and classifications are written to `survey.tsv`.

---

## 2. Tree Architecture and Subfamily Monophyly vs Paraphyly

PANTHER 19.0 divides `PTHR24350` (*SERINE/THREONINE-PROTEIN KINASE IAL-RELATED*) into 14 subfamilies (`SF0`, `SF3`, `SF4`, `SF5`, `SF8`, `SF24`, `SF25`, `SF26`, `SF27`, `SF29`, `SF30`, `SF31`, `SF32`, `SF33`). Four subfamilies are **paraphyletic** in the release tree because nested lineage-specific subfamilies were split out from within them, while ten subfamilies are strictly **monophyletic**:

| Subfamily | Leaves | Deepest LCA (`AN` / `PTN`) | Topology | Median Length (aa) | Median N-term Extension (aa) | Catalytic Status Breakdown |
|-----------|--------|----------------------------|----------|--------------------|------------------------------|----------------------------|
| `PTHR24350:SF0` | 125 | `AN4` / `PTN000681967` | Paraphyletic ancestral backbone (317-leaf Eukaryota clade) | 328 | 47 | 116 `INTACT`, 4 `TRUNCATED_FRAGMENT`, 3 `CATALYTIC_SUBSTITUTION`, 1 `ALPHAC_VARIANT`, 1 `ACTIVATION_LOOP_VARIANT` |
| `PTHR24350:SF25` | 69 | `AN239` / `PTN008614445` | Paraphyletic wrt `SF29` (71-leaf clade; Viridiplantae gamma-Aurora `AUR3` + ciliate/algal basal branches) | 286 | 20 | 58 `INTACT`, 6 `TRUNCATED_FRAGMENT`, 4 `ACTIVATION_LOOP_VARIANT`, 1 `CATALYTIC_SUBSTITUTION` |
| `PTHR24350:SF32` | 31 | `AN475` / `PTN001967838` | Paraphyletic wrt `SF27` (37-leaf clade; angiosperm alpha-Aurora `AUR1`/`AUR2`) | 293 | 29 | 31 `INTACT` |
| `PTHR24350:SF4` | 24 | `AN14` / `PTN002806146` | Paraphyletic wrt `SF3` (35-leaf Euteleostomi Aurora-B/C clade) | 344 | 76 | 24 `INTACT` |
| `PTHR24350:SF5` | 24 | `AN82` / `PTN004696469` | Monophyletic (Euteleostomi Aurora-A) | 403 | 132 | 22 `INTACT`, 2 `CATALYTIC_SUBSTITUTION` |
| `PTHR24350:SF30` | 16 | `AN412` / `PTN008614451` | Monophyletic (*Chlamydomonas* / *Klebsormidium* expanded kinases) | 802 | 222 | 14 `INTACT`, 1 `CATALYTIC_SUBSTITUTION`, 1 `ACTIVATION_LOOP_VARIANT` |
| `PTHR24350:SF3` | 11 | `AN20` / `PTN000757400` | Monophyletic (Eutherian Aurora-C, nested inside `SF4`) | 309 | 42 | 10 `INTACT`, 1 `CATALYTIC_SUBSTITUTION` |
| `PTHR24350:SF27` | 6 | `AN496` / `PTN004696603` | Monophyletic (Solanaceae alpha-Aurora, nested inside `SF32`) | 302 | 38 | 6 `INTACT` |
| `PTHR24350:SF24` | 3 | `AN151` / `PTN004696477` | Monophyletic (Holometabolous insect Aurora-B / `aurB`) | 310 | 52 | 3 `INTACT` |
| `PTHR24350:SF8` | 2 | `AN138` / `PTN000682032` | Monophyletic (*Caenorhabditis* Aurora-A / `air-1`) | 326 | 43 | 2 `INTACT` |
| `PTHR24350:SF26` | 2 | `AN227` / `PTN001219131` | Monophyletic (Kinetoplastid CPC Aurora `AUK1`) | 305 | 29 | 2 `INTACT` |
| `PTHR24350:SF29` | 2 | `AN323` / `PTN007797178` | Monophyletic (*Brassica* gamma-Aurora duplicate, nested inside `SF25`) | 285 | 21 | 2 `INTACT` |
| `PTHR24350:SF31` | 2 | `AN1` / `PTN008614433` | Monophyletic (*Monosiga brevicollis* + *Klebsormidium nitens* basal branch) | 869 | 7 | 2 `INTACT` |
| `PTHR24350:SF33` | 2 | `AN221` / `PTN009092597` | Monophyletic (Kinetoplastid divergent `AUK2`) | 486 | 172 | 2 `INTACT` |

Key architectural consequence for homology transfer: **`PTHR24350:SF0` is functionally heterogeneous** because it retains both single-Aurora fungal/amoebozoan CPC kinases (`IPL1`, `ark1`, *Dictyostelium* `aurK`) and unsplit bilaterian branches from opposite functional classes — notably *C. elegans* CPC Aurora-B (`air-2`, `O01427`, `AN142`) and *Drosophila* centrosomal Aurora-A (`aurA`, `Q9VGF9`, `AN158`). Likewise, eutherian `PTHR24350:SF3` (`AURKC`, `AN20` / `PTN000757400`) branches from within vertebrate `PTHR24350:SF4` (`AURKB`, `AN14` / `PTN002806146`), reflecting a mammalian duplication of `AURKB` accompanied by N-terminal truncation (median N-terminal extension `42` aa in `SF3` and `15` aa in mouse `O88445` vs `76` aa in `SF4` and `132` aa in `SF5`) that removes somatic N-terminal APC/C mitotic destruction motifs.

---

## 3. Active-Site Residue Coordinates Across Benchmark Orthologs and Paralogs

All 13 experimentally characterized model-organism Aurora kinases in `PTHR24350` retain 100% of the canonical eukaryotic protein kinase catalytic and activation-loop residues (`catalytic_status = INTACT` in `survey.tsv`):

| Protein | UniProt | Leaf `AN` | Subfamily | Length (aa) | N-term Ext (aa) | Gly-rich Loop (G1/G2/G3) | VAIK Catalytic Lys | alphaC Salt-Bridge Glu | HRD Catalytic Asp | DFG Mg2+ Asp | RxT Activation-Loop Thr |
|---------|---------|-----------|-----------|-------------|-----------------|--------------------------|--------------------|------------------------|-------------------|--------------|-------------------------|
| Human `AURKC` | `Q9UQB9` | `AN24` | `PTHR24350:SF3` | 309 | 42 | `G50/G52/G55` | `K72` | `E91` | `D166` | `D184` | `T198` |
| Mouse `Aurkc` | `O88445` | `AN28` | `PTHR24350:SF3` | 276 | 15 | `G23/G25/G28` | `K45` | `E64` | `D139` | `D157` | `T171` |
| Human `AURKB` | `Q96GD4` | `AN46` | `PTHR24350:SF4` | 344 | 76 | `G84/G86/G89` | `K106` | `E125` | `D200` | `D218` | `T232` |
| Human `AURKA` | `O14965` | `AN93` | `PTHR24350:SF5` | 403 | 132 | `G140/G142/G145` | `K162` | `E181` | `D256` | `D274` | `T288` |
| *C. elegans* `air-1` | `G5EDL3` | `AN139` | `PTHR24350:SF8` | 326 | 43 | `G51/G53/G56` | `K73` | `E92` | `D169` | `D187` | `T201` |
| *C. elegans* `air-2` | `O01427` | `AN142` | `PTHR24350:SF0` | 305 | 29 | `G37/G39/G42` | `K59` | `E78` | `D153` | `D171` | `T185` |
| *D. melanogaster* `aurB` | `Q9VKN7` | `AN153` | `PTHR24350:SF24` | 329 | 52 | `G60/G62/G65` | `K82` | `E101` | `D178` | `D196` | `T210` |
| *D. melanogaster* `aurA` | `Q9VGF9` | `AN158` | `PTHR24350:SF0` | 411 | 153 | `G161/G163/G166` | `K183` | `E202` | `D279` | `D297` | `T311` |
| *S. cerevisiae* `IPL1` | `P38991` | `AN181` | `PTHR24350:SF0` | 367 | 103 | `G111/G113/G116` | `K133` | `E152` | `D227` | `D245` | `T260` |
| *S. pombe* `ark1` | `O59790` | `AN199` | `PTHR24350:SF0` | 355 | 88 | `G96/G98/G101` | `K118` | `E137` | `D212` | `D230` | `T244` |
| *A. thaliana* `AUR1` | `Q9M077` | `AN521` | `PTHR24350:SF32` | 294 | 30 | `G38/G40/G43` | `K60` | `E79` | `D154` | `D172` | `T185` |
| *A. thaliana* `AUR2` | `Q683C9` | `AN520` | `PTHR24350:SF32` | 282 | 18 | `G26/G28/G31` | `K48` | `E67` | `D142` | `D160` | `T173` |
| *A. thaliana* `AUR3` | `O64629` | `AN331` | `PTHR24350:SF25` | 288 | 21 | `G29/G31/G34` | `K51` | `E70` | `D145` | `D163` | `T176` |

**Human `AURKC` isoform coordinate offsets**: Canonical human `AURKC` (`Q9UQB9-1`, `309` aa; `NM_001015878`) carries `L49`, `K72`, `E91`, `D166`, `D184`, `T198`, `C229`, and `Y248` (matching the clinical macrozoospermia variants `p.Leu49Trpfs*22`, `p.Cys229Tyr`, and `p.Tyr248*` in `PMID:27106102`). Isoform 2 (`Q9UQB9-2`, `275` aa) lacks residues `1..34` (`-34` offset: `K38`, `E57`, `D132`, `D150`, `T164`), whereas Isoform 3 (`Q9UQB9-3`, `290` aa, Aurora C-SV in `PMID:15670791`) replaces residues `1..20` with `M` (`-19` offset: `K53`, `E72`, `D147`, `D165`, `T179`).

---

## 4. Non-Canonical, Truncated, and Catalytically Substituted Leaves (`25 / 319`)

Across all `319` leaves, **`294` (`92.2%`)** are `INTACT` across all five active-site positions (`VAIK` `K`, `alphaC` `E`, `HRD` `D`, `DFG` `D`, and `RxT` `T/S`). The remaining **`25` leaves (`7.8%`)** fall into four structural/mechanistic classes:

1. **Truncated gene-model fragments (`10` leaves; `TRUNCATED_FRAGMENT`)**:
   - N-lobe deletions lacking the Gly-rich loop and `VAIK` catalytic Lys: *Anopheles gambiae* `Q5TYG9` (`AN160`, `142` aa, `kd_coverage=0.512`) and `Q5TXK5` (`AN161`, `131` aa, `kd_coverage=0.504`), *Setaria italica* `K4AIP3` (`AN265`, `288` aa, missing `VAIK` Lys), *Glycine max* `K7K3V8` (`AN346`, `217` aa) and `I1JKI5` (`AN347`, `187` aa, also missing `HRD` Asp), *Medicago truncatula* `A0A072V048` (`AN353`, `136` aa, missing `VAIK` Lys and `HRD` Asp), and *Selaginella moellendorffii* `D8T9L9` (`AN361`, `398` aa, `kd_coverage=0.496`).
   - Internal catalytic-loop / Mg2+-loop deletion: *Ixodes scapularis* `B7QAM5` (`AN168`, `294` aa, retains `K58` and `E77` but lacks both `HRD` Asp and `DFG` Asp).
   - C-lobe truncations lacking `DFG` Asp and `RxT` activation loop: *Eucalyptus grandis* `A0A059CIN9` (`AN319`, `150` aa, `kd_coverage=0.536`) and *Paramecium tetraurelia* `A0BYP2` (`AN371`, `206` aa, `kd_coverage=0.460`, also `VAIK` `K->D30` and `alphaC` `E->W49`).
2. **Catalytic-triad substitutions / pseudokinase or retrocopy-like paralogs (`8` leaves; `CATALYTIC_SUBSTITUTION`)**:
   - Mammalian `SF3` (`AURKC`) inactive paralog: *Bos taurus* `G3MZK9` (`AN34`, `257` aa) carries `HRD` `D->N111`, `RxT` `T->K137`, and a truncated Gly-rich loop (`-/-/G3`).
   - Mammalian `SF5` (`AURKA`) Mg2+-binding-defective paralogs: *Pan troglodytes* `A0A2I3TU63` (`AN96`, `379` aa, `DFG` `D->N261` plus Gly-loop deletion) and *Sus scrofa* `A0A287AFW9` (`AN108`, `377` aa, `DFG` `D->N270`).
   - Protist / algal / oomycete pseudokinases: *Leishmania major* `Q4Q8U7` (`AN225`, `SF0`, `1043` aa; `alphaC` `E->A344`, `HRD` `D->A423`, `RxT` `T->G460`), *Chlamydomonas reinhardtii* `A0A2K3CSI9` (`AN253`, `SF25`, `871` aa; `VAIK` `K->Q97`, `HRD` `D->L215`, `DFG` `D->G230`, `RxT` `T->E274`) and `A0A2K3CYC2` (`AN418`, `SF30`, `889` aa; `DFG` `D->G188`, `RxT` `T->D203`), and *Phytophthora ramorum* `H3H732` (`AN406`, `515` aa) and `H3GR81` (`AN409`, `515` aa) (`HRD` `D->E150`, `DFG` `D->A171`, `RxT` `T->R188`).
3. **AlphaC-helix salt-bridge substitution (`1` leaf; `ALPHAC_VARIANT`)**:
   - *Aspergillus fumigatus* `Q4WR13` (`AN189`, `SF0`, `423` aa) retains `K182`, `D276`, `D294`, and `T308` but substitutes `alphaC` `E->K201`, disrupting the canonical `K-E` salt bridge.
4. **Activation-loop phosphoacceptor substitutions with intact catalytic triad (`6` leaves; `ACTIVATION_LOOP_VARIANT`)**:
   - *Trichomonas vaginalis* `A2EAS8` (`AN235`, `SF0`, `271` aa; `RxT` `T->E167`, acidic phosphomimetic substitution), *Paramecium tetraurelia* `A0BWA1` (`AN241`, `A153`), `A0BFM2` (`AN243`, `A193`), `A0BZI1` (`AN246`, `A224`), and `A0CL17` (`AN250`, `I284`) in `SF25`, and *Klebsormidium nitens* `A0A1Y1HRG1` (`AN427`, `SF30`, `H198`).

Because `18 / 319` leaves (`10` truncated fragments + `8` catalytic-triad substitutions) lack essential catalytic residues (`VAIK` Lys, `HRD` Asp, or `DFG` Asp), family-level kinase activity (`GO:0004674` / `GO:0106310`) is **residue-determined** rather than unconditionally true of every leaf in `PTHR24350`.
