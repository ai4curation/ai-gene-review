# Sequence, Alignment, and Phylogenetic Analysis of `PANTHER:PTHR43389`

## 1. Family Tree Topology and Subfamily Architecture

In the PANTHER 19.0 reference phylogeny, `PANTHER:PTHR43389` (*V-TYPE PROTON ATPASE SUBUNIT B*) comprises 205 leaf sequences across 114 species partitioned into 8 subfamilies (`PTHR43389:SF1`, `SF2`, `SF4`, `SF5`, `SF18`, `SF19`, `SF27`, and `SF29`). At the root node `PTN009169437` (`AN0`, `LUCA`), the phylogeny splits into two primary lineages:

1. A basal 9-leaf prokaryotic rotary ATPase B-subunit branch comprising 5 bacterial sequences (`DEIRA` `Q9RWG7`, `BACTN` `Q8A876`, `CHLTR` `O84309`, `DICTD` `B8E137`, `FUSNN` `Q8RI79`) and 4 euryarchaeal sequences (`METAC` `Q8TIJ0`, `METJA` `Q57669`, `HALSA` `Q9HNE4`, `THEKO` `Q5JIR2`).
2. Speciation node `PTN000389697` (`Archaea-Eukaryota`, 196 leaves across 105 species), which bifurcates into `PTN000389793` (`Archaea`, 4 TACK/crenarchaeal/thaumarchaeal leaves: `NITMS` `A9A2Q9`, `KORCO` `B1L6G8`, `SACS2` `Q9UWW8`, `PYRAE` `Q8ZXR2`) and `PTN000389698` (`Eukaryota`, 192 leaves across 101 species).

All 8 subfamilies have single monophyletic root assignments in PANTHER's node-labeling table (`_subfamily_roots`), with `PTHR43389:SF4` (`108` leaves, rooted at `PTN009169437`) serving as the ancestral backbone grade from which specialized clades bud off:

- `PTHR43389:SF4` (`108` leaves, clade root `PTN009169437`): spans all 13 bacterial and archaeal sequences in the tree together with non-vertebrate and fungal eukaryotic B subunits, including *Saccharomyces cerevisiae* `VMA2` (`P16140`), *Schizosaccharomyces pombe* `vma2` (`P31411`), *Candida albicans* `VMA2` (`Q59PT0`), *Drosophila melanogaster* `Vha55` (`P31409`), *Caenorhabditis elegans* `vha-12` (`Q19626`), *Dictyostelium discoideum* `vatB` (`Q76NU1`), and *Arabidopsis thaliana* `VHA-B2` (`Q9SZN1`).
- `PTHR43389:SF2` (`2` leaves, clade root `PTN000389757` at *Caenorhabditis*): nematode paralog branch containing *C. elegans* `spe-5` (`Q9N5A0`) and *C. briggsae* `A8XMY2`, sister to `vha-12` (`Q19626`, `SF4`).
- `PTHR43389:SF1` (`16` leaves, clade root `PTN009169438` at `Euteleostomi`) and `PTHR43389:SF5` (`25` leaves, clade root `PTN002880542` at `Euteleostomi`): sister vertebrate paralog clades descending from duplication node `PTN000389708`, containing `ATP6V1B1` (`P15313`) / mouse `Atp6v1b1` (`Q91YH6`) and `ATP6V1B2` (`P21281`), respectively.
- `PTHR43389:SF18` (`10` leaves, `PTN005161668`), `PTHR43389:SF27` (`35` leaves, `PTN008107065`, containing *Arabidopsis thaliana* `VHA-B1` `P11574` and `VHA-B3` `Q8W4E2`), `PTHR43389:SF29` (`6` leaves, `PTN008107077`), and `PTHR43389:SF19` (`3` leaves, `PTN008107072`): nested angiosperm clades within `Bikonts` (`PTN008107052`).

