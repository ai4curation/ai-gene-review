# Curation Notes for *Saccharomyces cerevisiae* `ATP7` (`UniProtKB:P30902`, `SGD:S000001499` / `YKL016C`)

## Identity & Sequence Architecture
- **Gene / Locus**: *Saccharomyces cerevisiae* S288C `ATP7` (`YKL016C`, `SGD:S000001499`, `NCBITaxon:559292`), encoding mitochondrial F1Fo-ATP synthase peripheral-stalk subunit d (`Atp7p`, `UniProtKB:P30902`, reviewed Swiss-Prot, 174 aa precursor; mature chain 2–174 after initiator Met1 cleavage and N-acetylation of Ser2, `PMID:1832157`).
- **PANTHER 19.0 Placement**: Leaf `PTN000294714` in `PANTHER:PTHR12700:SF12` (`ATP SYNTHASE SUBUNIT D, MITOCHONDRIAL`), an experimental PAINT seed (`SGD:S000001499`) for all four root `PTN000294648` IBD annotations (`GO:0005743`, `GO:0045259`, `GO:0046933`, `GO:0015986`), sharing 22.4% identity over 147 aligned columns with human `ATP5PD` (`UniProtKB:O75947`).
- **Non-Circular Bioinformatics & Cryo-EM Coordinates (`PTHR12700-bioinformatics/RESULTS.md`, `PDB:6B2Z`, `6B8H`, `6CP6`, `8F39`)**:
  - `P30902` (174 aa) is completely hydrophilic (`max KD18 = 0.606`, zero transmembrane helices).
  - Directly resolved across intact yeast F1Fo monomer and dimer cryo-EM structures (`PMID:29074581`, `PMID:29650704`), conserving aromatic hydrophobic packing at `dH2` (`Phe56`, conservative `W -> F` substitution relative to human `O75947` `Trp54`; `claim_type: SUBSTITUTED`, `method: STRUCTURE` at `PANTHER:PTHR12700#dh2_stator_clamp_trp54`) and retaining invariant C-terminal peripheral-stalk foot proline (`Pro144`, structurally equivalent to human `O75947` `Pro141`; `claim_type: RETAINED`, `method: STRUCTURE` at `PANTHER:PTHR12700#cterm_stator_foot_pro141`).

## Experimental Literature Synthesis
1. **Gene Cloning, Mature Processing, & Null Mutant Phenotype (`PMID:1832157`, Norais et al. 1991)**:
   - Isolated subunit d from purified yeast mitochondrial ATP synthase, cloned `ATP7`, and showed mature Atp7p is 173 aa (`Ser2–Met174`) with N-acetylated Ser2 and no cleavable presequence.
   - `atp7` null mutant yeast cannot grow on respiratory glycerol medium, lack detectable mitochondrial oligomycin-sensitive ATPase activity, exhibit loosely bound catalytic F1, and fail to accumulate mitochondrially encoded hydrophobic subunit 6 (`Atp6p` / subunit a).
2. **Peripheral-Stalk Orientation & Membrane-Surface Tether (`PMID:18937496`, Bueler & Rubinstein 2008)**:
   - C-terminal in vivo biotinylation + avidin single-particle EM of *S. cerevisiae* ATP synthase localized the C-terminus of Atp7p (`Atp5p/OSCP`, `Atp4p/b`, `Atp7p/d`, `Atp14p/h` peripheral stalk) adjacent to the inner-membrane surface, showing the C-terminal ~50 residues span the F1-to-Fo gap to reinforce the peripheral stalk.
3. **Purified Yeast MFoF1 Proteoliposome ATP Synthesis (`PMID:20691145`, Förster et al. 2010)**:
   - Purified yeast mitochondrial `MF0F1` (verified by mass spectrometry to contain all subunits except dimer-accessory subunit k) reconstituted into phosphatidylcholine/phosphatidic acid liposomes catalyzes ΔpH + Δψ-driven, uncoupler- and oligomycin-abolished ATP synthesis up to `120 s^-1`.
4. **High-Resolution Yeast Fo & Full F1Fo Cryo-EM Structures (`PMID:29074581`, Guo et al. 2017; `PMID:29650704`, Srivastava et al. 2018)**:
   - `PMID:29074581` (3.6 Å dimeric yeast Fo cryo-EM) resolved the C-terminal 56 residues of subunit d wrapping around subunit 8 and subunit b as they exit the membrane micelle to clamp the base of the peripheral stalk, while proving proton translocation occurs at the subunit a (`Atp6p` `Arg176`/`Glu162`/`Glu223`/`Asp244`) / `c10`-ring (`Glu59`) interface.
   - `PMID:29650704` (3.6 Å nanodisc-reconstituted monomeric yeast F1Fo cryo-EM) traced all stator chains in lipid bilayers and resolved direct stator contact between subunit d and `αTP` (`Chain B`) along the non-catalytic `αTP/βDP` interface.
5. **Yeast Mitochondrial Proteomics (`PMID:16823961`, Reinders et al. 2006; `PMID:24769239`, Renvoisé et al. 2014; `PMID:4256832`, Tzagoloff & Meagher 1971)**:
   - `PMID:16823961` (PROMITO 851-protein multidimensional yeast mitochondrial proteome) and `PMID:24769239` (quantitative yeast mitochondrial proteome and phosphoproteome across glucose, galactose, and lactate) confirm mitochondrial residence (`GO:0005739`).
   - `PMID:4256832` (1971 pre-cloning JBC study of dispersed rutamycin-sensitive yeast mitochondrial ATPase; cached record has title/metadata only, no abstract) is corroborated on `GO:0005743` by `PMID:18937496` and `PMID:29074581`.

## Audit of External Provider Text (`ATP7-deep-research-sgd.md`) & Source Defects
- **`ATP7-deep-research-sgd.md` (SGD hand-written synopsis)**:
  - Verbatim text: `"Subunit d of the stator stalk of mitochondrial F1F0 ATP synthase; F1F0 ATP synthase is a large, evolutionarily conserved enzyme complex required for ATP synthesis"`.
  - Verdict: `relevance: HIGH`, `correctness: VERIFIED`. Concise and accurate (traceable to `PMID:1832157`, `PMID:18937496`, `PMID:29074581`), though uncited and omitting that subunit d (`Atp7p`) is an eukaryotic-specific peripheral-stalk innovation absent from bacterial/chloroplast F1Fo complexes.
- **UniProtKB `P30902` Defect (`ATP7-uniprot.txt`)**:
  - `CC:SUBUNIT` states `"F-type ATPases have 2 components, CF(1) - the catalytic core - and CF(0) - the membrane proton channel."` and `KW` includes `CF(0)` — chloroplast ATP synthase nomenclature misapplied to *S. cerevisiae* (a non-photosynthetic fungus lacking plastids), directly contradicting `CC:FUNCTION` (`F(1)` and `F(0)`). Recorded as `CONFIRMED` `WRONG_STATEMENT` in `source_defects`.
- **Uniform `GO:0015986` vs `GO:0042776` Handling**:
  - All four `GO:0015986` rows on `ATP7` (`IBA` `PTN000294648`, `IDA PMID:20691145` on purified yeast mitochondrial `MF0F1` proteoliposomes, `IEA` `InterPro:IPR008689`/`IPR036228`, and `IMP PMID:1832157` on `atp7` null yeast mitochondria) derive from strictly eukaryotic mitochondrial Complex V subunit d evidence and are refined uniformly via `MODIFY` to `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`).
