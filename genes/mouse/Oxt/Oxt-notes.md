# Curation Notes for Mouse `Oxt` (`UniProtKB:P35454`, `PANTHER:PTHR11681:SF2`)

## 1. Gene Identity & Preprohormone Architecture
- **Gene / Accession**: Mouse *Oxt* (`MGI:97453`, `UniProtKB:P35454`, 125 aa, sequence version 1), located on chromosome 2 tail-to-tail with *Avp* (`P35455`) [PMID:2176709].
- **Subfamily & Phylogeny**: Member (`PTN000188245`) of `PANTHER:PTHR11681:SF2` (*Oxytocin-neurophysin 1*, eutherian speciation clade `PANTHER:PTN000188237`).
- **Precursor Coordinates (`P35454`, sequence version 1)**:
  - `1..19`: Signal peptide (`MACPSLACCLLGLLALTSA`).
  - `20..28`: Mature **Oxytocin** (`CYIQNCPLG-NH2`), cyclized by `Cys20–Cys25`, carrying `Leu27` (position-8 neutral aliphatic OXTR-selectivity determinant) and C-terminal `Gly28`-amide (`MOD_RES 28 Glycine amide`) processed from `Gly29-Lys30-Arg31`.
  - `32..125`: **Neurophysin 1** (94 aa), retaining all 14 conserved cysteines (7 disulfide bonds) and `Glu78` (mature Neurophysin `Glu47`) hormone-binding salt-bridge residue.

## 2. Landmark Null-Mutant (`Oxt-/-`) Genetics in Mouse
Mouse *Oxt* knockout studies define the gold-standard genetic ground truth for mammalian oxytocin physiology:
1. **Indispensable for Milk Ejection (`GO:0007595` `lactation`), Dispensable for Parturition (`PMID:8876199`, `PMID:8933362`)**:
   - Nishimori et al. (1996) [source: PMID:8876199 "lacking oxytocin are both viable and fertile. ... However, although oxytocin-deficient females demonstrate normal maternal behavior, all offspring die shortly after birth because of the dam's inability to nurse."] and Young et al. (1996) [source: PMID:8933362 "These results indicate an absolute requirement for oxytocin for successful milk injection, but not for mating, parturition and milk production, in mice."] independently proved that `Oxt-/-` dams mate, gestate, deliver litters normally at term, and display maternal retrieval/crouching, but fail completely at suckling-induced milk ejection (`GO:0007595` added as `action: NEW`, as GOA remarkably omitted direct `GO:0007595` on `P35454`!).
2. **Opposing Luteotrophic vs Uterotonic Actions in Murine Labor (`PMID:9751758`)**:
   - Gross et al. (1998) [PMID:9751758] showed that `Ptgs1-/-; Oxt-/-` double-knockout mice restore normal onset of labor by relieving late-gestation luteotrophic actions of oxytocin while `Oxt` uterotonic smooth-muscle contraction (`GO:0070474`) acts alongside decidual prostaglandins.
3. **Essential for Olfactory Social Recognition Memory (`PMID:10888874`)**:
   - Ferguson et al. (2000) [source: PMID:10888874 "We found that male mice mutant for the oxytocin gene (Oxt-/-) failed to develop social memory, whereas wild-type (Oxt+/+) mice showed intact social memory."] demonstrated selective social amnesia in `Oxt-/-` mice rescued by central oxytocin (and not vasopressin) treatment (`GO:0035176`, `GO:0007613`).
4. **Anabolic Bone Remodeling (`PMID:19369205`) & Cold-Induced Thermogenesis (`PMID:18071238`)**:
   - Tamma et al. (2009) [source: PMID:19369205 "Deletion of OT or the OT receptor (Oxtr) in male or female mice causes osteoporosis resulting from reduced bone formation."] established non-core anabolic osteoblast regulation (`GO:0045778`), and Kasahara et al. (2007) [PMID:18071238] demonstrated cold-exposure hypothermia in `Oxt-/-` mice (`GO:0120162`).

## 3. Harmonized Term Decisions Across `mouse/Oxt`, `rat/Oxt`, and `human/OXT`
- **`ACCEPT` (+ `NEW` `GO:0007595` `lactation`)**: `GO:0005184`, `GO:0005185`, `GO:0031855`, `GO:0140597` (`protein carrier activity` of Neurophysin 1), `GO:0005576`, `GO:0030141`, `GO:0098992`, `GO:0007595` (`NEW`), `GO:0070474`, `GO:0035176`, `GO:0042711`.
- **`KEEP_AS_NON_CORE`**: `GO:0030133`, `GO:0043195`, `GO:0009914` (`hormone transport`), `GO:0001662` (`behavioral fear response`), `GO:0007204`, `GO:0007565`, `GO:0007613`, `GO:0010701`, `GO:0032308`, `GO:0042755`, `GO:0042756`, `GO:0045778`, `GO:0045924`, `GO:0045925`, `GO:0048167` (`regulation of synaptic plasticity`), `GO:0050806`, `GO:0051965`, `GO:0060138`, `GO:0060179`, `GO:0060406`, `GO:0060450`, `GO:0120162`.
- **`TOO_GENERAL`**: `GO:0005737` (`cytoplasm`, `IDA` `PMID:12383972` / `ISO` / `IEA` — somatic anti-oxytocin immunofluorescence reflects ER/Golgi/secretory-granule precursor pools entailed by `GO:0030141` `secretory granule` and `GO:0098992` `neuronal dense core vesicle`).
- **`MARK_AS_OVER_ANNOTATED`**: `GO:0035556`, `GO:0002125`, off-target V2R/V1aR cross-reactivity transfers (`GO:0035811`, `GO:0042713`, `GO:0045776`, `GO:0045777`, `GO:0002027`), and `ISO`/`IEA`/`ISS` expression-correlation/microinjection transfers (`GO:0001975`, `GO:0007507`, `GO:0007625`, `GO:0009744`, `GO:0014823`, `GO:0032094`, `GO:0032355`, `GO:0032526`, `GO:0032570`, `GO:0033595`, `GO:0034695`, `GO:0042220`, `GO:0043434`, `GO:0045472`, `GO:0051384`, `GO:0051591`, `GO:0051602`).
- **`UNDECIDED`**: Unverified bovine `P01175` `ISS` transfers `GO:0009612` (`response to mechanical stimulus`) and `GO:0043207` (`response to external biotic stimulus`).
