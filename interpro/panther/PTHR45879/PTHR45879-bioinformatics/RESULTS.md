# Bioinformatics Survey of `PANTHER:PTHR45879` (KID-bZIP CREB/ATF1/CREM Transcription Factor Family)

## 1. Scope, Inputs, and Non-Circular Methodology

`survey_pthr45879.py` performs a deterministic, strictly non-circular sequence, domain-architecture, and phylogenetic alignment survey of **`PANTHER:PTHR45879`** (*CYCLIC AMP RESPONSE ELEMENT-BINDING PROTEIN B*) across three local primary datasets without reading any Gene Ontology annotations:

1. **PANTHER 19.0 phylogenetic tree and multiple sequence alignment** (`.cache/panther_release/PANTHER19.0.sqlite`): **72 tree leaves across 32 metazoan species** (`PTN001119557`, *Eumetazoa* root), of which **66 leaves map to active UniProtKB sequences** cached in `.cache/uniprot_seq/` and **6 leaves correspond to retired TrEMBL records** (`A0A5F5XL40`, `A0A8I6AH23`, `A0A8M9PLS1`, `B7QE44`, `M3W964`, `M3WJP1`).
2. **PANTHER 19.0 local member index** (`.cache/panther/panther-members-19.0.tsv`): **33 rows** covering 28 active primary accessions, 3 secondary accessions of human `CREB1` (`P21934`, `Q6V963`, `Q9UMA7` -> `P16220`), and 2 retired TrEMBL accessions (`A0A8I6AH23`, `A0A8M9PLS1`).
3. **Reviewed Swiss-Prot entries** (`interpro/panther/PTHR45879/PTHR45879-entries.csv`): **16 reviewed proteins**, comprising 14 reference-proteome tree leaves plus 2 non-reference-proteome cnidarian entries (*Hydra viridissima* `P51984` and *Hydra vulgaris* `P51985` in `PTHR45879:SF3`).

All residue coordinates are anchored to canonical **human `CREB1` (`UniProtKB:P16220`, 327 aa, `sequence_version=3`, tree leaf `AN16`)**, which corresponds to isoform `CREB-B` (`P16220-2`) and is 14 residues shorter than the 341-residue `CREB-A` isoform (`P16220-1`) used in classic biochemical and structural numbering (where `P16220` `Ser119` = `Ser133`, `Cys286` = `Cys300`, `Tyr293` = `Tyr307`, `Glu298` = `Glu312`, and `Arg300` = `Arg314`). Structural contacts are taken from:
- **`PDB:1KDX` (`PMID:9413984`) and `PDB:2LXT` (`PMID:23651431`)**: NMR structures of the phosphorylated kinase-inducible domain (`pKID`) bound to the KIX domain of `CREBBP` (CBP).
- **`PDB:1DH3` (`PMID:10952992`) and `PDB:5ZK1` (`PMID:29733854`)**: X-ray crystal structures of the CREB bZIP homodimer bound to the palindromic somatostatin cAMP response element (`5'-TGACGTCA-3'`) and its central hexahydrated `Mg2+` cavity.
- **`PDB:5ZKO` (`PMID:29733854`)**: X-ray crystal structure of the ternary human `CREB1` bZIP–`CRTC2`–CRE DNA complex defining phosphorylation-independent CRTC coactivator recruitment.

---

## 2. Phylogenetic Topology and Subfamily Architecture

In PANTHER 19.0, `PTHR45879` is restricted exclusively to **Eumetazoa** (`PTN001119557`, 72 leaves, 32 species) and divides into one basal/protostome/invertebrate-deuterostome grade (`SF3`) plus three monophyletic jawed-vertebrate ohnolog clades (`SF1`, `SF2`, `SF4`) descending from the pre-Euteleostomi chordate duplication node **`PTN002342936`** (60 leaves, 20 species):

