# Curation Notes for *C. elegans* `lex-1` (`UniProtKB:P54816`)

## 1. Gene Identity, Sequence Architecture, and Loss-of-Function Alleles

- **Organism / Symbol / Accession**: *Caenorhabditis elegans* (`NCBITaxon:6239`), `lex-1` (*lin-48 expression abnormal 1*, ORF `F11A10.1`, `WB:WBGene00008682`), `UniProtKB:P54816` (`SV=3`, 1291 aa), single-copy nematode representative of `PANTHER:PTHR23069` (`PTHR23069:SF0`, leaf `PTN000552756`).
- **Domain architecture and active-site conservation (`RESULTS.md` & `lex-1-uniprot.txt`)**:
  - **N-terminal disordered acidic/polar region (`1..345`)**.
  - **Active `AAA1` (D1) ATPase module**: Walker A P-loop `432..439` (`GPPGTGKT`, catalytic **`Lys438`**), central pore-loop 1 aromatic staircase **`Trp470`** (`469-KWVGE-473`), Walker B `492..499` (`IIFFDEID`, catalytic **`Glu497`**), Sensor-1 **`Asn540`** (`539-TNRLD-543`), and trans-acting arginine fingers **`Arg551`/`Arg554`** (`551-RPGRFD-556`).
    - Notably, the forward-genetic loss-of-function allele **`gu24` (`Ala548Val`)** isolated by Tseng et al. (`PMID:17618463`; `FT   MUTAGEN         548`) maps directly inside the conserved Second Region of Homology (SRH) segment (`539-TNRLDTLDPALRRPGRFD-556`) between Sensor-1 `Asn540` and arginine fingers `Arg551`/`Arg554`, providing direct in vivo genetic validation of the `AAA1` catalytic ring!
  - **Catalytically degenerate `AAA2` (D2) structural ring**: P-loop-equivalent `750..757` (`LADGGQTS`, lacking Walker A `Lys-Thr`) and Walker B-equivalent `834..841` (`ILFLSTLD`, lacking `DEID`), matching the nucleotide-free hexamerization scaffold of human ATAD2 and yeast Yta7/Abo1.
  - **Canonical acetyl-lysine-binding bromodomain (`914..1022`) + `ATAD2_C` collar (`IPR061960`)**:
    - Crucially, unlike *S. cerevisiae* `Yta7p` (`P40340`), which substituted its bromodomain pocket (`Ser1016`, `Ile1078-Gly1079`), *C. elegans* `LEX-1` (and *C. briggsae* `A8X0L9`) **retains 100% of the canonical metazoan acetyl-lysine-coordinating pocket triad**: ZA-loop **`Tyr951`** (`949-EDYYEIIETPIC-960`), BC-loop **`Tyr993`**, and canonical amide hydrogen-bond donor **`Asn994`** (`985-LIQTNALEYNP-995`)!
    - Moreover, the second forward-genetic loss-of-function allele **`gu48` (`Gly1001Glu`)** (`PMID:17618463`; `FT   MUTAGEN         1001`) lies at the BC-loop / helix alpha-C junction (`993-YNPSTTKDGKLIR-1005`) only seven residues downstream of `Asn994`, and interallelic complementation observed among `lex-1` alleles (`PMID:17618463`) directly reflects multimerization (homohexamer assembly) in vivo!
  - **Alternative splice isoforms**: Isoform `a` (`P54816-1`, 1291 aa) is canonical; isoform `b` (`P54816-2`, `VSP_032725`) lacks two residues (`160..161`) in the disordered N-terminus; isoform `c` (`P54816-3`, `VSP_032726`) deletes `880..928`, removing the N-terminal helix alpha-Z of the bromodomain (`914..1022`).

## 2. Genetic Characterization (`PMID:17618463`) and Audit of WormBase MOD Description

- **Tseng et al. 2007 (`PMID:17618463`, abstract cached + UniProt `MUTAGEN` curation)**:
  - Identified `lex-1` alongside the RING-finger/B-box nuclear protein `tam-1` in a screen for mutants with reduced expression of repetitive `lin-48::GFP` transgenes in hindgut cells.
  - `lex-1` promotes transcription from repetitive DNA arrays (antagonizing heterochromatic repeat silencing) and acts as a class B synthetic Multivulva (`synMuv`) negative regulator of `lin-3`/EGF-mediated vulval precursor cell (VPC) induction, but unlike NuRD/Rb class B synMuv mutants, `lex-1` and `tam-1` mutants preserve normal soma/germline P-granule restriction.
  - Intragenic (interallelic) complementation between `lex-1` alleles supports homo-oligomeric complex formation, consistent with the conserved `PTHR23069` AAA1/AAA2 homohexamer.
- **Audit of `lex-1-deep-research-wormbase.md` (`WB:WBGene00008682`)**:
  - The WormBase hand-written gene description accurately summarizes the genetic findings of Tseng et al. (`PMID:17618463`) regarding `tam-1` co-function on repetitive transgene expression, class B `synMuv` negative regulation of VPC induction, and normal germline/soma P-granule fate specification.
  - However, it supplies zero citations or authoring date and states that `lex-1 encodes a protein that contains an ATPase domain and a bromodomain and is similar to Saccharomyces cerevisiae Yta7p which is involved in maintaining euchromatin-heterochromatin boundaries` — an outdated 2007 structural summary (`OUTDATED_STATEMENT`) that misses (1) the tandem `AAA1` (catalytically active) + `AAA2` (degenerate hexamerization scaffold) type II AAA+ architecture and (2) the closer Bilaterian orthology and conserved canonical acetyl-lysine-binding bromodomain pocket (`Tyr951`, `Tyr993`, `Asn994`) shared with human `ATAD2`/`ATAD2B` (`35-36%` identity across >1060 aligned residues), whereas yeast `Yta7p` lost those pocket residues.

## 3. Summary of Annotation Decisions

- **Accepted (`ACCEPT`)**: `GO:0003682` (`chromatin binding`, IBA), `GO:0005524` (`ATP binding`, IEA), `GO:0005634` (`nucleus`, IBA), `GO:0016887` (`ATP hydrolysis activity`, IBA/IEA), `GO:0031445` (`regulation of heterochromatin formation`, IMP `PMID:17618463`), `GO:0042393` (`histone binding`, IBA), `GO:0141137` (`positive regulation of gene expression, epigenetic`, IMP `PMID:17618463`).
- **Non-core (`KEEP_AS_NON_CORE`)**: `GO:0006337` (`nucleosome disassembly`, IBA) and `GO:0045815` (`transcription initiation-coupled chromatin remodeling`, IBA) — plausible given conservation of `AAA1` `Trp470`/`Glu497` and canonical bromodomain `Tyr951`/`Tyr993`/`Asn994` plus anti-silencing genetics, but retained as non-core because biochemical nucleosome disassembly and promoter-initiation remodeling have not yet been directly assayed for *C. elegans* LEX-1.
