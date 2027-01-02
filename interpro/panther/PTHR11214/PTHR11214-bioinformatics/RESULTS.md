# PANTHER `PTHR11214` Sequence, Active-Site Motif, and Architectural Survey

## Method (Non-Circular)

`analyze.py` inspects ONLY `.cache/panther_release/PANTHER19.0.sqlite` (`family` and `node` tables for `PTHR11214`, PANTHER 19.0 release) using the Python standard library (`sqlite3`, `zlib`, `csv`, `collections`). All `1,786` leaf rows of the `229`-column PANTHER multiple sequence alignment are embedded back onto their full-length protein sequences (`embed_row`) without consulting GO annotations, PAINT tables, UniProt feature records, or curated review files. Per-leaf metrics are written to `survey.tsv`.

## Global Active-Site Conservation and Donor-Sugar Partition (`n = 1,786` Leaves)

Across all `1,786` leaves in `PTHR11214` (`86` species):

1. **GT-A metal-coordinating `DxD` motif (`MSA cols 119–121`)**:
   - `1,574 / 1,786` leaves (`88.1%`) conserve canonical `DxD` (`D` at both `col 119` and `col 121`), dominated by `DDD` (`1,393` leaves), `DSD` (`92` leaves; fixed in vertebrate beta-1,3-galactosyltransferase subfamilies `SF19` `B3GALT2`, `SF20` `B3GALT1`, and `19/28` `SF265` `B3GALT5`), `DAD` (`28` leaves; `17/20` in `SF91` `B3GNT9`), `DTD` (`21` leaves; `9/12` in `SF153` `B3GALNT1` including human `O75752` `180-DTD-182`), and `DED` (`20` leaves; note *C. elegans* `sqv-2` `Q9N491` carries `158-DID-160`).
   - Three lineage-specific `DxD` remodelings account for most non-canonical leaves:
     - Angiosperm hydroxyproline O-galactosyltransferase `HPGT` clade (`PTHR11214:SF124`, `47` leaves): `0 / 47` carry `D` at `col 121`; instead, `32 / 47` carry `DDN` and `4 / 47` carry `EDN`, replacing the third aspartate with asparagine while preserving the catalytic base `D` (`46 / 47`).
     - Vertebrate `B3GNT8` (`PTHR11214:SF87`, `19` leaves): `10 / 19` orthologs (including human `Q7Z7M8` `246-QDD-248`) substitute the first `D` with `Q` (`QDD`), consistent with low standalone activity and heterodimeric activation alongside `B3GNT2`.
     - Vertebrate `B3GALT9` (`PTHR11214:SF29`, `19` leaves): `17 / 19` orthologs (including human `A8MXE2` `183-DEE-185`) lack canonical `DxD` (`9 DEE`, `3 DQE`) and carry `A`/`P` at `col 197` (`270-ADV-272` in `A8MXE2`).

2. **Inverting catalytic base `xED`/`xDD` motif (`MSA cols 197–199`)**:
   - `1,726 / 1,786` leaves (`96.6%`) conserve the catalytic base aspartate at `MSA col 198` (`Q96L58` `D242`, `Q9N491` `D241`, `O75752` `D267`, `Q8NCR0` `D440`, `Q9BYG0` `D283`, `Q24157` `D264`), and `1,536 / 1,786` (`86.0%`) simultaneously retain both canonical `DxD` (`cols 119, 121`) and catalytic base `D` (`col 198`).
   - The immediately preceding residue at `MSA col 197` partitions `PTHR11214` by nucleotide-sugar donor class across metazoan and fungal subfamilies (with the angiosperm `DDN` hydroxyproline O-galactosyltransferase clade `SF124` as the notable lineage-specific exception):
     - **`E` at `col 197` (`1,269 / 1,786` leaves, `71.1%`; `EDV` in `1,028` leaves)**: conserved across all characterized **UDP-Gal** and **UDP-GalNAc** subfamilies, including `SF3` (`B3GALT6` `Q96L58` `241-EDV-243`, `sqv-2` `Q9N491` `240-EDV-242`), `SF19` (`B3GALT2` `O43825` `340-EDV-342`), `SF20` (`B3GALT1` `Q9Y5Z6` `264-EDV-266`), `SF265` (`B3GALT5` `Q9Y2C3` `242-EDV-244`), `SF378` (`B3GALT4` `O96024` `290-EDV-292`), `SF153` (`B3GALNT1` `O75752` `266-EDV-268`), `SF219` (`B3GALNT2` `Q8NCR0` `439-EDV-441`), plant galactosyltransferase clades (`SF5`, `SF129`, `SF226`, `SF286`), and fungal `pvg3` (`SF351`).
     - **`D` at `col 197` (`426 / 1,786` leaves, `23.9%`; `DDV` in `312` leaves, `DDA` in `47` leaves)**: conserved across all characterized metazoan **UDP-GlcNAc** beta-1,3-N-acetylglucosaminyltransferase subfamilies, including `SF21` (`B3GNT5` `Q9BYG0` `282-DDV-284`), `SF349` (`brn` `Q24157` `263-DDV-265`), `SF25` (`B3GNT2` `Q9NY97` `332-DDV-334`), `SF23` (`B3GNT3` `Q9Y2A9` `296-DDV-298`), `SF368` (`B3GNT4` `Q9C0J1` `304-DDV-306`), `SF382` (`B3GNT6` `Q6ZMB0` `308-DDA-310`), `SF93` (`B3GNT7` `Q8NFL0` `326-DDV-328`), and `SF91` (`B3GNT9` `Q6UX72` `315-DDV-317`), as well as the plant `DDN` `HPGT` clade (`SF124`).

