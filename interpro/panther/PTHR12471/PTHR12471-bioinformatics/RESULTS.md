# PANTHER:PTHR12471 Bioinformatics Analysis (`VACUOLAR ATP SYNTHASE SUBUNIT S1`)

## 1. Scope & Non-Circular Methodology

`analyze.py` evaluates all **65 leaf proteins** in the PANTHER 19.0 phylogenetic tree of `PTHR12471` (`.cache/panther_release/PANTHER19.0.sqlite`, root `PTN007576952` at `Unikonts`, 33 species) plus the human 224-aa Swiss-Prot entry `UniProtKB:Q52LC2` (`ATP6AP1L`), which receives `PTHR12471:SF3` via HMM scoring in InterPro/UniProt (`PTHR12471-entries.csv`) but is absent from the 65-leaf PANTHER 19.0 tree (**66 proteins total** in `survey.tsv`). Note that `.cache/panther/panther-members-19.0.tsv` lists 29 accessions for `PTHR12471`, of which 26 are distinct UniProtKB entries and 3 (`A6ZKI4`, `Q8NBT4`, `Q9H0C7`) are secondary accessions merged into human `ATP6AP1` (`Q15904`).

All structural and motif features in `survey.tsv` are computed directly from raw amino-acid sequences and the PANTHER 19.0 alignment without reading UniProt feature tables, GO annotations, or subfamily descriptions:
- **N-terminal signal peptide (`sp_kd15`, `has_signal_peptide`)**: maximum 15-residue Kyte–Doolittle hydropathy score across residues 1–48 (threshold `>= 1.6`).
- **Prodomain length (`upstream_n_len`) & furin/proprotein convertase cleavage motif (`furin_motif`)**: sequence length upstream of the conserved luminal β-prism core (`Cys371_equiv - 140`) and regex scan (`R.[KR]R|RVAR|RLAR|RTAR|RAAR`) across the prodomain–luminal junction.
- **Conserved luminal β-prism & V0 c-ring transmembrane anchor residues**: exact 1-based sequence coordinates embedded from PANTHER MSA columns anchored on human `ATP6AP1` (`UniProtKB:Q15904`, `AN59`): `Arg231` (furin P1 cleavage residue), `Tyr313` and `Glu346` (`ATP6AP1`-CDG luminal β-prism disease positions), `Cys371` and `Cys418` (luminal β-prism disulfide bridge in `PDB:6WM2`), `Met428` (`ATP6AP1`-CDG TM residue), and `Gly429` (c-ring-embedded TM packing glycine).
- **C-terminal `VAS1/VOA1_TM` helix (`tm_kd19`, `tm_span`) & cytosolic tail (`ctail_len`, `ctail_seq`)**: maximum 19-residue Kyte–Doolittle hydropathy window downstream of `Cys418` (or within the C-terminal 110 aa for basal amoebozoan leaves).

---

## 2. Subfamily Architecture & Clade Summary (`survey.tsv`)

| Subfamily | Clade Root (`PANTHER 19.0`) | Taxonomic Scope | Proteins (`survey.tsv`) | Length Range (aa) | Signal Peptide (`KD15 >= 1.6`) | Junction Furin Motif | Disulfide `Cys371`–`Cys418` | V0 TM `Gly429` & TM Helix | Cytosolic Tail Length (aa) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `PTHR12471:SF2` | `PTN002647443` (`AN38`, Euteleostomi) | Jawed vertebrate canonical `ATP6AP1`/`Ac45` (absent in birds) | 24 | 282–491 (canonical 446–491) | 20/24 | 10/24 (`RVAR` conserved in eutherians) | 24/24, 24/24 | 24/24 `Gly`, 24/24 TM | 18–30 (mammals: 22 aa) |
| `PTHR12471:SF6` | `PTN000279798` (`AN40`, Tetrapoda) | Non-placental tetrapod `Ac45LP` (monotreme, sauropsids, amphibians) | 6 | 344–455 (full-length 431–455) | 5/6 | 0/6 (`NONE`) | 6/6, 4/6* | 4/6* `Gly`, 4/6* TM | 22–26 (in 4 complete models) |
| `PTHR12471:SF3` | `PTN002647436` (`AN7`, Euteleostomi) | Jawed vertebrate `ATP6AP1L`/`Ac45RP` (+ human `Q52LC2`) | 17 (16 tree + `Q52LC2`) | 313–500 (tree); **224 (`Q52LC2`)** | 12/16 tree; **0/1 `Q52LC2` (`0.37`)** | 1/17 (`NONE` in all mammals) | 17/17, 17/17 | 17/17 `Gly`, 17/17 TM | 57–58 (mammals/bird), 65–67 (frogs), 34–35 (fishes) |
| `PTHR12471:SF4` | `PTN008538824` (`AN110`, Endopterygota) | Holometabolous insect neuronal `VhaAC45RP` (`CG31030`) | 3 | 355–423 | 3/3 | 1/3 (`NONE` in *Drosophila* `Q0KHY8`) | 3/3, 3/3 | 3/3 `Gly`, 3/3 TM | 6–23 |
| `PTHR12471:SF7` | `PTN007576952` (`AN0`, Unikonts) | Paraphyletic basal/invertebrate canonical `Ac45`/`VhaAC45`/`vha-19`, fly `CG5421`, & *Dictyostelium* | 16 | 281–768 (canonical metazoan 379–480; *Dictyostelium* 281–295) | 15/16 | 5/16 (`RTRR` in `Q7JR49`; `NONE` in `Q9TYW1`) | 14/14 metazoans (0/2 *Dictyostelium*†) | 12/14 metazoans `Gly`, 16/16 TM | 17–27 (*Dictyostelium*: 17 aa with `KSKVL`/`KQKLL`) |

