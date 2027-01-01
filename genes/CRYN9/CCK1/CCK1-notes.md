# CCK1 curation notes

## Summary

CCK1 / CNAG_00556 is the H99 casein kinase I homolog reviewed as UniProtKB
J9VED5. UniProtKB has only six GOA rows: three kinase/ATP molecular-function
predictions, two plasma-membrane rows, and one experimental protein serine
kinase row. There is no PAINT IBA row for CCK1 in the 2026-07 GOA snapshot, so
the review rests on the Wang et al. CCK1 paper plus InterPro/UniProt sequence
features.

## Primary paper

Wang et al. identified Cck1 as a C. neoformans casein kinase I protein and
showed that it could partly complement the S. cerevisiae `yck1 yck2`
temperature-sensitive mutant; in the same heterologous system, GFP-Cck1 was
found at the cell membrane [PMID:21926330; quoted from the paper, not in our copy: Cck1 expression partially rescued | GFP-Cck1 protein was localized at the cell membrane]. The committed
`PMID_21926330.md` cache is abstract-only even though a PMC ID is present, so
the heterologous complementation and localization snippets were checked against
the ASM full text and stored as `supporting_text_fulltext`.

The C. neoformans phenotypes in Wang et al. support CCK1 as a stress-pathway
kinase rather than a structural wall enzyme: cck1-null strains were
hypersensitive to SDS, osmotic stress, and oxidative stress, were defective in
mating, had altered Mpk1 and Hog1 phosphorylation, and were attenuated in a
murine infection model [source: PMID:21926330 "Cck1 regulates the phosphorylation of both Mpk1 and Hog1"].

The Mpk1/Hog1 phospho-blots justify adding `GO:0043408 regulation of MAPK
cascade`, but the review still stops the catalytic/process chain at generic
protein phosphorylation because the direct physiological Cck1 substrates that
connect the membrane kinase to the Mpk1, Hog1, Fbp1, and mating outputs remain
unknown.

Two sequence-level observations support and delimit the plasma-membrane call.
First, CCK1 ends in `NGFIRFITCG CFR`, placing Cys479/Cys481 where Yck1/Yck2 use
a C-terminal palmitoylation motif for membrane attachment. Second, UniProt's
`DR GO; GO:0000324; C:fungal-type vacuole; IEA:UniProtKB-ARBA` line is not in
GOA and is likely a Yck3-like paralog over-propagation rather than a supported
location for this Yck1/Yck2-like family member.

## GOA decisions

- `GO:0004672 protein kinase activity`: modified to `GO:0004674 protein
  serine/threonine kinase activity`, because the row's InterPro
  `IPR008271 Ser/Thr_kinase_AS` evidence supports the more specific Ser/Thr
  kinase class.
- `GO:0004674 protein serine/threonine kinase activity`: accepted from the EC
  2.7.11.1 mapping and the UniProt serine/threonine Rhea reactions.
- `GO:0106310 protein serine kinase activity`: accepted from the Wang et al.
  experimental assignment and the curated L-seryl-protein reaction.
- `GO:0043408 regulation of MAPK cascade`: proposed from Wang et al.'s Mpk1 and
  Hog1 phosphorylation phenotypes.
- `GO:0005524 ATP binding`: kept as non-core because the kinase domain has a
  predicted ATP-binding pocket, but ATP binding is an auxiliary property of the
  catalytic kinase domain.
- `GO:0005886 plasma membrane`: accepted for both the EXP and
  UniProtKB-SubCell rows with a caveat that the direct assay expressed
  C. neoformans GFP-Cck1 heterologously in S. cerevisiae.
