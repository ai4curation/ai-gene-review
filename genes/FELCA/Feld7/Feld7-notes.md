# Fel d 7 (cat lipocalin, UniProt E5D2Z5) — curation notes

Curated from the ALLERGENS backlog (alias Feld7; UniProt unreviewed/TrEMBL).

- Secreted **lipocalin** (calycin superfamily) [source: file:FELCA/Feld7/Feld7-uniprot.txt "Belongs to the calycin superfamily. Lipocalin family."]; minor cat allergen
  (Allergome 8431), homolog of dog Can f 1 / von Ebner's gland protein.
- No curated UniProt FUNCTION (TrEMBL). GOA: extracellular region (IEA) + generic
  small molecule binding (IEA).
- Curation: ACCEPT extracellular region (secreted); ACCEPT small molecule binding —
  kept (not refined) because the lipocalin calyx binds small hydrophobic ligands but
  no specific ligand is established for Fel d 7.
- Core function: lipocalin small-molecule (lipophilic ligand) carrier, extracellular;
  **knowledge gap**: specific ligand/role unknown → a function-gap gene (contrast with
  the well-characterized Fel d 2/3/4).

## 2026-12-22 — re-review (second look, no prior history record)

- **Withdrew the proposed NEW `GO:0008270` zinc ion binding.** Reading PMID:36960093 in
  full: the Fel d 7 crystals were grown in "35% MPD, 100 mM cacodylate pH 6.5, and 0.05 M
  zinc acetate", and the paper does not discuss the zinc anywhere in its results or
  discussion. UniProt's five BINDING features and its Zinc/Metal-binding keywords are all
  `ECO:0007829|PDB:8EPV`, i.e. read off that structure. The first pass itself wrote that
  the physiological relevance was "not established" while still asserting the annotation.
  Positions 113, 137, 142, 143, 146 of E5D2Z5 are D, D, E, E, E — an acidic surface patch,
  exactly what a 50 mM zinc salt finds.
- Kept the NEW `GO:0005504` fatty acid binding; replaced the truncated quote with the
  75-ligand screen, the K132A calyx control and
  [source: PMID:36960093 "For both Can f 1 and Fel d 7, approximately a 2:1 ratio of oleate to protein was measured."].
- `GO:0036094` → TOO_GENERAL (licensed: `GO:0005504` is a descendant asserted here).
- Left the extracellular-region row's reasoning as written in the first pass — it correctly
  declines to rely on the ARBA-only "Secreted" line and builds the case from SignalP, Pfam,
  the von Ebner gland PRINTS signature and the tongue cDNA origin. No change needed.
- Fel d 7 has **no IBA rows** (`just phylo` writes nothing), so there is no tree citation to
  add; its PANTHER placement (PTHR11430:SF124) comes from the UniProt cross-reference.
