# Arrdc1 Curation Notes (Mus musculus, UniProtKB:Q99KN1)

## Gene & Family Placement
- **Symbol / UniProt / Taxon**: `Arrdc1` / `UniProtKB:Q99KN1` (`sv=2`, 434 aa) / `NCBITaxon:10090` (*Mus musculus*).
- **PANTHER 19.0**: `PANTHER:PTHR11188` (*ARRESTIN DOMAIN CONTAINING PROTEIN*), subfamily `PANTHER:PTHR11188:SF176` (*ARRESTIN DOMAIN-CONTAINING PROTEIN 1*), deuterostome clade `PANTHER:PTN008962560` (`Deuterostomia`, `taxon:33511`).
- **Domain & Motif Architecture (verified on `Q99KN1` `sv=2`)**:
  - Arrestin-like N-domain (`Phe88` conserved at `88-F-88`) and C-domain.
  - Conserved ESCRT-I (`Tsg101`) binding tetrapeptide motif: **`309-PSAP-312`** (`Ser310`).
  - Tandem C-terminal HECT E3 ligase WW-binding `PPxY` motifs: **`401-PPEY-404`** (`Tyr404`) and **`414-PPSY-417`** (`Tyr417`), shifted by -1 aa relative to human `ARRDC1` (`Q8N5I2`) due to a 1-aa tail indel upstream of `401-PPEY-404`.

## Synthesized Biological Function
1. **Conserved ARMMs Extracellular Vesicle Biogenesis & Proteome Regulation**: Mouse `Arrdc1` is the 1:1 ortholog of human `ARRDC1` (`Q8N5I2`), conserving `Phe88`, `309-PSAP-312`, `401-PPEY-404`, and `414-PPSY-417`. Anand et al. 2018 (`PMID:30035390`) analysed `Arrdc1-/-` mouse embryonic fibroblasts (MEFs) and demonstrated that endogenous mouse `Arrdc1` regulates both the number and protein cargo composition of shed extracellular vesicles (`GO:1903561`, `GO:0006900`).
2. **DMT1 (`Slc11a2`) Trafficking & Gut Explant EV Analysis**: Mackenzie et al. 2016 (`PMID:27462458`) directly assayed mouse `Arrdc1` alongside `Arrdc4` (`Arrdc1-GFP` co-immunoprecipitation with `DMT1`, `Nedd4-2` recruitment, ESCRT/`Vps4`-dependent release of `DMT1` into extracellular vesicles, and `Arrdc1-/-` mouse gut explant cultures), showing that `Arrdc1` acts as a `Nedd4` ubiquitin-ligase substrate adaptor (`GO:1990756`, `GO:0031625`) at the plasma membrane (`GO:0005886`), though `Arrdc1` loss alone in mouse gut explants is compensated by iron-inducible `Arrdc4`.
3. **Orthologous Notch Receptor Sorting**: Orthology to human `ARRDC1` (`PMID:23886940`) supports cooperative heterodimerization with beta-arrestins and `Itch` recruitment via `401-PPEY-404` / `414-PPSY-417` to promote lysosomal degradation of non-activated Notch receptors (`GO:0045746`).

## Key Annotation Review Decisions
- Harmonized 100% with human `ARRDC1` (`Q8N5I2`) and `PTHR11188-review.yaml`:
  - **`ACCEPT`**: `GO:0005886` (`plasma membrane`), `GO:1903561` (`extracellular vesicle`), `GO:0031625` (`ubiquitin protein ligase binding`), `GO:1990756` (`ubiquitin-like ligase-substrate adaptor activity`), `GO:0045746` (`negative regulation of Notch signaling pathway`).
  - **`MODIFY`**: `GO:0140112` (`obsolete extracellular vesicle biogenesis`, `ISO`/`ISS`/`IEA` from `Q8N5I2`) -> `GO:0006900` (`vesicle budding from membrane`), supported by `PMID:22315426`, `PMID:27462458`, and `PMID:30035390`.
  - **`KEEP_AS_NON_CORE`**: `GO:0031410` (`cytoplasmic vesicle`), `GO:0042802` (`identical protein binding`), `GO:1990763` (`arrestin family protein binding`), `GO:0006511` (`ubiquitin-dependent protein catabolic process`), `GO:0016567` (`protein ubiquitination`), `GO:0015031` (`protein transport`), and `GO:0006858` (`extracellular transport`).
  - **`TOO_GENERAL`**: `GO:0005737` (`cytoplasm`, entailed by `GO:0031410`).
