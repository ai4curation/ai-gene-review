# Research Notes: *Caenorhabditis elegans* `aha-1` (`UniProtKB:O02219`)

## 1. Gene & Protein Identity
- **Symbol / Name**: `aha-1` / Aryl hydrocarbon receptor nuclear translocator homolog (`C25A1.11`; WormBase `WB:WBGene00000095`; `UniProtKB:O02219`).
- **PANTHER Subfamily**: `PANTHER:PTHR23042:SF76` (*ARYL HYDROCARBON RECEPTOR NUCLEAR TRANSLOCATOR HOMOLOG*), orthologous to *Drosophila* `tgo` (`UniProtKB:O15945`) and vertebrate `ARNT` (`SF50`) / `ARNT2` (`SF6`).
- **Domain Architecture (453 aa)**:
  - N-terminal bHLH domain (aa 44–97; conserved E-box/XRE/HRE half-site recognition triad His49, Glu53, Arg57 corresponding to human BMAL1 His77, Glu81, Arg85 and human ARNT His94, Glu98, Arg102), PAS-A (aa 115–193), PAS-B (aa 277–347), PAC motif (aa 348–392), and C-terminal disordered region (aa 410–453).
- **Single Shared Class II bHLH-PAS Partner in *C. elegans***:
  - Because *C. elegans* lacks a canonical `CLOCK:BMAL1` heterodimer (`lin-42` is a `PER` homolog and `aha-1` is the sole canonical ARNT-clade class II bHLH-PAS partner), `AHA-1` serves as the general heterodimerization partner for multiple class I bHLH-PAS transcription factors:
    1. **`HIF-1`** (`UniProtKB:G5EGD2`, `WBGene00001851`): forms the hypoxia-inducible transcription complex required for survival in 1% O2 (`PMID:11427734`).
    2. **`AHR-1`** (`UniProtKB:O44712`, `WBGene00000096`): forms the `AHR-1:AHA-1` transcription complex that binds `5'-TNGCGTG-3'` XRE-like motifs (`PMID:9501178`) and specifies RMEL/RMER GABAergic motor neuron fate (`PMID:14757639`), SDQR/AVM neuronal migration and differentiation (`PMID:15136141`), and URX soluble guanylate cyclase expression / social aggregation behavior (`PMID:16919260`) — **crucially WITHOUT binding dioxin/TCDD or beta-naphthoflavone (`PMID:9501178`)**!
    3. **`CKY-1`** (`UniProtKB:G5EFA5`, `WBGene00000521`, mammalian NPAS4/NXF homolog): forms a sequence-specific DNA-binding transcriptional activator complex with `AHA-1` (`PMID:17628356`, `PMID:19123269`, `PMID:19632181`).

## 2. Critical Database Defects Discovered During Curation

### A. Confirmed `SYMBOL_COLLISION` in ComplexPortal `CPX-4002` & UniProt `O02219` (`PMID:20880838`)
- `aha-1-goa.tsv` contains two ComplexPortal annotations citing Gaiser, Kretzschmar & Richter 2010 (`PMID:20880838`):
  - `GO:0101031` (`protein folding chaperone complex`, `IDA`, `PMID:20880838`, `assigned_by: ComplexPortal`)
  - `GO:0051604` (`protein maturation`, `NAS`, `PMID:20880838`, `assigned_by: ComplexPortal`)
- Likewise, `aha-1-uniprot.txt` line 127 carries:
  - `DR   ComplexPortal; CPX-4002; Hsp90-cdc-37-aha-1 complex.`
- **Root cause (`SYMBOL_COLLISION`)**: Gaiser et al. 2010 (`PMID:20880838`) biochemically characterizes the *C. elegans* **Hsp90 ATPase activator co-chaperone Aha1** (`ahsa-1` / `C01G10.8`, `UniProtKB:Q9N4D9`, `WB:WBGene00007105`, yeast/mammalian *Activator of Hsp90 ATPase 1*), NOT the nuclear bHLH-PAS transcription factor `aha-1` (*Aryl Hydrocarbon receptor Associated 1*, `C25A1.11`, `UniProtKB:O02219`, `WB:WBGene00000095`):
  - `PMID:20880838`: `"Other Hsp90 co-chaperones, like the ATPase activator Aha1, also are implicated in kinase activation, and it is not yet clear how Cdc37 is integrated into Hsp90 co-chaperone complexes."` and `"The ternary Aha1-Cdc37-Hsp90 complex is disrupted by the nucleotide-induced closing reaction at the N terminus of Hsp90."`
- Both `GO:0101031` and `GO:0051604` must be **REMOVED** with `source_defects` (`WRONG_GENE_PRODUCT` on `COMPLEX_PORTAL` `CPX-4002`, `cause: SYMBOL_COLLISION`, `requested_change: REPOINT` from `UniProtKB:O02219` to `UniProtKB:Q9N4D9`), and `file:worm/aha-1/aha-1-uniprot.txt` receives a `WRONG_STATEMENT` defect on `slot: DR:ComplexPortal`.

