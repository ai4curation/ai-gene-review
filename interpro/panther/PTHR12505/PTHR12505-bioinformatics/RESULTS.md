# `PTHR12505` Bioinformatics Analysis: BAH and Tandem Tudor Chromatin Reader Architecture

## 1. Scope, Inputs, and Non-Circularity

This analysis evaluates domain architecture, evolutionary clade structure, and active-site residue conservation across `PTHR12505` (`PHD FINGER TRANSCRIPTION FACTOR`) using exclusively `.cache/panther_release/PANTHER19.0.sqlite` (phylogenetic tree, subfamily assignments, 2794-column HMM alignment, and release-pinned full-length sequences) and `.cache/uniprot_seq/` (live UniProtKB sequences and sequence versions). No GO annotations, GOA tables, PAINT propagation files, or review documents were read.

The PANTHER 19.0 tree for `PTHR12505` is rooted at `AN0` (`PANTHER:PTN000281799`, `SPECIATION`, taxon `Bilateria`) and contains 46 leaf proteins across 25 bilaterian species partitioned into 4 subfamilies. Cross-checking the 46 PANTHER 19.0 leaf accessions against current UniProtKB shows 41/46 (89.1%) active entries with identical sequences, 1/46 (2.2%) active entry with an updated sequence length (`BOVIN:F1MM81` (2634 aa in PANTHER 19.0 vs 2640 aa at sv 4)), and 4/46 (8.7%) entries now merged or retired in live UniProtKB (`FELCA:A0A5F5XKH9` in `PTHR12505:SF22`, `DANRE:A0A8M3B8L2` in `PTHR12505:SF25`, `DANRE:U3JAH0` in `PTHR12505:SF22`, `FELCA:A0A5F5Y4S0` in `PTHR12505:SF21`).

## 2. Subfamily Phylogeny and Verification of the Legacy Family Name

Although PANTHER labels `PTHR12505` `PHD FINGER TRANSCRIPTION FACTOR`, sequence scanning across all 46 release-pinned full-length proteins finds 0/46 (0.0%) matches to a canonical `C4HC3` PHD-finger motif (`C-x(1,2)-C-x(8,25)-C-x(2,4)-C-x(4,5)-H-x(2)-C-x(10,25)-C-x(2)-C`) and 0/46 (0.0%) matches to a relaxed `C4HC3`/`C3HC4` zinc-coordinating motif. Instead, alignment occupancy across the three globular regions mapped from human `TNRC18` (`UniProtKB:O15417`) shows conserved family-wide retention of an N-terminal/central SH3-like beta-barrel module (70 match columns; >=70% occupancy in 45/46, 97.8%), a central tandem Tudor domain (`TTD`, 135 match columns; >=70% occupancy in 46/46, 100.0%), and a C-terminal bromo-adjacent homology (`BAH`) domain (159 match columns; >=70% occupancy in 45/46, 97.8%).

| Subfamily | Official PANTHER Name | Clade Root (`AN` / `PTN`) | Leaves | Length Range (aa) | Intact `[YF]/W/Y/E` BAH Cage | Intact `W/Y/F/D/D` TTD Cage | BAH Inter-Strand Segment (aa) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `PTHR12505:SF21` | `TRINUCLEOTIDE REPEAT-CONTAINING GENE 18 PROTEIN` | `AN45` (`PANTHER:PTN002648160`, `Euteleostomi`) | 20 | 2783-3053 | 20/20 (100.0%) | 20/20 (100.0%) | 43-44 |
| `PTHR12505:SF22` | `BAH AND COILED-COIL DOMAIN-CONTAINING PROTEIN 1` | `AN4` (`PANTHER:PTN002648150`, `Euteleostomi`) | 19 | 2356-2698 | 19/19 (100.0%) | 18/19 (94.7%) | 18 |
| `PTHR12505:SF24` | `PROTEIN WINGED EYE` | `AN0` (`PANTHER:PTN000281799`, `Bilateria`) | 5 | 1508-3112 | 5/5 (100.0%) | 5/5 (100.0%) | 17-18 |
| `PTHR12505:SF25` | `BAH AND COILED-COIL DOMAIN-CONTAINING PROTEIN 1-LIKE ISOFORM X1` | `AN38` (`PANTHER:PTN007577956`, `Teleostei`) | 2 | 2774-2786 | 1/2 (50.0%) | 2/2 (100.0%) | 17-18 |

