# thyA (MG227, P47469) notes — Mycoplasma genitalium G37

Part of the M. genitalium whole-cell-model (Karr et al. 2012) mismatch pilot, reviewed
together with tdk (MG034, P47280).

## Literature search (manual; no deep-research provider available)

Date: 2026-12-02. PubMed MCP queries and outcome:

| Query | Hits | Relevant |
|---|---|---|
| `thymidylate synthase Mycoplasma` | 6 | PMID:20860090 (M. pneumoniae thyA mutant), PMID:20413228 (flavin-dependent TS in M. mycoides / Ureaplasma), PMID:11410345 (M. gallisepticum thyA locus); the rest are cell-culture contamination papers |
| `thymidine kinase Mycoplasma` | 22 | PMID:20860090, PMID:14617140, PMID:15611477, PMID:16336273, PMID:11737647, PMID:23919755, PMID:24940683, PMID:20378362 |
| `Wang L[Author] Ureaplasma thymidine kinase` | 4 | PMID:14617140, PMID:15611477, PMID:16336273, PMID:20378362 |
| `dihydrofolate reductase Mycoplasma` | 8 | PMID:11410345 (DHFR-dCMP deaminase fusion in M. gallisepticum); others irrelevant (DHFR fusion tags, Pneumocystis) |
| `Mycoplasma genitalium folate` | 2 | PMID:22057004 (in silico drug-target paper, not used), PMID:30642935 (statement that mycoplasmas do not synthesize folate) |

No paper was found that assays M. genitalium ThyA (MG227) itself, by enzyme assay,
structure or localisation. The only experiments on this gene are the transposon
disruption strain growth measurements (Glass 2006, PMID:16407165, abstract only in the
cache; Karr 2012, PMID:22817898). The closest experimental work is on the M. pneumoniae
ortholog MPN320 (PMID:20860090, abstract only).

## Identity and sequence

- 287 aa, PE 3 (homology). HAMAP MF_00008 bacterial-type ThyA subfamily; PANTHER
  PTHR11548:SF9; PROSITE PS00091 thymidylate synthase active site.
- Catalytic nucleophile Cys170 is present (residues 166-175 ALAPCHSLFQ; checked against
  the UniProt sequence). Arg21 (dUMP, other chain) and Asn51 (mTHF) also present.
- So this is the classical folate-dependent ThyA (EC 2.1.1.45), not the flavin-dependent
  ThyX. Note that M. mycoides SC and Ureaplasma parvum lack both thyA and thyX and have an
  unrelated flavin-dependent TS [source: PMID:20413228 "No homologs to either thyA or thyX have been identified in the U. parvum and M. mycoides subsp. mycoides SC genomes."]; M.
  genitalium, like M. pneumoniae and M. gallisepticum, keeps thyA.

## Folate supply: can ThyA work in M. genitalium?

ThyA needs 5,10-methylene-THF and produces DHF, so it needs DHFR (to regenerate THF) and
a methylene donor (SHMT). Genome content, from UniProt (looked up 2026-12-02 via the
UniProt REST API, organism 243273):

- MG228 folA (P47470), dihydrofolate reductase — the gene immediately downstream of thyA
  (MG227), the classical thyA-folA arrangement. Annotation by similarity only.
- MG394 glyA (P47634), serine hydroxymethyltransferase (methylene-THF from serine).
- MG013 folD (P47259), bifunctional methylene-THF dehydrogenase/cyclohydrolase.

Mycoplasmas do not make folate de novo [source: PMID:30642935 "mycoplasmas lack a cell wall and do not synthesize folic acid"], so the folate pool must be imported from host/medium (SP-4
contains serum and yeast extract). The thyA-folA-glyA set is a complete
methylene-THF/DHF cycle, so the ThyA reaction is metabolically feasible and the
dTMP-biosynthesis annotations are coherent. No experiment shows the folate pool or the
cycle in M. genitalium; this is genome inference.

"Methylation": ThyA's reaction is a reductive methylation of dUMP (transfer of a
one-carbon unit). The GOA row GO:0016741 (transferase activity, transferring one-carbon
groups) is true but general; GO:0004799 is the specific term. No "methylation" (GO:0032259)
row exists in GOA; none should be added (dTMP biosynthesis covers it).

## Ortholog experimental evidence (M. pneumoniae)

- Wang et al. 2010 (PMID:20860090): thyA (MPN320) transposon mutant of M. pneumoniae is
  viable. "Inactivation of thyA results in upregulation of TK transcript and a 10-fold
  increase in TK activity" and "upregulation of TK activity in the thyA mutant compensates
  for the lack of ThyA activity". Also: "incorporation of radioactivity into DNA in the thyA
  mutant indicates the presence of an alternative TS". TS activity itself was not
  growth-phase regulated.
- So in the closest relative, thyA is dispensable because thymidine salvage via TK is
  induced, and there may be a second, unidentified TS activity.

## Whole-cell model (Karr 2012, PMID:22817898) — what it claims, what kind of evidence

- Experimental part: the M. genitalium thyA transposon disruption strain is viable and grew
  more slowly than the model predicted (Figure 7A; one of four quantitatively mismatched
  strains). This is a growth phenotype: it shows thyA contributes to fitness in SP-4 medium
  (necessity), not what ThyA does.
- Model part: the model already encodes ThyA as dTMP production that "can be complemented
  by the tdk gene product". To reproduce the slow thyA-strain growth, the authors lowered the
  Tdk kcat; only a narrow kcat range fits both the wild-type and the thyA-strain growth rates
  (Figure 7F). This is a parameter fit, a computational hypothesis about Tdk capacity, not
  evidence about ThyA's function.
- Agreement with the reviewed annotation: the model's assignment of ThyA (dUMP -> dTMP
  thymidylate synthase, complemented by Tdk salvage) agrees with the GOA/UniProt annotation.
  No substrate or naming disagreement for thyA.
- Text slip in the paper: "we hypothesized that by reducing the kcat value for Tdk in the
  model we would see a reduction in the growth rate of the tdk disruption strain" — from
  context (and the next sentence and Figure 7F) this should read thyA disruption strain.
- What the model leaves out that the ortholog data say matter: (1) TK induction on thyA
  loss (10-fold in M. pneumoniae), (2) a possible alternative TS activity, (3) thymidine
  availability/uptake from the medium. A single fixed lower Tdk kcat is a phenomenological
  stand-in that cannot represent regulation; see the tdk notes for the kcat comparison.

## Annotation decisions (summary)

- GO:0004799 thymidylate synthase activity (IBA, IEA): ACCEPT — conserved active site,
  HAMAP, PAINT node at LUCA with 2 one-to-one orthologs among seeds.
- GO:0006231 dTMP biosynthetic process (IBA, IEA): ACCEPT.
- GO:0006235 dTTP biosynthetic process (IEA UniPathway): ACCEPT (pathway context; dTMP is
  the committed precursor, MG006 tmk continues it).
- GO:0003824 catalytic activity (ARBA): TOO_GENERAL.
- GO:0016741 transferase activity, transferring one-carbon groups (InterPro IPR045097,
  which also covers dCMP hydroxymethylases): TOO_GENERAL.
- GO:0005737 cytoplasm (IEA) and GO:0005829 cytosol (IBA): ACCEPT (prokaryote; soluble
  enzyme, no TM/signal peptide).
- No NEW rows: nothing experimental on this gene beyond the disruption phenotype.