| Subfamily | Official PANTHER Name | Clade Node (`PTN`) | Tree Leaves (Active / Total) | Swiss-Prot (`entries.csv`) | Active Length (Min / Median / Max aa) | Pre-KID N-Terminal Span (Min / Median / Max aa) | Architectural Hallmarks |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`PTHR45879:SF1`** | `CYCLIC AMP-RESPONSIVE ELEMENT-BINDING PROTEIN 1` | `PTN002913094` (*Euteleostomi*, monophyletic) | 23 / 25 | 4 (`P16220`, `P15337`, `Q01147`, `P27925`) | 278 / 327 / 351 | 66 / 115 / 138 | Full `Q1–KID–Q2–bZIP` activator architecture; constitutive activator + inducible pKID/CRTC coactivation. |
| **`PTHR45879:SF2`** | `CYCLIC AMP-DEPENDENT TRANSCRIPTION FACTOR ATF-1` | `PTN002913114` (*Euteleostomi*, monophyletic) | 19 / 20 | 3 (`P18846`, `P81269`, `Q08DA8`) | 268 / 280 / 412 | 1 / 70 / 198 (59 aa in human `P18846` & mouse `P81269`) | Lost the N-terminal `Q1` basal transactivation domain (59 aa pre-KID in mammalian `ATF1`), retaining `KID–Q2–bZIP` with lower basal activity and high kinase inducibility; forms `ATF1` homodimers, `ATF1`–`CREB1` heterodimers, and `ATF1`–`ATF4` complexes. |
| **`PTHR45879:SF3`** | `CYCLIC AMP RESPONSE ELEMENT-BINDING PROTEIN B` | Paraphyletic pre-vertebrate grade under `PTN001119557` | 11 / 12 | 4 (`Q9VWW0`, `Q9U2I0`, `P51984`, `P51985`) | 265 / 313 / 407 | 44 / 101 / 198 | Single-copy pre-duplication invertebrate orthologs across Cnidaria (`NEMVE` `A7S4F1`, *Hydra* `P51984`/`P51985`), Placozoa (`TRIAD` `B3RQF4`), Protostomia (`DROME` `CrebB` `Q9VWW0`, `CAEEL` `crh-1` `Q9U2I0`), Echinodermata (`STRPU` `A0A7M7GGA4`), and Tunicata (`CIOIN` `Q4H3R5`); conserves both `KID` (`RRPSY`) and `bZIP`. |
| **`PTHR45879:SF4`** | `CAMP-RESPONSIVE ELEMENT MODULATOR` | `PTN002913106` (*Euteleostomi*, monophyletic) | 13 / 15 | 5 (`Q03060`, `P27699`, `Q03061`, `Q1LZH5`, `P79145`) | 294 / 357 / 482 | 67 / 129 / 266 | Full-length canonical `Q1–KID–Q2–bZIP` chain (`CREMtau`), but locus uniquely generates both potent activators (`CREMtau`, activated via pKID–CBP or phosphorylation-independent `ACT`/`FHL5`) and `Q`-less/`KID`-less repressors (`CREMalpha/beta/gamma`, `S-CREM`, and intronic P2-driven `ICER`). |

**Key structural contrast between `SF2` (`ATF1`) and `SF1`/`SF4` (`CREB1`/`CREM`)**: Mammalian `ATF1` proteins (`P18846` 271 aa, `P81269` 269 aa, `F7FD47` 268 aa, `Q08DA8` 270 aa) have a compact 59-residue N-terminal segment preceding the `RRPSY` motif (`Arg60`–`Tyr64`), lacking the ~60-residue glutamine/hydrophobic `Q1` basal activation domain present upstream of the KID in `CREB1` (`P16220`, 115-residue pre-KID span) and `CREM` (`Q03060`, 116-residue pre-KID span; `P27699`, 129-residue pre-KID span).

---

## 3. Conservation of Mechanistic Residue Motifs Across Active Family Members

Across all **66 active UniProtKB tree leaves** of `PTHR45879`, both the KID coactivator-recruitment module and the C-terminal bZIP DNA-binding/dimerization/CRTC-binding module are conserved across every subfamily (`SF1`–`SF4`):

