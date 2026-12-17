# ATPsyndelta (Drosophila melanogaster) Curation Notes — Batch 60 (`PANTHER:PTHR13822`)

## Gene & Orthology Summary
- **Symbol / FlyBase / UniProt**: `ATPsyndelta` (`CG2968`, synonyms `ATP5D`, `ATPD`, `l(1)G0230`), `FlyBase:FBgn0028342`, `UniProtKB:Q9W2X6` (`SV=1`, 157 aa).
- **PANTHER Family / Subfamily**: `PANTHER:PTHR13822` (*`ATP SYNTHASE DELTA/EPSILON CHAIN`*), `PTHR13822:SF7` (*`ATP SYNTHASE SUBUNIT DELTA, MITOCHONDRIAL`*).
- **MOD Description Check**: `mod_description_deep_research DROME ATPsyndelta` confirmed that FlyBase currently provides no hand-written gene summary for `FBgn0028342` (only the automated GO-derived Alliance summary, which is excluded as circular).
- **Sequence & Structural Conservation**:
  - Shares 51% sequence identity over 136 aligned columns with human `ATP5F1D` (`UniProtKB:P30049`) and 41% identity with yeast `ATP16` (`UniProtKB:Q12165`).
  - Carries a basic N-terminal mitochondrial targeting presequence (`1-20`, `MSFVKNARLLAARGARLAQN`) followed by the conserved N-terminal antiparallel beta-sandwich (`Pfam:PF02823`, residues `27-109`) and C-terminal alpha-helical hairpin.
  - Strictly retains the Fo c-ring coupling loop (`His62`/`Pro64` in `61-KHVPT-65`, corresponding to `P30049:His73/Pro75`) and the beta-sandwich hydrophobic core residues mutated in human MC5DN5 (`Pro71` and `Val95`, corresponding to `P30049:Pro82` and `Val106`) [PMID:29478781; file:interpro/panther/PTHR13822/PTHR13822-bioinformatics/RESULTS.md].
  - Lacks the bacterial `atpC` C-terminal `I(L)DXXRA` regulatory ATP-binding motif (`114-IDANEA-119`, carrying `Glu118` at the `P0A6E6:Arg94` position) and co-assembles with supernumerary mitochondrial epsilon (`ATPsynepsilon`/`sun`, `CG9032`, `UniProtKB:Q9VXN2`).

## Functional & Genetic Evidence in Drosophila
- **Cross-species functional complementation (`PMID:29478781`)**: RNAi knockdown of `ATPsyndelta` (`ATPsynδ`) in developing *Drosophila* eyes and brains causes near-complete loss of the fly head, and ubiquitous knockdown causes developmental lethality; expression of wild-type human `ATP5F1D` completely rescues the head phenotype, whereas MC5DN5 missense alleles (`p.Pro82Leu`, `p.Val106Gly`) yield only partial rescue with glossy eyes and antennal defects.
- **Mitochondrial proteomics & Complex V characterization**: Identified directly in purified third-instar larval mitochondria (`PMID:16212416`), purified *Drosophila* F-ATPase dimers (`PMID:25550160`), and required alongside other Complex V subunits for male germ-cell maturation (`PMID:30628672`) and follicle-cell mitochondrial cristae morphogenesis (`PMID:26246606`).
- **Interactome studies (`PMID:37061542`, `PMID:38944040`)**: Both FlyBi Y2H and DPIM2 AP-MS detect direct interaction with `UniProtKB:Q9VXN2` (`ATPsynepsilon`/`stunted`, `CG9032`), the supernumerary mitochondrial central-stalk partner.

## Key Annotation & Source-Defect Decisions
1. **Bare `GO:0005515` (`protein binding`) `IPI` rows (`PMID:37061542`, `PMID:38944040` with `Q9VXN2`)**: `REMOVE` per repository `protein_binding_policy` (co-assembly within the central stalk is captured by `part_of GO:0045259`).
2. **`InterPro` `IEA` `enables GO:0046933` (`GO_REF:0000002`, `InterPro:IPR001469`)**: `ACCEPT` the core holoenzyme rotary activity term (matching the `IBA`, `ISS`, and `NAS` `contributes_to` rows), with a `CONFIRMED` `WRONG_QUALIFIER` `source_defect` (`enables` -> `contributes_to`).
3. **UniProt ARBA Text Defect in `ATPsyndelta-uniprot.txt` (`UniProtKB:Q9W2X6`)**: `CC:FUNCTION` (`ARBA:ARBA00056834`) propagates the typographical error `"a membrane F(1) domain - the membrane proton channel"` instead of `"a membrane F(0) domain - the membrane proton channel"` (contradicting `CC:SUBUNIT` directly below). Recorded as a `CONFIRMED` `WRONG_STATEMENT` `source_defect`.
