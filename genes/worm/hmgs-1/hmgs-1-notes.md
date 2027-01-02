# Review notes: *C. elegans* hmgs-1 (F25B4.6, UniProtKB:P54871)

## What the gene is

`hmgs-1` / F25B4.6 encodes the single *C. elegans* hydroxymethylglutaryl-CoA synthase
(EC 2.3.3.10), 462 aa, Swiss-Prot reviewed, PANTHER PTHR43323:SF2. It catalyses the
second step of mevalonate biosynthesis: the aldol condensation of acetyl-CoA with
acetoacetyl-CoA to (3S)-3-hydroxy-3-methylglutaryl-CoA
[source: file:worm/hmgs-1/hmgs-1-uniprot.txt "Reaction=acetoacetyl-CoA + acetyl-CoA + H2O = (3S)-3-hydroxy-3-"].
UniProt places it at "(R)-mevalonate from acetyl-CoA: step 2/3" and lists the catalytic
cysteine and the two general acid/base residues from the PROSITE HMG-CoA synthase rule
(ACT_SITE 92, 124, 257; BINDING 124 and 167 for HMG-CoA).

## The key point for this review: no sterol branch in nematodes

*C. elegans* is a sterol auxotroph. It has no squalene synthase and does not use the
mevalonate pathway to make sterols
[source: PMID:22204706 "C. elegans is a cholesterol auxotroph and it has no homologue for the enzyme squalene synthase (also known as farnesyl-diphosphate farnesyltransferase 1, or FDFT1). Therefore C. elegans does not use the mevalonate pathway to synthesize squalene or its derivative, cholesterol."].
The pathway is nevertheless essential: RNAi of any of the eight main-trunk enzymes is
embryonic lethal
[source: PMID:22204706 "RNAi knock-down of any one of the eight enzymes that belong to the main trunk of the pathway cause embryonic lethality"],
and the same review's Table 1 lists F25B4.6 (HMG-CoA synthase) as "Embryonic lethal (RNAi)".
Mörck et al. framed the organism exactly this way
[source: PMID:19826081 "The nematode Caenorhabditis elegans possesses a mevalonate pathway that lacks the branch leading to cholesterol synthesis, and thus represents an ideal organism to specifically study the noncholesterol roles of the pathway."].
Sterol auxotrophy is a shared invertebrate state
[source: PMID:32559444 "A sterol auxothropy signature in the genomes of many invertebrates, including nematodes and most arthropods, suggests widespread cholesterol auxotrophy in animals."].

Consequence for curation: no sterol or cholesterol process term should be propagated onto
*C. elegans* mevalonate-pathway enzymes. GOA currently carries **no** such row on hmgs-1,
so nothing had to be removed here — but UniProt's keyword block on this entry does list
`Steroid biosynthesis`, `Sterol biosynthesis`, `Sterol metabolism`
[source: file:worm/hmgs-1/hmgs-1-uniprot.txt "Steroid biosynthesis; Steroid metabolism; Sterol biosynthesis;"],
which is wrong for a nematode. Keywords are not GO annotations, so this is recorded as a
UniProt source defect rather than acted on in a row.

## Experimental work on the gene product itself

Sapir et al. identify HMGS-1 as the *C. elegans* counterpart of the cytosolic,
mevalonate-pathway enzyme, not of the ketogenic paralog
[source: PMID:25187565 "This protein is the ortholog of human HMGCS1 enzyme, which mediates the first committed step of the mevalonate pathway."],
show age-dependent sumoylation of HMGS-1 balanced by the ULP-4 SUMO protease
[source: PMID:25187565 "In vivo, HMGS-1 undergoes an age-dependent sumoylation that is balanced by the activity of ULP-4 small ubiquitin-like modifier protease."],
and additionally find proteasomal control of HMGS-1 levels. UniProt records the
ubiquitination and the RNAi phenotype from the same paper
[source: file:worm/hmgs-1/hmgs-1-uniprot.txt "RNAi-mediated knockdown results in sterility,"].
HMGS-1 is also the node of the pathway that the mitochondrial unfolded protein response
acts on: the UPRmt protects worms against statins by upregulating HMG-CoA synthase, through
ATFS-1 and DVE-1, and leaves HMG-CoA reductase levels unchanged
[source: PMID:29599115 "Instead, in C. elegans the UPRmt upregulates the first dedicated enzyme of the pathway, HMG-CoA synthase (HMGS-1)."].
These are regulatory and organism-level findings; none of them supports a new GO process
term for the gene product, which is the target of each response rather than a participant
in it (see the participation test in CLAUDE.md).

