# Bioinformatics Survey of `PANTHER:PTHR15117` (*ATAXIN 7 RELATED*)

## 1. Purpose and Non-Circularity Guarantee

This analysis characterizes domain architecture, zinc-coordinating motifs, nucleosome-binding interface residues, and sequence truncations across all members of `PANTHER:PTHR15117` (*ATAXIN 7 RELATED*) to inform family-level node assessments (`PTHR15117-review.yaml`) and member gene reviews.

**Non-circularity**: `analyze.py` reads **only** the release-pinned PANTHER 19.0 SQLite bundle (`.cache/panther_release/PANTHER19.0.sqlite`: phylogenetic tree topology, `.AN.fasta` alignment, full-length leaf sequences, and subfamily assignments) plus raw amino-acid sequences (`.cache/uniprot_seq/{Q9CZ05,Q3T136}.seq`, falling back to the raw `SQ` sequence block of committed `genes/{mouse/Atxn7l1/Atxn7l1,BOVIN/ATXN7L1/ATXN7L1}-uniprot.txt`) for the two short reviewed Swiss-Prot `PTHR15117:SF9` gene models that InterPro's PANTHER HMM assigns to `PTHR15117:SF9` outside the 66-leaf reference tree (`mouse/Atxn7l1` `UniProtKB:Q9CZ05`, 146 aa; `BOVIN/ATXN7L1` `UniProtKB:Q3T136`, 145 aa). Zero GOA annotations, PAINT rows, or UniProt functional/feature/GO annotations are read.

Reproduce deterministically from the repository root:

```bash
uv run python interpro/panther/PTHR15117/PTHR15117-bioinformatics/analyze.py
```

---

## 2. Phylogenetic Structure (`PANTHER 19.0`, 66 Tree Leaves + 2 Out-of-Tree Short Swiss-Prot `SF9` Gene Models)

The PANTHER 19.0 tree for `PTHR15117` comprises **66 leaves across 27 species** rooted at speciation node `PANTHER:PTN001031559` (*Eumetazoa*). Basal chordate/vertebrate duplication node `PANTHER:PTN000387799` (`AN4`, 2R whole-genome duplication prior to *Euteleostomi*, 59 leaves) splits the vertebrate repertoire into three monophyletic Euteleostomi ohnolog subfamilies above a paraphyletic pre-2R invertebrate/cephalochordate grade:

| Subfamily | Official PANTHER Label | Clade Root (`PTN`) | Tree Leaves | Out-of-Tree Swiss-Prot Entries | Taxonomic Span |
|---|---|---|---:|---:|---|
| `PTHR15117:SF2` | `ATAXIN-7` | `PTN002688728` (*Euteleostomi*) | 21 | 0 | Jawed vertebrates (mammals, birds, *Anolis*, *Xenopus*, teleosts, *Lepisosteus*) |
| `PTHR15117:SF5` | `ATAXIN-7-LIKE PROTEIN 2` | `PTN004468563` (*Euteleostomi*) | 19 | 0 | Jawed vertebrates (mammals, birds, *Anolis*, teleosts, *Lepisosteus*; lost in *Xenopus*) |
| `PTHR15117:SF9` | `ATAXIN-7-LIKE PROTEIN 1` | `PTN002688712` (*Euteleostomi*) | 19 | 2 (`Q9CZ05`, `Q3T136`) | Jawed vertebrates (mammals, birds, *Anolis*, *Xenopus*, medaka, *Lepisosteus*; absent in *Danio rerio*) |
| `PTHR15117:SF24` | `SCA7 DOMAIN-CONTAINING PROTEIN` | `PTN001031559` (*Eumetazoa*, paraphyletic) | 7 | 0 | Non-vertebrate eumetazoans (*Nematostella* `A7RK03`, protostomes `A7UUG3`/`E9H9Y6`/`B7PIK1`/`T1F3E4`, *Strongylocentrotus* `A0A7M7RAH3`, *Branchiostoma* `A0A9J7L4H8`) |

 Note that *Drosophila* Ataxin-7 (`CG9866`) and fungal Sgf73 (`UniProtKB:P53165`) are not placed in `PTHR15117` by PANTHER 19.0 due to divergence outside the central `SCA7` finger, and vertebrate/metazoan `ATXN7L3` (`UniProtKB:Q14CW9`, a distinct SAGA DUBm subunit) resides in a separate PANTHER family.

