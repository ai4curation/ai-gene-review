# Curation Notes for *Saccharomyces cerevisiae* `ATP3` (`UniProtKB:P38077`)

## 1. Identity, Nomenclature, and Family Placement

- **Gene / Protein**: *Saccharomyces cerevisiae* `ATP3` (`YBR039W`, `SGD:S000000243`), encoding mitochondrial F1Fo-ATP synthase central-stalk subunit gamma (`UniProtKB:P38077`, sequence version 1, 311 aa precursor: residues 1–33 cleavable mitochondrial matrix-targeting presequence, residues 34–311 mature 278-aa polypeptide per N-terminal sequencing in `PMID:7929329`).
- **PANTHER 19.0 & PAINT seed status**: Leaf `PANTHER:PTN000190431` in `PANTHER:PTHR11693:SF22` (*ATP SYNTHASE SUBUNIT GAMMA, MITOCHONDRIAL*). `SGD:S000000243` (`ATP3`) is an experimental PAINT seed for all three eukaryotic ancestral assertions in `PTHR11693`: root `PANTHER:PTN000190379` (`GO:0046933`, `GO:0015986`) and Unikonts `PANTHER:PTN000190383` (`GO:0005743`).
- **Conserved rotor coordinates (`file:interpro/panther/PTHR11693/PTHR11693-bioinformatics/RESULTS.md`)**:
  - N-terminal DELSEED-contacting collar: `Lys51`, `Thr53` (`NIQKQTK`, positions 48–54; mature `Lys18`/`Thr20`).
  - Globular Rossmann-like alpha/beta core: `Asp113`, `Lys114`, `Gly115`, `Cys117`, `Gly118` (`DKGLCG`, positions 113–118).
  - C-terminal catch-loop and central bearing: `Arg290`, `Arg292`, `Gln293`, `Glu299`, `Gly306` (`NRTRQAVITKELIEIISGA`, positions 289–307; mature `Asn256`–`Ala274`).

## 2. Primary Genetic, Structural, and Biochemical Evidence in Yeast

- **Cloning, presequence cleavage, and dual roles in F1 assembly and catalysis (`PMID:7929329`)**:
  - Cloned `ATP3` by complementation of *pet* mutant group `G115` (`C287/LU1`); Edman degradation established that mature Atp3p begins at residue 34 [source: PMID:7929329 "The amino-terminal sequence of the mature gamma-subunit matches the sequence encoded by ATP3 starting with the 34th amino acid confirming the identity of the gene, and earlier evidence indicating that this F1 component is synthesized as a precursor with a long amino-terminal extension."].
  - Null deletion `W303 delta ATP3` fails to assemble a stable F1 `alpha3beta3` oligomer or associate F1 with Fo, whereas the C-terminal bearing missense mutant `C287/LU1` (mature `Ala273->Val` = precursor `Ala307->Val`, immediately adjacent to `Gly306`) assembles an intact F1Fo complex with negligible ATPase/ATP synthase activity, separating the structural assembly scaffold role of gamma from its mechanical rotary-coupling role [source: PMID:7929329 "Both strains have negligible ATPase activity but near normal concentrations of the alpha- and beta-subunits of F1. In W303 delta ATP3, the subunits do not form a stable F1 oligomer nor are they firmly associated with F0. This is not true of C287/LU1, which was found to assemble an F1-F0 complex."].
- **Genetic suppression of `yme1` rho0 lethality (`PMID:7498726`)**:
  - Dominant C-terminal `ATP3` missense alleles (`ATP3-5` `Thr297->Ala` and `ATP3-1` `Ile303->Thr` in precursor numbering) suppress the severe slow-growth phenotype of `yme1` yeast lacking mtDNA (`rho0`), whereas `atp3` null mutants cannot grow on nonfermentable carbon sources [source: PMID:7498726 "Deletion of the ATP3 genomic locus resulted in an inability to utilize nonfermentable carbon sources."].
- **Crystal structure of yeast F1-ATPase (`PMID:17082766`)**:
  - High-resolution crystal structure of *S. cerevisiae* F1-ATPase resolves three asymmetric copies of `alpha3beta3gamma-delta-epsilon` without ADP inhibition, showing Atp3p coiled-coil helices (`N`-helix mature `1–56`, `C`-helix mature `208–277`) inside `alpha3beta3` and its Rossmann-like alpha/beta foot bound to mitochondrial delta and epsilon subunits.
