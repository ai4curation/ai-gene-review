# PTHR15046 Bioinformatics Survey: GT12 Catalytic Pocket Conservation and Ganglioside vs Glycoprotein Loop Divergence

## 1. Scope and Reproducibility

`analyze.py` performs a non-circular sequence, topology, and active-site conservation survey across all 66 leaves of PANTHER 19.0 family `PANTHER:PTHR15046` (`GLYCO_TRANS_2-LIKE DOMAIN-CONTAINING PROTEIN`; CAZy family GT12) and the six cached UniProt reference records curated in Batch 95:

- `human/B4GALNT1` (`UniProtKB:Q00973`, sequence version 2, 533 aa; `PANTHER:PTHR15046:SF1`, leaf `PTN002495410`)
- `mouse/B4galnt1` (`UniProtKB:Q09200`, sequence version 1, 533 aa; `PANTHER:PTHR15046:SF1`, leaf `PTN000791069`)
- `rat/B4galnt1` (`UniProtKB:Q10468`, sequence version 1, 533 aa; `PANTHER:PTHR15046:SF1`, leaf `PTN000791070`)
- `DANRE/b4galnt1a` (`UniProtKB:A1L229`, sequence version 1, 532 aa; `PANTHER:PTHR15046:SF1`, leaf `PTN000386040`)
- `human/B4GALNT2` (`UniProtKB:Q8NHY0`, sequence version 2, 566 aa; `PANTHER:PTHR15046:SF2`, leaf `PTN002495409`)
- `mouse/B4galnt2` (`UniProtKB:Q09199`, sequence version 1, 510 aa; `PANTHER:PTHR15046:SF2`, leaf `PTN000791064`)

Run reproducibly from the repository root with the shared runtime environment:

```bash
python interpro/panther/PTHR15046/PTHR15046-bioinformatics/analyze.py
```

## 2. Tree Architecture and Subfamily Partition (`PANTHER 19.0`)

At the chordate root `PANTHER:PTN008354151` (66 leaves across 20 species), `PTHR15046` splits into a jawed-vertebrate duplication node `PANTHER:PTN000385999` (44 leaves across 19 Euteleostomi species) and a cephalochordate-restricted sister radiation `PANTHER:PTN009022328`:

| Subfamily ID | Official PANTHER Name | Clade Node | Leaves | Length Range (Median) | Taxonomic Span |
| :--- | :--- | :--- | ---: | :--- | :--- |
| `PANTHER:PTHR15046:SF1` | `BETA-1,4 N-ACETYLGALACTOSAMINYLTRANSFERASE 1` | `PANTHER:PTN002688021` | 21 | 528–737 aa (533 aa) | Euteleostomi (mammals, birds, amphibians, teleosts) |
| `PANTHER:PTHR15046:SF2` | `BETA-1,4 N-ACETYLGALACTOSAMINYLTRANSFERASE 2` | `PANTHER:PTN002688016` | 23 | 413–566 aa (505 aa) | Euteleostomi (mammals, birds, reptiles, amphibians, teleosts) |
| `PANTHER:PTHR15046:SF3` | `BETA-1,4 N-ACETYLGALACTOSAMINYLTRANSFERASE 2-LIKE` | `PANTHER:PTN009022328` | 22 | 214–579 aa (495 aa) | *Branchiostoma floridae* tandem expansion (`BRAFL`, 22 paralogs) |

All six reviewed UniProt sequences match their PANTHER 19.0 full-length leaf sequences identically (`pthr_seq_match=True`).

## 3. Conserved GT-A `DxD` (`DDD`) Metal Motif and UDP-GalNAc Binding Pocket

In the 2025 crystal structures of homodimeric human B4GALNT1 (`PDB:9H6J`, `PDB:9H6K`, `PDB:9H6L`), the GT-A `DxD` motif is realized as the tri-aspartate block `D356-D357-D358` (`YVLWVDDDFV`, positions 351–360 of `UniProtKB:Q00973`), where `D356` and `D358` coordinate `Mn2+` and the diphosphate moiety of `UDP-GalNAc`, assisted by direct `UDP-GalNAc` contacts from `K284`, `R288`, `N437`, `R457`, `H483`, `Y501`, and `R505` [source: PMID:40593514 "In B4GALNT1, these are D356 and D358. In addition to these residues and Y501 and R505 mentioned above, the sidechains of K284, R288 and R457 all directly bind the UDP-GalNac substrate."]. Point mutants `D358A`, `R288H`, and `R505H` abolish catalytic turnover.

