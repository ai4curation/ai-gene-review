# Curation Notes for *Caenorhabditis elegans* `asg-1` (`UniProtKB:P90921`)

## 1. Gene & Sequence Identity
- **Organism**: *Caenorhabditis elegans* (`NCBITaxon:6239`)
- **Gene symbol**: `asg-1` (`WBGene00000209`, ORF `K07A12.3`; Chromosome I)
- **UniProtKB**: `P90921` (`ATPL1_CAEEL`, reviewed Swiss-Prot, sequence version 1, 131 aa)
- **PANTHER 19.0**: `PANTHER:PTHR12386:SF13` (*PROTON-TRANSLOCATING F0 ATP SYNTHASE COMPLEX SUBUNIT G HOMOLOG*), leaf `PTN000273169`
- **Nematode Paralog Pair (`SF13` `asg-1` vs `SF12` `asg-2`)**:
  - *C. elegans* encodes two tandemly/anciently diverged 131-aa subunit `g` paralogs: `asg-1` (`P90921`, `PTHR12386:SF13`) and `asg-2` (`Q18803`, `K07A12.2`, `WBGene00000210`, `PTHR12386:SF12`).
  - Both 131-aa proteins preserve the full `gH1-gH2-gH3` fold (`Pro29`/`Pro45`, `Glu86` equivalent to human `Glu82`, aromatic belt `Trp90`-`Phe91`, canonical transmembrane `GxxxG` motif `GEMIG` at `Gly94-Glu95-Met96-Ile97-Gly98` with `KD18 = 1.828`, and IMS `Gly104-Tyr105`) PLUS a nematode-specific **26-residue basic C-terminal intermembrane-space extension (`Pro106-Ala131`)**.

## 2. Primary Structural & Genetic Literature
- **[PMID:38164968]** (Buzzard et al. 2024): Cryo-electron tomography, ~36-Å sub-tomogram averaging (`EMD-18991`), mass spectrometry, and AlphaFold integrative modeling of native *C. elegans* mitochondrial ATP synthase dimers in situ and in isolated crista membranes.
  - Demonstrates that *C. elegans* Complex V lacks subunits `8` (`MT-ATP8`), `i/j`, and `k`, and resolves oligomeric ATP synthase dimer ribbons with a `105°` dimer angle (`50°` membrane bend vs `74°` in yeast) along sharp curved crista ridges, with mature C-terminal extensions on dimer-interface subunits `e`, `f`, and `g` confirmed by mass spectrometry. Integrative AlphaFold modeling states with appropriate hedges that *"extensions and rearrangements to subunits e and g in C. elegans relative to S. cerevisiae appear to induce a sharper membrane curvature (arrowhead in Figure 5B,C)"* and *"the C. elegans C-terminal extension to subunit g could be key in determining the extent of membrane curvature"*. Note that the cached main text selects the highest-pLDDT isoform (*"Where a subunit had more than one isoform, the version with the highest pLDDT score was used"*) without naming `asg-1` (`P90921`) versus 76%-identical `asg-2` (`Q18803`); Supplementary Figures S4/S5 are flagged via `full_text_request` (`CHECK_FIGURES_TABLES`).
- **[PMID:15970598]** (Bustos & Velours 2005): Site-directed mutagenesis of the conserved `GxxxG` transmembrane motif in *S. cerevisiae* subunit g (`Atp20p`, `Q12233`), demonstrating loss of subunit g, destabilization of supramolecular ATP synthase dimers/oligomers, and anomalous mitochondrial crista morphologies (supporting `ISS` transfer of `GO:0042407` via conserved `GEMIG(94-98)`).
- **[PMID:12906791]** (Vastenhouw et al. 2003): Genome-wide *C. elegans* RNAi screen identifying 27 genes whose knockdown causes germline `Tc1` transposition; `asg-1` knockdown causes pleiotropic germline transposon derepression secondary to impaired germline mitochondrial ATP supply.
- **[PMID:15741313]** (Grishok, Sinskey & Sharp 2005):Characterizes somatic vs germline RNAi silencing pathways in *C. elegans*.

