# Curation Notes for Mouse `Tnrc18` (`UniProtKB:Q80WC3`)

*External deep-research provider note*: Affinage is human-only, and MGI does not provide narrative hand-written MOD gene descriptions (its automated note summarizes mutant phenotypes; see `projects/MOD_DESCRIPTIONS.md`).

## 1. Family Context and Residue Mapping (`UniProtKB:Q80WC3`, sv 2, 2878 aa)

Mouse `Tnrc18` (`MGI:3648294`, historical synonyms `Kiaa1856`, `Zfp469`) is the 1:1 murine ortholog of human `TNRC18` (`UniProtKB:O15417`) in `PANTHER:PTHR12505:SF21` (`TRINUCLEOTIDE REPEAT-CONTAINING GENE 18 PROTEIN`). Cross-family alignment in `interpro/panther/PTHR12505/PTHR12505-bioinformatics/RESULTS.md` confirms full conservation of every functional module on `Q80WC3` (sv 2):

- **N-terminal Sin3-PAH-binding motif**: `ELADLARL` with core leucine `L687` (orthologous to human `O15417` `L760`).
- **Central cryptic tandem Tudor domain (`IPR048924`)**: intact five-residue `W/Y/F/D/D` pocket at `W2165, Y2173, F2195, D2197, D2199` (unassayed in `SF21`).
- **C-terminal BAH domain (`IPR001025`, residues 2727-2872)**: intact aromatic/acidic H3K9me2/3-binding cage at `Y2747, W2768, Y2770, E2774`, `-3` pocket `A2740`, and `SF21`-diagnostic 43-residue inter-strand insertion.

**Knock-in mutagenesis site in `Tnrc18-uniprot.txt` (`PMID:37938770`)**: UniProt Swiss-Prot `Q80WC3` (sv 2, 2878 aa) maps the murine BAH-cage knock-in mutation (`WFY -> AFA`, disrupting the second and third aromatic walls of the `Y2747/W2768/Y2770/E2774` cage) to `FT   MUTAGEN         2768..2770` (`PMID:37938770`).

## 2. Direct In Vivo Mouse Genetics & Ortholog Evidence (`PMID:37938770`)

- Point mutagenesis disrupting `Tnrc18(BAH)`-mediated `H3K9me3` engagement (`W2768A/Y2770A` in `Q80WC3`, `FT:MUTAGEN 2768..2770`) causes neonatal lethality, dwarfism in surviving animals, and derepression of endogenous retroviruses (`PMID:37938770`, `Tnrc18-uniprot.txt`), directly establishing `GO:0141005` (`IMP`) in mouse.
- Molecular functions (`GO:0062072` `histone H3K9me2/3 reader activity`, `GO:0140463` `chromatin-protein adaptor activity`, `GO:0003682` `chromatin binding`), `GO:0071168` (`protein localization to chromatin`), and `GO:0000785` (`chromatin`) are transferred by `ISS`/`ISO` from human `O15417` and fully supported by 100% conservation of the BAH cage (`Y2747/W2768/Y2770/E2774`) and `L687` Sin3-interaction motif plus direct `W2768A/Y2770A` knock-in phenocopy in mouse.

## 3. Source Defects Audited

1. **Propagated HPA extranuclear artifacts (`ISO` `GO_REF:0000119` from `UniProtKB:O15417`)**: `GO:0005739` (`mitochondrion`), `GO:0005829` (`cytosol`), and `GO:0031965` (`nuclear membrane`) were automatically projected onto mouse `Q80WC3` from defective HPA immunofluorescence rows on human `O15417`. All three are `REMOVE`d with `source_defects` targeting the upstream donor `record: UniProtKB:O15417` (`resource: HPA`).
2. **UniProt `CC:FUNCTION` miscitation (`file:mouse/Tnrc18/Tnrc18-uniprot.txt`)**: Line 68-74 of `Tnrc18-uniprot.txt` attributes ERV class-I `LTR12` silencing to `PubMed:15368895` (`{ECO:0000269|PubMed:15368895}`), whereas `PMID:15368895` (Okazaki et al. 2004) is a high-throughput cDNA sequencing paper of 500 mouse `mKIAA` clones (`Kiaa1856`) with zero functional assays, and the ERV/LTR12 finding comes from Zhao et al. `PMID:37938770`. Recorded as a `CONFIRMED` `WRONG_STATEMENT` `source_defect` on `file:mouse/Tnrc18/Tnrc18-uniprot.txt`.
