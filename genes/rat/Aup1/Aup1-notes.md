# Curation Notes for Rat `Aup1` (`UniProtKB:A1L134`)

## Summary & Phylogenetic Context (`PANTHER:PTHR15486`)
- **Gene / Accession**: *Rattus norvegicus* `Aup1` (`UniProtKB:A1L134`, 410 aa, sequence version 1; `RGD:1591777`).
- **PANTHER Subfamily & Clade**: Member of `PANTHER:PTHR15486:SF96` (*LIPID DROPLET-REGULATING VLDL ASSEMBLY FACTOR AUP1*), nested within the Eumetazoan `AUP1` clade `PANTHER:PTN001036063` (26 leaves) under `PANTHER:PTHR15486`.
- **Sequence & Structural Conservation**: Rat `Aup1` (410 aa) shares >97% amino-acid identity with mouse `Aup1` (`UniProtKB:P70295`) and ~89% identity with human `AUP1` (`UniProtKB:Q9Y679`), conserving every functional element of the metazoan ERAD/LD adaptor architecture:
  1. **N-terminal monotopic hairpin (`21–41`, `31-YAPVG-35`)**: Helix-breaking proline-knot inserting monotopically into the ER bilayer and LD surface monolayer with cytosolic N- and C-termini ([PMID:21127063], [PMID:23197321]).
  2. **Catalytically inactive PlsC pseudo-acyltransferase domain (`~68–245`)**: Carries `96-HVTPFD-101` (`V97`) in Block I and substitutes the PlsC Block III G3P-binding `CPEGTTCR` motif to `159-FPEEEATNG-167` (`G167` replacing the G3P-coordinating Arg; `PTHR15486-bioinformatics/RESULTS.md`), confirming loss of acyltransferase catalysis.
  3. **Internal `CUE` ubiquitin-binding domain (`296–338`)**: Conserves `306-EVLP-309` and `333-LL-334` (`PANTHER:PTHR15486#cue_ubiquitin_binding`) required for ubiquitin binding, `HRD1`–`SEL1L` and `gp78` association, `Aup1` monoubiquitination, and LD clustering ([PMID:21857022], [PMID:23223569], [PMID:24039768]).
  4. **C-terminal `G2BR` domain (`379–404`)**: Conserves `L386`, `K390`, `Y394`, `A397`, `R398`, and `R400` (`PANTHER:PTHR15486#g2br_ube2g2_binding`) for high-affinity backside binding, stabilization, recruitment, and allosteric activation of `UBE2G2` ([PMID:21127063], [PMID:23223569], [PMID:34879065]).

## Review Decisions on Existing GOA Annotations (27 rows)
- **Core ERAD & LD adaptor terms (`ACCEPT`)**:
  - `GO:0005789` (*endoplasmic reticulum membrane*; IBA, IEA, ISO, ISS) and `GO:0005811` (*lipid droplet*; IEA, ISO, ISS).
  - `GO:0036503` (*ERAD pathway*; IBA, IEA, ISO, ISS — label normalized from GOA's `ERAD quality control pathway` to canonical `ERAD pathway`) and `GO:0030970` (*retrograde protein transport, ER to cytosol*; ISO).
  - `GO:0031624` (*ubiquitin conjugating enzyme binding*; ISO, ISS), `GO:0031625` (*ubiquitin protein ligase binding*; ISO, ISS), and `GO:0043130` (*ubiquitin binding*; IEA `InterPro:IPR003892`).
  - `GO:0034389` (*lipid droplet organization*; ISO, ISS) and `GO:1990044` (*protein localization to lipid droplet*; ISO, ISS).
- **Broad ancestor subsumed by accepted specific term (`TOO_GENERAL`)**:
  - `GO:0005783` (*endoplasmic reticulum*; ISO): Subsumed by `ACCEPT`ed `GO:0005789` (*endoplasmic reticulum membrane*).
- **Context-dependent or secondary terms (`KEEP_AS_NON_CORE`)**:
  - `GO:0140042` (*lipid droplet formation*; ISO, ISS): Secondary effect on LD abundance ([PMID:21857022]).
  - `GO:0005776` (*autophagosome*; ISO), `GO:0009615` (*response to virus*; ISO), and `GO:0061724` (*lipophagy*; ISO): Flavivirus `NS4A`-induced autophagosome relocalization and lipophagy during viral exploitation ([PMID:29902443]).
