# Curation Notes for Drosophila melanogaster `Neb-cGP` (`UniProtKB:Q9W2U8`)

## Identity, Nomenclature Disambiguation, and MOD Check
- **Gene symbol**: `Neb-cGP` (`FlyBase:FBgn0083167`; ORF `CG15304` / `Dmel\CG15304`; synonyms `BcDNA:RE31692`, `BcDNA:RH45340`, `pncr006:X`; X-linked).
- **Critical nomenclature disambiguation**:
  1. `Neb-cGP` stands for *Neobellieria cAMP-generating peptide* homolog, an early sequence-similarity label originating from Päivärinne & Kainulainen 2001 ([PMID:11757806], *"The aminoacid sequence of DAPIT is similar to that of a putative protein of Drosophila melanogaster and to a cAMP-generating peptide isolated from the flesh fly Neobellieria bullata."*). In *D. melanogaster*, `Neb-cGP` (`Q9W2U8`, 48 aa) lacks any secretory signal peptide or prohormone cleavage motif and is instead the ubiquitously expressed somatic X-linked Fo membrane subunit k of mitochondrial F1Fo ATP synthase (`ComplexPortal:CPX-8618`).
  2. `Neb-cGP` (`FBgn0083167`, `CG15304`) must **not** be confused with *knockdown* (`kdn`, current FlyBase symbol `Cs1`, `FBgn0261955`, `CG3861`), which encodes mitochondrial citrate synthase and causes the classical bang-sensitive paralytic seizure phenotype (Fergestad et al. 2006).
- **Alliance / FlyBase MOD description check**: Ran `python -m ai_gene_review.etl.mod_description_deep_research DROME Neb-cGP`; Alliance API returned `no_curated` (`FB:FBgn0083167` has no hand-written FlyBase narrative summary, only automated summary text). Per `AGENTS.md`, no `-deep-research-flybase.md` file was fabricated.

## Phylogenetic Context and Conserved Fo Architecture
- **PANTHER 19.0**: `PANTHER:PTHR34038` / `PTHR34038:SF1`, leaf `PTN002145744` under Diptera-specific duplication node `PTN002145741` (alongside X-linked testis paralog `CG15458` / `Q9VR93` and autosomal 3R testis fusion paralog `CG15459` / `Q9VR92`), nested within `Diptera` (`PTN005034210`) -> `Endopterygota` (`PTN002854615`) -> `Hexapoda-Crustacea` (`PTN002145739`) -> `Arthropoda` (`PTN002145737`) -> `Bilateria` (`PTN002145699`).
- **Sequence features (`Q9W2U8`, 48 aa, sequence version 1)**:
  - Shares `44.7%` aligned identity across 47 columns (`97.9%` coverage of `Q9W2U8`) with rat seed `Q9JJW3` (`RGD:631426`) and `40.4%` with human `Q96IX5` and bovine `Q3ZBI7`.
  - Conserves matrix-proximal `Phe15-Asn16` (`KIFNGTTMS`), juxtamembrane `Gly22-Arg23` (`R23` at `PANTHER:PTHR34038#ncap_arg27`), the single-pass Fo transmembrane helix `Ala29-Thr30-Tyr31-Ala32-Val33-Met34-Gly35-Leu36-Leu37-Ile38-Ala39-Tyr40` (`T30` at `#tm_entry_thr34`, `Y31` at `#tm_entry_tyr35`, `L37` conservative aliphatic substitution at `#tm_core_ile41`; `KD18 = 1.472`, zero mid-helix charged residues), and the polybasic IMS C-terminal tail `QVLKPKKK` (`K44` conservative basic substitution at `#ims_stop_transfer_arg48`, 4 basic residues in the C-tail).

## Literature Synthesis
- **Comparative dipteran OXPHOS genomics (`PMID:15693940`)**: Tripoli et al. 2005 (*Genome Biol*) cataloged 78 nuclear OXPHOS orthologs and their testis-biased duplicates across *D. melanogaster*, *D. pseudoobscura*, and *Anopheles gambiae*, contrasting soma-expressed parental OXPHOS subunits (`Neb-cGP` / `CG15304`, expressed across 293 anatomical structures in Bgee) with strongly testis-biased duplicates (`CG15458` and `CG15459`).
- **Purified *Drosophila* F-ATPase dimers (`PMID:25550160`)**: von Stockum et al. 2015 (*J Biol Chem*) purified dimeric *D. melanogaster* F-ATPase from mitochondrial inner membranes and reconstituted 53-pS Ca2+-activated channels in planar lipid bilayers; cited by ComplexPortal (`CPX-8618`) as holocomplex evidence for *Drosophila* mitochondrial Complex V (`GO:0045259`) in the `mitochondrial inner membrane` (`GO:0005743`).

## Annotation Review Decisions
- `GO:0045259` (`IBA` `GO_REF:0000033`, `ISS` `GO_REF:0000024` from `Q3ZBI7`, `NAS` `PMID:25550160`): **ACCEPT** (`propagation_review` + 5 `residue_claims` on `IBA`).
- `GO:0005743` (`IC` `GO_REF:0000111`, `NAS` `PMID:15693940`, `NAS` `PMID:25550160`): **ACCEPT**.
- `GO:0015986` (`IC` `GO_REF:0000111`, `NAS` `PMID:15693940`): **MODIFY** -> `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`), as both rows' own evidence resolves mitochondrial Complex V (`CPX-8618`, `PMID:15693940`).
- `GO:0046933` (`contributes_to`, `IC` `GO_REF:0000111`, `NAS` `PMID:15693940`): **ACCEPT** (correct `contributes_to` qualifier for a non-catalytic structural Fo subunit).
- `GO:0031966` (`mitochondrial membrane`, `IEA`, `GO_REF:0000044`, `UniProtKB-SubCell:SL-0171`): **TOO_GENERAL** (electronic SubCell mapping stops at generic `mitochondrial membrane`, which is subsumed by `GO:0005743` `mitochondrial inner membrane` accepted in this review).
- `NEW` `GO:0005198` (`structural molecule activity`, `enables`, `ISS` `GO_REF:0000024` from `UniProtKB:Q96IX5`): **NEW** (aligning with `FAMILY_WIDE` structural molecule activity across intact `PTHR34038` Fo subunit k orthologs).
