# Curatorial & Bioinformatics Notes: Human `SMG1` (`UniProtKB:Q96Q15`)

## 1. Identity, Isoforms, and Chromosomal Duplication Context

- **Gene / Protein**: Human `SMG1` (`HGNC:30045`; aliases `ATX`, `KIAA0421`, `LIP`), encoding the 3,661-residue (~410 kDa) Serine/threonine-protein kinase SMG1 (`UniProtKB:Q96Q15`, EC 2.7.11.1), the sole mammalian PIKK dedicated to nonsense-mediated mRNA decay (NMD) [PMID:11331269, PMID:11544179].
- **Historical sequence & locus notes**:
  - Denning et al. (`PMID:11331269`) initially sequenced an N-terminally truncated 3,031-aa cDNA (`Q96Q15-3`), whereas Yamashita et al. (`PMID:11544179`) and subsequent full-length cryo-EM structures (`PMID:31729466`, `PMID:31792449`, `PMID:32469312`) established the canonical 3,661-aa isoform (`Q96Q15-1`).
  - Chromosome 16p12.3-13.11 segmental duplications harbor multiple `SMG1P*` (`BOLA2-SMG1P6`, `SMG1P1`-`SMG1P7`) transcribed pseudogenes (`PMID:11948212`, `PMID:15616553`); only `SMG1` (`Q96Q15`) encodes the functional full-length PIKK enzyme.

## 2. Active-Site Conservation & Resolution of PANTHER 19.0 C-Insertion MSA Shift

- In PANTHER 19.0, human `SMG1` (`Q96Q15`) belongs to **`PANTHER:PTHR11139:SF71`** (*SERINE_THREONINE-PROTEIN KINASE SMG1*, clade root `PTN001673341`).
- **Critical alignment finding (`interpro/panther/PTHR11139/PTHR11139-bioinformatics/RESULTS.md`)**:
  - In raw PANTHER 19.0 MSA columns (`PTHR11139.AN.fasta`), 16 vertebrate/metazoan `SF71` members including human `Q96Q15` appear misaligned at the PIKK catalytic columns (`A3340`, `E3491`, `T3493`, `L3496`, `L3510`) because vertebrate SMG1 possesses a unique ~1,165-residue **C-terminal insertion (`C-insertion`, aa 2464-3628)** between its PI3K/PI4K kinase domain (`aa 2124-2463`) and its C-terminal FATC helix (`aa 3629-3661`). PANTHER anchored the FATC helix and aligned the preceding C-insertion (`~3300-3530`) against the kinase domain of other PIKKs while excising SMG1's true kinase domain (`2124-2463`) as an unaligned insertion.
  - Full-length sequence and cryo-EM structures (`PMID:31729466`, `PMID:31792449`, `PMID:32469312`, `PMID:34698635`) confirm 100% conservation of the canonical PIKK catalytic machinery in human `Q96Q15`:
    - **N-lobe ATP-coordinating lysine**: **`Lys2155` (`K2155`)**
    - **Catalytic loop (`DRHxxN`)**: **`2335-DRHLDN-2340`** (`Asp2335` catalytic base — `D2335A` abolishes autophosphorylation and UPF1 kinase activity, `PMID:11331269`, `PMID:11544179`; `His2337`; `Asn2340` Mg2+ ligand)
    - **Activation-segment Mg2+-chelating motif**: **`2352-HIDYN-2356`** (`Asp2354` at the invariant +19 spacing after `Asp2335`)
    - **Inositol hexaphosphate (`InsP6`) cofactor pocket**: conserved between the FAT and kinase domains (`PMID:31792449`).

## 3. Holoenzyme Regulation & Cellular Functions

1. **Nonsense-Mediated mRNA Decay (`GO:0000184`, `GO:2000622`, `GO:1902554`)**:
   - SMG1 assembles with regulatory subunits `SMG8` and `SMG9` into the heterotrimeric **SMG1C** serine/threonine protein kinase complex (`ComplexPortal:CPX-2827`, `GO:1902554`) (`PMID:19417104`, `PMID:31729466`, `PMID:31792449`).
   - Within isolated SMG1C, kinase activity is restrained by dual autoinhibition: SMG8's C-terminal kinase inhibitory domain (KID) caps the catalytic pocket (`PMID:31729466`), and SMG1's own C-insertion blocks the substrate-binding path in an SMG8-stabilized conformation (`PMID:34698635`).
   - At premature termination codons (PTCs) on cytosolic ribosomes (`GO:0005829`), SMG1C joins `UPF1` and release factors `eRF1`/`eRF3` to form the transient **SURF** complex (`PMID:16452507`), scaffolded by `DHX34` (`PMID:25220460`, `PMID:26841701`) and `RUVBL1`-`RUVBL2` (`PMID:20371770`, `PMID:33205750`). Engagement of a downstream exon junction complex (EJC) via `UPF2`/`UPF3B` triggers conversion to the **DECID** complex, relieving autoinhibition so SMG1 phosphorylates UPF1 at N- and C-terminal `[ST]-Q` motifs (recognizing Gln at +1 and hydrophobic residues at -1, `PMID:32469312`), licensing SMG6 endonucleolytic cleavage and SMG5-SMG7-mediated decay (`PMID:14636577`, `Reactome:R-HSA-927802`).