Querying the PANTHER 19.0 release tree index also confirms that persistent node `PTN008558586` is absent from the `PTHR43389` tree (`AN0`..`AN410`) and instead maps to `PANTHER:PTHR15184` (`AN4`).

## 2. Non-Catalytic Nucleotide-Binding Loop Divergence vs Catalytic Subunit A

Polypeptide lengths across `PTHR43389` have a median of 489 amino acids (interquartile range around 485-513 aa; range 219-634 aa due to partial genome-annotation fragments), spanning the conserved N-terminal beta-barrel, central alpha/beta Rossmann nucleotide-binding fold, and C-terminal alpha-helical bundle.

Unlike catalytic V/A-type subunit A (`PANTHER:PTHR43607`), which carries a canonical phosphate-binding Walker-A P-loop (`GXXXXGKT/S`), `0/205` (`0.0%`) sequences in `PTHR43389` match the canonical `G....GK[ST]` motif at the equivalent central Rossmann loop (MSA columns 159 to 167). Instead, `PTHR43389` preserves a characteristic non-catalytic nucleotide-binding loop consensus `F-S-A-[A/S]-G-L-P-H-N-E`, with the loop histidine (`His180` in *S. cerevisiae* `P16140`, `His193` in human `P15313` and mouse `Q91YH6`, `His199` in human `P21281`) conserved in `193/197` (`98.0%`) of aligned leaves.

## 3. Conserved Inter-Subunit Arginine Finger and Nucleotide-Pocket Residues

Mapping the 5 functionally characterized nucleotide-pocket and catalytic-interface positions from *S. cerevisiae* Vma2p (`P16140`) across all 205 PANTHER alignment rows reveals sharp conservation of the residues subunit B projects into the A-B heterodimer catalytic cleft:

1. **Inter-subunit Arginine Finger (`MSA col 366`, `P-S-L-S-R-L-M-K` motif)**: Strictly invariant as `Arg` in `204/204` (`100.0%`) of aligned family members (with only 1 truncated fragment gapped at this column). This residue corresponds to `Arg381` in *S. cerevisiae* `VMA2` (`P16140`), `Arg394` in human `ATP6V1B1` (`P15313`) and mouse `Atp6v1b1` (`Q91YH6`), `Arg400` in human `ATP6V1B2` (`P21281`), `Arg380` in *Drosophila* `Vha55` (`P31409`), `Arg392` in *C. elegans* `spe-5` (`Q9N5A0`), `Arg376` in *Arabidopsis* `VHA-B1` (`P11574`), and `Arg353` in *Thermococcus kodakarensis* A1Ao subunit `atpB` (`Q5JIR2`).
2. **Catalytic-Interface Aromatic Residue (`MSA col 337`, `P-D-L-T-G-[Y/F]-I-T-E` motif)**: Conserved as an aromatic side chain (`Tyr` or `Phe`) in `201/204` (`98.5%`) of aligned leaves (`183` `Tyr`, `18` `Phe`). Whereas ancestral prokaryotic and eukaryotic subfamilies (`SF4`, `SF5`, `SF2`, `SF18`, `SF19`, `SF27`, `SF29`) predominantly retain `Tyr` (`Tyr352` in `P16140`, `Tyr371` in `P21281`, `Tyr351` in `P31409`, `Tyr363` in `Q9N5A0`, `Tyr347` in `P11574`, `Tyr324` in `Q5JIR2`), vertebrate `PTHR43389:SF1` exhibits a clade-specific aromatic substitution to `Phe` in `16/16` (`100.0%`) of `SF1` members, including `Phe365` in human `ATP6V1B1` (`P15313`) and mouse `Atp6v1b1` (`Q91YH6`).
3. **Non-Catalytic Adenine-Pocket Aromatic Position (`MSA col 355`)**: Retains an aromatic residue (`Tyr` or `Phe`) in `194/202` (`96.0%`) of aligned leaves (`Tyr370` in `P16140`, `Tyr383` in `P15313` and `Q91YH6`, `Tyr389` in `P21281`, `Tyr369` in `P31409`, `Tyr381` in `Q9N5A0`, `Tyr365` in `P11574`, and `Phe342` in `Q5JIR2`).