Across all 44 Euteleostomi members descending from `PANTHER:PTN000385999` (`SF1` n=21 and `SF2` n=23), eight core active-site positions (`K284`, `R288`, `D356`, `D357`, `D358`, `N437`, `R457`, and `H483` in `Q00973` numbering) are **44/44 (100%) invariant**, confirming that both vertebrate subfamilies share an intact `Mn2+`-dependent `UDP-GalNAc` donor-binding apparatus supporting `GO:0008376` (`acetylgalactosaminyltransferase activity`) at `PTN000385999`. By contrast, within the uncharacterized 22-leaf amphioxus `SF3` expansion (`PTN009022328`), multiple paralogs are C-terminally or N-terminally truncated (`UniProtKB:A0A9J7M4U4` at 214 aa and `UniProtKB:A0A9J7MIN7` at 350 aa lack `D356-D358` entirely; `UniProtKB:A0A9J7NAM2` at 219 aa and `UniProtKB:A0A9J7MBD3` at 215 aa lack `K284`/`R288`) or carry non-conservative active-site substitutions (`UniProtKB:A0A9J7NCM4` substitutes `K284->T298`, `R288->D302`, `N437->S448`, `H483->Q501`).

### Exact 1-Based Coordinates in the Six Reviewed Proteins

| Functional Element | Human `B4GALNT1` (`Q00973`, sv2) | Mouse `B4galnt1` (`Q09200`, sv1) | Rat `B4galnt1` (`Q10468`, sv1) | Zebrafish `b4galnt1a` (`A1L229`, sv1) | Human `B4GALNT2` (`Q8NHY0`, sv2) | Mouse `B4galnt2` (`Q09199`, sv1) | Conservation in `SF1` / `SF2` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| UDP-GalNAc pocket Lys | `K284` | `K284` | `K284` | `K284` | `K328` | `K272` | `21/21` `K` / `23/23` `K` |
| UDP-GalNAc pocket Arg | `R288` | `R288` | `R288` | `R288` | `R332` | `R276` | `21/21` `R` / `23/23` `R` |
| GT-A `DxD` (`DDD`) motif | `D356-D357-D358` | `D356-D357-D358` | `D356-D357-D358` | `D356-D357-D358` | `D400-D401-D402` | `D344-D345-D346` | `21/21` `DDD` / `23/23` `DDD` |
| UDP-GalNAc pocket Asn | `N437` | `N437` | `N437` | `N436` | `N474` | `N418` | `21/21` `N` / `23/23` `N` |
| UDP-GalNAc pocket Arg | `R457` | `R457` | `R457` | `R456` | `R494` | `R438` | `21/21` `R` / `23/23` `R` |
| Active-site pocket His | `H483` | `H483` | `H483` | `H482` | `H520` | `H464` | `21/21` `H` / `23/23` `H` |
| Membrane-insertion loop Trp | `W491` | `W491` | `W491` | `W492` | `D528` (polar) | `K474` (polar) | `21/21` `W` / `0/23` `W` |
| Active-site pocket Tyr | `Y501` | `Y501` | `Y501` | `Y501` | `Y538` | `Y482` | `19/21` `Y` / `23/23` `Y` |
| Active-site pocket Arg | `R505` | `R505` | `R505` | `R505` | `R542` | `R486` | `6/6` reviewed (`Y+4`)* |
| Catalytic-domain Cys pair | `C429-C476` | `C429-C476` | `C429-C476` | `C428-C475` | `C466-C513` | `C410-C457` | `21/21` `CC` / `23/23` `CC` |

*\*`R505` (`Y501+4`) lies in a lowercase C-terminal insert state outside the core PANTHER HMM match columns and is therefore verified directly on the 6 reviewed full-length sequences rather than across HMM match-column counts.*

## 4. Structural Basis of `SF1` Ganglioside vs `SF2` Glycoprotein/Mucin Acceptor Divergence

Biochemical characterization established that `B4GALNT2` (`SF2`, Sd(a)/CT synthase) transfers GalNAc onto `Neu5Ac-alpha-2,3-Gal` termini on glycoproteins (such as Tamm-Horsfall uromodulin, CD45, colonic mucins, and endothelial von Willebrand factor) and soluble `3'-O-sialyllactose`, whereas `GM3` ganglioside carrying the identical `Neu5Ac-alpha-2,3-Gal-beta-1,4-Glc` trisaccharide attached to ceramide fails to serve as an acceptor or competitive inhibitor [source: PMID:3094940 "The GM3 ganglioside, in which the identical carbohydrate moiety of 3'-O-sialyllactose is bound to a ceramide residue, did not serve as an acceptor of the kidney-N-acetyl-beta-D-galactosaminyltransferase and did not behave as a competitive inhibitor of the Tamm-Horsfall glycoprotein in the transferase assay."].

