# mvaA (Q8DNS5) — *Streptococcus pneumoniae* R6 class II HMG-CoA reductase

Curation journal, 2026-12-19. Chosen as the fourth gene of this batch (the brief asked for one
further well-characterised Gram-positive class II HMG-CoA reductase). No deep-research provider
was available here; this is my own reading of the primary literature with inline provenance.

## Why this protein rather than the S. aureus one

The brief suggested *Staphylococcus aureus* mvaA. I compared the candidates by UniProt REST
(`(ec:1.1.1.88 OR ec:1.1.1.34 OR protein_name:"HMG-CoA reductase")` restricted to taxa 1280,
1313, 1639, 1314, 1311) and by the literature attached to each:

| entry | organism | PDB | characterisation |
|---|---|---|---|
| Q9FD86 / A0A0H2XH90 / Q2FV77 | S. aureus | none | identified in PMID:10894743; no kinetics or structure of the protein itself |
| Q8Y8R9 | L. monocytogenes | none | genome paper only |
| **Q8DNS5** | **S. pneumoniae R6** | **3QAE, 3QAU, 5WPJ, 5WPK** | **steady-state cofactor kinetics and two structures, PMID:29224355** |

Q8DNS5 is the only Gram-positive class II HMG-CoA reductase with both measured cofactor kinetics
and crystal structures, and PDBe maps 5WPJ to it at 100% identity over the full length. The
organism mnemonic is STRR6 (which already exists as a directory in this repository) and the gene
symbol in UniProt is `mvaA`, with ordered locus name spr1570, so the folder is
`genes/STRR6/mvaA`. Sequence source: [source: PMID:11544234 "Here we report the 2,038,615-bp genomic sequence of the gram-positive bacterium S. pneumoniae R6."]

## What the protein does

Third step of the mevalonate pathway, in the biosynthetic direction: HMG-CoA + 2 NADPH →
mevalonate + CoA. S. pneumoniae has no methylerythritol-phosphate route
[source: PMID:10894743 "Genomic analysis revealed that the staphylococci, streptococci, and enterococci possess genes predicted to encode all of the enzymes of the mevalonate pathway and not the GAP-pyruvate pathway"]
and the pathway is essential, HMG-CoA reductase included
[source: PMID:10894743 "Genetic disruption experiments have shown that five genes encoding proteins involved in this pathway (HMG-CoA synthase, HMG-CoA reductase, mevalonate kinase, phosphomevalonate kinase, and mevalonate diphosphate decarboxylase) are essential for the in vitro growth of Streptococcus pneumoniae under standard conditions."],
[source: PMID:10894743 "The mevalonate pathway thus represents a potential antibacterial target in the low-G+C gram-positive cocci."].

Cofactor. Measured directly on the purified enzyme:
[source: PMID:29224355 "Here, we present crystal structures of HMGR from Streptococcus pneumoniae (SpHMGR) alongside kinetic data of the enzyme"],
[source: PMID:29224355 "These data show that although SpHMGR can use either cofactor for HMG-CoA reduction, NADPH is the preferred cofactor by approximately 280-fold in terms of kcat/Km, with both a lower Km and a higher kcat for NADPH as compared with NADH."]
and a structure with NADPH bound
[source: PMID:29224355 "The crystal structure of NADPH-bound SpHMGR is the first structure of a class II HMGR bound to NADPH"].
So **both** cofactor reactions are real for this protein, but NADPH is the physiological one by a
wide margin. The NADH activity is 280-fold worse by catalytic efficiency, which is the basis for
marking the NAD-specific GO row over-annotated rather than removing it.

Structural basis of the preference, and the family-wide signature:
[source: PMID:29224355 "This shift allows the 2′-phosphate of NADPH to interact with both conserved Ser146 in the center of the cofactor-helix and conserved Arg150 at the end of the helix, which also stacks with the NADPH adenine ring."],
[source: PMID:29224355 "this serine residue appears to be highly conserved among HMGRs that prefer NADPH, while HMGRs that prefer NADH have a hydrophobic residue in this position"],
[source: PMID:29224355 "such as Leu148 in PmHMGR"].

