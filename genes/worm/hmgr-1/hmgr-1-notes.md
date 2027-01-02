# Review notes: *C. elegans* hmgr-1 (F08F8.2, UniProtKB:Q19207)

## What the gene is

`hmgr-1` / F08F8.2 encodes the single *C. elegans* 3-hydroxy-3-methylglutaryl-CoA
reductase (EC 1.1.1.34), the rate-controlling enzyme of the mevalonate pathway. The entry
is unreviewed TrEMBL, 550 aa, PANTHER PTHR10572:SF24, and all of its functional lines come
from the UniRule RuleBase rule RU361219 rather than from curation of the nematode protein
[source: file:worm/hmgr-1/hmgr-1-uniprot.txt "Belongs to the HMG-CoA reductase family."].
GOA carries ten rows, all electronic or phylogenetic: there is no experimental GO
annotation on this gene despite a sizeable statin and RNAi literature.

## No sterol branch

*C. elegans* is a cholesterol auxotroph with no squalene synthase, so its mevalonate
pathway makes no sterols
[source: PMID:22204706 "C. elegans is a cholesterol auxotroph and it has no homologue for the enzyme squalene synthase (also known as farnesyl-diphosphate farnesyltransferase 1, or FDFT1). Therefore C. elegans does not use the mevalonate pathway to synthesize squalene or its derivative, cholesterol."],
a point Mörck et al. make the basis of their whole study
[source: PMID:19826081 "The nematode Caenorhabditis elegans possesses a mevalonate pathway that lacks the branch leading to cholesterol synthesis, and thus represents an ideal organism to specifically study the noncholesterol roles of the pathway."],
and which Shamsuzzama et al. generalise across the phylum
[source: PMID:32559444 "A sterol auxothropy signature in the genomes of many invertebrates, including nematodes and most arthropods, suggests widespread cholesterol auxotrophy in animals."].
So `GO:0016126 sterol biosynthetic process`, inherited by IBA from the Archaea-Eukaryota
node PTN000060346, is a lineage mismatch and is removed. Jahn et al. frame the organism
the same way
[source: PMID:32010481 "As C. elegans harbors the mevalonate pathway, but is cholesterol-auxotroph, it is particularly suitable to study cholesterol-independent effects of statins on aging-associated phenotypes."].

## What the pathway does instead, and what the gene's own phenotypes are

The non-sterol outputs are prenyl groups, dolichol, the coenzyme Q side chain and the
isopentenyl moiety of modified tRNA
[source: PMID:22396595 "The mevalonate pathway is highly conserved and mediates the production of isoprenoids, which feed into biosynthetic pathways for sterols, dolichol, ubiquinone, heme, isopentenyl adenine, and prenylated proteins."].
Inhibiting the enzyme pharmacologically or by RNAi arrests development and abolishes
membrane association of a prenylation reporter
[source: PMID:19826081 "Inhibiting HMG-CoA reductase in C. elegans using statins or RNAi leads to developmental arrest and loss of membrane association of a GFP-based prenylation reporter."],
with the unfolded protein response induced downstream and everything rescued by mevalonate
[source: PMID:22204706 "inhibiting the mevalonate pathway at the rate limiting step of HMG-CoA reductase (HMGR) using statins also causes embryonic lethality, which can be rescued by providing mevalonate exogenously"].
Partial knockdown is also enough to produce an ageing phenotype
[source: PMID:32010481 "we show that low doses of lovastatin or a mild HMG-CoA reductase knockdown via hmgr-1(RNAi) in C. elegans substantially attenuate aging pigment accumulation, which is a well-established surrogate marker for biological age."].
None of these support a new GO process term for the gene product: they are
organism-level consequences of removing the pathway's product, and the entity that
performs prenylation, glycosylation or quinone assembly is a different enzyme in each case
(the participation test in CLAUDE.md). They are recorded in the description instead.

Note also that the mitochondrial unfolded protein response, which protects worms against
statins, does not act by changing HMG-CoA reductase levels in this animal
[source: PMID:29599115 "we found that the UPRmt does not directly affect the levels of the statin target HMG-CoA reductase, the rate-controlling enzyme of the mevalonate pathway in mammals."],
which is one reason not to read mammalian HMGCR regulation onto hmgr-1. *C. elegans* also
has no Insig gene [source: PMID:22204706 "it lacks an Insig gene"], so the sterol-driven
degradation circuit that the mammalian membrane domain serves has no counterpart here.

## The main finding: the membrane and sterol-sensing region is absent

Canonical class I HMG-CoA reductases are polytopic ER membrane proteins with an
N-terminal sterol-sensing region. HMGR-1 is not. Three independent signals agree, and a
clade survey shows it is not a gene-model artefact; the analysis is in
`hmgr-1-bioinformatics/` [source: file:worm/hmgr-1/hmgr-1-bioinformatics/RESULTS.md "The only hydrophobic segments in HMGR-1 are a pair of overlapping windows at residues"].

1. No hydrophobic segment in residues 1-400 (0 windows at mean Kyte-Doolittle >= 1.6,
   against 9 for fly Hmgcr, 11 for human HMGCR and 4 for yeast Hmg1). The one hydrophobic
   stretch, 467-488, sits inside the catalytic region, where each comparator also has one
   that is not annotated as transmembrane.
2. No membrane-region signature. The entry matches the full catalytic set (IPR002202,
   IPR004554, IPR023074, IPR023076, IPR009023, IPR009029, PF00368, PS50065) and none of
   IPR000731, IPR053958, PF12349, PS50156 or the metazoan family signature IPR004816,
   all of which the fly, human and yeast records carry.