In human `B4GALNT1` (`SF1`), processing of membrane-embedded ceramide glycolipids (`GM3`, `GD3`, `LacCer`) requires two exposed hydrophobic surface loops (`83–98` carrying `F93` in `LPLPF`, and `486–494` carrying `W491` in `LPW`) that insert into the Golgi lumenal leaflet; polar point mutations `F93R` or `W491N` severely compromise ganglioside processing [source: PMID:40593514 "Relative enzyme activity of polar loop mutants F93R and W491N against three different lipid substrates"]. Alignment across PANTHER 19.0 demonstrates that **`W491` (alignment column 471) is `Trp` (`W`) in 21/21 (100%) of `SF1` (`B4GALNT1`) orthologs** (including `W491` in `Q00973`, `Q09200`, `Q10468` and `W492` in zebrafish `A1L229`) **and `0/23` (0%) of `SF2` (`B4GALNT2`) orthologs**, where the corresponding position is replaced predominantly by charged or polar residues (`D:10, E:3, gap:3, K:1, A:1, N:1, F:1, V:1, S:1, L:1`; specifically `D528` in human `Q8NHY0` and `K474` in mouse `Q09199`). Likewise, the N-terminal hydrophobic `LPF`/`FPF` segment (`LPLPF` at `89–93` in `Q00973` and `Q09200`, `FALPF` at `89–93` in `Q10468`, `ITFPF` at `87–91` in `A1L229`) is replaced by hydrophilic sequences in `SF2` (`GGYNFQDAY` in `Q8NHY0`, `KYKFQD` in `Q09199`). Loss or absence of this bilayer-insertion module explains why `SF1` (`PTN002688021`) is dedicated to short-headgroup ceramide ganglioside synthesis (`GO:0001574`, `GO:0003947`) while `SF2` (`PTN002688016`) acts on lumen-exposed `Neu5Ac-alpha-2,3-Gal-beta-R` antennae of glycoproteins and extended neolactosides (`GO:0047233`).

## 5. Disulfide Architecture and Human-Specific `B4GALNT2` Cytoplasmic Tail

1. **Conserved lumenal cysteines and the human `Sd(a-)` variant**: All three lumenal disulfide pairs resolved as intramolecular bonds in the 2025 human `B4GALNT1` crystal structure (`C80-C412`, `C82-C529`, `C429-C476` in `Q00973`) [source: PMID:40593514 "In the experimental structure, all are intramolecular disulphide bonds"] are conserved across reviewed `SF1` and `SF2` orthologs (`C139-C449`, `C141-C564`, `C466-C513` in human `Q8NHY0`; `C83-C393`, `C85-C508`, `C410-C457` in mouse `Q09199`; `C79-C411`, `C81-C528`, `C428-C475` in zebrafish `A1L229`). The catalytic-domain pair `C429-C476` (`Q00973`) / `C466-C513` (`Q8NHY0`) is invariant across `44/44` (`100%`) of `SF1` and `SF2` leaves; homozygosity for `rs7224888:T>C` (`p.Cys466Arg` on canonical 566-aa `Q8NHY0-1`, numbered `p.Cys406Arg` on the 506-aa short isoform `Q8NHY0-2`) disrupts this bond and is the predominant cause of the human `Sd(a-)` blood group phenotype [source: PMID:31367682 "Homozygosity for rs7224888:T > C dominated the cohort (n = 6) and causes p.Cys466Arg, which targets a highly conserved residue located in the enzymatically active domain"].
2. **N-terminal cytoplasmic tail divergence between human `Q8NHY0-1` and mouse `Q09199`**: Canonical human `B4GALNT2` (`UniProtKB:Q8NHY0`, 566 aa) encodes the long alternative exon-1L isoform (`TOPO_DOM 1..67 Cytoplasmic; TRANSMEM 68..88`), whose extended cytoplasmic tail directs post-Golgi sorting into dynamic cytoplasmic vesicles (`GO:0030659`) [source: PMID:30067891 "We demonstrated a critical role of its extended cytoplasmic tail for its Golgi targeting and post-Golgi sorting"]. Mouse `B4galnt2` (`UniProtKB:Q09199`, 510 aa) has only a short 15-aa cytoplasmic tail (`TOPO_DOM 1..15 Cytoplasmic; TRANSMEM 16..32`), corresponding to the Golgi-restricted short human isoform `Q8NHY0-2` (506 aa) and lacking the 60-residue exon-1L extension; orthology transfer (`ISO`) of `GO:0030659` (`cytoplasmic vesicle membrane`) from canonical human `Q8NHY0` onto mouse `Q09199` therefore transfers an isoform-specific sorting feature absent from the mouse protein.
