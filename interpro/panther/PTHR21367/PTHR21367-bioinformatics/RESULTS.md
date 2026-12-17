# Bioinformatics Survey of `PANTHER:PTHR21367` (Eukaryotic Arginyl-tRNA--Protein Transferase `ATE1` and Bacterial Aspartate/Glutamate Leucyltransferase `Bpt`)

## 1. Reproducibility & Data Sources

All counts, sequence coordinates, and multiple-sequence-alignment projections in this survey are generated reproducibly by `survey_pthr21367.py` (emitting `pthr21367_member_survey.tsv`) from pinned local artifacts with zero hardcoded residue coordinate tables:

- `.cache/panther_release/PANTHER19.0.sqlite`: PANTHER 19.0 phylogenetic tree (`121` leaves across `98` species), NHX speciation/duplication/horizontal-transfer events, family alignment (`PTHR21367.AN.fasta`), and leaf full-length sequences.
- `.cache/panther/panther-members-19.0.tsv`: `20` indexed `PTHR21367` members (`19` in `PTHR21367:SF1`, `1` in `PTHR21367:SF4`).
- `.cache/uniprot_seq/*.seq` and `*.sv`: live UniProtKB sequences and sequence versions for all `19` active indexed members (`A0A8M9QKC3` in *Danio rerio* is inactive/deleted in current UniProtKB and analyzed from its PANTHER 19.0 sequence).
- `interpro/panther/PTHR21367/PTHR21367-entries.csv`: `200` reviewed Swiss-Prot members (`9` eukaryotic arginyl-tRNA--protein transferases, `191` bacterial aspartate/glutamate leucyltransferases).
- `interpro/panther/PTHR21367/PTHR21367-paint.tsv` and `PTHR21367-tree-nodes.yaml`: PAINT ancestral assertions and clade summaries.

To regenerate `pthr21367_member_survey.tsv`:

```bash
python interpro/panther/PTHR21367/PTHR21367-bioinformatics/survey_pthr21367.py
```

---

## 2. Phylogenetic Topology & Subfamily Boundary Mismatch

In PANTHER 19.0, `PANTHER:PTHR21367` (*ARGININE-TRNA-PROTEIN TRANSFERASE 1*) comprises `121` tree leaves distributed across two official subfamilies (`PANTHER:PTHR21367:SF1` with `119` leaves and `PANTHER:PTHR21367:SF4` with `2` leaves, both officially named `ARGINYL-TRNA--PROTEIN TRANSFERASE 1`):

1. **Root node `PANTHER:PTN000483049` (`Eubacteria`, speciation, `121` leaves in `98` species)**: Splits basal bacterial `bpt` branches (`7` bacterial leaves: *Leptospira interrogans* `Q8F4R6`, *Rhodopirellula baltica* `Q7UET6`, and a 5-leaf proteobacterial/bacterial clade under horizontal-transfer node `PTN008369429` containing *Pseudomonas aeruginosa* `Q9I0M0`, *Vibrio cholerae* `Q9KRA6`, *Shewanella oneidensis* `Q8EDW7`, *Xanthomonas campestris* `Q8PBH8`, and *Bradyrhizobium diazoefficiens* `Q89K72`) from the monophyletic eukaryotic clade `PANTHER:PTN000482992`.
2. **Eukaryotic ancestor `PANTHER:PTN000482992` (`Eukaryota`, speciation, `114` leaves in `91` species)**: Contains all eukaryotic `ATE1` and `ATE2` orthologs and paralogs across Metazoa (`human` `O95260`, `mouse` `Q9Z2A5`, `DROME` `O96539`, `worm` `P90914`), Fungi (`yeast` `P16639`, `SCHPO` `O14133`), Amoebozoa (`DICDI` `Q55EI0`), and Viridiplantae (`ARATH` `ATE2` `Q9C776` in `SF1` and `ARATH` `ATE1`/`DLS1` `Q9ZT48` in `SF4`).
3. **Subfamily vs. Enzymatic-Function Mismatch**:
   - All `7` bacterial `bpt` tree leaves (and all `191` reviewed bacterial `bpt` proteins in `PTHR21367-entries.csv`) are classified in **`PANTHER:PTHR21367:SF1`** alongside `112` eukaryotic `ATE1`/`ATE2` leaves (`18` of the `19` eukaryotic indexed members).
   - Conversely, `PANTHER:PTHR21367:SF4` contains only `2` Brassicaceae/eudicot `ATE1` leaves (*Arabidopsis thaliana* `ATE1`/`DLS1` `Q9ZT48` and *Capsella rubella*) nested inside land plants under `PTN000482992`.
   - Because all three PAINT `IBD` rows (`GO:0004057`, `GO:0010498`, `GO:0005737`) are placed at the family root `PTN000483049` rather than `PTN000482992`, bacterial `bpt` proteins (`Q9I0M0`) falsely inherit `IBA` annotations for `GO:0004057` (*arginyl-tRNA--protein transferase activity*, EC `2.3.2.8`) and `GO:0010498` (*proteasomal protein catabolic process*), even though `Bpt` is an aspartate/glutamate **leucyltransferase** (EC `2.3.2.29`, `GO:0008914`) operating in the bacterial ClpS-ClpAP Leu/N-degron pathway (`PMID:16492767`).

