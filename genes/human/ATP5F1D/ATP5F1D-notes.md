# ATP5F1D (P30049) review notes

## Identity and core biology
- ATP5F1D = ATP synthase F(1) complex subunit delta, mitochondrial (formerly ATP5D). HGNC:837.
- Delta (δ) subunit of the **F1 catalytic head / central stalk** of mitochondrial ATP synthase (Complex V, F1Fo-ATP synthase).
- The central stalk = subunits γ (ATP5F1C), δ (ATP5F1D), ε (ATP5F1E). It rotates inside the F1 α3β3 catalytic core and couples proton flow through Fo to ATP synthesis.
- **Non-catalytic / structural subunit.** The catalytic nucleotide-binding sites are on the alpha (ATP5F1A) and beta (ATP5F1B) subunits. The metazoan mitochondrial "delta" subunit is homologous to the **bacterial epsilon subunit** ("Belongs to the ATPase epsilon chain family" — UniProt). This is a rotor/central-stalk subunit, distinct from the bacterial delta (= mitochondrial OSCP/ATP5PO peripheral-stalk subunit).
- Localises to the **mitochondrial inner membrane** (GO:0005743) as part of the F1 sector projecting into the matrix.
- Disease: biallelic mutations cause Mitochondrial complex V (ATP synthase) deficiency, nuclear type 5 (MC5DN5; MIM:618120), AR.

## Key evidence
- [source: PMID:29478781 "important role in coupling proton translocation and ATP production."] — establishes ATP5F1D as ATP-synthesis-coupling subunit; patient fibroblasts "exhibited impaired assembly of F1FO ATP synthase and subsequent reduced complex V activity". Drosophila ATPsynδ knockdown lethal, rescued by WT human ATP5F1D but not by disease variants → basis for the GO:0009060 aerobic respiration (IMP) and GO:0033615 assembly (IMP) annotations. iPSC-cardiomyocytes showed "impaired maximal respiration".
- [source: PMID:29499186 "The central stalk of mitochondrial ATP synthase consists of subunits γ, δ, and ε, and along with the membraneous subunit c oligomer constitutes the rotor domain of the enzyme."] — shRNA knockdown of δ reduced assembled ATP synthase and ATP synthase function; "similar phenotype of γ, δ and ε subunit deficiencies suggest uniform requirement for assembled central stalk as driver of the c-oligomer attachment in the assembly process". Basis for GO:0005198 structural molecule activity (IDA) and GO:0033615 assembly (IDA).
- "Structure of the human ATP synthase." (PMID:37244256) — cryo-EM structure identifies subunit delta in the F1/central stalk; basis for GO:0045259 complex membership (IDA) and understanding of the rotary mechanism.
- [PMID:12110673] — functionally active human F1Fo ATPase immunocaptured; complex V displayed oligomycin/IF1-sensitive ATP hydrolysis. Basis for older IDA complex-membership and rotary-mechanism (contributes_to) annotations.
- UniProt FUNCTION: "In vivo, can only synthesize ATP although its ATP hydrolase activity can be activated artificially in vitro" — core BP is ATP synthesis, not hydrolysis.

## Annotation strategy
- Core CC: GO:0045259 proton-transporting ATP synthase complex (current GOA term; ComplexPortal CPX-6151). Anatomical: GO:0005743 mitochondrial inner membrane.
- Core BP: GO:0042776 proton motive force-driven mitochondrial ATP synthesis / GO:0015986 proton motive force-driven ATP synthesis (accept both; 42776 is the mitochondrial-specific child).
- Core MF: GO:0005198 structural molecule activity (IDA, PMID:29499186) — the correct MF for a non-catalytic structural subunit. contributes_to GO:0046933 (rotational ATP synthase activity) is acceptable at the complex level.
- Over-annotations to flag:
  - GO:0005515 protein binding (IPI) x4 lines: keep as non-core / over-annotated (bare protein binding; most partners are non-mitochondrial high-throughput hits; ATP5F1E/P56381 is the one genuine complex partner). Not REMOVE (experimental IPI policy).
  - GO:0005524 ATP binding / GO:0043531 ADP binding (contributes_to, NAS from copper review PMID:12539966): delta does not bind nucleotides — those sites are on alpha/beta. NAS from a copper-nutrition review, not a structural determination. MARK_AS_OVER_ANNOTATED.
  - GO:0046688 response to copper ion (NAS, PMID:12539966): copper-deficiency review reports decreased delta-subunit protein as a downstream effect; not a direct function of ATP5F1D. MARK_AS_OVER_ANNOTATED.
  - GO:0005759 mitochondrial matrix (TAS Reactome) x4: the F1 head projects into the matrix, so defensible, but the curated anatomical location is inner membrane; keep as non-core.
  - GO:0005739 mitochondrion (several IEA/IDA/HTP/IC/NAS): correct but non-specific; accept broad, prefer inner membrane as specific.

## Interactor identities (IntAct IPI with/from)
- P56381 = ATP5F1E (epsilon) — genuine central-stalk complex partner.
- P54253 = ATXN1; P60410 = KRTAP10-8; Q99750 = MDFI; P0DPK4 = NOTCH2NLC; Q05519-2 = SRSF11; Q63HR2 = TNS2 — nuclear/cytoplasmic proteins, high-throughput Y2H/AP-MS; not established as biologically meaningful complex-V interactions.


---

## Batch 60 (`PANTHER:PTHR13822`) Comparative & Provider Audit Notes (2026-12-15)

