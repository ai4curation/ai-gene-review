# Curation Notes for *Drosophila melanogaster* `ATPsynG` (`UniProtKB:Q9VKM3`)

## 1. Gene & Sequence Identity
- **Organism**: *Drosophila melanogaster* (`NCBITaxon:7227`)
- **Gene symbol**: `ATPsynG` (`FBgn0010612`, `CG6105`, synonyms `l(2)06225`, `ATPN`; Chromosome 2L)
- **UniProtKB**: `Q9VKM3` (`Q9VKM3_DROME`, unreviewed TrEMBL in reference proteome `UP000000803`, `PE 1` via PeptideAtlas, sequence version 1, 99 aa)
- **PANTHER 19.0**: `PANTHER:PTHR12386:SF12` (*ATP SYNTHASE SUBUNIT G 2, MITOCHONDRIAL-RELATED*), leaf `PTN000273164`
- **Conserved Fo Subunit g Motifs (`RESULTS.md`)**:
  - Matrix amphipathic wedge helices `gH1` (`Pro21`) and `gH2` (`Pro39`).
  - Single tilted transmembrane helix `gH3` (`KD18 = 1.344` across `73-90`) conserving `Glu68` (`gh3_e72`), `Glu78` (`gh3_e82`), aromatic belt `Trp82`-`Phe83`, and the canonical transmembrane `GxxxG` dimerization motif `GECIG` (`Gly86-Glu87-Cys88-Ile89-Gly90`).
  - Intermembrane-space C-terminal hook conserving `Lys91-Arg92` and `Gly96-Tyr97`.
- **Dipteran Paralog Context**: *D. melanogaster* carries two intact `PTHR12386:SF12` genes: the ancestral soma-expressed nuclear-respiratory-gene-element (`NRG`)-bearing ortholog `ATPsynG` (`CG6105`, `Q9VKM3`, 99 aa, `GECIG`, lethal P-element alleles known) and the testis-biased duplicate `ATPsynGL` (`CG7211`, `Q9VZL5`, `PTN000273161`, 102 aa, `GEVIG` at `89-93`, `Tyr100`), which lacks the canonical `NRG` cis-regulatory motif and cannot compensate for lethal somatic loss of parental `ATPsynG` ([PMID:15693940], [PMID:18315839]).

## 2. Primary Literature & MOD Description Audit
- **[PMID:15693940]** (Tripoli et al. 2005) & **[PMID:18315839]** (Porcelli et al. 2007): Comparative genomic and expression analyses (MitoComp / MitoComp2) identifying `CG6105` (`ATPsynG`) as the conserved ancestral soma-expressed *D. melanogaster* Complex V subunit G gene containing the intronic/5' `NRG` (`RTTAYRTAAY`) element, paired with a testis-biased retroposed/duplicated paralog (`CG7211` / `ATPsynGL`).
- **[PMID:25550160]** (von Stockum et al. 2015): Biochemical purification of *D. melanogaster* F-ATPase monomers and dimers from adult fly mitochondria by digitonin blue-native PAGE, demonstrating typical Complex V subunit composition and showing that reconstituted dimers form Ca2+/thiol-oxidant-activated 53-pS mitochondrial Ca2+-release channels, while noting cryo-ET evidence that fly flight-muscle F-ATPase dimers form double parallel rows along high-curvature crista edges.
- **FlyBase MOD Description (`file:DROME/ATPsynG/ATPsynG-deep-research-flybase.md`)**:
  - Verbatim text: `"ATP synthase, subunit G (ATPsynG) encodes a subunit in the F0 portion of mitochondrial ATP synthase (Complex V). ATP synthase catalyzes the formation of ATP using energy from a proton gradient across the inner mitochondrial membrane after electron transport."`
  - **Audit**: `relevance: MEDIUM`, `correctness: VERIFIED`. Concise, accurate curator summary that properly attributes rotary proton-driven ATP synthesis to the Complex V holoenzyme rather than claiming direct catalysis or channel activity for `ATPsynG` itself; no `source_defects`.

## 3. GOA Review Summary (19 Rows: 13 `ACCEPT`, 3 `MODIFY`, 1 `MARK_AS_OVER_ANNOTATED`, 1 `TOO_GENERAL`, 1 `REMOVE`)
- **13 `ACCEPT`**:
  - `GO:0005739` (`IBA` `GO_REF:0000033`), `GO:0005743` (`IC` `GO_REF:0000111` from `GO:0045259`, `NAS` `PMID:15693940`, `NAS` `PMID:25550160`), `GO:0042776` (`IBA` `GO_REF:0000033`), `GO:0045259` (`IBA`, `ISS` `UniProtKB:Q6PDU7`, `NAS` `PMID:15693940`, `NAS` `PMID:18315839`, `NAS` `PMID:25550160`), and `GO:0046933` (`contributes_to`: `IBA`, `ISS` `UniProtKB:Q12233`, `NAS` `PMID:15693940`).
- **3 `MODIFY`**:
  - `GO:0015986` (`IEA` `GO_REF:0000120`, `ISS` `SGD:S000006224`, `NAS` `PMID:15693940`) -> `MODIFY` to `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`).
- **1 `MARK_AS_OVER_ANNOTATED`**:
  - `GO:1902600` (`proton transmembrane transport`, `ISS` `GO_REF:0000110` `UniProtKB:O75964`): over-propagated FlyBase `GO_REF:0000110` sequence-similarity transfer from human `O75964` (`O75964` itself only had an automated `GO_REF:0000108` IEA row from `GO:0015078`, and subunit g does not directly translocate protons across the inner membrane); marked `MARK_AS_OVER_ANNOTATED` to preserve ontology entailment with accepted `contributes_to` `GO:0046933` (`FLYBASE` `WRONG_TERM`, `FB:FBgn0010612`, `CHECK`, `PROBABLE`).
- **1 `TOO_GENERAL`**:
  - `GO:0031966` (`IEA` `SL-0171` `mitochondrial membrane`), subsumed by `GO:0005743` (`mitochondrial inner membrane`).
- **1 `REMOVE`**:
  - `GO:0015078` (`proton transmembrane transporter activity`, `IEA` `GO_REF:0000120` `[InterPro:IPR006808, UniRule:UR000977770]`): non-channel Fo dimerization/wedge subunit (`INTERPRO` `WRONG_TERM`).
