# ARR3 (Human Arrestin-C / Cone Visual Arrestin, UniProtKB:P36575) — Research Notes

## 1. Gene & Protein Identity
- **Symbol / Accession**: `ARR3` (`UniProtKB:P36575`, 388 aa, sequence version 2; Xq13.1). Also known as Arrestin-C, cone arrestin, retinal X-arrestin, or arrestin-4.
- **PANTHER classification**: `PANTHER:PTHR11792` (`ARRESTIN`), subfamily `PANTHER:PTHR11792:SF19` (`ARRESTIN-C`, clade `PANTHER:PTN002623637`).
- **Key structural features (1-based on P36575)**:
  - Preserves the canonical arrestin bilobed beta-sandwich fold and polar-core phosphate sensor: `Asp22`, `Arg166` (buried phosphate-sensor basic residue homologous to `Arg169` of human `ARRB1` and `Arg179` of human `SAG`), `Asp287`, and `Asp294`.
  - Lacks both the C-terminal clathrin heavy-chain box (`LIEF`/`LIEL`) and the AP-2 beta2-appendage `[DE](n)X(1-2)FXX[FL]XXXR` motif (`P36575` carries `365-IEEFTRKG-372`, substituting `Ile365` and `Gly372` for `Phe388` and `Arg395` of human `ARRB1` [PMID:16516836; PMID:16903783]). Consequently, `ARR3` does not mediate clathrin-dependent GPCR internalization (`GO:0002031`).

## 2. Expression, Subcellular Localization, and Cone Phototransduction Function
- Cloned independently as human retina-specific X-chromosomal `X-arrestin` (`PMID:8224247`) and `C-arrestin` (`PMID:8308033`), with mRNA enriched in retinal cone photoreceptors and a subpopulation of pinealocytes (`PMID:8308033`).
- Direct immunofluorescence in human retina (`PMID:8612728`) demonstrates selective expression across red-, green-, and blue-sensitive (`OPN1LW`, `OPN1MW`, `OPN1SW`) cone photoreceptors with strongest enrichment in cone outer segments (`GO:0001750`), alongside distribution in cone inner segments (`GO:0001917`, `PMID:8224247`, `PMID:23704327`) and dark-adapted cone synaptic pedicles (`GO:0045202`).
- Binds GRK-phosphorylated, photoactivated cone opsins (`GO:0002046`, `GO:0001664`, `GO:0051219`) to sterically block cone transducin (`GNAT2`) activation (`GO:0140311`), terminating cone opsin signaling (`GO:0016059`, `GO:0002029`) and accelerating photopic photoresponse recovery (`GO:0036368`).

## 3. Human Genetics: X-Linked Female-Limited Early-Onset High Myopia (MYP26)
- Heterozygous loss-of-function variants in `ARR3` (missense, nonsense, frameshift, and splice-site mutations such as `p.Ala298Asp`, `p.Arg100*`, `p.Leu80Pro`, `p.Arg72*`, `p.Tyr76*`) cause X-linked female-limited early-onset high myopia (`MYP26`), the most common Mendelian form of early-onset high myopia (`PMID:27829781`, `PMID:33482870`, `PMID:36180177`, `PMID:37268727`).
- Paradoxical female-limited penetrance arises from random X-chromosome inactivation generating a retinal mosaic of `ARR3`-proficient and `ARR3`-deficient cones, creating abnormal local luminance/chromatic contrast cues that drive axial elongation, whereas hemizygous male carriers lack cone mosaicism and are spared high myopia (`PMID:27829781`, `PMID:33482870`, `PMID:37268727`), though progressive cone/color-vision defects can occur in both sexes (`PMID:37268727`).

## 4. Audit of Provider Deep Research (`ARR3-deep-research-affinage.md`)
- Affinage accurately summarizes the MYP26 X-linked female-limited inheritance pattern and cone mosaicism (`PMID:27829781`), but exhibits three upstream defects recorded in `reference_review.source_defects`:
  1. `molecular_activity` emits only the coarse `goslim_generic` term `GO:0098772` (`molecular function regulator activity`) and omits phosphorylated opsin/GPCR binding (`GO:0002046`, `GO:0001664`) and opsin-sequestering activity (`GO:0140311`).
  2. `localization` emits only coarse `GO:0005929` (`cilium`) rather than `GO:0001750` (`photoreceptor outer segment`) and `GO:0001917` (`photoreceptor inner segment`).
  3. `dated_findings` and `partners` (`*(none)*`) omit the foundational human cone arrestin cloning, expression in red/green/blue cones (`PMID:8224247`, `PMID:8308033`, `PMID:8612728`), and the biochemical mechanism of phosphorylated cone opsin deactivation.