| Anchor (`P16220`) Residue | Structural Module | Mechanistic Role (`PDB` Reference) | Active Tree Conservation (`n = 66`) | Allowed / Observed Substitutions |
| :--- | :--- | :--- | :--- | :--- |
| **`Arg116`** | KID (`alphaA`–loop) | P-3 basophilic kinase-recognition determinant (`RRPSY`) | **`R`: 66/66 (100%) in full sequence** (`65/66` in raw MSA column projection*) | Strictly invariant in full sequence (`S161` in raw MSA projection of `A8XHE3`*) |
| **`Arg117`** | KID (`alphaA`–loop) | P-2 basophilic kinase-recognition determinant (`RRPSY`) | **`R`: 66/66 (100%)** | Strictly invariant |
| **`Pro118`** | KID (`alphaA`–loop) | P-1 turn proline positioning phospho-acceptor | **`P`: 65/66 (98.5%) in full sequence** (`64/66` in raw MSA column projection*) | `S`: 1 (`F7BUK7` platypus `CREM` `R103-R104-S105-S106-Y107`, `RRSSY`); `D163` in raw MSA projection of `A8XHE3`* |
| **`Ser119`** (`Ser133` in CREB-A) | KID (`alphaB` N-cap) | Primary PKA/CaMK/MSK/RSK phospho-acceptor; H-bonds to CBP KIX `Tyr658` and salt-bridges to KIX `Lys662` (`PDB:1KDX`, `PDB:2LXT`) | **`S`: 66/66 (100%) in full sequence** (`65/66` in raw MSA column projection*) | Strictly invariant in full sequence (`R164` in raw MSA projection of `A8XHE3`*; actual KID phospho-acceptor is `Ser48`) |
| **`Tyr120`** | KID (`alphaB`) | P+1 aromatic ring packing against CBP KIX `Tyr658` hydrophobic surface (`PDB:1KDX`) | **`Y`: 66/66 (100%) in full sequence** (`65/66` in raw MSA column projection*) | Strictly invariant in full sequence (gap `-` in raw MSA projection of `A8XHE3`*; actual KID P+1 residue is `Tyr49`) |
| **`Leu124`** | KID (`alphaB`) | Amphipathic helix hydrophobic contact buried in CBP KIX groove (`PDB:1KDX`, `PDB:2LXT`) | `L`: 58, `F`: 7, `Y`: 1 (**66/66 hydrophobic/aromatic**) | `F` in protostomes (`Q9VWW0` `Phe207`) and teleosts (`E7F9I0`) |
| **`Asp126`** | KID (`alphaB`) | Acidic side chain stabilizing KIX interface | `D`: 48, `E`: 18 (**66/66 acidic `D/E`**) | `D` in `SF1`/`SF2`/`crh-1`; `E` in `SF4` (`CREM`) and `CrebB` |
| **`Leu127`** | KID (`alphaB`) | Deep hydrophobic anchor in CBP KIX `alpha1`–`alpha3` pocket (`PDB:1KDX`) | `L`: 63, `I`: 3 (**66/66 aliphatic `L/I`**) | `I` in dipteran `SF3` (`Q9VWW0` `Ile210`) |
| **`Asn279`** | bZIP basic region | Bidentate major-groove H-bond donor/acceptor to conserved `5'-TGAC-3'` half-site bases (`PDB:1DH3`, `PDB:5ZK1`) | **`N`: 66/66 (100%)** | Strictly invariant |
| **`Ala282`** | bZIP basic region | Van der Waals contact with thymine methyls in CRE half-site (`PDB:1DH3`) | `A`: 65/66 (98.5%) | `V`: 1 (`H9GFI2` *Anolis* `CREB1`) |
| **`Ala283`** | bZIP basic region | Van der Waals contact with CRE major-groove bases (`PDB:1DH3`) | **`A`: 66/66 (100%)** | Strictly invariant |
| **`Cys286`** (`Cys300` in CREB-A) | bZIP basic region | Redox-sensitive pocket cysteine adjacent to central CRE step (`PDB:1DH3`) | **`C`: 66/66 (100%)** | Strictly invariant |
| **`Arg287`** (`Arg301` in CREB-A) | bZIP basic region | Direct guanidinium H-bonds to central `CpG` guanine of palindromic CRE (`5'-TGACGTCA-3'`, `PDB:1DH3`, `PDB:5ZK1`) | `R`: 65/66 (98.5%) | `H`: 1 (`H9GFI2`) |
| **`Tyr293`** (`Tyr307` in CREB-A) | bZIP basic–hinge | Coordinates hexahydrated `Mg2+` ion in the CRE minor/major-groove cavity (`PDB:1DH3`) | `Y`: 65/66 (98.5%) | `F`: 1 (`H9GFI2`) |
| **`Leu297`** | bZIP zipper (`d1`) | First heptad `d`-position hydrophobic core leucine (`PDB:1DH3`) | **`L`: 66/66 (100%)** | Strictly invariant |
| **`Glu298`** (`Glu312` in CREB-A) | bZIP hinge/zipper | Intermolecular salt-bridge partner for CRTC CREB-binding domain (`PDB:5ZKO`) | `E`: 65/66 (98.5%) | `K`: 1 (`H9GFI2`) |
| **`Arg300`** (`Arg314` in CREB-A) | bZIP hinge/zipper | Essential DNA-phosphate and CRTC2-helix contact (`R314A` abolishes CRTC2 assembly, `PDB:5ZKO`, `PMID:29733854`) | **`R`: 66/66 (100%)** | Strictly invariant |
| **`Leu304`** | bZIP zipper (`d2`) | Second heptad `d`-position hydrophobic core leucine (`PDB:1DH3`) | **`L`: 66/66 (100%)** | Strictly invariant |
| **`Gln307`** | bZIP zipper (`g2`) | Interhelical electrostatic/H-bond clamp across coiled-coil dimer (`PDB:1DH3`) | **`Q`: 66/66 (100%)** | Strictly invariant |
| **`Asn308`** | bZIP zipper (`a3`) | Buried interhelical polar `a`-position asparagine enforcing in-register parallel dimerization (`PDB:1DH3`) | `N`: 65/66 (98.5%) | `S`: 1 (`H9GFI2`) |
| **`Leu311`** | bZIP zipper (`d3`) | Third heptad `d`-position hydrophobic core leucine (`PDB:1DH3`) | `L`: 65/66 (98.5%) | `F`: 1 (`H9GFI2`) |
| **`Leu318`** | bZIP zipper (`d4`) | Fourth heptad `d`-position hydrophobic core leucine (`PDB:1DH3`) | `L`: 65/66 (98.5%) | `T`: 1 (`H9GFI2`) |

