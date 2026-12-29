# Curation Notes for *Xenopus tropicalis* `spmip1` (`UniProtKB:A0A8J1JAQ5`)

## 1. Identity, Nomenclature, and Amphibian Family Context
- **Gene symbol**: `spmip1` (`Xenbase:XB-GENE-29076870`, `RefSeq:XP_031754947.1` / `XM_031899087.1`; synonym `atp6v1fnb`).
- **UniProtKB**: `A0A8J1JAQ5` (`A0A8J1JAQ5_XENTR`, Unreviewed TrEMBL, PE 4 Predicted, 242 aa, sequence version 1, MW 28,169 Da, theoretical pI 9.86, net charge +11.6 at pH 7.4).
- **PANTHER 19.0**: `PANTHER:PTHR35826:SF2` (*PROTEIN ATP6V1FNB*), leaf `AN12` — non-mammalian tetrapod ortholog of human `SPMIP1` (`A0A1B0GUX0`, 31.6% pairwise identity) and mouse `Spmip1` (`B9EJX3`, 31.4% pairwise identity).
- **Paralog retention in *Xenopus tropicalis***: Like mouse and spotted gar, *X. tropicalis* retains both post-duplication vertebrate clades of `PANTHER:PTHR35826`: `spmip1` (`A0A8J1JAQ5`) in `SF2` on Chromosome 3 and an uncharacterized paralog (`UniProtKB:A0A1B8Y6H2`, 180 aa) in `SF5`.
- **Legacy name caveat**: As in mammals, the RefSeq description `Protein ATP6V1FNB isoform X1` and synonym `atp6v1fnb` derive solely from conserved synteny adjacent to `atp6v1f`; `spmip1` has zero sequence or structural homology to V-type proton ATPase subunits (`Pfam:PF22589` / `InterPro:IPR054323` at residues 128-231 is the sole domain).

## 2. Suspected N-Terminal Start-Site Extension (`reviewed_segment: 60-242`)
- **59-aa upstream N-terminal extension**: Full-length `A0A8J1JAQ5` is predicted at 242 aa (`RefSeq:XP_031754947.1`), carrying a 59-residue N-terminal leader (`1-MKGSSESCTVRWEHCFKCSRASPRLSFNSNIGHLRIKVQIYCPFLQEQRGRNSLGKHSK-59`) upstream of `Met60` (`60-MVREFSLTTQQQEFLKEAYGKEIQAKVNW...-88`).
- **Ortholog comparison**: Congeneric *Xenopus laevis* `SF2` ortholog `UniProtKB:A0A1L8GZM1` is 183 aa initiating directly at `Met1`, and canonical mammalian `SF2` orthologs are 176-177 aa initiating immediately ahead of the conserved N-terminal helix (`1-MSRQL...` in mouse `B9EJX3`). Segment `60-242` (183 aa) of `A0A8J1JAQ5` aligns colinearly from end to end with 183-aa *X. laevis* `A0A1L8GZM1` and 176-177-aa mammalian `SPMIP1`, indicating a suspected upstream start-site prediction artifact (`WRONG_START_SITE`, `reviewed_segment: 60-242`).
- **Conserved `PTHR35826:SF2` sequence modules in `A0A8J1JAQ5` (1-based coordinates)**:
  - **N-terminal aromatic-anchor helix**: `Q71, F73, L74, W88` (`71-QEFLKEAYGKEIQAKVNW-88`, conservative `W->L` at position 74 while retaining `Q71`, `F73`, and `W88`).
  - **C-terminal `Pfam:PF22589` (`128-231`)**: Harbors the conserved SNYG tubulin-heterodimer-binding block `196-TNSTYGW-202` (`T196`, invariant `Y200-G201-W202`) and the distal C-terminal luminal motif `225-FYRKNGIP-232` (`F225-Y226-R227-K228-N229-G230-I231-P232`).

## 3. Literature Search and Comparative Functional Inference
- **Literature status**: Targeted PubMed and PMC searches for `"A0A8J1JAQ5" OR "XP_031754947" OR "XB-GENE-29076870" OR ("Xenopus" AND ("spmip1" OR "atp6v1fnb"))` returned zero experimental publications on *Xenopus* `spmip1`, and `spmip1-goa.tsv` contains zero GOA annotations.
- **Orthology-based `ISS` annotations within `PANTHER:PTHR35826:SF2`**:
  - Consistent with the `SUBFAMILY_ONLY` taxonomic scope of `GO:0008017` (`microtubule binding`), `GO:0160112` (`axonemal B tubule inner sheath`), and `GO:0036126` (`sperm flagellum`) on `PANTHER:PTHR35826:SF2` (`PTN002861343`), `spmip1` is a 1:1 `SF2` clade ortholog of cryo-EM-resolved mouse `Spmip1` (`B9EJX3`, `PDB:9V10`, `PMID:41764189`) and bovine `SPMIP1` (`G3X8G1`, `PDB:8OTZ`, `PMID:37327785`; `PMID:38538594`) conserving all three luminal MIP modules (`Q71/F73/L74/W88`, `196-TNSTYGW-202`, and `225-FYRKNGIP-232`), supporting `NEW` `ISS` annotations for `GO:0008017`, `GO:0160112`, and `GO:0036126` (where clade orthology rather than raw 31.4-31.6% identity distinguishes `SF2` from paralogous `SF5`), while biological process remains `BP_DARK`.
