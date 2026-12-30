# ATXN3L (Ataxin-3-like protein) — Gene Review Notes

UniProt: `Q9H3M9` | HGNC: `ATXN3L` (`HGNC:24173`) | Aliases: `ATX3L`, `MJDL`
Organism: *Homo sapiens* (`NCBITaxon:9606`) | PANTHER: `PANTHER:PTHR14159:SF0` (leaf `PTN002494143`)

## Evolutionary & Structural Context (`PTHR14159-bioinformatics/survey.tsv`)

- **Origin**: Intronless X-linked (`Xq22.3`) Catarrhini-specific retrocopy paralog of `ATXN3`, joining human `ATXN3` (`UniProtKB:P54252`, `PTN002494144`) at duplication node `PANTHER:PTN008351804` (`70.3%` full-length alignment identity over 340 columns; `85%` identity across the ~180-aa N-terminal Josephin domain [`PMID:21118805`]).
- **Sequence & catalytic residues** (`Q9H3M9`, 355 aa, `sequence_version: 2`, `max_kd19 = 1.195` at `74..92`):
  - Conserves the complete papain-like Josephin catalytic machinery: oxyanion-hole `Gln9` (`Q9`), catalytic nucleophile `Cys14` (`C14`), ubiquitin C-terminal cleft clamp `Ile77` (`I77`), hydrophobic-patch aromatic `Trp87` (`W87`), `Lys117` (`K117`), general base `His119` (`H119`), active-site wall `Trp120` (`W120`), and triad orienter `Asn134` (`N134`), verified in the 2.6-A covalent ubiquitin complex crystal structure (`PDB:3O65`, [`PMID:21118805`]).
  - Acquires three rate-enhancing substitutions relative to vertebrate `ATXN3`: `Phe12` (`S12F`, forming a hydrophobic lid with `Phe74`), `Leu59` (`R59L`), and `Ala60` (`T60A`), making the `ATXN3L` Josephin domain dramatically faster than `ATXN3` on K48-linked and K63-linked polyubiquitin chains [`PMID:21118805`].
  - Retains **2 UIMs** (`223..238:DQDEEDFQRALELSRQ` and `243..256:EDEHLRSTIELSMQ`) and a short non-expanded penta-glutamine run (`296..300:Q5`), while **losing UIM3** (`328..343` degenerated to `DISEGTVQAAVDTILE`) and **losing all arginines of the `282RKRR` VCP/p97-binding & nuclear-localization motif** (`280..283:KKIK`, `R=0`).

## Biochemical & Cellular Literature

1. **High-efficiency K48/K63 cysteine-type deubiquitinase (`PMID:21118805`)**:
   - Purified recombinant `ATXN3L` Josephin domain cleaves `Ub-AMC`, `Ub-His6`, unanchored `K48`-linked polyubiquitin chains (rank #1 among the four human Josephin domains), and `K63`-linked polyubiquitin chains (robust activity, rank #2 behind `JOSD2`). Supports `ACCEPT` on `GO:0004843` and `GO:0016579` plus `NEW` `IDA` annotations for `GO:1990380` (`K48-linked deubiquitinase activity`) and `GO:0061578` (`K63-linked deubiquitinase activity`).
2. **Direct KLF5 deubiquitination and stabilization (`PMID:26079537`)**:
   - Identified in an 87-DUB siRNA screen in HeLa cells and validated in basal-like breast cancer lines (`HCC1806`, `SUM1315`): purified bacterial `GST-ATXN3L` directly binds purified `KLF5-6xHis` in vitro, and full-length `ATXN3L` (but not Josephin-deleted `M4`) removes polyubiquitin chains from `KLF5`, blocking `WWP1`- and `FBW7`-mediated proteasomal degradation and promoting cell proliferation. Notably, tested anti-ATXN3L antibodies failed to detect endogenous `ATXN3L` protein (`PMID:26079537`), leaving endogenous subcellular localization experimentally undetermined.
3. **HGF/Met epithelial scattering & PTEN/PTENP1 mRNA screens (`PMID:19699092`, `PMID:24292675`)**:
   - `ATXN3L` siRNA knockdown in `A549` cells causes flat cell morphology, loss of cell-cell contacts without HGF, and defective HGF-induced scattering without altering Met, PI3K, or MAPK signaling (`PMID:19699092`), and elevates `PTEN` and `PTENP1` mRNA levels >=2-fold (`PMID:24292675`, Fig. 1 & Fig. 3c).

## GOA & PAINT Propagation Decisions (`PTHR14159-review.yaml` Alignment)

- **`ACCEPT`**: `GO:0004843` (`EXP`, `IBA`, `IDA`, `IEA`, `TAS` — `ATXN3L` is itself an experimental seed at `PTN000366325`) and `GO:0016579` (`IDA`, `IEA`, `TAS`).
- **`REMOVE` (5 over-propagated `PTN000366325` `IBA`s + 1 `IEA`)**: `GO:0005634` (`IBA` + `IEA` from `UniProtKB:Q9H3M9` `ECO:0000250`, recorded with a `UNIPROT` `WRONG_TERM` `source_defect`), `GO:0006515`, `GO:0043161`, `GO:1904262`, and `GO:1904294` — all propagated across the primate `PTN008351804` retrocopy duplication despite loss of UIM3 and `282RKRR -> 280KKIK`, absence of localization data, and opposing KLF5-stabilizing anti-proteasomal activity.
- **`MARK_AS_OVER_ANNOTATED`**: `GO:0005829` (`cytosol`, `TAS` from `Reactome:R-HSA-5688797`), assigned via a grouped 4-member Reactome reaction set without direct `ATXN3L` localization data.

## Affinage Deep-Research Audit (`ATXN3L-deep-research-affinage.md`)

- Recorded `relevance: HIGH`, `correctness: PARTIALLY_CORRECT` with **2 `AFFINAGE` `source_defects`**:
  1. `WRONG_TERM` on `molecular_activity` (`REPOINT` coarse `GO:0016787` to `GO:0004843`).
  2. `WRONG_STATEMENT` (`PARALOG_CONFLATION`) on `dated_findings.PMID_24292675`, which misattributes `ATXN3`-only cycloheximide `PTEN` protein-turnover, `Akt` phosphorylation, and cell-viability experiments to `ATXN3L` depletion.
