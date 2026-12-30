# Curation Notes for Drosophila melanogaster `CG15458` (`UniProtKB:Q9VR93`)

## Identity and MOD Check
- **Gene symbol**: `CG15458` (`FlyBase:FBgn0040651`; Swiss-Prot entry `ATPMK_DROME`, `UniProtKB:Q9VR93`, 63 aa, sequence version 1, X-chromosomal).
- **Alliance / FlyBase MOD description check**: Ran `python -m ai_gene_review.etl.mod_description_deep_research DROME CG15458`; Alliance API returned `no_curated` (`FB:FBgn0040651` has no hand-written FlyBase narrative summary). Per `AGENTS.md`, no `-deep-research-flybase.md` file was fabricated.

## Phylogenetic Context, Testis Specialization, and Sequence Features
- **PANTHER 19.0**: `PANTHER:PTHR34038` / `PTHR34038:SF1`, leaf `PTN002145743` under Diptera-specific duplication node `PTN002145741` (alongside somatic X-linked `Neb-cGP` / `Q9W2U8` and autosomal 3R 302-aa fusion paralog `CG15459` / `Q9VR92`).
- **Expression specialization**: Strongly enriched in mid-late elongation-stage spermatids in adult *Drosophila* testis (Bgee `FBgn0040651`; Tripoli et al. 2005 [PMID:15693940]; ComplexPortal `CPX-8619`, *Mitochondrial proton-transporting ATP synthase complex, testis-specific variant*). Notably, `CG15458` is one of the rare X-linked testis-biased OXPHOS duplicates in *D. melanogaster* (`Proteomes: UP000000803; Chromosome X`), likely expressed post-meiotically or outside early X-inactivation windows alongside autosomal 3R paralog `CG15459`.
- **Sequence architecture (`Q9VR93`, 63 aa)**:
  - Shares `27.1%` aligned identity over 48 columns with human `Q96IX5` and bovine `Q3ZBI7` (`25.0%` with rat `Q9JJW3`).
  - Conserves `Phe11-Asn12` (`FNEAFNSQTMR`), juxtamembrane `Gly18-Arg19` (`R19` at `PANTHER:PTHR34038#ncap_arg27`), the single-pass hydrophobic Fo transmembrane alpha-helix `Ala25-Thr26-Trp27-Ala28-Ser29-Leu30-Gly31-Leu32-Val33-Tyr34-Val35-Leu36-Val37` (`T26` at `#tm_entry_thr34`, conservative aromatic `W27` at `#tm_entry_tyr35`, conservative aliphatic `V33` at `#tm_core_ile41`; `KD18 = 1.328` over residues 20–37, zero mid-helix charged residues), and a polybasic IMS stop-transfer segment `KMHRRNTKR` (`His40` at `#ims_stop_transfer_arg48` flanked by `Lys38`, `Arg41`, `Arg42`, `Lys45`, `Arg46`, `Arg47`), followed by a short cysteine-containing C-terminal extension (`LYCKGCQQAMLHG`, residues 51–63).

## Source Defect Audit
- **UniProtKB `Q9VR93` (`CC:SUBUNIT`)**: Lines 84–87 of `CG15458-uniprot.txt` state `"F-type ATPases have 2 components, CF(1) - the catalytic core - and CF(0) - the membrane proton channel. CF(1) has five subunits: alpha(3), beta(3), gamma(1), delta(1), epsilon(1). CF(0) has three main subunits: a, b and c."` `CF(1)` and `CF(0)` denote **chloroplast** F-ATPase (`CF1Fo`), whereas `CC:FUNCTION` on the very same mitochondrial entry correctly states `"F-type ATPases consist of two structural domains, F(1) - containing the extramembraneous catalytic core and F(0) - containing the membrane proton channel"`. Recorded as `WRONG_STATEMENT` on `UniProtKB:Q9VR93` (`slot: CC:SUBUNIT`, `requested_change: CHECK`).

## Annotation Review Decisions
- `GO:0005515` (`protein binding`, `IPI`, `PMID:14605208`, `UniProtKB:A0A0B4KEQ7` / `CG10209`): **REMOVE** per repository `protein_binding_policy.py` (uninformative bare `GO:0005515` derived solely from a high-throughput yeast two-hybrid screen of soluble/membrane fragments in Giot et al. 2003 [PMID:14605208]).
- `GO:0045259` (`IBA` `GO_REF:0000033`, `ISS` `GO_REF:0000024` from `Q3ZBI7`, `NAS` `PMID:30628672` via ComplexPortal `CPX-8619`): **ACCEPT** (`propagation_review` + 5 `residue_claims` on `IBA`). Note in `review_notes` that Yu et al. 2019 ([PMID:30628672]) screened major F1/stator ATP synthase subunits (`ATPsynbeta`, etc.) in *Drosophila* testes and is cited by ComplexPortal `CPX-8619` at the testis Complex V holocomplex level rather than directly knocking down `CG15458`.
- `GO:0005743` (`IC` `GO_REF:0000111`, `NAS` `PMID:25550160`): **ACCEPT**.
- `GO:0015986` (`IC` `GO_REF:0000111`, `NAS` `PMID:15693940`): **MODIFY** -> `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`), as both rows' own evidence resolves mitochondrial Complex V (`CPX-8619`, `PMID:15693940`, `PMID:30628672`).
- `GO:0046933` (`contributes_to`, `IC` `GO_REF:0000111`): **ACCEPT**.
- `GO:0031966` (`mitochondrial membrane`, `IEA` `GO_REF:0000044` and `ISS` `GO_REF:0000024` from `Q96IX5`): **TOO_GENERAL** (both rows reflect generic `Mitochondrion membrane` vocabulary and are subsumed by `GO:0005743` `mitochondrial inner membrane` accepted in this review).
- `NEW` `GO:0005198` (`structural molecule activity`, `enables`, `ISS` `GO_REF:0000024` from `UniProtKB:Q96IX5`): **NEW** (providing the positive molecular-function assertion after `REMOVE` of uninformative bare Y2H `GO:0005515`).