### 1. Evolutionary Orthology & Nomenclature Trap (`PTHR13822`)
- Human `ATP5F1D` (`UniProtKB:P30049`, `SV=2`, 168 aa; `PTHR13822:SF7`) is the eukaryotic mitochondrial F1 central-stalk **delta** subunit, which is the true evolutionary ortholog of **bacterial F1 epsilon (`atpC`, `P0A6E6`)** and **chloroplastic CF1 epsilon (`atpE`, `P09468`)** in `PTHR13822:SF10` (and plant mitochondrial `delta'` `AT5G47030`/`Q96252` in `PTHR13822:SF22`), NOT bacterial delta (`atpH`, orthologous to mitochondrial `ATP5PO`/OSCP in `PTHR11910`) and NOT mitochondrial supernumerary epsilon (`ATP5F1E` in `PTHR12448`).
- Sequence and structural mapping (`interpro/panther/PTHR13822/PTHR13822-bioinformatics/RESULTS.md` and cryo-EM `PMID:37244256`):
  - Residues `1-22`: cleavable mitochondrial matrix/inner-membrane transit peptide (`FT TRANSIT 1..22`).
  - N-terminal 10-stranded antiparallel beta-sandwich foot: carries the conserved beta3-beta4 c-ring coupling hairpin `72-AHVPT-76` (`His73`/`Pro75`, corresponding to `P09468:His37`/`Pro39` in `PMID:29748256` and `P0A6E6:His39`/`Pro41`) and conserved beta-sandwich core residues `Pro82` and `Val106` mutated in autosomal-recessive Complex V deficiency `MC5DN5` (`p.Pro82Leu` and `p.Val106Gly`, `PMID:29478781`).
  - C-terminal alpha-helical hairpin (`125-LDLGAA-130`): permanently clamped against the central-stalk foot by supernumerary mitochondrial epsilon (`ATP5F1E`, `PMID:21602818`), lacking the bacterial `I(L)DXXRA` regulatory ATP-sensor arginine (`Ala129` at `P0A6E6:Arg94`, `PMID:17581881`).

### 2. Audit of `ATP5F1D-deep-research-affinage.md` and `ATP5F1D-uniprot.txt`
- **Affinage (`ATP5F1D-deep-research-affinage.md`)**:
  - Correctly summarizes `PMID:29478781` (`p.Pro82Leu` and `p.Val106Gly` impair F1Fo assembly, cristae architecture, and Complex V activity, rescued by wild-type human `ATP5F1D` in *Drosophila* `ATPsyndelta` RNAi) and post-transcriptional m1A regulation (`PMID:35867754`).
  - **Defect 1 (`WRONG_STATEMENT` in `molecular_activity`)**: Asserts `- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity`. `ATP5F1D` is a non-catalytic structural central-stalk subunit (`GO:0005198`, `contributes_to GO:0046933`) that neither hydrolyzes ATP to drive an activity nor forms the transmembrane proton channel (`MT-ATP6`/`ATP5MC` c-ring).
  - **Defect 2 (`WRONG_STATEMENT` in `pathway`)**: Asserts `- **pathway (Reactome):** R-HSA-1430728 Metabolism, R-HSA-5357801 Programmed Cell Death`. `ATP5F1D` belongs to Reactome `R-HSA-163210` (*Formation of ATP by chemiosmotic coupling*); `R-HSA-5357801` (*Programmed Cell Death*) conflates indirect cancer/endothelial knockdown mtROS-pyroptosis phenotypes (`PMID:39079199`, `PMID:40817715`) with pathway membership.
  - Also note `PMID:24615392` (reported cytoplasmic/plasma-membrane c-Mpl interaction) represents questionable ectopic/non-canonical co-IP of a dedicated mitochondrial inner-membrane Complex V subunit and is not adopted into core annotations.
- **UniProt (`ATP5F1D-uniprot.txt`)**:
  - Contains a typographical error in `CC:FUNCTION`: `"ATP synthase complex consist of a soluble F(1) head domain - the catalytic core - and a membrane F(1) domain - the membrane proton channel (PubMed:37244256)."` (`membrane F(1) domain` instead of `membrane F(0) domain`, contradicting `CC:SUBUNIT`). Recorded as a `CONFIRMED` `WRONG_STATEMENT` `source_defect`.

### 3. GOA Updates for Full Policy & Family Consistency (`43` GOA rows)
- **All 9 `GO:0005515` (`protein binding`, `IPI`) rows**: `REMOVE` per repository `protein_binding_policy` (`ATP5F1E` interaction is captured by `part_of GO:0045259`; Y2H nuclear/cytoplasmic hits `ATXN1`, `KRTAP10-8`, `MDFI`, `NOTCH2NLC`, `SRSF11`, `TNS2` are non-physiological).
- **`GO:0046933` (`enables`, `IEA`, `GO_REF:0000002`, `InterPro:IPR001469`)**: `ACCEPT` the term (matching `IBA` and `IDA` `contributes_to GO:0046933`) while recording a `CONFIRMED` `WRONG_QUALIFIER` `source_defect` (`enables` -> `contributes_to`) on `INTERPRO` (`InterPro:IPR001469`).
- **`PMID:12539966` (`NAS`) rows for `GO:0005524` (`ATP binding`), `GO:0043531` (`ADP binding`), and `GO:0046688` (`response to copper ion`)**: `REMOVE` all three (`ATP5F1D` lacks both catalytic nucleotide-binding sites [on `ATP5F1A`/`ATP5F1B`] and the bacterial `I(L)DXXRA` sensor [`Ala129` at `P0A6E6:Arg94`], and `PMID:12539966` is a dietary copper-deficiency review noting secondary decreases in rat cardiac delta protein rather than nucleotide binding or copper sensing; `PROBABLE` + `CHECK` `source_defects` on `UNIPROT`).