- **Reconstituted proteoliposome ΔpH/Δψ-coupled ATP synthesis (`PMID:20691145`)**:
  - Purified monomeric yeast `MF0F1` containing Atp3p reconstituted into phosphatidylcholine/phosphatidic acid liposomes catalyzes oligomycin- and uncoupler-sensitive proton-motive-force-driven ATP synthesis up to `120 s^-1` (`ΔpH = 3.2`, `Δφ = 133 mV`), proving direct physiological rotary ATP synthesis [source: PMID:20691145 "The MF₀F₁ liposomes were energized by acid-base transitions (DeltapH) and a K(+)/valinomycin diffusion potential (Deltaphi). ATP synthesis was completely abolished by the addition of uncouplers as well as by the inhibitor oligomycin."].

## 3. Audit of SGD Gene Description and UniProt Text

- **SGD curated description (`file:yeast/ATP3/ATP3-deep-research-sgd.md`)**:
  - Reads: `"Gamma subunit of the F1 sector of mitochondrial F1F0 ATP synthase; F1F0 ATP synthase is a large, evolutionarily conserved enzyme complex required for ATP synthesis"`.
  - Verdict: `relevance: HIGH`, `correctness: VERIFIED`. Concise and biologically accurate; supplies no inline citations or authoring date, and all claims are verified against `PMID:7929329`, `PMID:17082766`, and `PMID:20691145`.
- **UniProt `CC:SUBUNIT` nomenclature defect (`file:yeast/ATP3/ATP3-uniprot.txt`)**:
  - States `"F-type ATPases have 2 components, CF(1) - the catalytic core - and CF(0) - the membrane proton channel."`, misapplying chloroplastic `CF(1)`/`CF(0)` nomenclature to yeast mitochondrial `F(1)`/`F(0)` ATP synthase; recorded as a `CONFIRMED` `WRONG_STATEMENT` `source_defects` on `file:yeast/ATP3/ATP3-uniprot.txt`.

## 4. Annotation Review Summary (20 Seeded YAML Rows Covering All 21 GOA Rows)

- Note: `ATP3-goa.tsv` contains 21 rows, of which rows 12 (`ComplexPortal`) and 19 (`SGD`) are identical `(GO:0015986, IDA, PMID:20691145, involved_in)` tuples represented by 1 row among the 20 seeded rows in `ATP3-ai-review.yaml` (`validate-goa` passes cleanly).
- **Core accepted terms (`ACCEPT`)**:
  - `GO:0046933` (`proton-transporting ATP synthase activity, rotational mechanism`; `IBA` `contributes_to`, `IEA` `enables` with `INTERPRO` `WRONG_QUALIFIER` `source_defects`, `IDA` `PMID:20691145` `contributes_to`).
  - `GO:0045259` (`proton-transporting ATP synthase complex`; `IEA`, `IDA` `PMID:7929329`, `IDA` `PMID:17082766`, `IMP` `PMID:7929329`, `NAS` `PMID:7498726`).
  - `GO:0005739` (`mitochondrion`; `IEA`, `HDA` `PMID:16823961`, `HDA` `PMID:24769239`; kept per `ORGANELLES.md`) and `GO:0005743` (`mitochondrial inner membrane`; `IBA`, `IEA`, `IDA` `PMID:4256832`).
- **Refined terms (`MODIFY`)**:
  - `GO:0015986` (`proton motive force-driven ATP synthesis`; experimental `IDA` `PMID:20691145` [representing both ComplexPortal and SGD GOA rows] and `IMP` `PMID:7929329`) -> `MODIFY` to `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`), since both yeast experimental studies directly assay mitochondrial inner-membrane F1Fo ATP synthesis (`PMID:20691145`, `PMID:7929329`).
- **Secondary / non-core kept terms (`KEEP_AS_NON_CORE`)**:
  - `GO:0046961` (`proton-transporting ATPase activity, rotational mechanism`, `IMP` `PMID:7929329` `contributes_to`): Reverse ATP-hydrolyzing proton-pumping mode of yeast F1Fo (used physiologically in `rho0` cells to maintain Δψ across the inner membrane, `PMID:7498726`, `PMID:7929329`).
  - `GO:1902600` (`proton transmembrane transport`, `IEA` `GO_REF:0000108` from `GO:0046961`): Entailed complex-level process mediated directly by Fo subunits `Atp6p`/`Atp9p` and coupled via `Atp3p` rotation.
- **Imprecise / subsumed ancestor terms (`TOO_GENERAL`)**:
  - `GO:0015986` (`proton motive force-driven ATP synthesis`; `IBA` at LUCA `PTN000190379` and `IEA` from `IPR000131`/`IPR035968`): Compartment-neutral term whose own homology/domain evidence spans bacterial, plastid, and mitochondrial F-ATPases and stops at `GO:0015986`, marked `TOO_GENERAL` under the asserted `MODIFY` replacement `GO:0042776` per the 2026-11-14 maintainer ruling.
  - `GO:0016020` (`membrane`, `IEA` `ARBA:ARBA00028763`): Subsumed by `GO:0005743` (`mitochondrial inner membrane`).