Residues checked with `ai-gene-review sequence-read residues` against Q8DNS5 sequence version 1:
Tyr144, Ser146 (UniProt BINDING 146, ligand NADPH, from PDB:5WPJ), Arg150 (BINDING 150, ligand
NADPH), His378 (ACT_SITE, proton donor), Lys263 and Glu81. A global pairwise alignment to
P13702 (P. mevalonii mvaA; BLOSUM62, 40.7% identity) maps the catalytic Glu83 → Glu81,
Lys267 → Lys263 and His381 → His378, and maps the NADH-determining Asp146 → Tyr144 and
Leu148 → Ser146, which is exactly the correspondence the paper states. Nine of the entry's
BINDING features (146, 150, 179-184, 212, 279) carry ligand NADPH with `ECO:0007829|PDB:5WPJ`.

## UniProt record defects (RuleBase RU361219)

The entry is unreviewed and its protein name, primary catalytic activity and pathway all come
from `RuleBase:RU361219`, a rule built on the *P. mevalonii* catabolic enzyme:

- `DE RecName: Full=3-hydroxy-3-methylglutaryl coenzyme A reductase; EC=1.1.1.88
  {ECO:0000256|RuleBase:RU361219}` — the NAD EC, on an enzyme that prefers NADPH 280-fold.
- `CC CATALYTIC ACTIVITY` lists the NAD reaction (RHEA:14833, EC 1.1.1.88, RuleBase) first and
  the NADP reaction (RHEA:15989, EC 1.1.1.34) second, from `PROSITE-ProRule:PRU10003`.
- `CC PATHWAY: Metabolic intermediate metabolism; (R)-mevalonate degradation;
  (S)-3-hydroxy-3-methylglutaryl-CoA from (R)-mevalonate: step 1/1.
  {ECO:0000256|RuleBase:RU361219}` — the **wrong direction**: S. pneumoniae *makes* mevalonate,
  and knocking the pathway out is lethal, while replacing the HMG-CoA synthase gene makes the
  organism a mevalonate auxotroph. A mevalonate-degrading organism is not a mevalonate auxotroph.
- `KW NAD {ECO:0000256|RuleBase:RU361219}` although the entry's own BINDING features are all
  NADPH from PDB 5WPJ.

Two `source_defects` are recorded: one on the GO:0140643 annotation row (the DE EC should be
1.1.1.34, with 1.1.1.88 retained at most as the weaker secondary activity), and one on the
UniProt reference for the degradation PATHWAY statement. Resource is `UNIPROT`, since RuleBase
is UniProt's own rule system (unlike PROSITE, whose ProRules the schema gives their own
resource value).

## GO terms

| row | evidence | action | why |
|---|---|---|---|
| GO:0004420 HMG-CoA reductase (NADPH) | IEA, GO_REF:0000120, IPR002202/IPR023074/IPR023076 + RHEA:15989 + EC:1.1.1.34 | ACCEPT | the measured, strongly preferred reaction; NADPH co-crystal on this very protein |
| GO:0140643 HMG-CoA reductase (NADH) | IEA, GO_REF:0000120, RHEA:14833 + EC:1.1.1.88 | MARK_AS_OVER_ANNOTATED | activity is real but 280-fold worse, and the row rests on a RuleBase EC, not a measurement |
| GO:0016616 oxidoreductase, CH-OH, NAD(P) | IEA, GO_REF:0000002, IPR004553 + IPR009029 | TOO_GENERAL | entailed by the accepted GO:0004420 |
| GO:0015936 coenzyme A metabolic process | IEA, GO_REF:0000002 | MARK_AS_OVER_ANNOTATED | by-product mapping, as in every other HMG-CoA reductase review here |
| GO:0019287 IPP biosynthesis, mevalonate pathway | NEW, IC | NEW | see below |

