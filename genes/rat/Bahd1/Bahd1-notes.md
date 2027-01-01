# Research Notes: Rat Bahd1 (`UniProtKB:D3ZHT3`)

## 1. Orthology, Sequence Version Shift, and BAH Aromatic Cage Conservation

Rat `Bahd1` (`UniProtKB:D3ZHT3`, `RGD:1563127`; 771 aa in live UniProt sequence version 2, `PE=1` from multi-organ phosphoproteomics) is the one-to-one *Rattus norvegicus* ortholog of human `BAHD1` (`UniProtKB:Q8TBE0`, `92%` identity across `723` aligned PANTHER columns) and mouse `Bahd1` (`UniProtKB:Q497V6`, sister leaf in `Murinae` `PTN000281778`) [source: file:genes/rat/Bahd1/Bahd1-phylo.yaml "The nearest, UniProtKB:Q8TBE0 (HUMAN), joins Bahd1 at PTN000281772, a speciation node at Euarchontoglires, at tree distance 0.103; 92% identity over 723 aligned columns, which span 94% of Bahd1 and 93% of the seed."].

- **Sequence version coordinate note**: PANTHER 19.0 indexes sequence version 1 (`772 aa`), where the `H3K27me3`-binding `BAH` aromatic cage sits at `Tyr637`, `Trp659`, and `Tyr661` [source: file:interpro/panther/PTHR46576/PTHR46576-bioinformatics/RESULTS.md "| `D3ZHT3` | `1563127` | RAT | Euteleostomi | `772` | `581` | `Y637` | `W659` | `Y661` | `E646` | `R662` | `E664` | `D761` | `yes` |"]. In current UniProt sequence version 2 (`771 aa`, `GRCr8` `ENSRNOP00000013878.6`, `FT DOMAIN 615..770`), a 1-residue N-terminal/central length difference shifts the conserved cage by `-1` to `Tyr636`, `Trp658`, and `Tyr660` (`...PYVAKISALWENPESGELMMSLLWYYRPE...`) [source: file:genes/rat/Bahd1/Bahd1-uniprot.txt "SQ   SEQUENCE   771 AA;  83641 MW;  C7579E8F1C477511 CRC64;"].
- **Proteomic detection**: Endogenous rat `Bahd1` protein phosphorylation was detected across rat organs by quantitative mass spectrometry in Lundby et al. (2012) [source: PMID:22673903 "Here we present the broadest tissue catalogue of phosphoproteins to date, covering 31,480 phosphorylation sites on 7,280 proteins quantified across 14 rat organs and tissues."].

## 2. Annotation Review Summary

- **`ACCEPT`**: `GO:0003682` (`chromatin binding`, IBA, IEA, ISO), `GO:0005677` (`chromatin silencing complex`, IBA, ISO), `GO:0031507` (`heterochromatin formation`, IBA, ISO), and `GO:0045892` (`negative regulation of DNA-templated transcription`, IBA, ISO), supported by `92%` identity to human `BAHD1`, `99%` identity across the `BAH` domain, and strict retention of the `Tyr636`/`Trp658`/`Tyr660` `H3K27me3`-reading cage.
- **`KEEP_AS_NON_CORE`**: `GO:0005654` (`nucleoplasm`, ISO from `UniProtKB:Q8TBE0`), capturing the soluble nucleoplasmic fraction alongside chromatin-bound `Bahd1`.
- **`REMOVE`**: `GO:0000976` (`transcription cis-regulatory region binding`, IBA from `FB:FBgn0052529` via `PANTHER:PTN000281764`), because neither vertebrate `BAHD1` nor *Drosophila* `Hers` is a sequence-specific cis-regulatory DNA-binding factor.
