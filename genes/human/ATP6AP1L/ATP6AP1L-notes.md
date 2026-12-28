# ATP6AP1L (Q52LC2, HGNC:28091, ENSG00000205464) — Curation Notes

## Genomic & Evolutionary Audit (`PANTHER:PTHR12471:SF3`)
- Human `ATP6AP1L` (alias `ATP6AP1LP`, chromosome `5q14.2`, `HGNC:28091`, `ENSG00000205464`, `RefSeq:NR_169868.1`) is the human syntenic locus of jawed-vertebrate `PTHR12471:SF3` (`Ac45RP` / `Atp6ap1l`), which arose by duplication at the jawed-vertebrate ancestor (`PTN000279799`, Euteleostomi).
- Across `PANTHER 19.0` (`PTHR12471-bioinformatics/RESULTS.md`), **zero catarrhine/primate species** (`HUMAN`, `PANTR`, `GORGO`, `MACMU`) retain an intact `SF3` ortholog in the phylogenetic tree (`PTN002647436`), whereas 9 non-primate mammals (including mouse `D3Z5W0`, 336 aa; rat `D3ZA00`, 336 aa), chicken, amphibians, and teleosts encode full-length (~313–369 aa) signal-peptide-bearing `Ac45RP` proteins.
- HGNC (`HGNC:28091`), Ensembl/GENCODE (`ENSG00000205464`), and NCBI RefSeq (`NR_169868.1`; former `NM_001017971.4` withdrawn as a pseudogene and `NM_001039779.1` suppressed as a nonsense-mediated decay candidate) classify human `ATP6AP1L` as a **transcribed unitary pseudogene**.
- The reviewed Swiss-Prot record `UniProtKB:Q52LC2` (`VAS1L_HUMAN`, 224 aa, `PE=2`) is a stale 2008 conceptual translation of MGC brain cDNAs (`BC093982`/`BC112191`, `PMID:15489334`) initiating at an internal methionine aligned to `Met113` of mouse `Atp6ap1l` (`D3Z5W0`). Consequently:
  1. `Q52LC2` completely lacks an N-terminal ER signal peptide (`sp_kd15 = 0.37` vs `2.45` in mouse `D3Z5W0` and `2.03` in human `ATP6AP1` `Q15904`) and lacks the N-terminal β-strands of the luminal `VAS1_LD` β-prism domain (including the `Tyr313`/`Phe144` position).
  2. Without a signal peptide, even a hypothetical translation product from internal `Met1` could not translocate into the ER lumen to form the metazoan luminal disulfide (`Cys91`–`Cys141`) or assemble into luminal/membrane V-ATPase V0 complexes.
  3. PeptideAtlas, MassIVE, and ProteomicsDB report zero uniquely mapping mass-spectrometry peptides for `Q52LC2` (`Pharos: Tdark`).
- Checked Affinage provider via `affinage_deep_research.py human ATP6AP1L --write`: Affinage serves no record for `ATP6AP1L` (HTTP 404 / not indexed because HGNC/Ensembl classify `ATP6AP1L` as a unitary pseudogene).

## Literature Search & Annotation Review (4 GOA IEA rows)
- PubMed searches for `"ATP6AP1L"`, `"Q52LC2"`, `"VAS1L_HUMAN"`, `"FLJ33817"`, and `"LOC92270"` retrieve:
  - `PMID:15489334` (MGC Project Team, 2004): high-throughput cDNA cloning resource paper (`BC093982`/`BC112191`), no functional characterization.
  - `PMID:34359652` (Ma, Ren & Huang, 2021, *Cancers*): breast cancer GWAS follow-up showing that intronic SNP `rs10514231` in neighboring `ATG10` alters `TCF7L2` enhancer binding and `ATP6AP1L` transcript abundance, and that ectopic plasmid overexpression of `ATP6AP1L` cDNA in cancer cell lines reduces proliferation, migration, and invasion. Ectopic overexpression does not establish endogenous translation or membrane-vesicle localization of a functional human `ATP6AP1L` protein.
  - `PMID:33933532` (Jansen et al., 2021, *Prog Neurobiol*): characterizes intact non-primate vertebrate `Ac45RP` (`Atp6ap1l`) in mouse neurons as a brain-specific V0-interacting constituent of unconventional neurite secretory vesicles.
- All 4 GOA rows (`GO:0012505` ARBA, `GO:0016020` UniProt SubCell, `GO:0030659` ARBA, `GO:0098588` ARBA) are automated domain/keyword projections onto a catarrhine unitary pseudogene conceptual fragment lacking an ER signal peptide and lacking endogenous protein evidence; all 4 are marked `REMOVE`.
