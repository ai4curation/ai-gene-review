# LDB19 Curation Notes (Saccharomyces cerevisiae, UniProtKB:Q12502)

## Gene & Family Placement
- **Symbol / Aliases / SGD / UniProt / Taxon**: `LDB19` (`ART1`, `YOR322C`, `SGD:S000005849`) / `UniProtKB:Q12502` (`sv=1`, 818 aa) / `NCBITaxon:559292` (*Saccharomyces cerevisiae S288C*).
- **PANTHER 19.0**: `PANTHER:PTHR11188` (*ARRESTIN DOMAIN CONTAINING PROTEIN*), subfamily `PANTHER:PTHR11188:SF76` (*PROTEIN LDB19*), ascomycete clade `PANTHER:PTN000127504` under fungal clade `PANTHER:PTN000878237` (`Fungi`, `taxon:4751`).
- **Domain & Motif Architecture (verified on `Q12502` `sv=1`, 818 aa)**:
  - Arrestin-fold core split by unstructured phosphoregulatory loops regulated by `TORC1`–`Npr1` kinase and `Ppz1`/`Ppz2` phosphatases; Rsp5-dependent activating monoubiquitination site at **`Lys486`** (`486-K-486`).
  - Tandem C-terminal `PY` (`PPxY`) motifs that bind the WW domains of HECT E3 ubiquitin ligase `Rsp5` (`P39940`): **`678-PPIY-681`** (`Tyr681`) and **`689-PPCY-692`** (`Tyr692`).

## Synthesized Biological Function
1. **Founding Arrestin-Related Trafficking Adaptor (`ART1`) for `Rsp5`-Dependent Permease Endocytosis**: Lin et al. 2008 (`PMID:18976803`) discovered `Ldb19`/`Art1` in chemical-genetic toxic-amino-acid screens (`canavanine`, `thialysine`) as the founding member of the budding-yeast `ART` family. `Ldb19` binds the WW domains of the NEDD4-orthologous HECT E3 ubiquitin ligase `Rsp5` (`P39940` / `SGD:S000000927`) via its C-terminal `PY` motifs (`678-PPIY-681`, `689-PPCY-692`; also captured in `PMID:18719252`) (`GO:0031625`, `GO:0030674`) and recruits `Rsp5` to specific plasma-membrane amino-acid permeases—arginine permease `Can1`, methionine permease `Mup1`, lysine permease `Lyp1`, and tryptophan permease `Tat2`—in response to substrate excess, cycloheximide/TORC1 activation, or proteotoxic stress (`GO:0070086`, `GO:0071230`, `GO:0033554`).
2. **TORC1–Npr1 Phosphoinhibition & Dynamic Cytosol / TGN / Plasma-Membrane Cycling**: MacGurn et al. 2011 (`PMID:22118465`) proved that nutrient-sensitive `TORC1` promotes plasma-membrane permease endocytosis by inhibiting `Npr1` kinase; active `Npr1` phosphorylates the N-terminal region of `Ldb19`/`Art1`, retaining it in the cytosol (`GO:0005829`, also seen in `PMID:26928762`) and Golgi / trans-Golgi network (`GO:0005794` Golgi apparatus, `GO:0000138` Golgi trans cisterna; `PMID:18976803`, `PMID:22118465`) and preventing its translocation to the plasma membrane (`GO:0005886`). Boeckstaens et al. / Bsc2 study (`PMID:32744498`) further showed complementary/antagonistic regulation of `Art1`–`Rsp5`-mediated nutrient transporter endocytosis.
3. **Basal GPCR (`Ste2`) Internalization During Mating**: Alvaro et al. 2014 (`PMID:24820415`) showed that `Ldb19`/`Art1` acts alongside `Rod1`/`Art4` and `Rog3`/`Art7` to recruit `Rsp5` via its two `PPxY` motifs to the alpha-factor pheromone GPCR `Ste2` (`GO:0002092`) to drive basal `Ste2` ubiquitylation and vacuolar turnover.

## External Provider Audit (`LDB19-deep-research-sgd.md`)
- Audited `SGD:S000005849` curated description (`correctness: VERIFIED`):
  - Accurately and concisely synthesizes `Ldb19`/`Art1` function across Lin et al. 2008 (`PMID:18976803`), MacGurn et al. 2011 (`PMID:22118465`), and Alvaro et al. 2014 (`PMID:24820415`) (Rsp5 adaptor via two `PPxY` motifs, starvation/substrate-induced amino-acid permease endocytosis, `Ste2` basal turnover, `Npr1` phosphoinhibition, and `Rsp5`-dependent ubiquitination). Noted in `review_notes` that it provides no inline citations or authoring date and predates later regulatory work (`PMID:32744498`).

## Key Annotation Review Decisions
- **`ACCEPT`**:
  - `GO:0005886` (`plasma membrane`), `GO:0005829` (`cytosol`), `GO:0005794` (`Golgi apparatus` — **protected root organelle term per `ORGANELLES.md`: NEVER `TOO_GENERAL` or `MODIFY` even alongside `GO:0000138`!**), `GO:0000138` (`Golgi trans cisterna`). Note that `publications/PMID_18976803.md` and `publications/PMID_22118465.md` are abstract-only caches (`full_text_available: false`) whose abstracts omit Golgi/TGN compartment names, so Golgi/cytoplasm/cytosol rows are backed by `LDB19-uniprot.txt` (`CC:SUBCELLULAR LOCATION`), `LDB19-deep-research-sgd.md`, and `PMID:24820415`; `core_functions[0].locations` lists only `GO:0005886` (`plasma membrane`) and `GO:0005829` (`cytosol`), with Npr1-controlled Golgi/TGN sequestration described in prose.
  - `GO:1990756` (`ubiquitin-like ligase-substrate adaptor activity`), `GO:0031625` (`ubiquitin protein ligase binding`), `GO:0070086` (`ubiquitin-dependent endocytosis`).
- **`MODIFY`**:
  - `GO:0005515` (`protein binding` IPI with `Rsp5` `UniProtKB:P39940`, `PMID:18976803`) -> `GO:0031625` (`ubiquitin protein ligase binding`), and `GO:0060090` (`molecular adaptor activity` IBA) -> `GO:1990756` (`ubiquitin-like ligase-substrate adaptor activity`); HTP Y2H `GO:0005515` (`PMID:18719252`) is **`REMOVE`** per `protein_binding_policy`.
- **`KEEP_AS_NON_CORE`**:
  - `GO:0002092` (`positive regulation of receptor internalization`, `PMID:24820415` `Ste2` basal internalization), `GO:0071230` (`cellular response to amino acid stimulus`, `PMID:18976803`), `GO:0033554` (`cellular response to stress`, `PMID:18976803`).
- **`TOO_GENERAL`**:
  - All 4 `GO:0005737` (`cytoplasm`) rows (`PMID:14562095` HDA, `GO_REF:0000033` IBA, `PMID:18976803` IDA, `GO_REF:0000044` IEA), entailed by kept `GO:0005829` (`cytosol`), `GO:0005794` (`Golgi apparatus`), and `GO:0000138` (`Golgi trans cisterna`).