*\*Two `SF6` TrEMBL models (`A0A6I8N6B7` platypus, 344 aa; `G1KFF3` green anole, 399 aa) are C-terminally incomplete genome predictions truncated upstream of `Cys418` and the TM helix.*
*†In the two amoebozoan `SF7` leaves (`Q557I5` 295 aa, `F0ZY16` 281 aa), PANTHER 19.0 leaves the C-terminal ~125 residues unaligned; full-sequence hydropathy recovers their conserved C-terminal `VAS1/VOA1_TM` helix (`260–278` in `Q557I5`, `KD19 = 2.65`) followed by a yeast-`Voa1`-like C-terminal ER retrieval dilysine motif (`KSKVL` / `KQKLL`), whereas the luminal `Cys371`–`Cys418` disulfide pair is a metazoan (Eumetazoan) synapomorphy (61/61 complete metazoan tree leaves).*

---

## 3. Key Comparative Findings Across the Six Target Genes & Paralogs

| Gene / Paralog | UniProtKB | Subfamily | Length (aa) | Signal Peptide (`sp_kd15`) | Furin Site (`Q15904 R231` equiv) | CDG `Y313` / `E346` equiv | Luminal Disulfide (`C371`–`C418` equiv) | V0 TM `M428` / `G429` & Span | C-Tail (len, C-term) |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- | :--- |
| Human `ATP6AP1` | `Q15904` | `SF2` | 470 | `YES` (`2.03`) | `RVAR(228-231)` (`R231`) | `Y313` / `E346` | `C371`–`C418` | `M428` / `G429` (`430-448`) | 22 aa (`HKGPTISLTQIV`) |
| Mouse `Atp6ap1` | `Q9R1Q9` | `SF2` | 463 | `YES` (`2.32`) | `RVAR(222-225)` (`R225`) | `Y307` / `E340` | `C365`–`C411` | `M421` / `G422` (`423-441`) | 22 aa (`HKGPTITLTQIV`) |
| *X. laevis* `Ac45LP` | `Q5XH19` | `SF6` | 431 | `NO`* (`0.29`; `D2WPH1` `2.46`) | `NONE` (`Q186`) | `Y268` / `Q303` | `C331`–`C379` | `M389` / `G390` (`391-409`) | 22 aa (`PKGQPLSVPQTE`) |
| Mouse `Atp6ap1l` (`Ac45RP`) | `D3Z5W0` | `SF3` | 336 | `YES` (`2.45`) | `NONE` (`T67`) | `F144` / `E177` | `C203`–`C253` | `I263` / `G264` (`261-279`) | 57 aa (`ELRNQQICKIYI`) |
| Human `ATP6AP1L` (`ATP6AP1LP`) | `Q52LC2` | `SF3` (HMM) | **224** | **`NO` (`0.37`)** | **`NONE` (`-`, deleted)** | **`-` / `E65`** | **`C91`–`C141`** | **`I151` / `G152` (`149-167`)** | 57 aa (`KLRSQQISKIYV`) |
| *Drosophila* `VhaAC45` | `Q7JR49` | `SF7` | 379 | `YES` (`2.05`) | `RTRR(182-185)` (`R181`) | `M235` / `V261` | `C282`–`C326` | `M336` / `G337` (`334-352`) | 27 aa (`KGKTITINAAAE`) |
| *Drosophila* `VhaAC45RP` | `Q0KHY8` | `SF4` | 423 | `YES` (`2.77`) | `NONE` (`A155`) | `F234` / `E260` | `C290`–`C332` | `A342` / `G343` (`399-417`†) | 6 aa (isoform B C-tail) |
| *C. elegans* `vha-19` | `Q9TYW1` | `SF7` | 451 | `YES` (`2.02`) | `NONE` (`T162`) | `I259` / `A311` | `C349`–`C399` | `M409` / `G410` (`410-428`) | 23 aa (`PKQRQIVINVRE`) |
| *Dictyostelium* `DDB_G0273483` | `Q557I5` | `SF7` | 295 | `YES` (`2.89`) | `NONE` (`-`) | `-` / `-` | `-` / `-` | `-` / `-` (`260-278`) | 17 aa (`PDRYEAPKSKVL`) |

