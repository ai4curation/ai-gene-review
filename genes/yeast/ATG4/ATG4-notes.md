# Curation Notes for *Saccharomyces cerevisiae* `ATG4` (`P53867`, `AUT2` / `APG4`)

## Identity & Phylogenetic Placement
- **UniProtKB**: `P53867` (`ATG4_YEAST`, SV=2, 494 aa; SGD:`S000005167`, systematic ORF `YNL223W`).
- **PANTHER 19.0**: `PANTHER:PTHR22624` (*CYSTEINE PROTEASE ATG4*), basal paraphyletic grade `PTHR22624:SF49`, leaf `PTN000504634` (single-copy budding yeast Atg4; founding eukaryotic seed for the entire peptidase C54 family).
- **Coordinate note**: Early cloning and biochemical papers (e.g., Kirisako et al. 2000 `PMID:11038174`; Mijaljica et al. 2012 `PMID:22768199`) used an older 506-aa ORF prediction (`CAA93375.1`) starting 12 codons upstream of the current 494-aa S288C reference sequence (`P53867`, SV=2). Thus legacy `Cys159` (`C159S` / `C159A`), `Asp334`, and `His336` correspond to **`Cys147`**, **`Asp322`**, and **`His324`** in `P53867` SV=2 (`PMID:28821724` directly uses `C147S` and `S307` numbering).
- **Conserved C54 Active-Site & Recognition Architecture** (`interpro/panther/PTHR22624/PTHR22624-bioinformatics/RESULTS.md`):
  - Oxyanion-hole tyrosine: `Tyr98` (`94-VNFTYRTRFVPIAR-107`)
  - N-terminal APEAR (Atg8-PE association region) motif: `102-FVPI-105` (`PMID:28330855`)
  - Catalytic nucleophile: `Cys147` (`143-IGWGCMIRT-151`)
  - Active-site substrate-tail clamp: `Trp215` (`211-RPGEWFGPA-219`)
  - Atg1 inhibitory phosphorylation site: `Ser307` (`PMID:28821724`)
  - Catalytic aspartate & histidine: `Asp322` and `His324` (`318-FLHFDPHIPQP-328`)
  - Thioredoxin-regulated reversible disulfide pair: `Cys338` and `Cys394` (`PMID:25483965`)
  - C-terminal classical LIR motif: `424-YVDI-427` (`422-GDYVDIGA-429`, `PMID:28330855`)

## Core Biochemical & Cellular Functions
1. **Pro-Atg8 C-terminal priming (`GO:0004197` cysteine-type endopeptidase activity; `GO:0016485` protein processing)**:
   - Newly synthesized yeast Atg8 (`P38182`, 117 aa) carries a single C-terminal `Arg117` residue after `Gly116`. Cytosolic Atg4 cleaves the `Gly116-Arg117` peptide bond to expose `Gly116` (`Atg8FG`), an absolute prerequisite for E1 (`Atg7`)- and E2 (`Atg3`)-mediated conjugation to phosphatidylethanolamine (`PMID:11038174`, `PMID:11149920`).
2. **Atg8-PE deconjugation / delipidation (`GO:0019786` protein-phosphatidylethanolamide deconjugating activity; `GO:0051697` protein delipidation)**:
   - Atg4 hydrolyzes the amide bond linking `Atg8-Gly116` to phosphatidylethanolamine (`Atg8-PE`), both recycling inappropriately lipidated Atg8 from vacuolar, endosomal, and ER membranes to maintain a cytosolic Atg8 reservoir for the phagophore assembly site (PAS, `GO:0000407`; `PMID:22240591`, `PMID:22302004`) and releasing Atg8 from the outer autophagosomal membrane prior to vacuolar fusion (`PMID:11038174`, `PMID:17632063`).
   - Recruitment to autophagosomal membranes requires cooperation between the C-terminal constitutive LIR (`424-YVDI-427`) and the N-terminal APEAR motif (`102-FVPI-105`) selective for `Atg8-PE` (`PMID:28330855`).
   - At the PAS (`GO:0000407`), `Atg1` kinase phosphorylates `Atg4` on `Ser307` to locally inhibit premature `Atg8-PE` deconjugation on nascent phagophores while leaving cytosolic pro-Atg8 priming intact (`PMID:28821724`), and thioredoxin (`Trx1`/`Trx2`) reduces the `Cys338`-`Cys394` regulatory disulfide bond (`PMID:25483965`).
3. **Selective autophagy pathways in *S. cerevisiae* (`KEEP_AS_NON_CORE`)**:
   - Because `ATG4` is the sole Atg8-priming and delipidating protease in budding yeast, `atg4Δ` blocks all Atg8-dependent selective trafficking pathways in addition to bulk autophagosome assembly (`GO:0000045`): the biosynthetic cytoplasm-to-vacuole targeting (`Cvt`) pathway (`GO:0032258`, `PMID:11149920`), mitophagy (`GO:0000422` / `GO:0000423`, `PMID:19793921`, `PMID:30510114`), piecemeal microautophagy of the nucleus at Nvj1-Vac8 nucleus-vacuole junctions (`GO:0034727`, `PMID:18701704`, where `P53867` is the sole experimental PAINT seed), late nucleophagy (`GO:0044804`, `PMID:22768199`), and aggrephagy (`GO:0035973`).

## External Provider Audit (`ATG4-deep-research-sgd.md`)
- `file:yeast/ATG4/ATG4-deep-research-sgd.md` reproduces the hand-written SGD locus summary verbatim (`SGD:S000005167`).
- While its core functional claims (C-terminal Arg removal and Atg8-PE deconjugation in autophagy and the Cvt pathway) trace directly to Kirisako et al. 2000 (`PMID:11038174`), the text contains a chemical nomenclature error: `"in preparation for conjugation with phosphatidylethanolamide (PE)"` — the free membrane glycerophospholipid substrate is **phosphatidylethanolamine (PE)** (`CHEBI:16038`), whereas `"phosphatidylethanolamide"` refers only to the covalent amide moiety *after* linkage to the C-terminal glycine carboxyl group. It also lacks citations and omits post-2014 regulatory mechanisms (`Cys338`-`Cys394` thioredoxin regulation `PMID:25483965`, dual APEAR/LIR Atg8 recognition `PMID:28330855`, and PAS-localized `Atg1` `Ser307` phospho-inhibition `PMID:28821724`). Recorded in `reference_review` (`correctness: DISPUTED`) and `source_defects` (`WRONG_STATEMENT` on `SGD`).
