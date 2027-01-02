# Curation Notes: Drosophila melanogaster Sgf11 (`UniProtKB:Q9VVR6`)

## Summary & Domain Architecture
- **Gene / Protein**: `Sgf11` (`CG13379`; `FB:FBgn0036804`; `UniProtKB:Q9VVR6`, sequence version 2, 196 aa; classified in `PANTHER:PTHR46367:SF1` via UniProt/InterPro HMM scan, out-of-tree in PANTHER 19.0 reference proteome slice).
- **Conserved Motifs (`survey.tsv`)**:
  - N-terminal `e(y)2` (`Sus1`/`ENY2`)-binding helix + conserved `90:PNLDIFG` linker.
  - `ZnF-Sgf11` C2HC zinc finger at `Cys108`, `Cys111`, `His123`, `Cys127` (`108-127:CPNCDRLVAAARFAPHLEKC`; UniProt `FT ZN_FING 106..127` starts at `Pro106`), conserving the nucleosome acidic-patch-docking basic triad `Arg113`, `Arg119`, `Lys126`.
  - Lacks the C-terminal `SCA7` C3H zinc finger (`SCA7 = NONE`), a secondary loss shared across all Dipteran/Hexapod members (`AEDAE/Sgf11` `Q17CJ5`, `ANOGA` `Q7PPB6`, `APIME` `A0A7M7SQ47`, `DAPPU` `E9GT35`) in `PTHR46367`.

## Key Literature Synthesis
1. **SAGA DUBm assembly, H2Bub1 deubiquitination & visual-system axon targeting (`PMID:18188155`, `PMID:24493646`)**:
   - Weake et al. (`PMID:18188155`, 2008) showed `Sgf11` physically interacts with the ubiquitin protease `Nonstop` (`FB:FBgn0013717`, ortholog of `Ubp8`/`USP22`) within *Drosophila* SAGA, is required for SAGA-mediated histone H2B deubiquitination, regulates SAGA target gene expression, and causes photoreceptor R1-R6 lamina/medulla axon-targeting defects identical to `nonstop` mutants when mutated.
   - Mohan et al. (`PMID:24493646`, 2014) purified the *Drosophila* SAGA DUB module (`Nonstop` + `Sgf11` + `e(y)2`, anchored to SAGA by `Ataxin-7`) and demonstrated that recombinant DUBm (`Nonstop`/`Sgf11`/`e(y)2`) is enzymatically active in deubiquitinating H2Bub1 in vitro even when released from SAGA upon `Ataxin-7` loss.
2. **Tissue-specific Pol II gene activation (`PMID:21764853`, `PMID:27261002`)**:
   - Weake et al. (`PMID:21764853`, 2011) purified SAGA from late-stage *Drosophila* embryonic muscle and neurons, showing Sgf11 is a stoichiometric nuclear SAGA subunit that colocalizes with RNA polymerase II across transcribed sequences and whose DUB activity is required for full expression of tissue-specific SAGA-bound genes.
3. **DUBm-independent Cbp80/AMEX mRNA nuclear export function (`PMID:22989713`)**:
   - Gurskiy et al. (`PMID:22989713`, 2012) discovered that in addition to its SAGA-associated DUBm pool, a DUBm-independent pool of `Sgf11` directly binds `Cbp80` (cap-binding complex subunit, without `Nonstop` or `e(y)2`), is recruited to nascent `hsp70` mRNA in an RNase-sensitive, Cbp80-dependent manner, binds `hsp70`, `Ras2`, and `tubulin` mRNAs, interacts with `Xmas-2` of the `AMEX` (`TREX-2`) mRNA export complex, colocalizes with NPCs at the nuclear periphery and shows both nuclear and dot-like cytoplasmic distribution, and is essential for nuclear export of `hsp70` and bulk poly(A)+ mRNA upon RNAi knockdown (whereas `Nonstop` RNAi has no mRNA export defect).

