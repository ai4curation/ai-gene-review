# asb-1 (Caenorhabditis elegans, UniProtKB:Q20053) — Curator Notes

## 1. Identity, Germline vs Somatic Subfunctionalization (`asb-1` vs `asb-2`), and Nematode Stator Remodeling
- **Gene / Protein**: *Caenorhabditis elegans* `asb-1` (`WB:WBGene00000206`, `F35G12.10`, Chromosome III; `UniProtKB:Q20053`, sequence version 1, 301 aa; PANTHER 19.0 leaf `PTN000296534` in `PANTHER:PTHR12733:SF3`).
- **Autosomal germline `asb-1` vs X-linked somatic `asb-2` (`PMID:17223323`)**:
  - *Caenorhabditis* duplicated peripheral-stalk subunits `b` and `g` into autosomal germline-specific isoforms (`asb-1` `Q20053` in `PTHR12733:SF3` and `asg-1`) and X-linked somatic isoforms (`asb-2` `Q19126` in `PTHR12733:SF6`, 305 aa, ~75% identical to `asb-1`, and `asg-2`), compensating for meiotic X-chromosome silencing in the *C. elegans* germ line (`PMID:17223323`).
  - Endogenous `asb-1` is expressed specifically in germline mitochondria from the L1 larval stage; `asb-1` loss-of-function mutants and RNAi cause 100% penetrant sterility and halve the rate of germline proliferation/progression without altering the rate of somatic development (*"We found that development of asb-1 mutant germ line was not arrested at any stage, but did slow to half the rate of wild type, whereas the rate of somatic development was the same in asb-1 mutants as that of wild type, indicating that asb-1 is required to maintain the rate of germline development but has no effect on somatic development"*, `PMID:17223323`).
- **Nematode-specific peripheral-stalk extension (`PMID:38164968`, `PTHR12733-bioinformatics/RESULTS.md`)**:
  - Because *C. elegans* mitochondrial DNA lacks `MT-ATP8` (subunit 8) and supernumerary subunits `i/j` and `k`, nematode Complex V incorporates lineage-specific N-terminal extensions on peripheral-stalk subunits including subunit `b` (`asb-1` is 301 aa vs 256 aa in human; `ntail_len = 107`) and rearranges subunits `b`, `d`, `e`, `f`, and `g` into a wider ~86-degree crista dimer angle (`PMID:38164968`).
  - Downstream of this N-terminal matrix extension, `asb-1` (`Q20053`) conserves the canonical eukaryotic dual-transmembrane Fo hairpin (`bH2` `125-140`, `KD = 2.208`; `KELWVFEEQ` IMS loop carrying `Glu142` and `Trp144`; `bH3` `149-167`, `KD = 1.629`, N-capped by polar `Gln149` aligned to human `Glu98` and carrying `Leu162` aligned to yeast `Atp4p` `Leu103`), continuous 114-aa matrix stator rod (`168-281`, carrying `Ile271` aligned to human `Val219`), and C-terminal `bH4` OSCP-binding helix (`282-301`, carrying `Ile291`/`Leu294`/`Leu297` aligned to human `Ile240`/`Leu243`/`Leu246`).

## 2. Critical Re-Evaluation of Somatic Ciliary Claim (`PMID:15563610`) and `asb-1-deep-research-wormbase.md`
- **`PMID:15563610` (Hu & Barr 2005) ciliary localization (`GO:0097730 non-motile cilium`, `UNDECIDED` + `full_text_request`)**:
  - `PMID:15563610` is abstract-only in the local cache (`full_text_available: false`), and its abstract mentions only `"ATP-2 and other ATP synthase components"` colocalizing with `LOV-1` and `PKD-2` in cilia without naming `asb-1` versus its ~75%-identical somatic X-linked paralog `asb-2` or reporting reporter promoter/copy-number details.
  - Subsequent genetic and expression analysis by Kawasaki et al. (`PMID:17223323`) proved that endogenous `asb-1` is germline-specific and has zero effect on somatic development when specifically mutated, whereas somatic tissues express X-linked `asb-2`. Because full text of `PMID:15563610` is unavailable locally, `GO:0097730` (`non-motile cilium`) is marked `UNDECIDED` with a `CHECK_FIGURES_TABLES` `full_text_request`.
- **Audit of `asb-1-deep-research-wormbase.md` (`WB:WBGene00000206`, `correctness: DISPUTED`, `relevance: HIGH`)**:
  1. **Mechanistic error (`WRONG_STATEMENT`)**: States *"asb-1 encodes the B subunit of the membrane-bound F0 proton channel portion of ATP synthase"*, conflating stationary peripheral-stalk stator subunit `b` with the `a`/`c`-ring Fo proton channel (`PMID:38164968`, `PMID:32900941`).
  2. **Somatic ciliary/mating overstatement (`OUTDATED_STATEMENT`)**: States *"in addition, asb-1 is required for response to hermaphrodite contact, the first step in a series of stereotypical male mating behaviors; expression of asb-1 mRNA is enriched in the germline and an ASB-1::GFP fusion localizes to mitochondria and to cilia of the male-specific CEM neurons"* (`PMID:15563610`) without noting that Kawasaki et al. (`PMID:17223323`) subsequently demonstrated that endogenous `asb-1` is germline-specific, has no somatic mutant phenotype, and shares high nucleotide/protein identity with somatic X-linked `asb-2`.

## 3. GOA Annotation Review Summary (12 existing rows)
- **`ACCEPT` (Core)**:
  - `GO:0045259` (`proton-transporting ATP synthase complex`, `part_of`: `IBA`)
  - `GO:0046933` (`proton-transporting ATP synthase activity, rotational mechanism`, `contributes_to`: `IBA`)
  - `GO:0005743` (`mitochondrial inner membrane`, `is_active_in`/`located_in`: `IBA`, `IEA`)
  - `GO:0005739` (`mitochondrion`, `located_in`: `IEA`, `EXP PMID:17223323`, `IDA PMID:15563610`)
- **`TOO_GENERAL`**:
  - `GO:0015986` (`proton motive force-driven ATP synthesis`, `involved_in`: `IBA`, `IEA`) — true compartment-neutral parent term subsumed by mitochondrial descendant `GO:0042776`.
- **`MARK_AS_OVER_ANNOTATED`**:
  - `GO:0015078` (`proton transmembrane transporter activity`, `enables`, `IEA`) and `GO:1902600` (`proton transmembrane transport`, `involved_in`, `IEA`) — peripheral-stalk stator subunit, not the proton-conducting channel.
- **`UNDECIDED` (pending full-text figures/tables check)**:
  - `GO:0097730` (`non-motile cilium`, `located_in`, `IDA PMID:15563610`) — cached `PMID:15563610` is abstract-only and does not name `asb-1` vs somatic `asb-2` in its abstract, while endogenous `asb-1` is germline-specific (`PMID:17223323`); marked `UNDECIDED` with `full_text_request` (`CHECK_FIGURES_TABLES`).
- **`NEW` (Core mitochondrial process)**:
  - Propose `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`, `involved_in`) supported by germline mitochondrial Complex V function (`PMID:17223323`, `PMID:38164968`).