3. Length: 550 aa against 888-1054 for the comparators, and the PANTHER family alignment
   covers only 46% of human HMGCR against 74% of hmgr-1
   [source: file:worm/hmgr-1/hmgr-1-phylo.yaml "51% identity over 405 aligned columns, which span 74% of hmgr-1 and 46% of the seed"].

The UniProt survey of nematode PTHR10572 members (166 entries) splits cleanly by clade:
24 of 35 Enoplea entries (*Trichinella*, *Trichuris*) carry 3-7 transmembrane segments at
670-1192 aa, while across 131 Chromadorea entries - ten *Caenorhabditis* species, the
strongylids, the filarial worms, *Ascaris*, *Enterobius* and the plant-parasitic genera -
the only TRANSMEM call is on a 346-aa fragment. Ten independently sequenced
*Caenorhabditis* genomes give the same short protein, so F08F8.2 is not a truncated model
and no `gene_model_issues` entry is warranted. The simplest reading is loss of the
N-terminal membrane and sterol-sensing region on the branch to Chromadorea.

Consequences for curation:

- `GO:0005789 endoplasmic reticulum membrane`, both the IBA from PTN000060347 and the IEA
  from the UniProt subcellular-location line, are removed. A protein with no
  transmembrane segment is not a multi-pass ER membrane protein. Peripheral association
  through a partner is not excluded, which is why no replacement location is asserted.
- `GO:0005778 peroxisomal membrane` (IBA, single human seed 19 steps below the node) goes
  for the same architectural reason plus the one the family review already records: the
  node needs pruning, and the human peroxisomal pool it rests on is itself contested.
- The UniProt line "Endoplasmic reticulum membrane; Multi-pass membrane protein" is
  recorded as a source defect against RU361219, which applies the canonical architecture
  to members that lack the membrane region.
- No replacement location is proposed. The enzyme could be cytosolic, but short class I
  reductases are not automatically soluble - the *Leishmania major* member that seeds the
  same node, Q9Y0F3 (434 aa), is reported in the mitochondrion - so this is left as a
  knowledge gap with an experiment.

## Phylogeny (PTHR10572)

`just phylo worm hmgr-1`: hmgr-1 is PTN000060385 in PTHR10572:SF24, on the lineage
Archaea-Eukaryota (PTN000060346) -> Eukaryota (PTN000060347) -> Unikonts -> Opisthokonts ->
Metazoa -> Eumetazoa -> Bilateria -> Protostomia -> Ecdysozoa -> Rhabditida-Chromadorea ->
Caenorhabditis. All five IBA rows descend from the two deep nodes PTN000060346 and
PTN000060347, no duplication and no PAINT loss on any path, and hmgr-1 is inside the clade
the seeds span for four of the five rows (not for `GO:0005778`, whose single seed is human
HMGCR). The seeds are called one-to-one orthologs, which is why the removals here are
argued from the lost domain and from nematode sterol auxotrophy rather than from the tree:
orthology of the catalytic enzyme is not in dispute, and the activity rows are accepted.

## Queries run

- Europe PMC `TITLE:"mevalonate pathway" AND TITLE:"elegans"`; `TITLE:"sterol" AND
  TITLE:"elegans"`; `TITLE:"Statins inhibit protein lipidation"`.
- UniProt REST `(taxonomy_id:6231) AND (xref:panther-PTHR10572)` with `ft_transmem`
  (166 entries; see `hmgr-1-bioinformatics/RESULTS.md`).
- QuickGO ancestors of `GO:0004420`: `GO:0016616` is an is_a ancestor, so that row is
  TOO_GENERAL rather than over-annotated. `GO:0016126` is not under `GO:0008299`
  (its ancestors run through steroid and lipid biosynthesis), so removing the sterol row
  while keeping the isoprenoid row is not a REMOVE-on-ancestor conflict.
- QuickGO `GO:0019287` across taxa 9606, 7227, 6239, 559292, 284812: human HMGCR carries
  it (GO_REF:0000107) and so do the fly and worm kinases and decarboxylase, but not
  hmgr-1. As for hmgs-1, it is not proposed here, because it is a descendant of the
  `GO:0008299` row the review keeps and the row's own signature evidence does not resolve
  it; noted for the module owner.

## Decisions

| term | rows | action |
|---|---|---|
| GO:0004420 hydroxymethylglutaryl-CoA reductase (NADPH) activity | IBA, IEA | ACCEPT (core) |
| GO:0008299 isoprenoid biosynthetic process | IBA, IEA | ACCEPT |
| GO:0005789 endoplasmic reticulum membrane | IBA, IEA | REMOVE (no membrane region) |
| GO:0005778 peroxisomal membrane | IBA | REMOVE |
| GO:0016126 sterol biosynthetic process | IBA | REMOVE (sterol auxotroph) |
| GO:0015936 coenzyme A metabolic process | IEA | MARK_AS_OVER_ANNOTATED |
| GO:0016616 oxidoreductase activity, CH-OH donors, NAD(P) acceptor | IEA | TOO_GENERAL |

## For the family and module owner

- PTHR10572 `GO:0005789` is a FAMILY_WIDE term assessment with a member exception only for
  EMENI AN1593. This review's REMOVE on hmgr-1 needs a second exception, and the clade
  survey argues it should cover Chromadorea nematodes rather than *C. elegans* alone, with
  `pruned_node_id: PANTHER:PTN000060347`.
- PTHR10572 `GO:0016126` at PTN000060346 is assessed SOUND on the strength of human HMGCR
  alone. The node sits at Archaea-Eukaryota, so it reaches nematodes and insects, neither
  of which makes sterols; it is TOO_DEEP and wants an IRD or a move. The same applies to
  the fly reviews in this batch.
- PTHR10572 `GO:0005778` at PTN000060347 is already NEEDS_PRUNING; hmgr-1 and fly Hmgcr
  are two more recipients that remove it.