| Accession | Symbol | Organism | Subfamily | Length | Non-Catalytic Loop (`His`/`Asn`) | Catalytic-Cleft Aromatic | Non-Catalytic Pocket | Arginine Finger | C-term 4 aa |
|---|---|---|---|---:|---|---|---|---|---|
| `P16140` | `VMA2` | `YEAST` | `PTHR43389:SF4` | 517 | `SASGLPHNE` (`H180`/`N181`) | `Y352` | `Y370` | `R381` | `ESLI` |
| `P15313` | `ATP6V1B1` | `HUMAN` | `PTHR43389:SF1` | 513 | `SAAGLPHNE` (`H193`/`N194`) | `F365` | `Y383` | `R394` | `DTAL` |
| `P21281` | `ATP6V1B2` | `HUMAN` | `PTHR43389:SF5` | 511 | `SAAGLPHNE` (`H199`/`N200`) | `Y371` | `Y389` | `R400` | `SAKH` |
| `Q91YH6` | `Atp6v1b1` | `MOUSE` | `PTHR43389:SF1` | 513 | `SAAGLPHNE` (`H193`/`N194`) | `F365` | `Y383` | `R394` | `DTAL` |
| `P31409` | `Vha55` | `DROME` | `PTHR43389:SF4` | 490 | `SAAGLPHNE` (`H178`/`N179`) | `Y351` | `Y369` | `R380` | `DSRH` |
| `Q9N5A0` | `spe-5` | `CAEEL` | `PTHR43389:SF2` | 501 | `SAAGLPHNE` (`H193`/`N194`) | `Y363` | `Y381` | `R392` | `RKKQ` |
| `P11574` | `VHA-B1` | `ARATH` | `PTHR43389:SF27` | 486 | `SAAGLPHNE` (`H171`/`N172`) | `Y347` | `Y365` | `R376` | `DSTS` |
| `Q5JIR2` | `atpB` | `THEKO` | `PTHR43389:SF4` | 465 | `SGSGLPHNM` (`H160`/`N161`) | `Y324` | `Y342` | `R353` | `KRGE` |

## 4. Subfamily-Specific C-Terminal Class-I PDZ-Binding Motif (`-DTAL`) in Mammalian `SF1`

Inspection of extreme C-terminal tetrapeptides across all 205 leaves shows that the canonical class-I PDZ-binding sequence `-DTAL` (positions `510-513` in full-length 513-aa human `P15313` and mouse `Q91YH6`) occurs in `8/16` (`50.0%`) `PTHR43389:SF1` leaves (conserved across full-length placental mammalian B1 orthologs including human `P15313`, chimpanzee `A0A2J8KUK5`, gorilla `A0A2I2YJ09`, macaque `F6WPC2`, mouse `Q91YH6`, rat `D3ZZS8`, bovine `P31407`, and cat `M3WIV9`, whereas marsupial `MONDO` `F6RLX9` ends in a related `-DSIL` tetrapeptide and non-mammalian `SF1` sequences lack `-DTAL`). Across all 189 non-`SF1` leaves in `PTHR43389`, `-DTAL` occurs in `0/189` (`0.0%`) sequences: vertebrate paralog `ATP6V1B2` (`P21281`, `SF5`) terminates in `-SAKH`, *Drosophila* `Vha55` (`P31409`, `SF4`) in `-DSRH`, *C. elegans* `spe-5` (`Q9N5A0`, `SF2`) in `-RKKQ`, *S. cerevisiae* `VMA2` (`P16140`, `SF4`) in `-ESLI`, and *Arabidopsis* `VHA-B1` (`P11574`, `SF27`) in `-DSTS`.