## Phylogeny (PTHR43323)

`just phylo worm hmgs-1` puts hmgs-1 at PTN000222476 in PTHR43323:SF2, 10 steps below the
family root PTN000222418 with no duplication on the path. Both IBA rows (GO:0004421,
GO:0006084) descend from that root node; all nine seeds resolve, they sit in one branch
whose common ancestor PTN000222421 (Opisthokonts) contains hmgs-1, and the nearest seed is
chicken HMGCS1 at 44% identity over 412 columns (89% of hmgs-1). The seeds span both
vertebrate paralog subfamilies (SF4 cytoplasmic HMGCS1: chicken P23228, mouse Q8JZK9, rat
P17425; SF1 mitochondrial HMGCS2: human P54868, mouse P54869, rat P22791) plus three
fungal SF2 members. Nothing in the tree argues against either row.

The single nematode gene is therefore co-orthologous to both vertebrate paralogs: the
HMGCS1/HMGCS2 split is a vertebrate duplication, and SF2 is the pre-duplication
subfamily. This matters for the MOD description (below) and for the fly review
(`genes/DROME/Hmgs`), whose FlyBase rows transfer HMGCS2's mitochondrial location onto the
single-copy insect enzyme.

## WormBase gene description

`hmgs-1-deep-research-wormbase.md` says only: "F25B4.6 is orthologous to the human gene
3-HYDROXY-3-METHYLGLUTARYL COA SYNTHASE (HMGCS2; OMIM:600234), which when mutated leads to
disease." The disease half is right (HMGCS2 deficiency, OMIM 605911/600234 locus), but
naming HMGCS2 alone is one-sided: the PANTHER tree makes the single worm gene an
out-group to the vertebrate HMGCS1/HMGCS2 pair, and the only primary paper on the protein
calls it the HMGCS1 ortholog [PMID:25187565]. Recorded as `DISPUTED` in the reference
review. The description says nothing about the gene's own biology.

## Queries run

- Europe PMC `TITLE:"mevalonate pathway" AND TITLE:"elegans"` (4 hits; PMID:22204706,
  PMID:32010481, PMID:29599115, PMID:22396595).
- Europe PMC `TITLE:"sterol" AND TITLE:"elegans"` (19 hits; PMID:32559444, PMID:19826081).
- Europe PMC `TITLE:"Statins inhibit protein lipidation"` -> PMID:19826081.
- UniProt REST for P54871 and for PTHR10572/PTHR43323 nematode members.
- QuickGO annotation search for `GO:0019287` restricted to taxa 9606, 7227, 6239, 559292,
  284812: 60 rows. Human HMGCS1 (Q01581) and HMGCR (P04035) both carry GO:0019287, as do
  yeast ERG12/ERG8/MVD1 and fly Mvk/Pmvk/Mvd, but no HMG-CoA synthase outside human does.
  So GO:0019287 would be a defensible finer process term for hmgs-1; it is not proposed
  here because GO:0019287 is a descendant of the GO:0008299 row the review keeps (adding it
  would be redundancy, not coverage) and because that row's own evidence is a family
  signature (IPR000590, IPR010122) that does not separate the mevalonate from the ketogenic
  branch. Noted as a curation observation for the module/family owner, not as a knowledge gap.
- QuickGO annotation search for `GO:0006718` (juvenile hormone biosynthetic process) with
  descendants: 52 rows, all on JH-specific enzymes (JHAMT, CYP15A1/CYP15C1, SDR-1,
  CG15739); no mevalonate-trunk enzyme in any insect. Used in the fly reviews.

## Decisions

| term | rows | action |
|---|---|---|
| GO:0004421 hydroxymethylglutaryl-CoA synthase activity | IBA, IEA | ACCEPT (core) |
| GO:0006084 acetyl-CoA metabolic process | IBA, IEA | KEEP_AS_NON_CORE |
| GO:0008299 isoprenoid biosynthetic process | IEA | ACCEPT |
| GO:0016746 acyltransferase activity | IEA | TOO_GENERAL (ancestor of GO:0004421) |

No NEW rows: there is no localisation evidence for the worm protein, and the
sumoylation/aging and RNAi results are regulatory or organism-level.
