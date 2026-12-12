# Curation Notes for *Drosophila melanogaster* `Atat` (`UniProtKB:Q9VSY4`)

## 1. Identity, Dipteran Duplication (`Atat` vs `lky`), and Active-Site Pocket Substitution
- **Gene / Protein**: *Drosophila melanogaster* `Atat` (`FB:FBgn0035989`, `CG3967`, also published as `dTAT` / `Atat1`), canonical `UniProtKB:Q9VSY4` (`sequence_version: 2`, 461 aa; alternative splice isoform `Q9VSY4-2` 412 aa varies only in the far C-terminus `413-461`), leaf `PTN000269123` in `PANTHER:PTHR12327:SF0`.
- **MOD description check**: `mod_description_deep_research` confirmed FlyBase currently provides no hand-written curated gene summary for `FB:FBgn0035989` (`no_curated: 1`).
- **Dipteran paralog context (`Atat` `Q9VSY4` vs `lky` `Q9W5X9`)**:
  - `Atat` (`Q9VSY4`, 461 aa, 267-aa C-tail) diverged from `leaky` (`lky` / `CG17003` / `Atat2`, `UniProtKB:Q9W5X9`, `FB:FBgn0031082`, 287 aa, 89-aa C-tail) at dipteran duplication node `PANTHER:PTN000269121` (`46.8%` alignment identity).
  - `Atat` is the ubiquitous/neuronal major somatic alpha-tubulin K40 acetyltransferase required for dendritic microtubule mechanical resilience, NOMPC mechanotransduction, and central spindle microtubule acetylation (`PMID:30355484`, `PMID:36302967`), whereas `lky` (`Q9W5X9`) is specialized for alpha-tubulin K40 acetylation in early female germline cells of the *Drosophila* ovary (`PMID:36342916`).
- **Active-site coordinates (`Q9VSY4`, `sequence_version: 2`, 1-based)**:
  - Retains `Gln57` (`Q57` = human `Q58`), `Asp122`-`Phe123` (`D122`/`F123` = `D123`/`F124`), `130-QRHGHGR-136` (`Q130`, `R131`, `G133`, `G135` = `Q131`, `R132`, `G134`, `G136`), `Asp156`-`Arg157` (`D156`/`R157` = `D157`/`R158`), `Lys161` (`K161` = `K162`), and `Asn181`-`Phe182` (`N181`/`F182` = `N182`/`F183`).
  - **Natural pocket substitution (`C120S`)**: Carries **`Ser119`** (`SUBSTITUTED` at human `Cys120` in `#oxyanion_accoa_pocket`, while paralog `lky` `Q9W5X9` carries `Ala123`). Robust catalytic activity of both *Drosophila* paralogs in vivo and in vitro confirms that `Cys120` (>10.6 A from the bisubstrate amide in `PDB:4PK3`, `PMID:24906155`) is not a required catalytic residue.

## 2. Key Curation Decisions
1. **Core Functions (`ACCEPT` + `NEW` `GO:0071929`)**:
   - `GO:0019799` (`tubulin N-acetyltransferase activity`: `IMP` `PMID:30355484`, `IMP` `PMID:36302967`, `IBA` `GO_REF:0000033`, `IEA` `GO_REF:0000120`) and `GO:0005874` (`microtubule`: `IEA` `GO_REF:0000002`) are `ACCEPT`ed.
   - **Missing core BP (`NEW` `GO:0071929` `alpha-tubulin acetylation`)**: Despite two `IMP` rows for `GO:0019799`, `Atat-goa.tsv` lacks `GO:0071929` (`alpha-tubulin acetylation`). Added as `NEW` (`IMP`, `involved_in`), directly supported by loss of alpha-tubulin K40 acetylation across peripheral sensory neurons and central spindles upon `Atat` knockout or depletion (`PMID:30355484`, `PMID:36302967`).
2. **Non-Core & Over-Annotated Phenotype Rows**:
   - `GO:0000226` (`microtubule cytoskeleton organization`), `GO:0070507` (`regulation of microtubule cytoskeleton organization`), and `GO:0048666` (`neuron development`) are `KEEP_AS_NON_CORE` (`Atat` maintains microtubule integrity under mechanical load in sensory dendrites, `PMID:30355484`).
   - `GO:0048149` (`behavioral response to ethanol`, `IMP` `PMID:19951294`): Derived from a genome-wide P-element/transposon behavioral screen of 61 ethanol-regulated candidate genes (`CG3967` listed in supplementary tables of Kong et al. 2010) without molecular complementation, clean allele verification, or follow-up linking K40 tubulin acetylation to ethanol sedation/tolerance. Marked `MARK_AS_OVER_ANNOTATED`.
