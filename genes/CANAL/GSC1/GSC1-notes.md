# CANAL GSC1 notes

## Scope

The review was seeded with:

```bash
just fetch-gene CANAL GSC1 --uniprot-id A0A1D8PCT0
```

`GSC1` is the CGD/UniProt standard symbol for the C. albicans SC5314 FKS1 ortholog
(`orf19.10446`; UniProt `A0A1D8PCT0`). `just fetch-gene CANAL FKS1` failed because
the alias is not the indexed FungiDB symbol.

The fetch created 22 GOA rows: exact beta-1,3-glucan synthase molecular-function
calls, PAINT/InterPro beta-glucan process calls, PAINT and direct plasma-membrane
localization, one extracellular-vesicle row, one fungal-type cell wall organization
row, and seven `GO:0071466` cellular response to xenobiotic stimulus rows from
echinocandin-target or biofilm drug-resistance papers.

## Automated research

`just deep-research CANAL GSC1 --provider perplexity` could not produce a provider
report. The first run exposed the intentionally sparse checkout's missing
`templates/gene_research_go_focused.md`; after adding `templates/`, the recipe failed
because only `claude_code` was available and the requested `perplexity` provider was
not installed. No provider-authored deep-research file was created.

## Literature notes

- Mio et al. cloned `GSC1` and `GSL1/GSL2`, found 10-16 predicted transmembrane
  helices in each product, detected `GSC1` and `GSL1` mRNA in growing yeast-phase
  cells, and connected GSC1 to beta-1,3-glucan synthase biochemically: peptides from
  the purified 210-kDa enzyme mapped to Gsc1 and partial disruption reduced cell-wall
  beta-glucan [source: PMID:9209021 "GSC1 is the gene for a subunit of beta-1,3-glucan synthase"].
- Kurtz et al. isolated spontaneous pneumocandin-resistant C. albicans mutants with
  resistant in vitro glucan synthase activity; the paper predates cloning of
  CaFKS1/GSC1 and is interpreted via Douglas et al.'s subsequent mapping of those
  semidominant resistant alleles to CaFKS1 [source: PMID:8757860 "in vitro glucan synthase activity that is more resistant to pneumocandins"] [source: PMID:9371352 "CaFks1p is a target of the echinocandins"].
- Douglas et al. disrupted CaFKS1 alleles in the spontaneous resistant strains and
  showed that strains CAI4R1, NR2, and NR4 were heterozygous for dominant or
  semidominant resistance mutations at CaFKS1; they also could not inactivate both
  CaFKS1 alleles [source: PMID:9371352 "unable to inactivate both alleles at CaFKS1"].
- Park et al. showed that FKS1 substitutions are necessary and sufficient for reduced
  echinocandin susceptibility in C. albicans and S. cerevisiae, and Garcia-Effron et
  al. tied MICs to kinetic inhibition of mutant C. albicans Fks1 enzymes
  [source: PMID:16048935 "substitutions in the Fks1p subunit of GS are sufficient"] [source: PMID:18955538 "mutant 1,3-beta-d-glucan synthase enzymes"].
- Xu et al. used the C. albicans fitness test to identify the glucan synthase
  catalytic and regulatory subunits, FKS1 and RHO1, with their cognate inhibitors,
  caspofungin and ergokonin A [source: PMID:17604452 "the catalytic subunit (FKS1) and the regulatory subunit (RHO1)"].
- Angiolella et al. selected a micafungin-resistant strain with a homozygous
  FKS1/`FSK1` mutation and broader wall/pathogenicity phenotypes; these data are
  mutant drug-resistance phenotypes rather than the wild-type Gsc1 function
  [source: PMID:18180350 "CO23 RFK had a homozygous mutation in the FSK1 gene"].
- Nett et al. showed that Smi1, Rlm1, and Fks1 help produce drug-sequestering biofilm
  beta-glucan [source: PMID:21666076 "Smi1p functions in conjunction with Rlm1p and Fks1p"].
- Cabezón et al. performed C. albicans plasma-membrane proteomics; the cached record
  is abstract-only, but the direct CGD row agrees with Gsc1's predicted topology and
  the PAINT FKS plasma-membrane node [source: PMID:19824013 "global picture of the protein composition of the C. albicans plasma membrane"].
- Dawson et al. found Gsc1 among proteins enriched in C. albicans extracellular
  vesicles, making EV residence a supported but non-core location for this
  plasma-membrane synthase [source: PMID:32363014 "marker candidates with numerous transmembrane domains such as GSC1"].

## Review decisions

- Keep all exact `GO:0003843` beta-1,3-glucan synthase rows, the synthase-complex row,
  and the plasma-membrane rows.
- Modify `(1->3)-beta-D-glucan biosynthetic process` and fungal-type cell-wall
  polysaccharide biosynthesis to `GO:0071970`, the fungal cell-wall beta-1,3-glucan
  branch used for FKS/GSC proteins.
- Mark generic `membrane` as too general because the plasma-membrane localization is
  retained.
- Keep extracellular vesicle as non-core: the proteomics evidence is direct, but EVs
  are not the main site of Gsc1 catalysis.
- Mark `GO:0031505` fungal-type cell wall organization as over-annotated because
  PMID:18180350 assayed broad consequences of a micafungin-selected fks1 mutant.
- Mark the seven `GO:0071466` rows as over-annotated. Resistant FKS1 alleles,
  target haploinsufficiency under beta-glucan synthase inhibitors, and biofilm
  matrix drug sequestration all support Gsc1 as the synthase target; they do not make
  the constitutive wild-type enzyme a xenobiotic-response effector.