## Audit of FlyBase Gene Description (`Sgf11-deep-research-flybase.md`)
- **Text**: *"SAGA associated factor 11kDa (Sgf11) encodes a component of the highly conserved Spt-Ada-Gcn5 Acetyltransferase (SAGA) chromatin modifying complex. This complex is responsible for acetylation of histones and deubiquitination of the product of His2B at active promoters. The product of Sgf11 is a component of the deubiquitinase module, interacts with the non-stop deubiquitinase, and is essential for non-stop enzymatic activity in vitro."*
- **Verdict**: `relevance: HIGH`, `correctness: VERIFIED` for all stated claims (traced to `PMID:18188155` and `PMID:24493646`), with one `MISSING_STATEMENT` `source_defects` entry on `FLYBASE` (`record: FB:FBgn0036804`, `slot: MOD_provided_gene_description`, `requested_change: ADD`) because the summary omits Sgf11's experimentally established DUBm-independent role in `Cbp80`- and `AMEX`-associated mRNA export from the nucleus (`PMID:22989713`) and photoreceptor axon guidance (`PMID:18188155`).

## Existing Annotation Decisions (22 GOA Rows)
- **Core Retained (`ACCEPT`)**: `GO:0000124` (`SAGA complex`), `GO:0071819` (`DUBm complex`), `GO:0003713` (`transcription coactivator activity`), `GO:0005634` (`nucleus`), `GO:0005654` (`nucleoplasm`), `GO:0008270` (`zinc ion binding`), and `GO:0045893` (`positive regulation of DNA-templated transcription`).
- **`KEEP_AS_NON_CORE`**:
  - `GO:0006406` (`mRNA export from nucleus`, `IEA` `UniRule:UR000161210`) — verified in *Drosophila* S2 cells by RNAi + oligo(dT)/`hsp70` FISH (`PMID:22989713`) as a specialized DUBm-independent moonlighting role.
  - `GO:0005737` (`cytoplasm`, `IEA`) — verified by nuclear/cytoplasmic biochemical fractionation and immunofluorescence in S2 cells (`PMID:22989713`).
- **`MODIFY`**:
  - `GO:0005515` (`protein binding`, `IPI` `PMID:18188155` with `FB:FBgn0013717` `nonstop`) -> `GO:0035800` (`deubiquitinase activator activity`).
  - `GO:0006325` (`chromatin organization`, `IMP` `PMID:18206972`) -> `GO:0035520` (`monoubiquitinated protein deubiquitination`), capturing the specific SAGA DUBm histone H2B/H2A deubiquitination process underlying heterochromatin/PEV modulation (`PMID:18206972`, `PMID:18188155`).
  - `GO:0006355` (`regulation of DNA-templated transcription`, `IMP` `PMID:18188155`) -> `GO:0006357` (`regulation of transcription by RNA polymerase II`), since SAGA/Sgf11 regulates RNA Pol II protein-coding target genes (`PMID:18188155`, `PMID:21764853`).
- **`TOO_GENERAL`**: `GO:0070461` (`SAGA-type complex`, `ARBA:ARBA00029111` `IEA`) — subsumed by `GO:0000124`.
- **`MARK_AS_OVER_ANNOTATED`**: `GO:0005643` (`nuclear pore`, `qualifier: part_of`, `IEA` `UniRule:UR000161210`) — Sgf11 transiently colocalizes with NPCs at the nuclear periphery via AMEX/SAGA (`PMID:22989713`) and is not a structural subunit (`part_of`) of the nuclear pore complex.
- **`REMOVE`**: `GO:0005515` (`protein binding`, `IPI` `PMID:38944040` with `UniProtKB:Q9VYX1` `e(y)2`) — removed under the generic `GO:0005515` policy (DUBm complex membership with `e(y)2` is captured by `GO:0071819`).
- **Proposed `NEW` Annotation**: `GO:0031491` (`nucleosome binding`, `ISS` with `UniProtKB:Q03067`, `PMID:26912860`) based on conservation of all three basic nucleosome acidic-patch-docking residues (`Arg113`, `Arg119`, `Lys126`), alongside `GO:0035520` (`monoubiquitinated protein deubiquitination`) and `GO:0035800` (`deubiquitinase activator activity`) captured via `MODIFY` above.