Phylogenetically, `PTHR12505:SF24` (`PROTEIN WINGED EYE`, 5 protostome and non-vertebrate deuterostome leaves) forms a basal bilaterian grade whose minimal spanning ancestor is the family root `PANTHER:PTN000281799`, whereas vertebrate duplication separates `PTHR12505:SF21` (`TNRC18`, 20 gnathostome leaves) from `PTHR12505:SF22` (`BAHCC1`, 19 gnathostome leaves) plus a teleost-specific sister duplicate `PTHR12505:SF25` (2 leaves).

## 3. C-Terminal BAH Methyl-Lysine Cage and Subfamily Divergence

### 3.1 Conservation of the Aromatic/Acidic Methyl-Lysine Cage

Anchored on human `BAHCC1` (`UniProtKB:Q9P281`, sv 4: `Y2533,W2554,Y2556,E2560`) and human `TNRC18` (`UniProtKB:O15417`, sv 3: `Y2837,W2858,Y2860,E2864`), the four methyl-lysine cage positions map to 0-based MSA columns `2687, 2708, 2710, 2714`. Across the family, 45/46 (97.8%) leaves retain an intact aromatic/acidic `[YF]/W/Y/E` cage: 42/46 (91.3%) carry strict `Y/W/Y/E`, and 3/46 (6.5%) teleost orthologs carry a conservative `Y->F` substitution at the first aromatic wall (`DANRE:U3JAH0` `F2581,W2602,Y2604,E2608` in `PTHR12505:SF22`, `ORYLA:A0A3B3H9D8` `F2785,W2806,Y2808,E2812` in `PTHR12505:SF21`, `DANRE:X1WHA2` `F2805,W2826,Y2828,E2832` in `PTHR12505:SF21`). Only 1/46 (2.2%) leaf lacks an aromatic residue at the first cage position (`DANRE:A0A8M3B8L2` `L2667,W2688,Y2690,E2694` in `PTHR12505:SF25`).

### 3.2 Subfamily Architecture Distinguishing `SF21` (`TNRC18`) from `SF22` (`BAHCC1`) and `SF24` (`wge`)

Both H3K9me3 (`T6-A7-R8-K9me3-S10`) and H3K27me3 (`A24-A25-R26-K27me3-S28-A29-P30`) share a central `A-R-Kme3-S` cassette. Mapping the eight aligned H3-contacting pocket positions anchored on `UniProtKB:O15417` (`L2828,A2830,H2908,D2910,N2912,T2916,P2953,T2954`, MSA columns `2678, 2680, 2733, 2735, 2737, 2741, 2778, 2779`; corresponding to `L2524,A2526,H2579,D2581,N2583,T2587,P2624,T2625` in `UniProtKB:Q9P281` and `L2528,A2530,H2583,D2585,N2587,T2591,P2628,T2629` in `UniProtKB:Q3UHR0`) shows that `L/A/H/D/N/T/P/T` is conserved in 20/20 (100.0%) `SF21` leaves and 15/19 (78.9%) `SF22` leaves. By contrast, basal `PTHR12505:SF24` diverges at the `-3` pocket column (`2680`): 5/5 (100.0%) `SF24` leaves carry Thr rather than Ala (including *Drosophila* `wge` `UniProtKB:Q3LHL9` `T1523`).

