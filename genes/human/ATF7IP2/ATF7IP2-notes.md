# Curation Notes: Human `ATF7IP2` (`MCAF2`, `UniProtKB:Q5U623`, `PANTHER:PTHR23210:SF23`)

## 1. Gene & Protein Summary
- **Accession / Sequence**: `UniProtKB:Q5U623` (`SV=2`, 682 aa), human `ATF7IP2` (`MCAF2`, *MBD1-containing chromatin-associated factor 2*), member of therian germline-enriched paralogous subfamily `PANTHER:PTHR23210:SF23`.
- **Domain & Motif Architecture** (`interpro/panther/PTHR23210/PTHR23210-bioinformatics/RESULTS.md` and `ATF7IP2-phylo.yaml`):
  - **Zero intrinsic catalytic domains**: Lacks any `SET` methyltransferase catalytic domain (`0/55` in `PTHR23210`) or P-loop NTPase domain (`0/55`).
  - **Conserved N-terminal H3K9-mimic motif** (`14-ARKT-17`; `Lys16`–`Thr17` retained at `Q5U623` positions 16–17).
  - **Central `SETDB1`-binding coiled-coil (`Domain 1`, aa 285–508; core 2:1 interface `Phe337`, `Cys353`, `Ile368`, `Leu371`, `PF16788`/`IPR031654`)**: Directly binds `SETDB1` in a 2:1 `ATF7IP2:SETDB1` heterotrimeric coiled-coil (`PDB:8WWT`, `PMID:40339988`) and recruits `SETDB1` alongside `MBD1` [PMID:15691849, PMID:40339988].
  - **Conserved `SIM` motif** (`503-IIDLT-507`; `Ile503`, `Ile504`, `Asp505`, `Leu506` retained).
  - **C-terminal `FN3` domain (`Domain 2`, aa 568–681, `PF00041`/`IPR003961`)**: Retains all six invariant hydrophobic/basic pocket positions (`Trp596`, `Tyr611`, `Trp626`, `Leu637`, `Phe654`, `Arg664`) and directly binds `MBD1` and `SP1` [PMID:15691849].

## 2. Experimental Characterization & Knowledge Gaps
- **Direct human biochemical characterization**: Ichimura et al. (`PMID:15691849`) cloned human `MCAF2`/`ATF7IP2` (`Q5U623`), demonstrated nuclear euchromatic and heterochromatic localization, direct binding of Domain 1 to `SETDB1` and Domain 2 (`FN3`) to `MBD1` and `SP1`, siRNA knockdown-induced loss of `MBD1`/`MCAF1`/`SETDB1` recruitment at heterochromatin, and transcriptional repression when tethered via GAL4 in human cells. Pan et al. (`PMID:40339988`) solved the 2.38 Å crystal structure of the human 2:1 `ATF7IP2:SETDB1` complex (`PDB:8WWT`) and showed conserved hydrophobic coiled-coil assembly essential for `SETDB1` nuclear localization.
- **Germline / meiotic specialization in mammals**: While mouse `Atf7ip2` (`Q3UL97`) is genetically established as essential for male meiosis I, meiotic sex chromosome inactivation (`MSCI`), and germline transposable element silencing (`PMID:37542719`, `PMID:38383062`), direct loss-of-function genetics of `ATF7IP2` in human spermatogenesis and human male infertility remain uncharacterized in primary literature (recorded in `knowledge_gaps`, without transferring mouse-only meiotic phenotypes as `NEW` human annotations).

## 3. Audit of External Provider Deep Research (`ATF7IP2-deep-research-affinage.md`)
- Source: `https://affinage.wi.mit.edu/api/gene/ATF7IP2` (cached verbatim in `genes/human/ATF7IP2/ATF7IP2-deep-research-affinage.md`).
- Defects recorded in `references[].reference_review.source_defects`:
  1. `WRONG_STATEMENT` (`slot: molecular_activity`): Asserts `- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0140110 transcription regulator activity, GO:0060090 molecular adaptor activity`, falsely attributing intrinsic protein-modifying catalytic activity (`GO:0140096`) to non-catalytic `ATF7IP2` (`Q5U623`, 682 aa), which lacks any `SET` or catalytic fold (`0/55` in `PTHR23210`) and acts as a non-catalytic 2:1 coiled-coil cofactor of `SETDB1` [PMID:15691849, PMID:40339988].
  2. `OUTDATED_STATEMENT` (`slot: dated_findings`): Retains superseded bioRxiv preprint `PMID:37873266` as a separate discovery entry alongside its peer-reviewed *Genes & Development* publication `PMID:38383062`.

## 4. Key GOA Annotation Decisions
- **`GO:0005634` (`nucleus`, `IBA` & `IEA`)**: `ACCEPT` — confirmed in human cells by immunofluorescence (`PMID:15691849`) and structural/cellular nuclear retention assays (`PMID:40339988`).
- **`GO:0005667` (`transcription regulator complex`, `IBA`)**: `ACCEPT` — forms the 2:1 `ATF7IP2:SETDB1` complex (`PMID:15691849`, `PMID:40339988`).
- **`GO:0003712` (`transcription coregulator activity`, `IBA`)**: `ACCEPT` — PAINT clade evidence stops at `GO:0003712`, which accurately captures nuclear coregulator function.
- **`GO:0006355` (`regulation of DNA-templated transcription`, `IBA`)**: `TOO_GENERAL` — subsumed by `GO:0045892` / `GO:0031507` / corepressor function demonstrated in human cells (`PMID:15691849`).
- **Proposed `NEW` annotations**: `GO:0003714` (`transcription corepressor activity`, `PMID:15691849`) and `GO:0031507` (`heterochromatin formation`, `PMID:15691849`), plus `contributes_to_molecular_function: GO:0046974` (`histone H3K9 methyltransferase activity`) in `core_functions`.