## Transmembrane Signal-Anchor Topology and Three Luminal Stem Architectures

- `1,281 / 1,786` leaves (`71.7%`) contain a hydrophobic N-terminal type-II signal-anchor helix (`19`-residue Kyte-Doolittle hydropathy `>= 1.6` within residues `1..60`), and `0 / 1,786` leaves carry a soluble C-terminal `[KHRED]DEL` ER-lumen retrieval tetrapeptide.
- Measuring the N-terminal + luminal stem segment preceding the GT-A `DxD` motif (`pre_dxd_len = dxd_pos1 - 1`) resolves three distinct architectural regimes across `PTHR11214`:
  1. **Short-stem Golgi GT31 enzymes (`median pre_dxd_len = 160–251 aa`, median protein length `314–422 aa`)**: encompasses eumetazoan `SF3` (`PTN000880300`, `41` leaves, median length `331 aa`, median `pre_dxd_len = 160 aa`), `SF153` (`B3GALNT1`, `331 aa`, `pre_dxd_len = 179 aa`), `SF20` (`B3GALT1`, `326 aa`), `SF265` (`B3GALT5`, `314 aa`), `SF19` (`B3GALT2`, `422 aa`), `SF378` (`B3GALT4`, `371 aa`), `SF21` (`B3GNT5`, `378 aa`, `pre_dxd_len = 192 aa`), `SF349` (`brn`, `337 aa`, `pre_dxd_len = 190 aa`), and chordate poly-LacNAc/mucin/keratan-sulfate `B3GNT` subfamilies (`SF23`, `SF25`, `SF87`, `SF91`, `SF93`, `SF368`, `SF382`). Within eumetazoan `SF3` (`PTN000880300`), raw `MSA col 160` holds cysteine (`Q96L58` `C206`, forming the intermolecular homodimer disulfide in `PDB:9SP7`) in `12 / 41` vertebrate orthologs and places *C. elegans* `sqv-2` (`Q9N491`) at `P200` only because PANTHER's automated 229-column alignment drops unaligned lowercase loop insertions (`201-ewnlc-205`); in full-length sequence `sqv-2` conserves the homologous dimer-loop cysteine at `Cys205` (`201-EWNLC-205`), reconciling the raw MSA column count with the 19-species full-sequence alignment of Weidler et al. (`PMID:41316887`) where the `Cys206`-equivalent cysteine is conserved across vertebrates, nematodes, and insects except two *Drosophila* species (`Ser`).
  2. **ER-resident luminal-domain-expanded `B3GALNT2` (`PTHR11214:SF219`, `26` leaves, median length `500 aa`, median `pre_dxd_len = 355 aa`)**: `SF219` retains a canonical N-terminal signal-anchor (`23 / 26` with `KD >= 1.6`; `Q8NCR0` max `KD = 2.089` starting at residue `3`) and `DDD` + `EDV` catalytic motifs (`26 / 26` `DDD`, `25 / 26` `EDV`), but inserts an ~`180–200`-residue ER-luminal stem domain (`Q8NCR0` `pre_dxd_len = 355 aa`, full length `500 aa`) absent from all `310–422 aa` Golgi metazoan paralogs.
  3. **Plant galectin-GT31 fusion hydroxyproline O-galactosyltransferases (`median pre_dxd_len = 481–513 aa`, median length `633–664 aa`)**: includes `SF286` (`GALT4`, `64` leaves, median length `664 aa`, median `pre_dxd_len = 513 aa`), `SF129` (`GALT1`, `53` leaves, median length `633 aa`, median `pre_dxd_len = 481 aa`), and the `50` non-eumetazoan leaves grouped by PANTHER into basal `SF3` (`GALT3`, median length `634 aa`, median `pre_dxd_len = 483 aa`), reflecting an N-terminal luminal galectin domain fused upstream of the GT31 catalytic domain.

## Exact Coordinates in Owned Target Proteins

| Gene (`Organism`) | Accession | Subfamily | Length | `DxD` (`cols 119–121`) | `Col 160` | Catalytic Base (`cols 197–199`) |
|---|---|---|---|---|---|---|
| `B3GALT6` (`HUMAN`) | `Q96L58` | `PTHR11214:SF3` | `329 aa` | `156-DDD-158` | `C206` | `241-EDV-243` (`D242`) |
| `sqv-2` (`CAEEL`) | `Q9N491` | `PTHR11214:SF3` | `330 aa` | `158-DID-160` | `P200` (`C205` in unaligned `201-ewnlc-205` loop) | `240-EDV-242` (`D241`) |
| `B3GALNT1` (`HUMAN`) | `O75752` | `PTHR11214:SF153` | `331 aa` | `180-DTD-182` | `Q227` | `266-EDV-268` (`D267`) |
| `B3GALNT2` (`HUMAN`) | `Q8NCR0` | `PTHR11214:SF219` | `500 aa` | `356-DDD-358` | `L400` | `439-EDV-441` (`D440`) |
| `B3GNT5` (`HUMAN`) | `Q9BYG0` | `PTHR11214:SF21` | `378 aa` | `193-DDD-195` | `E242` | `282-DDV-284` (`D283`) |
| `brn` (`DROME`) | `Q24157` | `PTHR11214:SF349` | `325 aa` | `175-DDD-177` | `E224` | `263-DDV-265` (`D264`) |
