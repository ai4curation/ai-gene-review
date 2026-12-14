# PANTHER:PTHR43294 Non-Circular Sequence and Motif Survey

## 1. Scope and Non-Circular Methodology

`PANTHER:PTHR43294` (*SODIUM/POTASSIUM-TRANSPORTING ATPASE SUBUNIT ALPHA*) in PANTHER 19.0 contains **205 phylogenetic tree leaves** across **49 reference-proteome species** and **16 subfamilies**, plus **26 additional Swiss-Prot orthologues** in `PTHR43294-entries.csv` (total **231 protein records** surveyed in `survey.tsv`).

To avoid annotation circularity, `analyze.py` inspects exclusively:
1. Phylogenetic topology, multiple-sequence alignment columns, and full-length ungapped leaf sequences from `PANTHER19.0.sqlite`.
2. Canonical ungapped sequences and sequence versions from UniProtKB (`P05023` v1, `P50993` v1, `P13637` v3, `Q13733` v3, `P20648` v5, `P54707` v3, and all 58 `PTHR43294-entries.csv` entries).

No Gene Ontology annotations (`*-goa.tsv`), PAINT assertions (`PTHR43294-paint.tsv`), or curated review files are read by `analyze.py`. Every motif slice and 1-based Met1-inclusive residue coordinate in `survey.tsv` and this report is extracted directly from ungapped native sequences and verified to contain zero alignment gap characters.

---

## 2. Conserved P-Type ATPase Catalytic Core and Catalytically Degenerate Outliers

Canonical P-type ATPases couple transmembrane ion occlusion and translocation (`E1` <-> `E2`) to reversible autophosphorylation and dephosphorylation across three cytoplasmic domains (A, P, and N):
- **A-domain phosphatase loop (`LTGES`)**: Glu221 in human `ATP1A1` (`UniProtKB:P05023` v1, `218-LTGES-222`) positions the hydrolytic water molecule for `E2P` acyl-phosphate dephosphorylation.
- **P-domain phosphorylation motif (`DKTGTLT`)**: Asp376 in human `ATP1A1` (`376-DKTGTLT-382`) is the invariant catalytic nucleophile transiently phosphorylated by ATP (`4-aspartylphosphate`), assisted by Lys377 and Thr378.
- **N-domain nucleotide-binding pocket (`KGAPE`)**: Lys508 in human `ATP1A1` (`508-KGAPE-512`) stabilizes the adenine ring inside the nucleotide-binding pocket.
- **P-domain Mg2+-coordinating loop (`TGDGVND`)**: Asp717 and Asp721 in human `ATP1A1` (`715-TGDGVND-721`) chelate the catalytic Mg2+ ion required for phosphoryl transfer and hydrolysis.

Across the 205 PANTHER 19.0 tree leaves, **192 leaves retain an intact catalytic core** (`TGES` Glu + `DKTGT` Asp/Lys + `TGDGVND` Asp1/Asp2), whereas **13 leaves are catalytically degenerate** due to active-site substitutions or gene-model deletions:
- ***Drosophila melanogaster* `UniProtKB:A0A0B4LG94` (`AN302`, `PTN002450727`, `PTHR43294:SF13`, 794 aa)**: Lacks the N-terminal A-domain `TGES` loop entirely, substitutes the P-domain phosphorylation motif to `145-DLVGTMT-151` (`Lys377->Leu146`, `Thr378->Val147`, with `Asp145` retained), and mutates the Mg2+-binding motif to `485-IGGTLHD-491` (`Asp717->Gly487`), abolishing catalytic ATPase competence.
- **Nematode divergent `PTHR43294:SF21` clade (`AN150`–`AN155`)**: *Caenorhabditis elegans* `UniProtKB:G5EBE7` (`AN150`, `PTN000643269`, 1121 aa) substitutes `LTGES` to `246-VTGHR-250` (`Glu->His249`) and `TGDGVND` to `814-TGGGVDD-820` (`Asp->Gly816`); *Pristionchus pacificus* `UniProtKB:A0A2A6B9I9` (`AN153`, 1599 aa) mutates both `LTGES` (`781-ITGDM-785`, `Glu->Asp784`) and the phosphorylation nucleophile `DKTGTLT` (`944-EKTGVLT-950`, `Asp->Glu944`).
- **Ciliate *Paramecium tetraurelia* `PTHR43294:SF21` paralogs**: `UniProtKB:A0E3A5` (`AN358`, 1023 aa) and `UniProtKB:A0DWI2` (`AN359`, 917 aa) lack `TGES` and replace `DKTGTLT` with `370-GLNEVIT-376` / `267-GLNEVIT-273` (`Asp->Gly370`/`Gly267`), while `UniProtKB:A0BYB0` (`AN362`, 1127 aa) carries `287-FTGDC-291` (`Glu->Asp290`), `457-NKEAVLV-463` (`Asp->Asn457`), and `756-IGFDTID-762` (`Asp->Phe758`).
- **Truncated / exon-gapped vertebrate, leech, and choanoflagellate models**: *Lepisosteus oculatus* `W5M0Y2` (`AN274`, `SF15`) and *Monosiga brevicollis* `A9V756` (`AN329`, `SF21`) lack the `TGDGVND` segment, and *Helobdella robusta* `T1FQH3` (`AN320`, `SF13`) and `T1EMC5` (`AN325`, `SF13`) lack `DKTGTLT` or `TGES` respectively.

