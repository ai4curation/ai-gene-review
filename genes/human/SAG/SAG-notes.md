# SAG (Human S-Arrestin / Rod Visual Arrestin / Retinal S-Antigen, UniProtKB:P10523) — Research Notes

## 1. Gene & Protein Identity and Bovine-vs-Human Residue Offset
- **Symbol / Accession**: `SAG` (`UniProtKB:P10523`, 405 aa, sequence version 3; 2q37.1). Also known as S-arrestin, retinal S-antigen (48 kDa protein), or visual arrestin-1 (`PMID:3164688`).
- **PANTHER classification**: `PANTHER:PTHR11792` (`ARRESTIN`), subfamily `PANTHER:PTHR11792:SF15` (`S-ARRESTIN`, clade `PANTHER:PTN002623649`).
- **Bovine vs Human Numbering Offset**:
  - Bovine `SAG` (`UniProtKB:P08168`, 404 aa) has a 4-residue shorter N-terminus than human `SAG` (`UniProtKB:P10523`, 405 aa) and a 2-residue C-domain/hinge insertion (`364-DT-365` in `P08168`), creating a **+4 offset** across the N- and C-domains and **+2 offset** across the C-tail polar-core/AP-2 region when mapping bovine crystal/mutagenesis studies onto human `P10523`:
    - Polar core in human `P10523`: `Asp34`, `Arg179` (phosphate sensor), `Asp300`, `Asp307`, and C-tail `Arg384` (corresponding to bovine `P08168` `Asp30`, `Arg175`, `Asp296`, `Asp303`, `Arg382`).
    - C-tail AP-2 motif region in human `P10523`: `379-FEEFARHNL-387` (bovine `P08168` `377-FEEFARQNL-385`), carrying **`Asn386`** (bovine `Asn384`) at the critical `+7` basic position (`Arg395` in human `ARRB1`) required for AP-2 beta2-appendage recruitment (`PMID:16516836`, `PMID:16903783`), and lacking a clathrin heavy-chain box.

## 2. Molecular Mechanism, Self-Association, and Subcellular Localization
- **Rhodopsin phototransduction termination**: Light-activated rhodopsin (`RHO`, metarhodopsin II) is phosphorylated on its C-terminal Ser/Thr cluster by rhodopsin kinase (`GRK1`); monomeric `SAG` engages the receptor's phosphorylated C-tail via its polar-core phosphate sensor (`Arg179`) and inserts its finger loop into the cytoplasmic transmembrane cleft (`PMID:26200343`, `PMID:28753425`), sterically blocking transducin (`GNAT1`) coupling (`GO:0140311`, `GO:0016059`, `GO:0002029`) and driving rod photoresponse recovery (`GO:0036368`).
- **Substrate-directed protection of phosphorhodopsin vs PP2A**: Palczewski et al. (`PMID:2550422`) showed that S-arrestin blocks PP2A dephosphorylation of freshly photolyzed phosphorhodopsin by binding the receptor substrate rather than inhibiting PP2A catalytic activity (`"Arrestin has no effect on the dephosphorylation of phorphorylase a, indicating that the effect was substrate-directed."`). Thus `GO:0004864` (`protein phosphatase inhibitor activity`) in GOA is an upstream curation error (`WRONG_TERM`).
- **Self-association & compartments**: Purified human, mouse, and bovine `SAG` undergo conserved physiological monomer-dimer-tetramer self-association in the cytosol (`GO:0005829`), where oligomers serve as a storage form while only the monomer binds rhodopsin (`PMID:21288033`). In dark-adapted rods `SAG` resides predominantly in the photoreceptor inner segment (`GO:0001917`) and translocates upon illumination into the rod outer segment (`GO:0001750`), localizing specifically to rod **photoreceptor disc membranes** (`GO:0097381`) rather than the plasma membrane (`PMID:3720866`).

## 3. Human Disease Genetics
- **Autosomal recessive Oguchi disease type 1 (`CSNBO1`) & retinitis pigmentosa (`RP47`)**: Homozygous `1147delA` frameshift in `SAG` is a major cause of congenital stationary night blindness with Mizuo-Nakamura fundus phenomenon (`PMID:7670478`) and can also manifest as autosomal recessive retinitis pigmentosa (`PMID:9565049`).
- **Autosomal dominant retinitis pigmentosa (`RP96`)**: Dominant founder missense variant `c.440G>T` (`p.Cys147Phe`, `Cys147` in `P10523`) causes adRP across Hispanic families (`PMID:28549094`).

## 4. Audit of Provider Deep Research (`SAG-deep-research-affinage.md`)
- Affinage accurately describes the two-step rhodopsin deactivation, finger-loop activation sensor, C-edge membrane anchor, and all-trans-retinal coupling, but has four upstream defects recorded in `reference_review.source_defects`:
  1. `localization` asserts `GO:0005886 plasma membrane`, directly contradicted by human retinal immunoelectron microscopy (`PMID:3720866`: `"appeared to be distributed on the disc membrane but not on the plasma membrane"`).
  2. `molecular_activity` asserts `GO:0060089 molecular transducer activity`, which is false for a stoichiometric opsin-sequestering arrestin.
  3. Narrative states bovine `P08168` residue numbers (`Arg175, Asp30, Asp296, Asp303, Arg382`) as if they were coordinates of human `SAG` (`P10523`, where the homologous residues are `Arg179, Asp34, Asp300, Asp307, Arg384`).
  4. Omits all human `SAG` genetics (Oguchi disease `PMID:7670478`, recessive RP47 `PMID:9565049`, and dominant RP96 `PMID:28549094`).
