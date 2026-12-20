# ASPH (`UniProtKB:Q28056`, *Bos taurus*) — Curation Notes

## Identity & Sequence Architecture
- **Gene / Accession**: `ASPH` (`UniProtKB:Q28056`, Swiss-Prot reviewed, `SV=1`, 754 aa; `NCBITaxon:9913` *Bos taurus*; `PANTHER:PTHR12366:SF33`).
- **Domain architecture (`file:interpro/panther/PTHR12366/PTHR12366-bioinformatics/RESULTS.md`, `ASPH-uniprot.txt`)**:
  - Cytoplasmic N-terminus (`1..56`), single-pass type II endoplasmic reticulum transmembrane helix (`57..77`), luminal EF-hand-like acidic calcium-binding motif (`109-DADGDGDFDVDDAK-122`, with Ca2+-coordinating `Asp109`, `Asp111`, `Asp113`, `Asp115`, `Asp120`), luminal TPR repeat region (`337..553`), and C-terminal Fe(II)/2-oxoglutarate-dependent `Asp_Arg_Hydrox` double-stranded beta-helix dioxygenase domain (`IPR007803`).
- **Catalytic & 2-oxoglutarate-binding residues (`Q28056`, `SV=1`)**:
  - Atypical two-histidine Fe(II)-coordinating dyad (`675-HTG-677` + `His721`): `His675` (`ACT_SITE`, mutagenesis `H675A`, `H675D`, `H675E` selectively elevates Km(Fe2+) or abolishes activity in `PMID:8672427`), `Gly677` (occupying the canonical carboxylate position), `His721`, and second-sphere water-stabilizing `Asp717`.
  - 2-oxoglutarate C5-carboxylate and substrate-pocket ligands: `Ser664`, `Arg684`, `His686`, and `Arg731`.

## Key Primary Literature
- **Wang et al. 1991 (`PMID:1856229`)**: Purified monomeric bovine liver aspartyl beta-hydroxylase (~52/56 kDa active luminal fragments derived from the ~90 kDa ER precursor) and demonstrated that a single Fe(II)/2-oxoglutarate-dependent dioxygenase hydroxylates both L-Asp- and L-Asn-containing EGF-like domains (`"Since the purified L-Asp(L-Asn)-beta-hydroxylase hydroxylated both L-Asp- and L-Asn-containing substrates, it is possible that a single enzyme is responsible for the hydroxylation of Asp and Asn residues in vivo."`).
- **Jia et al. 1992 (`PMID:1378441`)**: Cloned full-length bovine `ASPH` cDNA (754 aa), expressed active aspartyl/asparaginyl beta-hydroxylase in *Xenopus* oocytes and COS cells, localized the enzyme to the endoplasmic reticulum membrane without a KDEL motif, and refuted an earlier misassignment of protein disulfide isomerase activity.
- **McGinnis et al. 1996 (`PMID:8672427`)**: Site-directed mutagenesis of conserved histidines in recombinant bovine ASPH established that `His675` (orthologous to human `Q12797` `His679`) directly coordinates catalytic Fe2+ (`"These results support the conclusion that histidine 675 is specifically involved in Fe2+ coordination."`).

## GO Disposition Summary
- **`ACCEPT` (core)**:
  - `GO:0062101` (`peptidyl-aspartic acid 3-dioxygenase activity`; `EXP`, `IBA`, `IDA`, `IEA`): directly purified and assayed on bovine liver and recombinant bovine ASPH (`PMID:1856229`, `PMID:1378441`, `PMID:8672427`).
  - `GO:0005789` (`endoplasmic reticulum membrane`; `IEA`): single-pass type II ER transmembrane anchor (`57..77`, `PMID:1378441`).
  - `GO:0005783` (`endoplasmic reticulum`; `IBA`, `IEA`): root organelle kept alongside `GO:0005789` per `projects/ORGANELLES.md`.
  - `GO:0051480` (`regulation of cytosolic calcium ion concentration`; `IBA` `GO_REF:0000033`): conserved mammalian `SF33` locus architecture including the luminal `109-DADGDGDFDVDDAK-122` EF-hand-like Ca2+-sensing motif.
- **`KEEP_AS_NON_CORE`**:
  - `GO:0005788` (`endoplasmic reticulum lumen`; `TAS` `Reactome:R-BTA-9631356`): soluble 56/52-kDa N-terminally cleaved luminal catalytic fragments recovered from bovine liver microsomes (`PMID:1856229`, `PMID:1378441`), whereas full-length 754-aa ASPH is anchored in `GO:0005789`.
- **`TOO_GENERAL`**:
  - `GO:0016020` (`membrane`; `IEA`): true of the type II transmembrane enzyme, but uninformative given `GO:0005789`.
- **`NEW` (non-redundant)**:
  - `GO:0036140` (`[protein]-asparagine 3-dioxygenase activity`; `IDA` `PMID:1856229`): directly assayed on Asn-containing EGFD substrates (`GO:0036140` is a sibling of `GO:0062101`, not an ancestor).
  - `GO:0005506` (`iron ion binding`; `IDA` `PMID:8672427`): catalytic Fe2+ coordination proven by `His675` mutagenesis.
  - `GO:0005509` (`calcium ion binding`; `ISS` from `UniProtKB:Q12797`, `PMID:22586105`): 100% conservation of the 14-residue luminal EF-hand-like Ca2+-binding motif (`109-DADGDGDFDVDDAK-122`).
  - `GO:0042264` (`peptidyl-aspartic acid hydroxylation`; `IDA` `PMID:1856229`): core biological process missing from bovine GOA (`Reactome:R-BTA-9631356` Factor IX Asp110 beta-hydroxylation).