1. **Universal V0 Transmembrane Anchor & Eumetazoan Luminal Disulfide Core**:
   - Every complete family member across `SF2`, `SF3`, `SF4`, `SF6`, and `SF7` retains the single C-terminal `VAS1/VOA1_TM` transmembrane α-helix (`KD19 = 1.88–3.13`), which in mammalian cryo-EM structures (`PDB:6WM2`, `PMID:33065002`; `PDB:6VQ6`, `PMID:32165585`) inserts into the central lumen of the V0 proteolipid c-ring alongside `ATP6AP2` and ordered phospholipids.
   - All 61 complete metazoan tree leaves (100% across `SF2`, `SF3`, `SF4`, complete `SF6`, and metazoan `SF7`) strictly conserve the luminal β-prism disulfide pair (`Cys371`–`Cys418` in `Q15904`; `Cys203`–`Cys253` in mouse `Atp6ap1l` `D3Z5W0`; `Cys282`–`Cys326` in fly `VhaAC45` `Q7JR49`; `Cys349`–`Cys399` in worm `vha-19` `Q9TYW1`), and 59/61 conserve the c-ring TM packing glycine (`Gly429` in `Q15904`; `Gly264` in `D3Z5W0`).
2. **Independent Loss of Prodomain Cleavage in Tissue-Specific Vertebrate (`SF3`, `SF6`) and Insect (`SF4`) Paralogs**:
   - Jawed-vertebrate `PTHR12471` split at an early Euteleostome duplication (`PTN000279799`, `AN6`) into canonical `SF2`+`SF6` (`PTN002647443`) and brain-specific `SF3` (`ATP6AP1L`/`Ac45RP`, `PTN002647436`). Canonical eutherian `SF2` orthologs conserve the furin `RVAR` cleavage motif (`Arg228`–`Arg231` in `Q15904`; `Arg222`–`Arg225` in `Q9R1Q9`), whereas both tetrapod `SF6` (`Ac45LP`, 0/6 furin motifs) and mammalian `SF3` (`Ac45RP`, 0/9 furin motifs, shortened ~63–108 aa N-terminal region upstream of the β-prism core, and an extended conserved 57-aa cytoplasmic tail ending in `-QQICKIYI/V`) function without furin cleavage — matching experimental findings for *Xenopus* `Ac45LP` (`PMID:19946730`) and mouse neuronal V0-interacting `Ac45RP` (`PMID:33933532`). Independently within insects (`PTN000279856`), neuron-specific `SF4` (`VhaAC45RP`/`Q0KHY8`) also lost the canonical `RTRR(182-185)` furin motif retained by ubiquitous *Drosophila* `VhaAC45` (`Q7JR49`) while retaining V-ATPase V0/ATP6AP2 association (`PMID:34620624`).
3. **Catarrhine Primate Unitary Pseudogenization of `ATP6AP1L` & Truncation of Human `UniProtKB:Q52LC2`**:
   - Notably, **zero primate species** (`HUMAN`, `PANTR`, `GORGO`, `MACMU`) possess an `SF3` leaf in the PANTHER 19.0 phylogenetic tree (`PTN002647436` contains 9 non-primate mammals — mouse, rat, cow, pig, horse, cat, dog, opossum, platypus — plus chicken, frogs, and teleosts).
   - In humans, official first-party records cached in `genes/human/ATP6AP1L/ATP6AP1L-hgnc.json` (`HGNC:28091`, approved symbol `ATP6AP1L`, alias `ATP6AP1LP`, `5q14.2`, `ENSG00000205464`, `RefSeq:NR_169868`, `"locus_type": "pseudogene"`, `"gene_group": ["Unitary pseudogenes"]`) and `genes/human/ATP6AP1L/ATP6AP1L-ncbi-gene.json` (`Gene ID 92270`, `"type": "PSEUDO"`, `"description": "ATPase H+ transporting accessory protein 1 like (pseudogene)"`) classify human `ATP6AP1L` as a **transcribed unitary pseudogene**.
   - Compared with intact 336-aa mouse `Atp6ap1l` (`D3Z5W0`), the stale 224-aa Swiss-Prot entry `Q52LC2` initiates at an internal methionine corresponding to `Met113` of `D3Z5W0`, deleting the entire N-terminal ER signal peptide (`sp_kd15 = 0.37` vs `2.45` in `D3Z5W0`) and the N-terminal beta-strands of the luminal beta-prism domain (`Tyr313` equivalent deleted) while retaining downstream C-terminal exon coordinates (`Cys91`-`Cys141`, `Gly152`). Without an ER signal peptide, a hypothetical 224-aa translation product could not enter the secretory lumen to fold its luminal beta-prism disulfide (Cys91-Cys141) or assemble into luminal/membrane V0 complexes.
