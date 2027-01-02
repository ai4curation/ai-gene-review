# pedH Gene Research Notes

## Gene Overview
- **Gene Symbol**: pedH (PP_2679)
- **Organism**: Pseudomonas putida KT2440
- **UniProt ID**: Q88JH0
- **Protein Name**: Quinoprotein alcohol dehydrogenase PedH
- **Alternative Names**: Lanthanide-dependent PQQ-ADH, qedH-II

## Core Function
PedH encodes a lanthanide-dependent pyrroloquinoline quinone (PQQ)-dependent alcohol dehydrogenase that catalyzes the oxidation of alcohols and aldehydes in the periplasm. This enzyme is crucial for bacterial growth on volatile organic compounds (VOCs) as carbon and energy sources.

## Enzymatic Properties

### Cofactor Requirements
1. **Pyrroloquinoline Quinone (PQQ)**: Essential cofactor bound 1:1 per subunit
2. **Lanthanides**: Absolute requirement for enzymatic activity
   - Active lanthanides: La³⁺, Ce³⁺, Pr³⁺, Nd³⁺, Sm³⁺, Gd³⁺, Tb³⁺
   - Highest activity with Pr³⁺ and Nd³⁺
   - Activity range: 10 nM to 100 μM lanthanides, peak at 1 μM
   - Responds to ecologically relevant concentrations (1-10 nM La³⁺)

### Substrate Specificity
"Functional Role of Lanthanides in Enzymatic Activity and Transcriptional Regulation of Pyrroloquinoline Quinone-Dependent Alcohol Dehydrogenases in Pseudomonas putida KT2440" (PMID:28655819) [source: PMID:28655819 "exhibits enzyme activity on a range of substrates similar to that of its Ca2+-dependent counterpart PedE (PP_2674), including linear and aromatic primary and secondary alcohols, as well as aldehydes"]

**Primary Alcohols**:
- Ethanol → Acetaldehyde (KM = 177 μM, Vmax = 10.6 μmol/min/mg)
- Butan-1-ol → Butanal
- Hexan-1-ol → Hexanal  
- Octan-1-ol → Octanal
- 2-Phenylethanol → 2-Phenylacetaldehyde (KM = 329 μM, Vmax = 11.8 μmol/min/mg)
- Cinnamyl alcohol → Cinnamaldehyde
- Farnesol → Farnesal

**Secondary Alcohols**:
- Butan-2-ol → Butan-2-one

**Aldehydes**:
- Acetaldehyde → Acetate (KM = 2261 μM, Vmax = 8.4 μmol/min/mg)
- Butanal → Butanoate
- Hexanal → Hexanoate
- Octanal → Octanoate

### Electron Transfer
PedH carries a cytochrome-c alcohol dehydrogenase reaction assignment, but the
specific physiological cytochrome partner in KT2440 has not been directly
established. UniProt assigns the adjacent cytochrome c550 by similarity, while
the purified-enzyme kinetics in PMID:28655819 used an artificial electron
acceptor. The expected PQQ-dependent mechanism is:
1. Two-electron oxidation of substrate by PQQ
2. Two sequential one-electron transfers to cytochrome c via PQQ semiquinone radical
3. Reoxidation of PQQ for next catalytic cycle

## Subcellular Localization
- **Primary Location**: Periplasm [source: PMID:28655819 "Functional Role of Lanthanides"] [source: PMID:28655819 "periplasmic oxidation system"]
- **Signal Peptide**: Present (residues 1-27)
- **Mature Protein**: Residues 28-595

## Regulation and Expression
[source: PMID:28655819 "Functional Role of Lanthanides"] [source: PMID:28655819 "The underlying regulatory network is responsive to as little as 1 to 10 nM lanthanum, a concentration assumed to be of ecological relevance"]

### Transcriptional Control
- **Induction**: Presence of lanthanides
- **Repression**: Absence of lanthanides (pedE is induced instead)  
- **REE-switch**: Inverse regulation with pedE (calcium-dependent counterpart)
- **Feedback phenotype**: PedH affects pedE/pedH promoter output genetically,
  but no DNA-binding or transcription-regulator molecular function has been
  established; the mechanism remains unresolved.

### Two-Component System
- **Regulatory System**: PedS2/PedR2 two-component system
- **Response Range**: 5 nM to 10 μM La³⁺ depending on medium

## Physiological Role
[source: PMID:28655819 "Functional Role of Lanthanides"] [source: file:PSEPK/pedH/pedH-uniprot.txt "These enzymes are crucial for efficient bacterial growth with a variety of volatile alcohols"] (PMID:28655819)

1. **VOC Metabolism**: Enables growth on volatile organic compounds as sole carbon/energy source
2. **Environmental Adaptation**: Responds to lanthanide availability in soil environments
3. **Metabolic Flexibility**: Provides functional redundancy with pedE for alcohol oxidation
4. **Ecological Strategy**: Adaptive response to variable rare earth element availability

## Structural Features
- **Crystal Structures**: PDB entries 6ZCW (wild-type) and 6ZCV (F412V/W561A mutant)
- **Resolution**: 1.65-1.70 Å
- **Domain Architecture**: Eight-bladed β-propeller fold typical of PQQ dehydrogenases
- **Disulfide Bond**: Cys-131/Cys-132 essential for electron transfer to cytochrome c550
- **PQQ Binding Sites**: Multiple residues coordinate PQQ cofactor