## 3. Audit of WormBase MOD Description & UniProt Record
- **WormBase MOD Description (`file:worm/asg-1/asg-1-deep-research-wormbase.md`)**:
  - Verbatim text: `"asg-1 encodes a homolog of the proton-translocating F0 ATP synthase complex subunit g; by homology, ASG-1 is predicted to function in ATP synthesis, although its precise role in ATP anabolism is not yet known; in C. elegans, asg-1 activity is required for transposon silencing in the germline, suggesting that healthy energy metabolism is necessary for this process; in addition, large-scale RNAi screens indicate that asg-1 activity is required for embryonic and germline development, normal post-embryonic growth rates, and normal body morphology."`
  - **Audit**: `relevance: MEDIUM`, `correctness: DISPUTED`. While its germline `Tc1` transposon-silencing statement traces accurately to `PMID:12906791` (and developmental/growth phenotypes trace to large-scale RNAi screens as downstream bioenergetic consequences), the hedged claim `"by homology, ASG-1 is predicted to function in ATP synthesis, although its precise role in ATP anabolism is not yet known"` is outdated following Buzzard et al. 2024 ([PMID:38164968]), which directly confirmed mature *C. elegans* subunit g extension peptides by mass spectrometry and defined subunit g's structural role at the sharp `50°` crista-ridge dimer interface (`OUTDATED_STATEMENT` on `WB:WBGene00000209`, `requested_change: CHECK`).
- **UniProtKB `P90921` (`file:worm/asg-1/asg-1-uniprot.txt`)**:
  - Retains `PE   3: Inferred from homology;` and `RecName: Full=Probable ATP synthase subunit g 1, mitochondrial;` because it has not yet integrated PeptideAtlas / `PMID:38164968` mass-spectrometric detection, and retains legacy chloroplast-style `CF(1)` / `CF(0)` wording in `CC:SUBUNIT`.

## 4. GOA Review Summary (8 Existing Rows: 4 `ACCEPT`, 1 `MODIFY`, 1 `TOO_GENERAL`, 2 `REMOVE` + 2 `NEW` Rows)
- **4 `ACCEPT`**: `GO:0005739` (`IBA`), `GO:0042776` (`IBA`), `GO:0045259` (`IBA`), `GO:0046933` (`contributes_to` `IBA`).
- **1 `MODIFY`**: `GO:0015986` (`IEA` `InterPro:IPR006808`) -> `MODIFY` to `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`).
- **1 `TOO_GENERAL`**: `GO:0031966` (`IEA` `SL-0171` `mitochondrial membrane`), subsumed by paired `NEW` `IC` `GO:0005743` (`mitochondrial inner membrane`).
- **2 `REMOVE`**: `GO:0015078` (`IEA` `InterPro:IPR006808` -> `INTERPRO` `WRONG_TERM`) and `GO:1902600` (`IEA` `GO_REF:0000108`).
- **2 `NEW`**:
  - `GO:0005743` (`mitochondrial inner membrane`, `IC` `GO_REF:0000036` from `GO:0045259`, `located_in`): inferred from accepted inner-membrane Complex V Fo membership and corroborated at the complex level by *C. elegans* crista-membrane cryo-ET (`PMID:38164968`), with `CHECK_FIGURES_TABLES` `full_text_request` on Supplementary Figures S4/S5 because the cached main text does not distinguish `asg-1` (`P90921`) from 76%-identical paralog `asg-2` (`Q18803`).
  - `GO:0042407` (`cristae formation`, `ISS` `GO_REF:0000024` from *S. cerevisiae* `UniProtKB:Q12233`, `involved_in`): grounded in conservation of transmembrane `GEMIG(94-98)` with yeast `Atp20p` `GxxxG` mutagenesis (`PMID:15970598`) alongside hedged *C. elegans* cryo-ET + AlphaFold modeling (`PMID:38164968`: *"appear to induce"*, *"could be key"*).