---

## 3. Atomic Mechanism of Na+/K+ vs Gastric H+/K+ vs Non-Gastric H+/K+ Ion Selectivity

Within the metazoan P2C clade (`PTN001944066`, 171 leaves), transmembrane helices TM4, TM5, TM6, and TM8 form the intramembrane cation-binding pocket (`PMID:24089211`, `PMID:36075933`, `PMID:29618813`, `PMID:39596464`). Four acidic ligands are invariant across all six human paralogs (`ATP1A1`, `ATP1A2`, `ATP1A3`, `ATP1A4`, `ATP4A`, `ATP12A`): TM4 Glu (`Glu334` in `P05023`), TM5 Glu (`Glu786` in `P05023`), TM6 second Asp (`Asp815` in `P05023`), and TM8 Asp (`Asp933` in `P05023`). By contrast, **two co-evolving residues in TM5 and TM6 cleanly partition the metazoan P2C clade into three functional transport regimes**:

1. **Electrogenic `3 Na+ : 2 K+` Na+/K+-ATPases (`TM5 Ser/Thr` + `TM6 Asp`, `ELECTROGENIC_NAK_P2C_SER_ASP`)**:
   - Present in **100% of active leaves** of `SF9` (`ATP1A1`, 27/27 `S/D`), `SF6` (`ATP1A2`, 15/15 `S/D`), `SF15` (`ATP1A3`, 20/20 catalytically intact `S/D`), `SF3` (`ATP1A4`, 11/11 `S/D`), `SF8` (6/6 `S/D` or `T/D`), `SF18` (3/3 `S/D`), `SF22` (2/2 `S/D`), `SF24` (2/2 `S/D`), and 26/29 catalytically intact `SF13` invertebrate pumps.
   - In human `ATP1A1` (`P05023` v1), `ATP1A2` (`P50993` v1), `ATP1A3` (`P13637` v3), and `ATP1A4` (`Q13733` v3), uncharged polar **Ser** at TM5 (`Ser782`, `Ser779`, `Ser772`, `Ser788` in `TLTSNIPEI`) pairs with **Asp** at the first acidic position of TM6 (`Asp811`, `Asp808`, `Asp801`, `Asp817` in `CIDLGTD`) and **Asp** at TM8 (`QWAD`). Leaving the TM5 side chain uncharged keeps cation-binding Site III open and accessible, enabling cooperative binding and outward electrogenic extrusion of **three cytoplasmic Na+ ions** in exchange for **two extracellular K+ ions** per ATP hydrolyzed (`EC 7.2.2.13`, `PMID:24089211`, `PMID:36075933`).