*\*Reconciliation of PANTHER MSA column projection vs. full-sequence motif scan for `A8XHE3` (`Caenorhabditis briggsae`, `PTHR45879:SF3`)*: In `pthr45879_member_survey.tsv`, raw projection of PANTHER 19.0 alignment columns `p116_R`–`p120_Y` onto `A8XHE3` yields `S161 R162 D163 R164 -` because PANTHER's archived alignment omits `A8XHE3`'s N-terminal segment as an unaligned lowercase stretch. However, the independent full-sequence motif scan on the same TSV row confirms `has_kid_rrpsy = True` with an intact canonical KID `RRPSYRSSQLNRE` (`Arg45-Arg46-Pro47-Ser48-Tyr49`, `kid_phospho_pos = 48`, matching *C. elegans* `crh-1` `Q9U2I0` `Ser48`). Conversely, platypus `CREM` (`F7BUK7`, `PTHR45879:SF4`) aligns cleanly in-register across `p116_R`–`p120_Y` as `R103-R104-S105-S106-Y107` (`RRSSY`), retaining both arginines, the phospho-acceptor `Ser106`, and `Tyr107`, with `Pro118 -> Ser105` as the sole genuine KID `RRPSY` sequence substitution across all 66 active tree leaves.

Both non-tree cnidarian Swiss-Prot entries in `PTHR45879-entries.csv` (*Hydra viridissima* `P51984`, 249 aa; *Hydra vulgaris* `P51985`, 217 aa) also retain the intact `NREAARECRRKKKEYVKCLENRVAVLENQNKTLIEELKALKDLYC` bZIP domain (`Asn199`/`Cys206`/`Arg207`/`Tyr213`/`Glu218`/`Arg220` in `P51984`; `Asn167`/`Cys174`/`Arg175`/`Tyr181`/`Glu186`/`Arg188` in `P51985`).