### B. Mis-curated `GO:0009410` (`response to xenobiotic stimulus`, `IDA`, `PMID:9501178`) & `GO:0030522` (`TAS`, `PMID:9501178`)
- WormBase annotated `aha-1` to `GO:0009410` (`IDA`) and `GO:0030522` (`intracellular receptor signaling pathway`, `TAS`) from Powell-Coffman et al. 1998 (`PMID:9501178`).
- In fact, `PMID:9501178` tested recombinant `AHR-1:AHA-1` binding to a synthetic mammalian XRE oligonucleotide in vitro and explicitly proved the **negative** result for xenobiotic/dioxin binding and activation:
  - `"Preliminary experiments suggest that if AHR-1 is ligand-activated, its spectrum of ligands is different from that of the mammalian receptor: C. elegans AHR-1 is not photoaffinity labeled by a dioxin analog, and it is not activated by beta-naphthoflavone in the yeast system."`
- Furthermore, subsequent in vivo genetics (`PMID:14757639`) showed that `ahr-1`/`aha-1` GABAergic neuron fate specification does not even require `daf-21`/Hsp90 (`"This function of ahr-1 requires aha-1, but not daf-21/hsp90."`), establishing that *C. elegans* `AHR-1:AHA-1` acts as an intrinsic developmental/neuronal transcription factor complex (`GO:0034751` `ACCEPT`!) rather than a xenobiotic-sensing receptor pathway (`GO:0009410` `REMOVE`, `GO:0030522` `REMOVE`).

### C. WormBase MOD Gene Description Audit (`file:worm/aha-1/aha-1-deep-research-wormbase.md`)
- Emitted text: `"aha-1 encodes an ortholog of human aryl-hydrocarbon receptor nuclear translocator; AHA-1 interacts with AHR-1 and HIF-1 in vitro, requires HIF-1 for proper localization, and is expressed ubiquitously; AHA-1 also physically interacts with CKY-1, and when co-expressed in vitro, an AHA-1/CKY-1 complex exhibits sequence-specific DNA binding; when co-expressed in cultured cells, the AHA-1/CKY-1 complex can stimulate reporter gene transcription;"`
- **Audit Verdict**: `relevance: HIGH`, `correctness: DISPUTED`.
  - Overgeneralized / inaccurate claim (`WRONG_STATEMENT`): `"requires HIF-1 for proper localization"` — Jiang et al. 2001 (`PMID:11427734`) explicitly demonstrated that the requirement for `hif-1` in `AHA-1` nuclear localization holds in intestinal cells (`hif-1(ia04)` disrupts intestinal nuclear accumulation) **but NOT in neurons**, where other partners (`AHR-1`, `CKY-1`) localize `AHA-1` to the nucleus (`"This requirement for hif-1 is cell type-specific, as AHA-1 is localized to the nuclei of some neuronal cells in the hif-1 mutant (data not shown)."` — also noted accurately in `aha-1-uniprot.txt` line 100!).
  - Staleness / omissions: Truncated at a trailing semicolon and omits all post-2003 in vivo functions of `aha-1` (`PMID:11427734` hypoxia adaptation, `PMID:14757639` RMEL/RMER GABAergic fate, `PMID:15136141` SDQR migration, `PMID:16919260` URX guanylate cyclase regulation and social aggregation).

### D. Missing Core Annotations Added as `NEW` & `GO:0005515` Criterion
- `GO:0046982` (`protein heterodimerization activity`, `IPI`, `PMID:9501178`, `PMID:11427734`, `PMID:17628356`): `aha-1-goa.tsv` only had bare `GO:0005515` (`IPI`) and `GO:0046983` (`IEA`, `TOO_GENERAL`). Following the uniform Batch 15 criterion, the 7 targeted TF/bHLH dimerization `GO:0005515` rows (`PMID:11427734` `HIF-1`, `PMID:17628356` `CKY-1`, `PMID:19632181` `CKY-1`/`HIF-1`/`AHR-1`, `PMID:23791784` `HIF-1`/`AHR-1`) are `MODIFY` -> `GO:0046982`, while the proteome-scale WI-2007 Y2H screen row (`PMID:19123269` `CKY-1`) is `REMOVE` because `CKY-1:AHA-1` heterodimerization is captured under `GO:0046982`.
- `GO:0001666` (`response to hypoxia`, `IDA`, `PMID:11427734`): `AHA-1` is the obligate beta subunit of the *C. elegans* hypoxia-inducible factor (`HIF-1:AHA-1`) complex (`"Here, we present evidence that a similar complex mediates response to hypoxia in Caenorhabditis elegans. This complex consists of HIF-1 and AHA-1, which are encoded by C. elegans homologs of the hypoxia-inducible factor (HIF) alpha and beta subunits, respectively."`).
- `GO:0005737` (`cytoplasm`, `IEA` `GO_REF:0000002` `InterPro:IPR001067`): **`MARK_AS_OVER_ANNOTATED`** (wild-type `AHA-1` is predominantly nuclear in `PMID:11427734`, and cytoplasmic intestinal staining was observed only upon `hif-1` loss-of-function).