2. **Genotoxic Stress & Telomeric TERRA Homeostasis (`GO:0006974`, `GO:0032204`)**:
   - Nuclear/nucleoplasmic pools of SMG1 (`PMID:14636577`, `PMID:15175154`, `GO_REF:0000052`) are activated by ionizing radiation and UV/DSBs to phosphorylate `TP53` at Ser15 and `UPF1`, protecting cells against spontaneous DNA damage (`PMID:15175154`, `PMID:21701263`).
   - SMG1 also enriches at mammalian chromosome ends by ChIP, negatively regulates telomeric chromatin retention of `TERRA` lncRNA, and prevents sudden telomere loss (`PMID:17916692`).

## 4. Key Curatorial Corrections & `source_defects`

- **`GO:0046854` (`phosphatidylinositol phosphate biosynthetic process`, `IDA`, `PMID:11331269`, `UniProt`) -> `REMOVE` + `UNIPROT` `source_defects`**:
  - SMG1 is a *protein* serine/threonine kinase (`EC 2.7.11.1`) of the PIKK superfamily and lacks lipid kinase activity; Denning et al. (`PMID:11331269`) assayed protein phosphorylation of PHAS-1 and hUPF1, never phosphatidylinositol phosphate biosynthesis.
- **`GO:0006406` (`mRNA export from nucleus`, `TAS`, `PMID:16488880`, `UniProt`) -> `REMOVE` + `UNIPROT` `source_defects`**:
  - Derived from a speculative background sentence in Azzalin & Lingner (`PMID:16488880`: `"The NMD machinery is also thought to coordinate mRNA nuclear export and translation"`); the paper studied UPF1/ATR in S-phase DNA replication and did not assay SMG1 in nuclear mRNA export.
- **`GO:0042162` (`telomeric repeat DNA binding`, `IDA`, `PMID:17916692`, `BHF-UCL`) -> `MARK_AS_OVER_ANNOTATED`**:
  - Azzalin et al. (`PMID:17916692`) showed ChIP enrichment of SMG factors at telomeres and regulation of TERRA chromatin association in vivo, which reflects indirect recruitment to telomeric chromatin/RNPs rather than direct selective binding to telomeric repeat DNA sequences.
- **`GO:0005737` (`cytoplasm`) -> `TOO_GENERAL`**:
  - Per `cytoplasm_policy.py`, cytosolic NMD localization (`GO:0005829` `cytosol`, `ACCEPT` and listed in `core_functions.locations`) entails `located_in GO:0005737`.
- **Audit of `SMG1-deep-research-affinage.md` (`https://affinage.wi.mit.edu/api/gene/SMG1`)**:
  - High-quality mechanistic prose covering UPF1 `SQ` recognition (`PMID:32469312`), SMG8 KID + SMG1 C-insertion dual autoinhibition (`PMID:31729466`, `PMID:34698635`), `InsP6` cofactor binding (`PMID:31792449`), DHX34 scaffolding (`PMID:26841701`), and CK2-TELO2-R2TP stabilization (`PMID:20864032`).
  - Defects recorded in `references[].reference_review.source_defects`:
    1. `WRONG_STATEMENT` (`LABEL_WITHOUT_DEFINITION`) on `mechanism_profile.molecular_activity`: asserts `GO:0140657 ATP-dependent activity` (which GO restricts to reactions energetically coupled to ATPase hydrolysis such as motors/helicases/chaperones, excluding kinases that use ATP as a phosphoryl donor) while omitting `GO:0004674` / `GO:0016301`.
    2. `MISSING_STATEMENT` on `mechanism_profile.localization`: lists only `GO:0005829 cytosol`, omitting documented nuclear/nucleoplasmic SMG1 pools (`GO:0005634` / `GO:0005654`) despite citing nuclear DSB signaling (`R-HSA-73894`, `PMID:21701263`).
    3. Mixes non-human *C. elegans* `smg-1` (`PMID:15314158`), mouse `Smg1` (`PMID:20566848`, `PMID:23277562`), and moss *Physcomitrella patens* `SMG1` (`PMID:24103012`, `PMID:29596649`) rows into a nominally human-only record while omitting landmark human discovery papers (`PMID:11544179`, `PMID:16452507`, `PMID:19417104`).
