# PTHR12040 (Histone Chaperone ASF1): domain-architecture, C-terminal tail, and interface-residue survey

Script: `member_survey.py` (this folder); output table: `member_architectures.tsv`.

## Methods and Reproducibility

`member_survey.py` programmatically constructs the 45-accession union of InterPro-matched reviewed entries (`interpro/panther/PTHR12040/PTHR12040-entries.csv`, 37 accessions) and PANTHER 19.0 reference-proteome leaves (`.cache/panther/panther-members-19.0.tsv`, 29 accessions) without hardcoded member tables. For each accession, it reads local `genes/*/*/*-uniprot.txt` records when present and fetches remaining UniProtKB `.txt` flatfiles from `https://rest.uniprot.org/uniprotkb/{acc}.txt` (caching under gitignored `.cache/uniprot_txt/`), extracts sequence version, InterPro domain assignments, transmembrane features, and sequence, and aligns the human ASF1A globular core (`UniProtKB:Q9Y294`, `SV=1`, residues 1-153 ending at conserved `Trp153`) to each target sequence with `Bio.Align.PairwiseAligner` (`BLOSUM62`, `open_gap_score=-10`, `extend_gap_score=-0.5`, `target_end_gap_score=0.0`) to map 12 structural/mutagenesis benchmark positions (`Glu36`, `Asp37`, `Asp54`, `Val62`, `Gly63`, `Pro64`, `Val94`, `Arg108`, `Tyr112`, `Arg145`, `Thr147`, `Trp153`) and compute C-terminal tail length and Asp+Glu fraction downstream of the `Trp153`-equivalent core boundary.

Reproduce from the repository root:

```bash
uv run python interpro/panther/PTHR12040/PTHR12040-bioinformatics/member_survey.py
```

## Question

PANTHER family `PTHR12040` (`ANTI-SILENCING PROTEIN 1`) spans six subfamilies across fungi, amoebozoa, invertebrates, vertebrates, and land plants (`SF0`, `SF8`, `SF18`, `SF22`, `SF26`, `SF32`), and PAINT ancestral node `PTN000247832` (`NCBITaxon:2759`, `Eukaryota`) propagates four core annotations family-wide: `GO:0000785` (`chromatin`), `GO:0005634` (`nucleus`), `GO:0042393` (`histone binding`), and `GO:0006335` (`DNA replication-dependent chromatin assembly`). This survey tests across all 45 union accessions:

1. Whether every member retains the immunoglobulin-like beta-sandwich ASF1 histone-chaperone fold (`IPR006818` / `IPR036747`) and lacks spurious transmembrane or non-chaperone domain fusions;
2. How strictly the H3-H4 dimer-binding concave-sheet residues (`Asp54`, `Val94`, `Arg108`, `Tyr112`, `Arg145`, `Thr147` in `Q9Y294` / `P32447`; `PMID:15840725`, `PMID:17081973`) and the B-domain co-chaperone docking cleft (`Glu36`/`Asp37` and `Val62`-`Gly63`-`Pro64`; `PMID:15621527`, `PMID:16980972`, `PMID:22407294`) are conserved;
3. How C-terminal tail length and acidity partition across fungal/nematode `SF0`, vertebrate `SF8` (`ASF1A`) vs `SF22` (`ASF1B`), and plant `SF18`/`SF26`/`SF32`.

## Summary of Findings (`member_architectures.tsv`)

1. **Universal conservation of the soluble `IPR006818` / `IPR036747` ASF1 core (45/45 entries)**:
   - Every one of the 45 accessions (37 in `PTHR12040-entries.csv`, 29 in `panther-members-19.0.tsv`; note `D6VW69` in `panther-members-19.0.tsv` is a secondary UniProtKB accession merged into *S. cerevisiae* `P32447`) carries `IPR006818` (`ASF1-like`) and `IPR036747` (`ASF1-like_sf`), and **0/45** carry any `FT TRANSMEM` helix (`ft_transmem=none`) or non-ASF1 domain architecture. Even the shortest family member, *Dictyostelium discoideum* `asf1` (`Q54N45`, 154 aa, `c_tail_len=1`), spans the complete 153-residue beta-sandwich core (`E36/D37/D54/L62/G63/P64/V94/R108/Y112/V145/T147/W153`).