2. **Strict Electroneutral Gastric `H+/K+`-ATPases (`TM5 Lys` + `TM6 Glu`, `STRICT_HK_P2C_LYS_GLU`)**:
   - Present in **20/20 leaves of `PTHR43294:SF10`** (vertebrate gastric `ATP4A`, including human `P20648` v5, pig `P19156` v3, rat `P09626` v3, mouse `Q64436` v4, rabbit `P27112` v3, dog `P50996` v3, and *Xenopus* `Q92126` v3) and **2/2 leaves of `PTHR43294:SF23`** (*Xenopus* `F6UAJ5` and `A0A8J0U429`, demonstrating that `SF23` is an amphibian H+/K+-ATPase lineage despite PANTHER's generic `SODIUM_POTASSIUM-TRANSPORTING ATPASE SUBUNIT ALPHA` subfamily label).
   - Human `ATP4A` (`UniProtKB:P20648` v5, 1035 aa) replaces the TM5 serine with positively charged **Lys793** (`790-TLTKNIPEL-798`; mature/pig literature numbering **Lys791** in `P19156`, which has 1034 aa) and simultaneously lengthens the opposing TM6 acidic residue by one methylene group from Asp to **Glu822** (`820-FIELCTD-826`; pig literature numbering **Glu820**), alongside luminal-vestibule **Cys815** (`814-GCITIL-819`; pig/mature literature numbering **Cys813**, the covalent target of omeprazole-class proton pump inhibitors).
   - As established by mutagenesis and the 2.8 Å crystal structures of gastric H+,K+-ATPase (`PMID:15644331`, `PMID:29618813`), positively charged `Lys793` (`Lys791`) occupies cation space in `E2P` and forms a tight intramembrane salt bridge with `Glu822` (`Glu820`). This tethered positive charge physically blocks third-cation (`3 Na+`) occupancy, depresses the `pKa` of `Glu822` so a single hydronium/proton is expelled into a `pH ~1` gastric lumen against a million-fold H+ gradient, and enforces strict electroneutral `H+ : K+` exchange (`EC 7.2.2.19`) without physiological Na+ export.

3. **Apical Non-Gastric `H+/K+`-ATPases with Relaxed Secondary `Na+/K+` Competence (`TM5 Lys` + `TM6 Asp`, `APICAL_HK_P2C_LYS_ASP`)**:
   - Present in **18/18 leaves of `PTHR43294:SF1`** (tetrapod non-gastric `ATP12A` / `ATP1AL1`, including human `P54707` v3, rat `P54708` v1, mouse `Q9Z1W8` v3, rabbit `Q9TV52` v1, guinea pig `Q64392` v1, and cane toad `Q92036` v1).
   - Human `ATP12A` (`UniProtKB:P54707` v3, 1039 aa) shares the H+/K+-defining TM5 **Lys797** (`794-SLTKNIAEL-802`) with gastric `ATP4A`, conferring core electroneutral apical `H+/K+` exchange (`EC 7.2.2.19`) that acidifies airway surface liquid (`pH ~6.5–6.8`) and prostatic luminal fluid (`PMID:16525125`, `PMID:26823428`). However, unlike `ATP4A` (`Glu822`), `ATP12A` retains the shorter **Asp826** side chain (`824-FIDLGTD-830`) found in Na+/K+-ATPases (`CIDLGTD`). Because `Asp826` is one methylene shorter than `Glu822`, the `Lys797–Asp826` interaction is less sterically rigid than `ATP4A` `Lys793–Glu822`, explaining both why `ATP12A` operates against moderate (`pH ~6`) rather than extreme (`pH ~1`) luminal acidity and why `ATP12A` retains experimentally demonstrated secondary, ouabain-sensitive `Na+/K+` transport competence (`EC 7.2.2.13`) in Na+-loaded cells (`PMID:9774385`, `PMID:12055100`).

4. **Basal Non-P2C Cation-Transporting P-Type ATPases (`NON_P2C_BASAL_P_ATPASE`)**:
   - Outside the metazoan P2C duplication (`PTN001944066`), subfamilies `SF5` (4 nematode `catp-2`/`catp-3` leaves, `TM5/TM6_1 = H/D`), `SF7` (2 dictyostelid `ionA` leaves `Q76P11`/`F1A2S2`, `H/D`), `SF20` (3 leaves including apicomplexan *Plasmodium falciparum* Na+-efflux pump `PfATP4` `A0A143ZZK9` `PMID:23414762`, cyanobacterial `pma1` `P37367`, and archaeal `Q8TUP0`, `A/E` or `A/-`), and 21/37 leaves of basal `SF21` (including *Bacillus subtilis* Ca2+-ATPase `yloB` `O34431`, *Synechococcus* Ca2+-ATPase `pacL` `P37278`, *Mycobacterium tuberculosis* `ctpF` `P9WPS9`, and *Toxoplasma gondii* `TgATP4` `B9QMJ0`) conserve the P-type catalytic triad (`TGES`, `DKTGT`, `TGDGVND`) and TM4 `PEG[LV]`, but lack the metazoan P2C beta-subunit-binding ectodomain and the P2C `TLT[SK]NIPE` + `[CF]I[DE]L[GC]TD` + `Q[WI]AD` Na+/K+-exchange scaffold. Consequently, PAINT annotations placed at `PTN000643123` (*Eukaryota*) or `PTN001944065` (*Archaea-Eukaryota*) for metazoan P2C-specific functions (`GO:0005391`, `GO:0036376`, `GO:1990573`, `GO:0006883`, `GO:0030007`) are placed four to five nodes too deep relative to the metazoan P2C ancestor `PTN001944066`.

---

## 4. Exact 1-Based Met1-Inclusive Native Coordinates Across the Six Human Paralogs

All coordinates below are 1-based, Met1-inclusive positions verified directly on canonical UniProtKB sequences in `survey.tsv`:

| Gene | UniProtKB (ver, len) | Subfamily (Node) | A-domain `LTGES` | TM4 `VPEGL` | P-domain `DKTGTLT` | N-domain `KGAPE` | P-domain `TGDGVND` | TM5 Motif (Selectivity, Glu) | TM6 Motif (Site 1, Asp2) | TM8 Motif | Sequence Class |
|------|----------------------|------------------|------------------|-------------|--------------------|------------------|--------------------|------------------------------|--------------------------|-----------|----------------|
| `ATP1A1` | `P05023` (v1, 1023 aa) | `PTHR43294:SF9` (`AN176`) | `218-LTGES-222` (`E221`) | `332-VPEGL-336` (`E334`) | `376-DKTGTLT-382` (`D376`) | `K508` | `715-TGDGVND-721` (`D717`, `D721`) | `779-TLTSNIPEI-787` (`S782`, `E786`) | `809-CIDLGTD-815` (`D811`, `D815`) | `930-QWAD-933` (`D933`) | `ELECTROGENIC_NAK_P2C_SER_ASP` |
| `ATP1A2` | `P50993` (v1, 1020 aa) | `PTHR43294:SF6` (`AN118`) | `216-LTGES-220` (`E219`) | `330-VPEGL-334` (`E332`) | `374-DKTGTLT-380` (`D374`) | `K505` | `712-TGDGVND-718` (`D714`, `D718`) | `776-TLTSNIPEI-784` (`S779`, `E783`) | `806-CIDLGTD-812` (`D808`, `D812`) | `927-QWAD-930` (`D930`) | `ELECTROGENIC_NAK_P2C_SER_ASP` |
| `ATP1A3` | `P13637` (v3, 1013 aa) | `PTHR43294:SF15` (`AN236`) | `208-LTGES-212` (`E211`) | `322-VPEGL-326` (`E324`) | `366-DKTGTLT-372` (`D366`) | `K498` | `705-TGDGVND-711` (`D707`, `D711`) | `769-TLTSNIPEI-777` (`S772`, `E776`) | `799-CIDLGTD-805` (`D801`, `D805`) | `920-QWAD-923` (`D923`) | `ELECTROGENIC_NAK_P2C_SER_ASP` |
| `ATP1A4` | `Q13733` (v3, 1029 aa) | `PTHR43294:SF3` (`AN98`) | `226-LTGES-230` (`E229`) | `340-VPEGL-344` (`E342`) | `384-DKTGTLT-390` (`D384`) | `K515` | `721-TGDGVND-727` (`D723`, `D727`) | `785-TLTSNIPEI-793` (`S788`, `E792`) | `815-CIDLGTD-821` (`D817`, `D821`) | `936-QWAD-939` (`D939`) | `ELECTROGENIC_NAK_P2C_SER_ASP` |
| `ATP4A` | `P20648` (v5, 1035 aa) | `PTHR43294:SF10` (`AN20`) | `229-LTGES-233` (`E232`) | `343-VPEGL-347` (`E345`) | `387-DKTGTLT-393` (`D387`) | `K519` | `726-TGDGVND-732` (`D728`, `D732`) | `790-TLTKNIPEL-798` (`K793`, `E797`) | `820-FIELCTD-826` (`E822`, `D826`) | `941-QIAD-944` (`D944`) | `STRICT_HK_P2C_LYS_GLU` |
| `ATP12A` | `P54707` (v3, 1039 aa) | `PTHR43294:SF1` (`AN59`) | `233-LTGES-237` (`E236`) | `347-VPEGL-351` (`E349`) | `391-DKTGTLT-397` (`D391`) | `K523` | `730-TGDGVND-736` (`D732`, `D736`) | `794-SLTKNIAEL-802` (`K797`, `E801`) | `824-FIDLGTD-830` (`D826`, `D830`) | `945-QIAD-948` (`D948`) | `APICAL_HK_P2C_LYS_ASP` |

### Domain Topology Check for Human `ATP4A` Disease Variant `p.Arg703Cys`
In human `ATP4A` (`UniProtKB:P20648` v5, 1035 aa), residue `Arg703` (`701-ALRTHPEMVFARTSP-715`) resides inside the large cytoplasmic M4–M5 catalytic loop (`UniProt TOPO_DOM 350..783`), 23 residues upstream of `726-TGDGVND-732` in the cytoplasmic P-domain (`PMID:29618813`). Claims in `PMID:25678551` and downstream automated summaries placing `p.Arg703Cys` inside a transmembrane helix contradict the native P2C 10-helix transmembrane topology (`TM4 = 332..349`, `TM5 = 784..803`).
