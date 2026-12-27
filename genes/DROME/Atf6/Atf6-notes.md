# Curation Notes for *Drosophila melanogaster* `Atf6` (`UniProtKB:Q8SX87`)

## 1. Gene, Accession, and MOD Description Audit
- **Locus**: `FlyBase:FBgn0033010` (`CG3136`), symbol `Atf6`, 741 aa.
- **Canonical PANTHER / GOA Accession (`UniProtKB:Q8SX87`) vs Unlinked Duplicate (`UniProtKB:A1Z6E3`)**:
  - `UniProtKB:Q8SX87` (`SV=1`, 741 aa, `CRC64: 0423F67EADD5772A`, TrEMBL) carries `DR FlyBase; FBgn0033010; Atf6.`, `DR AGR; FB:FBgn0033010`, `DR PANTHER; PTHR46164:SF3`, and all 10 GOA annotations (including the 5 `PTN005284906` IBAs). A second unreviewed TrEMBL entry (`UniProtKB:A1Z6E3`) encodes the identical 741 aa sequence from genome re-import without `DR FlyBase` or IBA projections; `Q8SX87` is curated here to match `PTHR46164` and FlyBase/GOA.
- **FlyBase MOD Description Check**:
  - Running `python -m ai_gene_review.etl.mod_description_deep_research DROME Atf6` returned `('no_curated', None, 'FB:FBgn0033010 has no curated description')`, confirming FlyBase/Alliance currently has no hand-written `MOD_provided_gene_description` for `FBgn0033010` (so no `Atf6-deep-research-flybase.md` file is emitted).

## 2. Sequence & Domain Architecture (`PTHR46164-bioinformatics/RESULTS.md`)
- *Drosophila* `Atf6` (`Q8SX87`, leaf `PTN000537139` under Eumetazoa `PTN001882766`, `PTHR46164:SF3`) conserves the complete Eumetazoan type-II ER-transmembrane UPR sensor architecture:
  1. **Cytosolic bZIP DNA-binding and coiled-coil domain (`FT DOMAIN 286..337`, `COILED 302..336`)**: Conserves 5/5 canonical DNA-contacting basic residues (`N294/R295/A298/S301/R302` in `RMIKNRESASLSRKKRKEY`) and leucine-zipper heptads (`L312/L326/L333`).
  2. **Post-bZIP single-pass type-II transmembrane helix (`391..411` `VAILFAMAFVVSLNAGNFQKY`; peak 19-aa window `385..403`, KD19 = 1.637)** with intramembrane polar S2P-destabilizing Asn pair (`N404/N407` aligned to human `P18850` `N391/P394`). Because `Q8SX87` is still in TrEMBL, `Atf6-uniprot.txt` lacks a manual `FT TRANSMEM` line and only maps generic `GO:0016020` (*membrane*) via `UniProtKB-SubCell:SL-0162`.
  3. **Luminal juxtamembrane S1P cleavage site (`N435-R436-R437-L438-L439` = `NRRLL`)**: 100% conservation of the canonical `R-x-x-L` / `R-R-x-L` S1P motif at MSA cols 401..404 (`R436/L439` aligned to human `P18850` `R416/L419`).
  4. **Conserved luminal ER-stress disulfide cysteines (`C508` and `C667`)**: Aligned at MSA cols 455 and 607 to human `P18850` `C467` and `C618` (`MIQVDCEVF` vs human `MMQIDCQVM`).

## 3. Literature Evidence in *Drosophila*
- **[PMID:30210580](https://pubmed.ncbi.nlm.nih.gov/30210580/) (Allen & Seo 2018, *J Mol Signal*)**: Demonstrates directly in *Drosophila* S2R+ cells via RNAi and overexpression that ER-stress-inducing drugs (thapsigargin, tunicamycin, DTT) activate TORC1/S6K signaling in an `Atf6`-dependent manner and that knockdown of both *Drosophila* Site-1 and Site-2 proteases (`S1P`/`S2P`) blocks ER-stress-induced TOR activation ("Activating transcription factor 6 (Atf6), a major stress-responsive ER transmembrane protein, is responsible for ER stress-induced TOR activation. Supporting the finding, we further show that knocking down of both site-1/2 proteases (S1P/S2P), Atf6 processing enzymes, are necessary to connect the two pathways.").
- **[PMID:36741393](https://pubmed.ncbi.nlm.nih.gov/36741393/) (Kang et al. 2023 / *Drosophila* ER stress context)**: Contextualizes canonical UPR branches in *Drosophila* tissues alongside IRE1/Xbp1 and PERK.

## 4. GOA Curation Decisions
- **ACCEPT** `GO:0000978`, `GO:0000981`, `GO:0003700`, `GO:0043565`, `GO:0005634` (IBA & IEA), `GO:0006355`, `GO:0006357`, `GO:0030968`: All 9 rows accurately capture the conserved nuclear bZIP Pol II transcription factor and ER unfolded protein response transducer functions of *Drosophila* Atf6.
- **TOO_GENERAL** on `GO:0016020` (*membrane*, IEA `UniProtKB-SubCell:SL-0162`) — or **MODIFY** to `GO:0005789` (*endoplasmic reticulum membrane*) if consistent with row evidence; per the 2026-11-14 maintainer ruling in `AGENTS.md`, because an automated `UniProtKB-SubCell:SL-0162` (`GO_REF:0000044`) mapping stops at generic `membrane` while primary *Drosophila* literature (`PMID:30210580`) and Eumetazoan orthology establish `GO:0005789` (*endoplasmic reticulum membrane*, proposed as `NEW`), `GO:0016020` is marked `TOO_GENERAL` (and `NEW` annotations are proposed for `GO:0005789` *endoplasmic reticulum membrane*, `GO:0005794` *Golgi apparatus*, and `GO:0036500` *ATF6-mediated unfolded protein response*).