---

## 3. Conserved Modules Anchored on Human `ATXN7` (`UniProtKB:O15265`, 892 aa, SV=1)

Full-length vertebrate `ATXN7` (`O15265`) is a soluble, predominantly intrinsically disordered scaffold (`max_kd19 = 1.289`; 64 of 66 tree leaves have `max_kd19 <= 1.516`, with only two unreviewed TrEMBL models — *Monodelphis* `F6VHU3` carrying a 5' poly-leucine repeat extension and *Anolis* `A0A803SLX8` carrying a short C-terminal hydrophobic exon — exceeding `1.6`) punctuated by three structured zinc-coordinating modules resolved in NMR (`PDB:2KKR`, Bonnet et al. 2010 `PMID:20634802`) and human SAGA cryo-EM (`PDB:7KTR`):

1. **Block I — N-terminal SAGA-DUBm-docking zinc finger (`O15265` `Cys139`–`Tyr166`)**:
   - In human `ATXN7` (`O15265`), residues `(139, 142, 150, 153, 165, 166)` are `C-H-C-C-H-Y` (`Cys139`, `His142`, `Cys150`, `Cys153`, `His165`, `Tyr166`), where `Cys139`/`Cys150`/`Cys153`/`His165` coordinate structural `Zn(2+)` inside the 4-subunit SAGA deubiquitination module (`USP22`–`ATXN7L3`–`ENY2`–`ATXN7`).
   - **Subfamily remodeling**:
     - `SF2` (`ATAXIN-7`, `n=21`): **21/21** retain an intact 4-ligand module (`20/21` `intact_C3H` with `C139-X10-C150-X2-C153-X11-H165`, including `CHCCHY` in mammals/birds/reptiles, `CYCCHY` in *Xenopus*, and `CQCCHY` in teleosts/`Lepisosteus` such as `DANRE` `E7F640` `103,106,114,117,129,130`; plus `1/21` `CHCCHC` in rat TrEMBL `A0A8I5ZME5`).
     - `SF5` (`ATAXIN-7-LIKE PROTEIN 2`, `n=19`): **17/19** carry `CHCCHC` (`intact_CHCC_HC`, e.g. human `Q5T6C5` `72,75,83,86,98,99` and mouse `Q8C8K6` `14,17,25,28,40,41`), `1/19` carries `YHCCHC` (`ORYLA` `H2M3I3`), and `1/19` carries `YQCCHC` (`DANRE` `A0A8M2BK86`).
     - `SF9` (`ATAXIN-7-LIKE PROTEIN 1`, `n=19` tree + `2` short Swiss-Prot): **13/19** tree leaves and **both** out-of-tree short reviewed Swiss-Prot gene models (`mouse/Atxn7l1` `Q9CZ05`, `BOVIN/ATXN7L1` `Q3T136`) substitute `Cys139 -> Tyr` (`Tyr91`) while gaining an adjacent `Cys` at the `Tyr166` equivalent (`Cys118`), yielding a conserved **`YHCCHC`** signature (`His94`, `Cys102`, `Cys105`, `His117`, `Cys118` in `Q9ULK2`, `Q9CZ05`, and `Q3T136`)! Four mammalian Ensembl TrEMBL entries (`H2QV75`, `G3QKA5`, `F1N344`, `F7D4F1`) are 5'-truncated downstream of Block I, `MONDO` `F6VHU3` retains `CHCCHC`, and `ORYLA` `A0A3B3HBE2` has `FLCCHY` (`3/4` ligands).
     - `SF24` (`n=7`): `4/7` retain `intact_C3H` (`A7RK03`, `A0A7M7RAH3`, `A7UUG3`, `E9H9Y6`), `1/7` is N-terminally truncated (`B7PIK1`), and `2/7` diverge at the first ligand (`A0A9J7L4H8` `RECCHI`, `T1F3E4` `YHNESK`).

2. **Block II — Central `SCA7` atypical C3H zinc finger & nucleosome-binding elbow (`O15265` `330–401`, `PDB:2KKR`)**:
   - **C3H zinc tetrad (`Cys347`, `Cys358`, `Cys364`, `His367`) & `Cys347-Gly348-Val349` hook**: Strictly conserved as **`CCCH`** + **`CGV`** in **66/66 (100%)** PANTHER 19.0 tree leaves across `SF2`, `SF5`, `SF9`, and `SF24` (`Leu362` second hydrophobic hook is `L` in `65/66` and conservative `I` in `T1F3E4`), and `Arg373`/`Phe382`/`Asp383` helix-packing triad is `RFD` in `64/66` (`RFN` in `A0A7M7RAH3`, `RLD` in `A7UUG3`).
   - **Incomplete/split out-of-tree Swiss-Prot `SF9` gene models**: Mouse `Q9CZ05` (146 aa, `TRUNCATED_GENE_MODEL`) and bovine `Q3T136` (145 aa, `CONFIRMED` `SPLIT_GENE_MODEL` paired with 730-aa C-terminal `F1N344` carrying `SCA7` and Block III) terminate ~28 residues C-terminal to Block I (`Cys118`), lacking `SCA7` (`----`) and Block III (`-----`) due to incomplete/split database gene models rather than clade-level evolutionary domain loss.
   - **Subfamily divergence at the nucleosome-binding `Gly377-Arg378-Arg379` helical elbow (`PMID:20634802`)**:
     - Bonnet et al. (`PMID:20634802`) demonstrated that `O15265` `Gly377-Arg378-Arg379` in the `α1`–`α2` elbow is required for nucleosome binding (`G377I/R378Y/R379L` abolishes nucleosome binding).
     - `SF2` (`ATAXIN-7`, `n=21`): **21/21** conserve the dibasic elbow (`18/21` `GRR`, including `O15265` `377-379`, `Q8R4I1` `363-365`, `E7F640` `336-338`; `3/21` conservative `GRK` in *Xenopus*).
     - `SF9` (`ATAXIN-7-LIKE PROTEIN 1`, `n=19` tree leaves): **19/19** conserve the dibasic elbow (`18/19` `GRK`, including human `Q9ULK2` `327-329`; `1/19` `GRR` in *Anolis* `A0A803TTA3`).
     - `SF5` (`ATAXIN-7-LIKE PROTEIN 2`, `n=19`): **18/19** have **lost the second basic residue** (`Arg379` equivalent), replacing it with neutral or acidic side chains: **`GRA`** in **14/14** mammals + chicken (`Q5T6C5` `273-275`, `Q8C8K6` `247-249`), **`GRD`** in *Anolis* (`A0A803SLX8`), **`GRS`** in medaka/zebrafish `atxn7l2a` (`H2M3I3`, `A0A8M2BK86`), and **`GRT`** in *Lepisosteus* (`W5N3G8`), with only zebrafish paralog `atxn7l2b` (`A5PMH0`) retaining `GRR`.
     - `SF24` (`n=7`): Mixed (`GRR` in *Nematostella* `A7RK03` and sea urchin `A0A7M7RAH3`, `GRK` in *Ixodes* `B7PIK1`, `GRS` in `A7UUG3`/`E9H9Y6`/`T1F3E4`, and `QRR` in *Branchiostoma* `A0A9J7L4H8`).

3. **Block III — C-terminal SAGA-core-anchoring zinc module (`O15265` `Cys509`, `His510`, `Cys522`, `Cys545`, `His554`, `PDB:7KTR`)**:
   - In human SAGA (`PDB:7KTR`), `ATXN7` anchors the DUBm onto the SAGA core TAF/SPT lobe via a second C-terminal zinc finger (`509–557`).
   - **`SF2` (`ATAXIN-7`) exclusively retains intact `CCCH` coordination (`20/21` leaves)**: `Cys509`, `Cys522`, `Cys545`, `His554` (`CHCCH` in `17/21` including `O15265` `509,510,522,545,554`, `Q8R4I1` `488,489,501,524,533`, `E7F640` `467,468,480,503,512`; `CNCCH` in `A0A2I3T8Q1`; `CLCCH` in `A0A6I8PSD9`/`H9G4M2`; single `CHCYH` substitution in *Lepisosteus* `W5MW94`).
   - **Complete loss of `Cys545` in `SF5`, `SF9`, and `SF24` (`0/45` non-`SF2` leaves retain `intact_CCCH`)**:
     - `SF5` (`ATXN7L2`): **15/15** tetrapods substitute `Cys545 -> Ser` (`CHCSH`; `Q5T6C5` `Ser437`, `Q8C8K6` `Ser411`), and **4/4**actinopterygians degrade further (`FSCAH`, `LPCSH`, `WHCSH`, `WSCAH`).
     - `SF9` (`ATXN7L1`): **18/19** tree leaves substitute `Cys545` to a bulky hydrophobic residue (`Phe`, `Leu`, or `Val`: `CQCFH` in human `Q9ULK2` `Phe490`, `CHCFH`, `CHCLH`, `CHCVH`, `CYCFH`, `CFCFH`), and `ORYLA` `A0A3B3HBE2` has `LQCLH`.
     - `SF24`: **7/7** lack canonical Block III coordination (`CPCSQ`, `SPCAQ`, `PSGLN`, `LTCSS`, `CKQQS`, `AKSAT`, `LSCCC`).

4. **N-terminal Polyglutamine Tract (`O15265` `Gln30–Gln39`)**:
   - Expanded/polymorphic homopolymeric polyQ runs (`>=4Q` in residues `1..120`) occur exclusively in vertebrate **`SF2`** (`10Q` at `30–39` in human `O15265`, `8Q` in chimpanzee `A0A2I3T8Q1`, `7Q` in opossum `A0A5F8G5J8` and spotted gar `W5MW94`, `5Q` in mouse `Q8R4I1` `25–29` and zebrafish `E7F640` `13–17`), whereas all `SF5`, `SF9`, and `SF24` proteins carry at most `1Q–2Q` (`<=2Q` across all 47 non-`SF2` proteins).

---

## 4. Curated Target Member Summary Table

| UniProtKB | Gene (`Organism`) | Subfamily | Tree (`PTN`) | Length | PolyQ (`1..120`) | Block I (`O15265` `139,142,150,153,165,166`) | Block II `SCA7` ZnF (`347,358,364,367`) & Elbow (`377–379`) | Block III (`509,510,522,545,554`) |
|---|---|---|---|---:|---|---|---|---|
| `O15265` | `ATXN7` (`HUMAN`) | `PTHR15117:SF2` | `PTN002495513` | 892 | `10Q` (`30–39`) | `CHCCHY` (`139,142,150,153,165,166`) | `CCCH` (`347,358,364,367`), `GRR` (`377–379`) | `CHCCH` (`509,510,522,545,554`) |
| `Q8R4I1` | `Atxn7` (`MOUSE`) | `PTHR15117:SF2` | `PTN000387854` | 867 | `5Q` (`25–29`) | `CHCCHY` (`126,129,137,140,152,153`) | `CCCH` (`333,344,350,353`), `GRR` (`363–365`) | `CHCCH` (`488,489,501,524,533`) |
| `E7F640` | `atxn7` (`DANRE`) | `PTHR15117:SF2` | `PTN001031565` | 866 | `5Q` (`13–17`) | `CQCCHY` (`103,106,114,117,129,130`) | `CCCH` (`306,317,323,326`), `GRR` (`336–338`) | `CHCCH` (`467,468,480,503,512`) |
| `Q5T6C5` | `ATXN7L2` (`HUMAN`) | `PTHR15117:SF5` | `PTN002495511` | 722 | `1Q` (`-`) | `CHCCHC` (`72,75,83,86,98,99`) | `CCCH` (`243,254,260,263`), `GRA` (`273–275`) | `CHCSH` (`401,402,414,437,446`) |
| `Q8C8K6` | `Atxn7l2` (`MOUSE`) | `PTHR15117:SF5` | `PTN000387813` | 696 | `1Q` (`-`) | `CHCCHC` (`14,17,25,28,40,41`) | `CCCH` (`217,228,234,237`), `GRA` (`247–249`) | `CHCSH` (`375,376,388,411,420`) |
| `Q9ULK2` | `ATXN7L1` (`HUMAN`) | `PTHR15117:SF9` | `PTN002495510` | 861 | `2Q` (`23–24`) | `YHCCHC` (`91,94,102,105,117,118`) | `CCCH` (`297,308,314,317`), `GRK` (`327–329`) | `CQCFH` (`454,455,467,490,499`) |
| `Q9CZ05` | `Atxn7l1` (`MOUSE`) | `PTHR15117:SF9` | `out_of_tree` | 146 | `2Q` (`23–24`) | `YHCCHC` (`91,94,102,105,117,118`) | Absent (truncated at aa 146) | Absent (truncated at aa 146) |
| `Q3T136` | `ATXN7L1` (`BOVIN`) | `PTHR15117:SF9` | `out_of_tree` | 145 | `2Q` (`23–24`) | `YHCCHC` (`91,94,102,105,117,118`) | Absent (truncated at aa 145) | Absent (truncated at aa 145) |

---

## 5. Implications for Family-Level Curation (`PTHR15117-review.yaml`)

1. **`PTN001031559` (`GO:0030674` `protein-macromolecule adaptor activity`) requires `NEEDS_PRUNING` (`ADD_IRD` at `PANTHER:PTN004468563` for `PTHR15117:SF5`)**:
   - PAINT placed `GO:0030674` at the Eumetazoa family root (`PTN001031559`) from human `ATXN7` (`UniProtKB:O15265`). Because SAGA DUBm-to-core bridging is ancestral across Opisthokonta/Eumetazoa — established experimentally in budding yeast `Sgf73` (`UniProtKB:P53165`, which tethers the Ubp8–Sgf11–Sus1 DUBm to the SAGA core without an alignable 4-ligand `CCCH` Block III) and *Drosophila* `Ataxin-7` (`CG9866`, `PMID:24493646`, `PMID:30445451`) — pre-2R non-vertebrate eumetazoan `Ataxin-7` orthologs in `PTHR15117:SF24` (`7` leaves) represent the ancestral single-copy lineage and retain the root IBD alongside vertebrate `PTHR15117:SF2` (`PTN002688728`, `21` leaves, which additionally stabilizes SAGA core anchoring via an intact Block III `CCCH` fold in `20/21` leaves). Following the vertebrate 2R whole-genome duplication (`PTN000387799`), paralog clade `PTHR15117:SF5` (`PTN004468563`, `ATXN7L2`) lost both the `REQUIRED` `SCA7` `Arg379` nucleosome-binding elbow residue (`18/19` leaves) and Block III `Cys545` (`19/19` leaves) and has zero SAGA or DUBm association, warranting `ADD_IRD` pruning at `PANTHER:PTN004468563`. By contrast, `PTHR15117:SF9` (`PTN002688712`, `ATXN7L1`) retains an intact shifted `HCCH` Block I (`intact_shifted_HCCH`, `YHCCHC`), conserves the canonical `CCCH` + `GRK`/`GRR` `SCA7` module across all `19/19` tree leaves, and binds `USP22` across 10 human interactome experiments while losing only `CONTRIBUTES`-grade Block III `Cys545` (and out-of-tree short entries `Q9CZ05`/`Q3T136` are database gene-model artifacts rather than clade divergence), so `SF9` SAGA-core tethering remains an open experimental question rather than a demonstrated loss and is not pruned with `ADD_IRD`.
2. **All four `PTN002688728` (`PTHR15117:SF2` *Euteleostomi*) IBDs (`GO:0005634` `nucleus`, `GO:0005737` `cytoplasm`, `GO:0045944` `positive regulation of transcription by RNA polymerase II`, `GO:0000226` `microtubule cytoskeleton organization`) are `SOUND`**:
   - Vertebrate `SF2` (`ATXN7`) is architecturally and functionally cohesive across all 21 leaves (`21/21` intact Block I DUBm ZnF, `21/21` intact `SCA7` `CCCH` + `GRR`/`GRK` nucleosome-binding elbow, `20/21` intact Block III `CCCH`), with nuclear SAGA transcriptional coactivation conserved from mammals (`O15265`, `Q8R4I1`) to zebrafish (`E7F640`, rescued by human `ATXN7` mRNA in `PMID:23226359`).
