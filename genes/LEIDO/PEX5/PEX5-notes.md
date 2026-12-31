# PEX5 notes

## Deep research

`just deep-research LEIDO PEX5 --provider perplexity` was attempted after
seeding the review, but `agentapi` was not available on `PATH` and the command
reported only `claude_code` as an available provider. No generated
`PEX5-deep-research-*.md` file was written; the literature synthesis for this
review is instead recorded in `PEX5-deep-research-manual.md`.

## Annotation decisions

The three direct `GO:0000268` rows are all true for LdPEX5. PMID:10788481
measured full-length and C-terminal LdPEX5 binding to an XPRT PTS1 cargo;
PMID:15929724 mapped the LdPEX5 surface that docks the PTS1-laden receptor at
LdPEX14; PMID:38675653 purified the C-terminal LdPEX5 TPR domain and measured
binding to PTS1 peptides from three glycosomal matrix cargos.

The single `GO:0005515 protein binding` row is removed under the generic
protein-binding policy even though the underlying LdPEX5-LdPEX14 interaction
is well supported. The row is biologically represented by the existing
`GO:0016560 protein import into peroxisome matrix, docking` row.

`GO:0034468 glycosome lumen` is kept as non-core. UniProt's SubCell mapping
faithfully follows its glycosome-matrix statement, and PEX5-family receptors
enter the matrix transiently during the import cycle, but the direct
experiment only resolves LdPEX5 as predominantly cytosolic with a
glycosome-associated pool. The core review therefore names cytosol and
glycosome membrane, not glycosome lumen.

## PANTHER and PAINT

UniProt places A0A3S7X906 in PEX5 family `PTHR10130:SF0`. The cached PAINT
slice has `GO:0000268`, `GO:0030674`, `GO:0005778`, `GO:0005829`,
`GO:0016560` and `GO:0016561` IBDs at the PEX5-family Eukaryota node
`PTN000014838`. GOA has corresponding direct, TreeGrafter, ARBA or UniProt IEA
rows for four of those terms but no GO-Central IBA rows because L. donovani is
not currently receiving PAINT IBA in this project; `GO:0030674` and
`GO:0016561` are larger coverage gaps because no L. donovani GOA row covers
either term at all. The review records that as a candidate PAINT/GOA coverage
request rather than a biological propagation defect.

QuickGO checks on 2026-12-06 returned `GO:0005777 peroxisome` and
`GO:0042579 microbody` among the `is_a`/`part_of` ancestors of
`GO:0020015 glycosome`, and returned `GO:0005778 peroxisomal membrane`,
`GO:0031903 microbody membrane`, `GO:0020015 glycosome`, and `GO:0005777
peroxisome` among the `is_a`/`part_of` ancestors of `GO:0046860 glycosome
membrane`. The GOA `peroxisome` and `peroxisomal membrane` rows are therefore
true in GO parentage; the `peroxisomal membrane` row is still modified to the
taxon-specific glycosome membrane term for clarity.

## Membrane docking evidence, 2026-12-27

Cyr et al. used the lipid composition of *L. donovani* promastigote glycosomes to model the membrane. [PMID:29259081](https://pubmed.ncbi.nlm.nih.gov/29259081/) reports “To examine the LdPEX14-membrane interaction, we purified L. donovani promastigote glycosomes and determined the phospholipid and fatty acid composition.”

In these large unilamellar vesicles, free and cargo-loaded LdPEX5 both required surface LdPEX14 for docking. [PMID:29259081](https://pubmed.ncbi.nlm.nih.gov/29259081/) reports “Moreover, we demonstrated that the binding of LdPEX5 receptor or LdPEX5-PTS1 receptor-cargo complex was contingent on the presence of LdPEX14 at the surface of LUVs.” The assay measured membrane binding. Cargo passage across the membrane and the depth of receptor entry remain unresolved by this experiment.

The merged glycosomal matrix protein import module assigns A0A3S7X906 to `pex5_pts1_receptor` and its partner to `pex14_docking_unit`.