Within gnathostomes, `SF21` (`TNRC18`) and `SF22` (`BAHCC1`) are cleanly separated inside the BAH domain by two conserved structural features:
1. **Clade-diagnostic inter-strand segment between the cage glutamate and the `ARKS`-binding histidine** (MSA columns `2714` to `2733`): 20/20 (100.0%) `SF21` orthologs carry an extended 43-44 aa segment (`E2864` to `H2908` = 43 intervening residues in `UniProtKB:O15417`), whereas 26/26 (100.0%) non-`SF21` family members (`SF22`, `SF24`, and `SF25`) carry a compact 17-18 aa segment (`E2560` to `H2579` = 18 intervening residues in `UniProtKB:Q9P281`; `E1557` to `H1575` = 17 intervening residues in `UniProtKB:Q3LHL9`).
2. **Strictly disjoint subfamily-specific BAH match columns**: 11 well-aligned BAH match columns have non-overlapping amino acid sets between `SF21` and `SF22` (col `2641`: `O15417:F2791` `SF21=F` vs `Q9P281:S2487` `SF22=L/S`; col `2669`: `O15417:I2819` `SF21=I` vs `Q9P281:L2515` `SF22=L/V`; col `2716`: `O15417:S2866` `SF21=N/S` vs `Q9P281:K2562` `SF22=K/R`; col `2717`: `O15417:P2867` `SF21=P` vs `Q9P281:L2563` `SF22=L`; col `2721`: `O15417:F2871` `SF21=F/L` vs `Q9P281:Q2567` `SF22=H/Q`; col `2747`: `O15417:L2922` `SF21=L` vs `Q9P281:Q2593` `SF22=Q`; col `2751`: `O15417:L2926` `SF21=L/V` vs `Q9P281:R2597` `SF22=K/R`; col `2782`: `O15417:M2957` `SF21=M` vs `Q9P281:R2628` `SF22=Q/R`). Together with the 25-27-residue `SF21` inter-strand insertion, this divergence in local BAH architecture is consistent with differential flanking-sequence readout of H3K9me3 (`H3T6`) by `SF21` versus H3K27me3 (`H3A24`/`H3P30`) by `SF22`, and cautions against propagating specific H3-tail methyl-lysine reader terms across subfamilies.

## 4. Central Tandem Tudor Domain (`TTD`) H4K20me1 Cage Conservation

Anchored on mouse `Bahcc1` (`UniProtKB:Q3UHR0`, sv 2: `W1990,Y1998,F2020,D2022,D2024`, MSA columns `2149, 2157, 2179, 2181, 2183`; corresponding to `W1985,Y1993,F2016,D2018,D2020` in human `UniProtKB:Q9P281`), the five-residue mono-methyllysine pocket (`W/Y/F/D/D`) is completely conserved in 45/46 (97.8%) leaves across `PTHR12505`: all `SF21`, `SF24`, and `SF25` members retain `W/Y/F/D/D`, and only 1/46 (2.2%) leaf diverges (`ANOCA:G1KQX4` `-,L1793,F1810,D1812,D1814` in `PTHR12505:SF22`). Notably, human `TNRC18` (`UniProtKB:O15417` `W2234,Y2242,F2264,D2266,D2268`), mouse `Tnrc18` (`UniProtKB:Q80WC3` `W2165,Y2173,F2195,D2197,D2199`), zebrafish `tnrc18` (`UniProtKB:X1WHA2` `W2229,Y2237,F2259,D2261,D2263`), and *Drosophila* `wge` (`UniProtKB:Q3LHL9` `W1192,Y1200,F1233,D1235,D1237`) all retain the exact `W/Y/F/D/D` pocket geometry, indicating that the mono-methyllysine-binding TTD pocket is ancestral to bilaterian `PTHR12505`.

## 5. Mammalian `SF21` Specialization of the Sin3-Interacting Motif

