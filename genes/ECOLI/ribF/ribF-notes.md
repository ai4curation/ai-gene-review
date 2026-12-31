# ribF (P0AG40, b0025) notes

- Reviewed on 2026-11-10 for the `riboflavin_biosynthesis` module.
- Deep research was not generated: no deep-research provider API key was available in this session. The review rests on the cached UniProt record, InterPro/NCBIfam/HAMAP/PIRSF family classification, the PANTHER PAINT files for the family, cached literature (PMID:42017481 riboflavin pathway review and the family-specific papers cited in the review), and the module-level OpenScientist research in `modules/riboflavin_biosynthesis-deep-research-openscientist.md` and `projects/P_PUTIDA/deep-research/`.
- No organism-specific enzymology for this protein was found; activities are assigned by family membership with conserved catalytic residues.


## PANTHER 19.0 IBA phylogenetic audit (2026-12-14)

- **Tree placement (`ribF-phylo.yaml`)**: *E. coli* `ribF` (`UniProtKB:P0AG40`) is leaf `PTN000507964` in `PTHR22749:SF6` (`RIBOFLAVIN KINASE`), 5 speciation steps (`0` duplications, path length `1.696`) below the `LUCA` family root `PTN000507877` (`189` leaves in `131` species across `4` subfamilies). Note `PTHR22749:SF6` mixes bifunctional bacterial `RibF` (`313` aa, with N-terminal FAD synthetase residues `13-183` + C-terminal flavokinase) and monofunctional fungal `FMN1` (`163-218` aa, C-terminal flavokinase only), as documented in `PTHR22749-review.yaml`.
- **`GO:0008531` (`riboflavin kinase activity`, `ACCEPT`, `NO_FAILURE_CORE`)**: `PTN000507877` (`SOUND` / `FAMILY_WIDE` in `PTHR22749-review.yaml`) is supported by 6 resolved seeds across both branches, including self-seed `UniProtKB:P0AG40` and bacterial `RibC` `UniProtKB:Q8Y7F2` (`34%` identity over `292` full-length columns).
- **`GO:0009398` (`FMN biosynthetic process`, `ACCEPT`, `NO_FAILURE_CORE`)**: `PTN000507877` (`SOUND` in `PTHR22749-review.yaml`) is supported by Ascomycota 1:1 orthologs `PomBase:SPCC18.16c` (`29%` identity over `124` flavokinase columns) and `SGD:S000002644` (`28%` identity over `113` columns) [source: PMID:9473052 "This work shows that the ribC wild-type gene product has both flavokinase and flavin adenine dinucleotide synthetase (FAD-synthetase) activities."].
- **`GO:0006771` (`riboflavin metabolic process`, `KEEP_AS_NON_CORE`, `NO_FAILURE_NON_CORE`)**: Single-seed propagation at `PTN000507877` (`SOUND` in `PTHR22749-review.yaml`) from human `RFK` (`UniProtKB:Q969G6`, `PTHR22749:SF13`, `27%` identity over `123` C-terminal flavokinase columns); retained as non-core metabolic context alongside core `GO:0009398` and `GO:0006747`.