---

## 3. Domain Architecture & Sequence Length Dichotomy

Across the `200` reviewed Swiss-Prot entries in `PTHR21367-entries.csv`, length and domain architecture cleanly separate the two enzymatic classes:

- **Eukaryotic arginyltransferases (`ATE1`/`ATE2`, `9` reviewed Swiss-Prot entries; `391–632` aa)**: Bi-lobed architecture comprising an N-terminal regulatory `[4Fe-4S]`-binding / tRNA-recognition domain (`ATE_N`, `Pfam:PF04376` / `InterPro:IPR007471`) fused to a split/C-terminal GNAT-fold catalytic core (`ATE_C`, `Pfam:PF04377` / `InterPro:IPR007472`) and C-terminal β-barrel lobe. Metazoan, amoebozoan, and land-plant `ATE1`s carry an extended internal unstructured/α-helical tRNA-acceptor-stem-binding insertion between `ATE_N` helix αC and β3 (`117–219` aa in metazoans/plants vs. `37–42` aa in budding/fission yeasts).
- **Bacterial aspartate/glutamate leucyltransferases (`bpt`, `191` reviewed Swiss-Prot entries; `231–286` aa, e.g. *P. aeruginosa* `Q9I0M0` at `235` aa)**: Compact single-domain FemABX/GNAT-like aminoacyl-transferase lacking both the eukaryotic N-terminal `[4Fe-4S]` `CGYC`/`CC` regulatory module and the eukaryotic inter-domain insertion.

---

## 4. Quantitative Active-Site & `[4Fe-4S]` Cluster Conservation

Using human `ATE1` (`UniProtKB:O95260`, `SV=2`, `518` aa) as the sequence anchor, `survey_pthr21367.py` maps three mechanistically defined residue sets across all `20` indexed members (`19` eukaryotic, `1` bacterial) and all `121` PANTHER 19.0 tree leaves (`114` eukaryotic under `PTN000482992`, `7` bacterial outgroups):

### 4.1 N-Terminal `[4Fe-4S]` Cluster C4 Ligands (`Cys23, Cys26, Cys71, Cys72` in `O95260`)
- **Mechanistic role**: Coordinates an oxygen-sensitive `[4Fe-4S]2+/+` cluster (`[2Fe-2S]2+` upon oxic conversion) in the N-terminal `ATE_N` domain (`Cys20, Cys23, Cys94, Cys95` in *S. cerevisiae* `P16639`, `PMID:36709327`, `PMID:37076488`; `Cys23, Cys26, Cys71, Cys72` in human `O95260` and mouse `Q9Z2A5`, `PMID:27685622`, `PMID:39068213`).
- **Conservation**:
  - **Indexed eukaryotic members (`SF1` + `SF4`)**: **`19/19` (`100%`)** retain all four coordinating cysteines (`4/4` intact `Cys`).
  - **PANTHER 19.0 eukaryotic leaves (`PTN000482992`, `114` leaves)**: `99–107` leaves retain each cysteine; missing calls occur predominantly in N-terminally truncated unreviewed gene models (`7–13` gaps), plus two *Paramecium tetraurelia* paralogs (`A0EF09` `CI/CC`, `A0EF10` `CE/CC`) and one gorilla TrEMBL model (`G3RST8` `CC/CY`).
  - **Bacterial `bpt` leaves (`7` leaves, including `Q9I0M0`)**: **`0/7` (`0%`)** — all four positions are unaligned gaps (`-`) because bacterial `Bpt` lacks the eukaryotic N-terminal `[4Fe-4S]` domain.