Mapping the octapeptide Sin3-PAH-interacting amphipathic helix of human `TNRC18` (`UniProtKB:O15417` `E756-L763` = `ELADLARL`, core hydrophobic residue `L760` at MSA column `815`, full span columns `811, 812, 813, 814, 815, 816, 817, 818`) reveals lineage-restricted specialization within `PTHR12505:SF21`. Among mammalian `SF21` orthologs, 13/13 (100.0%) conserve Leu at column `815` within a `ELADLAR[LI]` consensus (for example mouse `UniProtKB:Q80WC3` `L687` in `ELADLARL`). By contrast, 0/7 (0.0%) non-mammalian `SF21` orthologs carry Leu at this column (substituting Phe or Tyr, such as zebrafish `UniProtKB:X1WHA2` `Y779` in `ELADYTQL`), and 0/19 (0.0%) `SF22` (`BAHCC1`) orthologs carry Leu, with 19/19 (100.0%) carrying Phe (`UniProtKB:Q9P281` `F783`, `UniProtKB:Q3UHR0` `F787`, `UniProtKB:D3ZX10` `F788`).

## 6. Focal Cross-Subfamily Residue Coordinate Table

| Member (`Org:Acc`) | Subfamily | UniProt Status (`sv`) | Length (aa) | BAH Cage (`[YF]/W/Y/E`) | BAH `-3` Pocket | BAH Loop (aa) | TTD Cage (`W/Y/F/D/D`) | Sin3-PAH Site (col `815`) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `HUMAN:O15417` (`HGNC:11962`) | `PTHR12505:SF21` | active (`sv=3`) | 2968 | `Y2837,W2858,Y2860,E2864` | `A2830` | 43 | `W2234,Y2242,F2264,D2266,D2268` | `L760` (`ELADLARL`) |
| `MOUSE:Q80WC3` (`MGI:MGI=3648294`) | `PTHR12505:SF21` | active (`sv=2`) | 2878 | `Y2747,W2768,Y2770,E2774` | `A2740` | 43 | `W2165,Y2173,F2195,D2197,D2199` | `L687` (`ELADLARL`) |
| `DANRE:X1WHA2` (`ZFIN:ZDB-GENE-100326-1`) | `PTHR12505:SF21` | active (`sv=1`) | 2936 | `F2805,W2826,Y2828,E2832` | `A2798` | 43 | `W2229,Y2237,F2259,D2261,D2263` | `Y779` (`ELADYTQL`) |
| `HUMAN:Q9P281` (`HGNC:29279`) | `PTHR12505:SF22` | active (`sv=4`) | 2639 | `Y2533,W2554,Y2556,E2560` | `A2526` | 18 | `W1985,Y1993,F2016,D2018,D2020` | `F783` (`DRVEFARI`) |
| `MOUSE:Q3UHR0` (`MGI:MGI=2679272`) | `PTHR12505:SF22` | active (`sv=2`) | 2643 | `Y2537,W2558,Y2560,E2564` | `A2530` | 18 | `W1990,Y1998,F2020,D2022,D2024` | `F787` (`DLVEFARI`) |
| `RAT:D3ZX10` (`RGD:1306500`) | `PTHR12505:SF22` | active (`sv=4`) | 2651 | `Y2545,W2566,Y2568,E2572` | `A2538` | 18 | `W2000,Y2008,F2030,D2032,D2034` | `F788` (`DLVEFARI`) |
| `DROME:Q3LHL9` (`FlyBase:FBgn0051151`) | `PTHR12505:SF24` | active (`sv=1`) | 1658 | `Y1530,W1551,Y1553,E1557` | `T1523` | 17 | `W1192,Y1200,F1233,D1235,D1237` | `F190` (`DLNCFGRV`) |
| `ORYLA:H2LU24` (`Ensembl:ENSORLG00000007659.2`) | `PTHR12505:SF25` | active (`sv=2`) | 2786 | `Y2740,W2761,Y2763,E2767` | `D2733` | 17 | `W2181,Y2189,F2211,D2213,D2215` | `F962` (`ERVEFARI`) |
| `ANOCA:G1KQX4` (`Ensembl:ENSACAG00000015255.4`) | `PTHR12505:SF22` | active (`sv=2`) | 2356 | `Y2250,W2271,Y2273,E2277` | `A2243` | 18 | `-,L1793,F1810,D1812,D1814` | `F768` (`DLVEFARI`) |