## Comparison with PedE
- **PedE**: Calcium-dependent PQQ-ADH (PP_2674)
- **PedH**: Lanthanide-dependent PQQ-ADH (PP_2679)
- **Substrate Overlap**: Similar range of alcohols and aldehydes
- **Regulation**: Inversely regulated (REE-switch mechanism)
- **Function**: Provides metabolic redundancy for VOC utilization

## Biotechnology Applications  
[From structural studies; not in our copy: attractive biocatalyst for oxidation of 5-(hydroxymethyl)furoic acid into 5-formylfuroic acid]
- **Biocatalysis**: Engineered variants for bio-based chemical production
- **FDCA Production**: Key enzyme in furan-2,5-dicarboxylic acid synthesis pathway
- **Green Chemistry**: Alternative to terephthalic acid in polymer production

## Key Research Papers
- [PMID:28655819] Wehrmann et al. 2017 - Initial functional characterization
- Crystal structure studies (2020) - Protein engineering and structural biology
- [PMID:31736923] 2019 - REE transport and iron availability effects

## Implications for GO Annotation
Based on this research, key functional aspects for GO annotation include:
- Specific alcohol dehydrogenase activity (cytochrome c dependent)
- PQQ cofactor binding
- Lanthanide metal ion binding (NOT calcium!)
- Periplasmic localization
- Role in volatile organic compound catabolism
- No direct transcription-regulator molecular function; retain the feedback
  phenotype as a mechanistic knowledge gap

## OpenScientist adjudication

The OpenScientist report correctly retrieves PedH's lanthanide-dependent PQQ
alcohol dehydrogenase activity, periplasmic localization, and PedS2/PedR2
context. Its direct sensor/regulator framing is too strong and is not used for
GO molecular-function curation. The report also states that no experimental
PedH structure was found, but UniProt Q88JH0 lists the PedH crystal structures
6ZCV and 6ZCW; that generated claim is rejected. Its explicit caveat that the
physiological cytochrome partner remains unresolved is retained.


## Acetoin audit: primary-source reassessment

Reviewed all 13 inherited rows without changing source payloads; retained inherited proposals, added no new rows. Current UniProt and native papers identify pedH, Q88JH0, PP_2679. Genuine existing Falcon/OpenScientist research was reused only for retrieval, and primary texts were read independently. New normal publication retrieval passed; actual FEBA fitness retrieval failed (see acquisition log), so no fitness result is inferred. Raw records and provider reports remain unchanged.

GO:0052934 denotes primary-alcohol oxidation to aldehydes; GO:0016614 independently preserves the secondary-alcohol chemistry. PMID:28655819 assays use artificial PMS/DCPIP, not an identified native cytochrome. PMID:34513815 Figure 5 establishes native S,S entry through PedE/PedH and metal-dependent rescue, not a new purified stereospecificity assay. Its sentence reversing the lanthanide expression switch is inconsistent with its own phenotypes and PMID:30158283. Broad alcohol-metabolism proposals already cover the catalytic process; no redundant NEW butanediol term is added.

The earlier assertion that GO:0030288 requires outer-membrane association is false: it is the periplasmic compartment. General membrane inference is over-annotation for these soluble type I enzymes, without pretending that missing transmembrane helices exclude every peripheral contact. Heme mapping conflates quinoproteins with quinohemoproteins. Calcium inactivity in PedH does not prove absolute inability to bind calcium. Source-qualified periplasm and measured metal/cofactor roles supersede stronger older notes.

Native reporter feedback (PMID:28655819 Figure 7; PMID:30158283) supports the inherited non-core expression-regulation proposal, not a direct DNA-binding or proven sensor MF. RCSB 6ZCW was normally cached and inspected: Q88JH0, mature recombinant construct, PQQ and Pr ligands. ACS DOI full text was unavailable. Old claims that vicinal cysteines are proven essential for transfer to native cytochrome c550 exceed the inspected structure and assays. Previous provider failure to locate structures is superseded. Ontology suggestions are questions rather than claims that all lanthanides activate PedH.


## PR 5588 follow-up — 2026-10-26

Withdrew the inherited GO:0010468 NEW proposal to UNDECIDED: PMID:28655819 measures PedH-dependent promoter feedback, while PMID:30158283 proposes an unresolved sensor mechanism. Necessity alone does not identify regulatory work performed by PedH; indirect metabolic signaling remains possible. The positive phenotype and expert question remain. The retired marker records withdrawal of an author-created proposal absent from GOA, not retirement of a GOA annotation. Two measured alcohol/aromatic-substrate process proposals retain NEW with IC and PMID:28655819 replacing inherited IEA placeholders.

## 2026-11-02 — acetoin/butanediol module completion pass

- The retired, previously proposed GO:0010468 regulation of gene expression row moved from UNDECIDED
  to MARK_AS_OVER_ANNOTATED. PedH-dependent pedH promoter feedback is necessity evidence; no
  experiment shows PedH itself doing regulatory work [source: PMID:30158283 "in which a functional PedH protein is an essential component, most likely by acting as a lanthanide sensor"].
- Cited the falcon deep-research file for the active-site Asp/Ln3+ coordination point on the
  metal ion binding row.
- 2026-11-02 (addendum): the falcon deep-research citation added above was dropped in PR review. The
  GO:0046872 row it was attached to is already carried by primary evidence. The provider files were
  read; they are simply not cited as support. This leaves the advisory "No annotations reference
  available deep research files" warning on this gene, accepted deliberately.