### 4.2 Donor Aminoacyl-tRNA Side-Chain Specificity Pocket (`Glu387` in `O95260`)
- **Mechanistic role**: Forms the negatively charged carboxylate pocket in the GNAT catalytic cleft that recognizes the positively charged guanidinium group of donor `L-Arg-tRNA^Arg` (`Glu387` in human `O95260`, `E387A` abolishes RGS4 arginylation/degradation in `PMID:39068213`; `Asp277` in *S. cerevisiae* `P16639`, `PMID:36087779`; `Glu277` in *K. lactis* `Ate1`, where `E277K`/`E277A` abolish or severely impair activity whereas conservative `E277D` preserves full activity, `PMID:35878037`).
- **Conservation & Specificity Switch**:
  - **Indexed eukaryotic members**: **`19/19` (`100%`)** carry an acidic carboxylate (`18 Glu`, `1 Asp` at `Asp277` in *S. cerevisiae* `P16639`).
  - **PANTHER 19.0 eukaryotic leaves covering the column (`111/114` leaves; `3` C-terminally truncated `TOBAC`/`TRIAD` TrEMBL fragments gapped)**: **`111/111` (`100%`)** carry an acidic residue (`110 Glu`, `1 Asp`).
  - **Bacterial `bpt` leaves (`7/7` leaves)**: **`0/7` (`0%`)** carry `Glu` or `Asp`; instead they carry uncharged/non-acidic residues — **`Gln190`** in *P. aeruginosa* `Q9I0M0` and *V. cholerae* `Q9KRA6`, `Gln191` in *S. oneidensis* `Q8EDW7`, `Gln200` in *X. campestris* `Q8PBH8`, `Gln221` in *R. baltica* `Q7UET6`, `His202` in *B. diazoefficiens* `Q89K72`, and `Ser197` in *L. interrogans* `Q8F4R6` — remodeling the pocket to accommodate hydrophobic `L-Leu` rather than cationic `L-Arg` (`PMID:35878037`).

### 4.3 Universal Catalytic Oxyanion-Stabilizing `Tyr`-`Lys` Dyad (`Tyr418, Lys419` in `O95260`)
- **Mechanistic role**: Stabilizes the tetrahedral oxyanion intermediate on the 3'-adenosine aminoacyl ester of donor tRNA during nucleophilic attack by the substrate N-terminal α-NH2 (or midchain carboxylate) (`Tyr303`/`Lys304` in *S. cerevisiae* `P16639` and *K. lactis* `Ate1`, `Y303F` and `K304A` abolish catalysis in `PMID:35878037`; `Lys419` in human `O95260`, `K419A` abolishes RGS4 degradation in `PMID:39068213`).
- **Conservation**:
  - **Indexed members (`20/20`, eukaryotic + bacterial `Q9I0M0`)**: **`20/20` (`100%`)** retain `Tyr` + `Lys` (`Tyr418/Lys419` in `O95260`, `Tyr303/Lys304` in `P16639`, `Tyr216/Lys217` in *P. aeruginosa* `Q9I0M0`).
  - **PANTHER 19.0 leaves covering the motif (`116/121` leaves: `109` eukaryotic + `7` bacterial)**: **`116/116` (`100%`)** retain `Tyr` + `Lys`.

---

## 5. Focal Clade-Spanning Genes & Key Controls

| Accession | Organism | Gene | Subfamily | Clade | SV | Length (aa) | `[4Fe-4S]` C4 Ligands | Donor Pocket | Catalytic `YK` |
|---|---|---|---|---|---:|---:|---|---|---|
| `O95260` | *Homo sapiens* | `ATE1` | `PTHR21367:SF1` | `Eukaryota` (`PTN000482992`) | 2 | 518 | `C23, C26, C71, C72` | `E387` | `Y418, K419` |
| `Q9Z2A5` | *Mus musculus* | `Ate1` | `PTHR21367:SF1` | `Eukaryota` (`PTN000482992`) | 2 | 516 | `C23, C26, C71, C72` | `E385` | `Y416, K417` |
| `O96539` | *Drosophila melanogaster* | `Ate1` | `PTHR21367:SF1` | `Eukaryota` (`PTN000482992`) | 3 | 484 | `C16, C19, C64, C65` | `E350` | `Y381, K382` |
| `P90914` | *Caenorhabditis elegans* | `ate-1` | `PTHR21367:SF1` | `Eukaryota` (`PTN000482992`) | 2 | 485 | `C17, C20, C99, C100` | `E346` | `Y377, K378` |
| `P16639` | *Saccharomyces cerevisiae* | `ATE1` | `PTHR21367:SF1` | `Eukaryota` (`PTN000482992`) | 2 | 503 | `C20, C23, C94, C95` | `D277` | `Y303, K304` |
| `O14133` | *Schizosaccharomyces pombe* | `ate1` | `PTHR21367:SF1` | `Eukaryota` (`PTN000482992`) | 3 | 391 | `C17, C20, C65, C66` | `E232` | `Y258, K259` |
| `Q9C776` | *Arabidopsis thaliana* | `ATE2` | `PTHR21367:SF1` | `Eukaryota` (`PTN000482992`) | 1 | 605 | `C35, C38, C84, C85` | `E425` | `Y456, K457` |
| `Q9ZT48` | *Arabidopsis thaliana* | `ATE1` | `PTHR21367:SF4` | `Eukaryota` (`PTN000482992`) | 2 | 632 | `C31, C34, C80, C81` | `E428` | `Y459, K460` |
| `Q9I0M0` | *Pseudomonas aeruginosa* | `bpt` | `PTHR21367:SF1` | `Bacteria` (outgroup) | 1 | 235 | `- , - , - , -` (`0/4`) | `Q190` | `Y216, K217` |