2. **Conservation of the H3-H4 heterodimer interface (`Asp54`, `Val94`, `Arg108`, `Tyr112`, `Arg145`, `Thr147`)**:
   - `Asp54` (forming the `D54`-`H3 R129` salt bridge; `D54R` reduces H3 binding, `PMID:15840725`, `PMID:17081973`) is **invariant (`D`) in 45/45 members** (`D54` in human/yeast/fly/plants, `D55` in *C. elegans* `Q19326`/`Q17603`, `D171` in N-terminally extended rat TrEMBL `D3ZFM1`, `D111` in *X. laevis* TrEMBL `A0A8J1MVA0`).
   - `Val94` (center of the hydrophobic H3 `alpha3`-binding pocket; `V94R` abolishes H3-H4 binding, `PMID:15840725`, `PMID:29478807`) is **`Val` in 43/45 members**, conservatively substituted by aliphatic `Ile94` (`I94`) in *Drosophila melanogaster* `asf1` (`Q9V464`, experimentally verified H3-H4 chaperone in RCAF; `PMID:10591219`), and substituted by `Ser94` (`S94`) only in the fast-evolving obligate intracellular microsporidian *Encephalitozoon cuniculi* `ASF1` (`Q8SRM1`, which also carries an ~115-aa internal insertion between `Ile112` and `Val260`/`Asn262`/`Trp268`).
   - `Arg108` (`R` in 43/45; `Asn109` in *C. elegans* `Q19326`/`Q17603`), `Tyr112` (`Y` in 42/45; aromatic `Phe113` in *C. elegans* `Q19326`/`Q17603`; `Ile112` in `Q8SRM1`), and `Thr147` (the H3-H4-ASF1 strand-capture hydrogen-bond hub; `T` in 43/45, `Asn262` in `Q8SRM1`, and C-terminally truncated in unreviewed *X. laevis* `asf1b.S` `A0A8J1MVA0`) are likewise strongly conserved across eukaryotes.
3. **Conservation of the B-domain co-chaperone docking cleft (`Asp37` and `Val62`-`Gly63`-`Pro64`)**:
   - `Asp37` (essential salt-bridge partner for the antiparallel beta-hairpin B-domain of HIRA, CAF-1 p60/`CHAF1B`, and Codanin-1/`CDAN1`; `D37A` abrogates HIRA, `CHAF1B`, and `CDAN1` binding, `PMID:16980972`, `PMID:22407294`) is **conserved as `Asp` in 44/45 members** (`D37` in human `ASF1A`/`ASF1B`, yeast `P32447`/`O74515`, *Drosophila* `Q9V464`, *Arabidopsis* `Q9C9M6`/`Q9LS09`; `D38` in *C. elegans* `Q19326`/`Q17603`; `G37` only in microsporidian `Q8SRM1`).
4. **C-terminal tail divergence across `SF0`, vertebrate `SF8`/`SF22`, and land-plant `SF18`/`SF26`/`SF32`**:
   - Ascomycete fungi (`P32447`, `O74515`, `Q59MV1`, `Q2UKV7`, `Q4WXX5`, `Q6FL84`) and *C. elegans* paralogs (`Q19326` `unc-85`, `Q17603` `asfl-1`) in `PTHR12040:SF0` possess 91-152 aa polyacidic disordered C-terminal tails (`c_tail_de_frac = 0.373-0.595`, matched by `IPR017282`), whereas basidiomycete (`P0CM26`, `Q4PBU8`), insect (`Q9V464`, `c_tail_len=65`, `DE=0.185`), and amoebozoan (`Q54N45`, `c_tail_len=1`) `SF0` members have shorter, less acidic or absent tails.
   - Vertebrate `PTHR12040:SF8` (`ASF1A`, 201-204 aa canonical; `c_tail_len=48-51`, `E36/D37`) and `PTHR12040:SF22` (`ASF1B`, 197-202 aa canonical; `c_tail_len=44-49`, `D36/D37` in tetrapods and `E36/D37` in teleosts) carry ~45-51 aa Ser/Thr-rich C-terminal tails (`DE=0.143-0.216`) phosphorylated by Tousled-like kinases (`TLK1`/`TLK2`; `Ser192` in human `ASF1A`, `Ser169`/`Ser198` in human `ASF1B`) and diverge in the N/C-terminal segments that confer `ASF1A`-selective HIRA binding versus shared CAF-1 `CHAF1B` binding (`PMID:16980972`, `PMID:35136069`).
   - Land-plant `PTHR12040:SF18` (`AtASF1B` `Q9LS09`, *Populus* `B9H343`), `SF26` (`AtASF1A` `Q9C9M6`), and `SF32` (*Populus* `U5GIA8`) arose from independent tracheophyte duplications (`F153` core boundary, `c_tail_len=40-65`, `DE=0.231-0.275`) and act redundantly in S-phase chromatin replication and transcription (`PMID:21807893` / plant ASF1 studies).
