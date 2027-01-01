# Curation Notes for *Danio rerio* `atrx` (`UniProtKB:A0A8M9QKH6`)

## 1. Orthology, Domain Architecture, and Sequence Version Note

Zebrafish `atrx` (`UniProtKB:A0A8M9QKH6`, `AN32`, `PANTHER:PTN000085191`, live UniProt SV=2 length 2053 aa; PANTHER 19.0 SV=1 was 2005 aa) is the single-copy teleost 1:1 ortholog of human `ATRX` (`UniProtKB:P46100`) inside the `Euteleostomi` clade (`PANTHER:PTN002923543`) of `PTHR46357:SF1` (not duplicated in the teleost genome duplication).

Intrinsic sequence analysis (`file:interpro/panther/PTHR46357/PTHR46357-bioinformatics/RESULTS.md`, `file:DANRE/atrx/atrx-phylo.yaml`) confirms complete retention of all functional modules of full-length vertebrate `ATRX`:
- **ADD zinc-finger histone-reader domain**: `12/12` zinc-coordinating cysteines (`C162..C259`), intact `Y194,Y195,D198,Q210` H3K9me2/3-binding pocket (aligned to human `Tyr203,Tyr204,Asp207,Gln219`), and intact `D203,D208,E209` unmodified-H3K4 acidic triad (aligned to human `Asp212,Asp217,Glu218`).
- **DAXX-binding motif**: Intact `DPENRI` at residues `867–872` (human `DPENRI@1266`).
- **SNF2 ATPase/DNA-translocase motor**: Intact Walker A `CMGLGKTL@1189` with catalytic `K1194` (human `K1600`), DEXHc motif II `DEGHVLK@1313` (`D1313,E1314,H1316`, aligned to human `D1719,E1720,H1722`), and Helicase-C motif V `STRAGSLGINLV@1699`.

Note that an older zebrafish developmental loss-of-function study of embryonic erythropoiesis and neurodevelopment (`atrx` mutant/morpholino literature) is not yet curated onto `A0A8M9QKH6` in QuickGO; all 12 rows in `atrx-goa.tsv` are phylogenetic (`IBA`) and electronic (`IEA`) annotations.

## 2. Key Annotation Decisions (`12` GOA rows)

- **`ACCEPT`**: `GO:0005524` (`ATP binding`), `GO:0006338` (`chromatin remodeling`), `GO:0140719` (`constitutive heterochromatin formation`), `GO:0031297` (`replication fork processing`), `GO:0005634` (`nucleus`, 2 rows), `GO:0005721` (`pericentric heterochromatin`), and `GO:0000781` (`chromosome, telomeric region`), plus proposed `NEW` `ISS` rows for `GO:0140658`, `GO:0016887`, and `GO:0062072`.
- **`MODIFY`**: `GO:0031490` (`chromatin DNA binding`, `IBA`) -> `GO:0003682` (`chromatin binding`), because the sole PAINT seed (`FB:FBgn0026573` / `ADD1`, `PMID:24990964`) rests on crosslinked ChIP-seq chromatin occupancy rather than direct DNA binding, while mammalian `PMID:21029860` establishes tandem-repeat ChIP-seq occupancy (`GO:0003682`) and naked G-quadruplex oligonucleotide binding (`GO:0051880`, not projected beyond mammals until its sequence determinant is mapped) rather than nucleosomal chromatin DNA binding.
- **`TOO_GENERAL`**: `GO:0000166` (`nucleotide binding`, subsumed by `GO:0005524`) and `GO:0005694` (`chromosome`, subsumed by `GO:0000781` and `GO:0005721`), plus `GO:0016787` (`hydrolase activity`) once paired with the conserved `GO:0140658` (`ATP-dependent chromatin remodeler activity`) motor annotation.