---

## 4. Exact 1-Based Residue Coordinates Across the 8 Curated `PTHR45879` Proteins

| Protein (`UniProtKB`) | Species / Gene | Subfamily | Length (`sv`) | KID `RRPSY` (`Arg-Arg-Pro-Ser-Tyr`) | KID `alphaB` (`Leu/Phe`, `Asp/Glu`, `Leu/Ile`) | bZIP Basic CRE Motif (`Asn`, `Ala`, `Ala`, `Cys`, `Arg`, `Tyr`) | CRTC Dyad (`Glu`, `Arg`) | Zipper Core (`Leu`, `Leu`, `Gln`, `Asn`, `Leu`, `Leu`) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`P16220`** (anchor) | Human `CREB1` | `SF1` | 327 (`sv=3`) | `R116-R117-P118-S119-Y120` | `L124`, `D126`, `L127` | `N279`, `A282`, `A283`, `C286`, `R287`, `Y293` | `E298`, `R300` | `L297`, `L304`, `Q307`, `N308`, `L311`, `L318` |
| **`P15337`** | Rat `Creb1` | `SF1` | 327 (`sv=2`) | `R116-R117-P118-S119-Y120` | `L124`, `D126`, `L127` | `N279`, `A282`, `A283`, `C286`, `R287`, `Y293` | `E298`, `R300` | `L297`, `L304`, `Q307`, `N308`, `L311`, `L318` |
| **`P18846`** | Human `ATF1` | `SF2` | 271 (`sv=2`) | `R60-R61-P62-S63-Y64` | `L68`, `D70`, `L71` | `N223`, `A226`, `A227`, `C230`, `R231`, `Y237` | `E242`, `R244` | `L241`, `L248`, `Q251`, `N252`, `L255`, `L262` |
| **`P81269`** | Mouse `Atf1` | `SF2` | 269 (`sv=1`) | `R60-R61-P62-S63-Y64` | `L68`, `D70`, `L71` | `N221`, `A224`, `A225`, `C228`, `R229`, `Y235` | `E240`, `R242` | `L239`, `L246`, `Q249`, `N250`, `L253`, `L260` |
| **`Q03060`** | Human `CREM` | `SF4` | 345 (`sv=6`) | `R117-R118-P119-S120-Y121` | `L125`, `E127`, `L128` | `N296`, `A299`, `A300`, `C303`, `R304`, `Y310` | `E315`, `R317` | `L314`, `L321`, `Q324`, `N325`, `L328`, `L335` |
| **`P27699`** | Mouse `Crem` | `SF4` | 357 (`sv=2`) | `R130-R131-P132-S133-Y134` | `L138`, `E140`, `L141` | `N309`, `A312`, `A313`, `C316`, `R317`, `Y323` | `E328`, `R330` | `L327`, `L334`, `Q337`, `N338`, `L341`, `L348` |
| **`Q9VWW0`** | *D. melanogaster* `CrebB` | `SF3` | 331 (`sv=2`) | `R199-R200-P201-S202-Y203` | `F207`, `E209`, `I210` | `N282`, `A285`, `A286`, `C289`, `R290`, `Y296` | `E301`, `R303` | `L300`, `L307`, `Q310`, `N311`, `L314`, `L321` |
| **`Q9U2I0`** | *C. elegans* `crh-1` | `SF3` | 327 (`sv=2`) | `R45-R46-P47-S48-Y49` | `L53`, `D55`, `L56` | `N276`, `A279`, `A280`, `C283`, `R284`, `Y290` | `E295`, `R297` | `L294`, `L301`, `Q304`, `N305`, `L308`, `L315` |