Note that the InterPro2GO mapping IPR002202/IPR023074/IPR023076 → GO:0004420, which is recorded
as a source defect on the *P. mevalonii* mvaA review, is **correct** for this protein. That is
the nature of the defect: a class I/II signature mapped to a cofactor-specific term is right for
some members and wrong for others. No InterPro defect is recorded here.

GO:0019287 comparator check. Same picture as for the Enterococcus genes: in S. pneumoniae the
lower-pathway enzymes carry the term — mvk (Q8DR51, by IBA as well as IEA), mvaK2 (Q8DR49) and
mvd1 (Q8DR50) — and the upper-pathway enzymes carry no pathway term at all. The split follows
UniPathway: the lower enzymes are keyed to UPA00057 ("isopentenyl diphosphate biosynthesis via
mevalonate pathway"), which GO_REF:0000041 maps to GO:0019287, while this entry is keyed to
UPA00257 ("(R)-mevalonate degradation", the wrong pathway at that), which has no GO mapping.
Comparators in the same role therefore do carry the term, the query shape returns positives
(19145 annotations overall), and the absence here is a pipeline artefact.
Evidence code IC, not IDA: the activity is measured directly on the purified protein and the
pathway context and essentiality are established, but no single experiment demonstrates this
protein acting inside the pathway (unlike the E. faecalis case, where the segment was
reconstituted with the two purified enzymes).

## PANTHER PTHR10572 — the main family finding of this gene

Q8DNS5 **is** a leaf of the PANTHER 19.0 tree (`leaf` table: PTHR10572, AN442), unlike P13702
and Q9FD70. Its lineage, read from `.cache/panther_release/PANTHER19.0.sqlite`:

```
AN0  (PTN001633189) SPECIATION           256 leaves  — family root
AN4  (PTN004169562) HORIZONTAL_TRANSFER  254 leaves  — branches: Archaea-Eukaryota, Bacilli, VIBCH
AN440(PTN008307619) HORIZONTAL_TRANSFER   15 leaves  — branches: Archaea-Eukaryota, Bacilli
AN441(PTN001633184) SPECIATION (Bacilli)   3 leaves  — Q8DNS5, Q2FV77 (S. aureus), Q8Y8R9 (L. monocytogenes)
AN442(PTN001633185) LEAF (STRR6)                     — Q8DNS5
```

Three consequences, all reported to the coordinator:

1. **The GO:0004420 IBD does not reach the Gram-positive bacteria.** It sits at
   PTN000060346, which `PTHR10572-tree-nodes.yaml` describes as a speciation node at
   Archaea-Eukaryota with 238 leaves, branching into Eukaryota (232) and Archaea (6). Q8DNS5 is
   not below it (`is_ancestor(AN5, AN442)` is false), which is why its GO:0004420 row is an
   EC-derived IEA and not an IBA. The same holds for the other two Bacilli leaves. So there is
   no over-propagation of the NADPH term into the bacteria from PAINT — but equally, PAINT gives
   the bacterial clade nothing.
2. **PTHR10572:SF24 is not a class I selector.** Q8DNS5, Q2FV77 and Q8Y8R9 are all SF24, the
   same subfamily as S. cerevisiae HMG1 (AN95), human HMGCR (AN25) and, by HMM assignment, the
   NADH-specific P. mevalonii mvaA. The family review currently calls the family "Class I
   HMG-CoA reductase family" with `functional_coherence: COHERENT` and the reason "All
   subfamilies are class I HMG-CoA reductases", which the membership contradicts.
3. **PANTHER reconstructs the Gram-positive enzymes as horizontally acquired**, through two
   HORIZONTAL_TRANSFER nodes, which matches
   [source: PMID:10894743 "Phylogenetic and comparative genome analyses suggest that the genes for mevalonate biosynthesis in gram-positive cocci, which are highly divergent from those of mammals, were horizontally transferred from a primitive eukaryotic cell."].

`just phylo STRR6 mvaA` writes nothing ("no IBA rows"), and `just paint-losses` declines because
the PANTHER API now serves release 20 while the repository is pinned to 19.0; the tree reading
above was therefore done directly against the pinned release database.
