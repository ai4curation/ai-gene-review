# Research Notes: Xenopus tropicalis bahd1 (`UniProtKB:F6VIN9`)

## 1. Orthology, Accession Resolution, and Conserved BAH Domain

Western clawed frog `bahd1` (`UniProtKB:F6VIN9`, `Xenbase:XB-GENE-1008672`, `GeneID:100496335`; 797 aa, sequence version 4) is the one-to-one *Xenopus tropicalis* ortholog of human `BAHD1` (`UniProtKB:Q8TBE0`), joining it at `Tetrapoda` (`PANTHER:PTN000281767`) with `55%` sequence identity across `703` aligned columns [source: file:genes/XENTR/bahd1/bahd1-phylo.yaml "The nearest, UniProtKB:Q8TBE0 (HUMAN), joins bahd1 at PTN000281767, a speciation node at Tetrapoda, at tree distance 1.323; 55% identity over 703 aligned columns, which span 88% of bahd1 and 90% of the seed."]. Note that the initial QuickGO/UniProt symbol lookup returned secondary isoform entry `A0A8J0SWP7`; this review is anchored to the reference-proteome PANTHER leaf accession `F6VIN9` (`UP000008143`) matching `bahd1-uniprot.txt`, `bahd1-goa.tsv`, and `bahd1-phylo.yaml` [source: file:genes/XENTR/bahd1/bahd1-uniprot.txt "ID   F6VIN9_XENTR            Unreviewed;       797 AA."].

Its C-terminal `BAH` domain (`FT DOMAIN 644..796`) strictly conserves the `H3K27me3`-reading aromatic cage at `Tyr665`, `Trp687`, and `Tyr689` (`...PYVAKISALWEEPKTGELMMSLFWYYRPE...`), homologous to human `BAHD1` `Tyr645`, `Trp667`, and `Tyr669` [source: file:interpro/panther/PTHR46576/PTHR46576-bioinformatics/RESULTS.md "| `F6VIN9` | `XB-GENE-1008672` | XENTR | Euteleostomi | `797` | `609` | `Y665` | `W687` | `Y689` | `E674` | `R690` | `E692` | `D786` | `yes` |"].

## 2. Annotation Review Summary

- **`ACCEPT`**: `GO:0003682` (`chromatin binding`, IEA and IBA), `GO:0005677` (`chromatin silencing complex`, IBA), `GO:0031507` (`heterochromatin formation`, IBA), and `GO:0045892` (`negative regulation of DNA-templated transcription`, IBA), supported by one-to-one tetrapod orthology to human and mouse `BAHD1` and strict conservation of the `BAH` `H3K27me3` aromatic cage (`Tyr665`, `Trp687`, `Tyr689`).
- **`REMOVE`**: `GO:0000976` (`transcription cis-regulatory region binding`, IBA from `FB:FBgn0052529` at `PANTHER:PTN000281764`), as `bahd1` has no sequence-specific DNA-binding domain and engages chromatin via histone `H3K27me3` recognition and corepressor interactions.
