# Curation Notes for Zebrafish `aup1` (`UniProtKB:Q6PBN5`)

## Summary & Phylogenetic Context (`PANTHER:PTHR15486`)
- **Gene / Accession**: *Danio rerio* `aup1` (`UniProtKB:Q6PBN5`, 423 aa, sequence version 2; `ZFIN:ZDB-GENE-030131-3375`).
- **PANTHER Subfamily & Clade**: Member of `PANTHER:PTHR15486:SF96` (*LIPID DROPLET-REGULATING VLDL ASSEMBLY FACTOR AUP1*), nested within the Eumetazoan `AUP1` clade `PANTHER:PTN001036063` (26 leaves) under `PANTHER:PTHR15486`.
- **Sequence & Motif Architecture**: Zebrafish `aup1` (423 aa) is the teleost ortholog of mammalian `AUP1` (`UniProtKB:Q9Y679`) and conserves the complete vertebrate pseudo-acyltransferase ERAD/LD adaptor architecture:
  1. **N-terminal monotopic hairpin (`20–40`, `30-YAPVG-34`)**: Conserves the proline-knot `Y30-A31-P32-V33-G34` motif within the N-terminal intramembrane hairpin that anchors `AUP1` monotopically in the ER membrane and LD phospholipid monolayer with cytosolic N- and C-termini ([PMID:21127063], [PMID:23197321]).
  2. **Catalytically inactive PlsC pseudo-acyltransferase core (`~67–250`)**: Carries `93-HVTHFD-98` (`V94` replacing canonical PlsC basic `R/K`) and substitutes the PlsC Block III G3P-binding `CPEGTTCR` motif to `158-FPEEDTTNG-166` (`G166` replacing the essential G3P-coordinating Arg; `PTHR15486-bioinformatics/RESULTS.md`), confirming that teleost `aup1` lacks glycerol-3-phosphate acyltransferase activity.
  3. **Internal `CUE` ubiquitin-binding domain (`304–346`)**: Conserves the α1 `314-EVLP-317` (`E314-V315-L316-P317`) and α3 `341-LL-342` ubiquitin-contacting hydrophobic surface (`PANTHER:PTHR15486#cue_ubiquitin_binding`), mediating ubiquitin binding, ERAD complex recruitment, and LD clustering ([PMID:21857022], [PMID:24039768]).
  4. **C-terminal `G2BR` amphipathic helix (`390–415`)**: Conserves all critical backside `UBE2G2`-binding residues (`L396`, `K400`, `Y404`, `A407`, `R408`, `R410` in `394-MSLQERKEALYEYARRRYIEKH-415`; `PANTHER:PTHR15486#g2br_ube2g2_binding`), supporting `UBE2G2` binding, stabilization, and ER/LD recruitment ([PMID:21127063], [PMID:34879065]).

## Review Decisions on Existing GOA Annotations (12 rows)
- **Core ERAD & LD adaptor terms (`ACCEPT`)**:
  - `GO:0005789` (*endoplasmic reticulum membrane*; IBA, IEA, ISS) and `GO:0005811` (*lipid droplet*; IEA, ISS).
  - `GO:0036503` (*ERAD pathway*; IBA, IEA, ISS — label normalized from GOA's `ERAD quality control pathway` to canonical `ERAD pathway`).
  - `GO:0043130` (*ubiquitin binding*; IEA `InterPro:IPR003892`).
  - `GO:0034389` (*lipid droplet organization*; ISS) and `GO:1990044` (*protein localization to lipid droplet*; ISS).
- **Proposed `NEW` annotation**:
  - `GO:0031624` (*ubiquitin conjugating enzyme binding*; `NEW`): Zebrafish `aup1` (`Q6PBN5`) conserves the complete C-terminal `G2BR` amphipathic helix (`L396`, `K400`, `Y404`, `A407`, `R408`, `R410`; `PANTHER:PTHR15486#g2br_ube2g2_binding`), which is missing from zebrafish GOA only because ISS transfer from `Q9Y679` omitted `GO:0031624`.
- **Secondary LD-abundance term (`KEEP_AS_NON_CORE`)**:
  - `GO:0140042` (*lipid droplet formation*; ISS): Secondary effect of `AUP1` levels on LD abundance ([PMID:21857022]).