**Important isoform numbering offsets resolved by this survey**:
- **Human `CREM` (`Q03060`, 345 aa, `sv=6`, Isoform 1)**: Literature reports on rodent/testis `CREMtau` routinely refer to PKA phosphorylation at **"Ser-117"** (e.g., `PMID:8404858`, `PMID:10086359`). In canonical human `Q03060` (`112-REILSRRPSYRKILNELSSDVPGVP-136`), the KID phospho-acceptor is **`Ser120`**, whereas in canonical mouse `Crem` (`P27699`, 357 aa, `sv=2`, `125-REILSRRPSYRKILNELSSDVPGIP-149`) it is **`Ser133`**.
- ***C. elegans* `crh-1` (`Q9U2I0`, 327 aa, `sv=2`, Isoform `a`)**: Kimura et al. 2002 (`PMID:12231504`) characterized the 308-aa `CRH-1beta` isoform (`Q9U2I0-2`, lacking residues 1–19 of `Q9U2I0-1`), numbering the `CMK-1` phospho-acceptor as **"Ser29"** (`29 + 19 = Ser48` in canonical `Q9U2I0`).
- ***D. melanogaster* `CrebB` (`Q9VWW0`, 331 aa, `sv=2`)**: UniProt sequence version 2 (`331 aa`) is 28 residues shorter than the older 359-aa translation archived in PANTHER 19.0 (`AN133`), shifting the KID `RRPSY` motif to `Arg199`–`Tyr203` (`Ser202`) and the bZIP `NREAARECR` motif to `Asn282`–`Arg290`.

---

## 5. Curation Consequences for `PTHR45879` PAINT Nodes

1. **Root `PTN001119557` (*Eumetazoa*) core TF assertions are `SOUND` (`FAMILY_WIDE`)**: Because all 66 active tree leaves across `SF1`–`SF4` conserve both the `NxxAAxxCR` CRE-recognition helix (`Asn279`, `Ala283`, `Cys286`, `Arg300` 100% invariant) and the `RRPSY` + `alphaB` KID motif (`Arg116`, `Arg117`, `Ser119`, and `Tyr120` 100% invariant in full sequence; `Pro118` 65/66 with `F7BUK7` `RRSSY`), the five root IBD assertions (`GO:0000978`, `GO:0000981`, `GO:0005667`, `GO:0006357`, `GO:0141156`) validly apply across the entire family, and `GO:0035497` (*cAMP response element binding*, placed by PAINT only at `SF1` node `PTN002913094`) is likewise functionally conserved `FAMILY_WIDE`.
2. **Duplication node `PTN002342936` `GO:1990589` (*ATF4-CREB1 transcription factor complex*) is `TOO_DEEP`**: `PTN002342936` is the pre-Euteleostomi chordate duplication ancestor of `SF1` (`CREB1`, `PTN002913094`), `SF2` (`ATF1`, `PTN002913114`), and `SF4` (`CREM`, `PTN002913106`). `GO:1990589` names the gene-product-specific `ATF4`–`CREB1` heterodimer (`ComplexPortal:CPX-8`) and is seeded solely from human `CREB1` (`P16220`) and mouse `Creb1` (`MGI:MGI:88494`) inside `SF1`. Placing it at `PTN002342936` falsely propagates `ATF4-CREB1 transcription factor complex` onto `ATF1`/`Atf1` (`SF2`, which instead forms its own `GO:1990590` *ATF1-ATF4 transcription factor complex*) and `CREM`/`Crem` (`SF4`). Moving the IBD from `PTN002342936` down one step to `SF1` clade root `PTN002913094` (*Euteleostomi*) eliminates all false `SF2` and `SF4` IBAs while retaining `SF1` inheritance.
3. **Isoform-level activator/repressor divergence in `SF4` (`CREM`) and `SF3` (`CrebB`)**: While full-length canonical chains in `SF1`–`SF4` share activator competence (`GO:0001228`), `SF4` (`CREM`/`Crem`) and `SF3` (`CrebB`) additionally generate dedicated transcriptional repressor isoforms (`ICER`, `CREMalpha/beta/gamma`, `CrebB` blocker isoforms) that retain the C-terminal bZIP CRE-binding dimerization domain while lacking `Q1`/`Q2` and/or `KID`, conferring `GO:0001227` (*DNA-binding transcription repressor activity, RNA polymerase II-specific*) and `GO:0000122` alongside `GO:0001228`.
