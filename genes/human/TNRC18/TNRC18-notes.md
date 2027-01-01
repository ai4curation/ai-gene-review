# Curation Notes for Human `TNRC18` (`UniProtKB:O15417`)

## 1. Family Context and Domain Architecture

`TNRC18` (*Trinucleotide repeat-containing gene 18 protein*, 2968 aa in canonical isoform `O15417-1`, sequence version 3; also historically called `CAGL79` or `KIAA1856`) belongs to gnathostome subfamily `PANTHER:PTHR12505:SF21` (`TRINUCLEOTIDE REPEAT-CONTAINING GENE 18 PROTEIN`) within `PANTHER:PTHR12505` (`PHD FINGER TRANSCRIPTION FACTOR`). As quantified in `interpro/panther/PTHR12505/PTHR12505-bioinformatics/RESULTS.md`, PANTHER's legacy family name is a misnomer: 0/46 family members contain a canonical `C4HC3` PHD finger or sequence-specific DNA-binding domain. Instead, `TNRC18` contains:

1. An N-terminal amphipathic Sin3-PAH-binding motif (`E756-L763` = `ELADLARL`, centered on `L760`), conserved across 13/13 mammalian `SF21` orthologs (`RESULTS.md`).
2. An N-terminal/central SH3-like beta-barrel module (`Pfam:PF24912` / `InterPro:IPR056841`).
3. A central cryptic tandem Tudor domain (`Pfam:PF21744` / `InterPro:IPR048924`), conserving the five-residue `W/Y/F/D/D` mono-methyllysine pocket (`W2234, Y2242, F2264, D2266, D2268`) characterized structurally in paralog `BAHCC1` (`PMID:40592879`), though never experimentally assayed in `TNRC18`.
4. A C-terminal bromo-adjacent homology (`BAH`) domain (`Pfam:PF01426` / `InterPro:IPR001025`, residues 2817-2962; X-ray structure `PDB:8DS8`), harboring an aromatic/acidic methyl-lysine cage (`Y2837, W2858, Y2860, E2864`) and an `SF21`-diagnostic 43-residue inter-strand insertion (`E2864` to `H2908`, compared with 18 residues in paralog `BAHCC1` `PTHR12505:SF22`).

## 2. Core Experimental Biology (`PMID:37938770`, cached abstract + Swiss-Prot `O15417`)

Zhao et al. (`PMID:37938770`, *Nature* 2023; `content_type: abstract_only` in `publications/PMID_37938770.md`, with X-ray structure `PDB:8DS8` and point-mutagenesis sites curated in `TNRC18-uniprot.txt`) established `TNRC18` as an H3K9me3 reader and ERV corepressor adaptor:

- **H3K9me2/3 reader activity (`GO:0062072`)**: Biochemical, biophysical, and crystallographic (`PDB:8DS8`, residues 2785-2967) studies identified the C-terminal BAH domain (`TNRC18(BAH)`) as an H3K9me3-specific reader; UniProt `FT:MUTAGEN` curates alanine substitutions at cage residues `Y2837`, `W2858`, `Y2860`, `E2864` and flanking contacts `H2908`, `D2910`, `N2912` as abolishing H3K9me3 binding (and `W2858A` as causing ERV derepression).
- **Chromatin-protein adaptor (`GO:0140463`) and protein localization to chromatin (`GO:0071168`)**: The N-terminal segment of `TNRC18` serves as a platform for direct recruitment of `HDAC-Sin3-NCoR` corepressor complexes onto `H3K9me3`-demarcated ERVs; UniProt `FT:MUTAGEN` curates `L760A` as abolishing interaction with `SIN3A`/`SIN3B` and causing ERV derepression.
- **Transposable element silencing (`GO:0141005`)**: `TNRC18` recognizes `H3K9me3` to silence evolutionarily young class I endogenous retroviruses (`ERV1`) such as `LTR12`; disrupting `TNRC18(BAH)`-mediated `H3K9me3` engagement causes ERV derepression across mammalian cell models and neonatal lethality in mice (`PMID:37938770`).

## 3. Contextual & Disease Literature Not Over-Annotated as Core Functions

- **Myeloid inflammatory enhancer modulation (`PMID:41285767`, *Nat Commun* 2025)**: Genome-wide CRISPR knockout screening in PMA-differentiated, LPS-stimulated human `U937` monocytic cells and primary macrophages showed that `TNRC18` loss (and a Finnish-enriched intronic enhancer variant `rs748670681` that lowers `TNRC18` and adjacent `WIPI2` expression) reduces LPS-induced `IL1B`, `CCL4`, and `CCL24` expression by altering `H3K27ac` at inflammatory regulatory loci via `TNRC18`-associated `HDAC3`/`Sin3`/`NCoR` complexes. This is a downstream cell-type-specific transcriptional consequence of `TNRC18`'s chromatin co-repressor/co-regulator scaffold rather than a direct immune receptor or cytokine-processing activity.
- **Leukemic fusion & clinical structural variants (`PMID:33428799`, `PMID:32535594`, `PMID:38188848`)**: Chromosomal rearrangements fuse `TNRC18` to `RARA` (`TNRC18-RARA`) in variant acute promyelocytic leukemia lacking `PML-RARA` (`PMID:33428799`).

## 4. Audit of External Provider Research (`TNRC18-deep-research-affinage.md`) and HPA Subcellular Annotations

- **Affinage audit (`file:human/TNRC18/TNRC18-deep-research-affinage.md`)**: Narrative synthesis of `PMID:37938770` and `PMID:41285767` is accurate and high-relevance, and correctly notes `TNRC18-RARA` fusion reports in prose. However, two reportable defects exist in Affinage's structured fields (`correctness: MISCITED`):
  1. `- **partners:** HDAC, SIN3, NCOR, RARA`: lists `RARA` as a protein interaction partner of wild-type `TNRC18`, conflating oncogenic chromosomal translocation fusions (`TNRC18-RARA` in variant APL, `PMID:33428799`) with physiological binding partners.
  2. `- PMID:bio_10.1101_2025.03.12.642879`: emits a malformed pseudo-PMID identifier wrapping a bioRxiv DOI.
- **HPA immunofluorescence rows (`GO_REF:0000052`)**: `GO:0005739` (`mitochondrion`), `GO:0005829` (`cytosol`), and `GO:0031965` (`nuclear membrane`) are high-throughput antibody staining artifacts inconsistent with `TNRC18` lacking transit peptides or transmembrane segments and functioning as a nuclear/chromosomal `H3K9me3` chromatin reader (`PMID:37938770`, `TNRC18-uniprot.txt` `CC:SUBCELLULAR LOCATION: Nucleus ... Chromosome`); all three rows are `REMOVE`d with `HPA` `source_defects`, while `GO:0005654` (`nucleoplasm`) is retained as `KEEP_AS_NON_CORE` alongside `GO:0005634` (`nucleus`) and `GO:0005694` (`chromosome`), with `GO:0000785` (`chromatin`) accepted as the core site of action.
