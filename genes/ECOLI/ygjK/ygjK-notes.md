# ygjK (P42592) — curator notes

Escherichia coli K-12, b3080. Periplasmic glycoside hydrolase family 63 (GH63) glucosidase.
Reviewed de novo December 2026. No provider deep-research file exists for this gene; the
Falcon/Perplexity recipes are not configured in this environment, so these notes were written
from PubMed, UniProt P42592, QuickGO, Complex Portal and the PANTHER 19.0 tree extract.
Nothing here was named `-deep-research-*.md`.

## What is solid

- **Measured specificity.** [source: PMID:18586271 "YgjK showed the highest activity for the *-1,3-glucosidic linkage of nigerose, but also hydrolyzed trehalose, kojibiose, and maltooligosaccharides from maltose to maltoheptaose, although the activities were low."]
  (the asterisks are the cached abstract's substitution for "alpha"). The authors' own
  summary: "These findings suggest that YgjK is a glucosidase with relaxed specificity for
  sugars."

- **Mechanism: inverting, not retaining.** [source: PMID:27688023 "Glycoside hydrolase family 63 (GH63) is composed of inverting α-glycosidases, which act mainly on α-glucosides."] The
  enzyme-product structures show "the glucose pyranose ring might be distorted immediately
  after nucleophilic attack by a water molecule". This matters for term choice: see below.

- **Likely natural substrate.** Glycosynthase mutants pointed to the Glc-alpha1,2-Gal
  disaccharide [source: PMID:23826932 "The crystal structure of E727A complexed with the reaction product indicated that the disaccharide bound at the active site was 2-O-α-D-glucopyranosyl-α-D-galactopyranose (Glc12Gal)."] [source: PMID:23826932 "These results suggest that sugars containing the Glc12Gal structure are the most likely candidates for natural substrates of YgjK."], and YgjK hydrolyses it [source: PMID:27688023 "We previously found that Escherichia coli GH63 enzyme, YgjK, can hydrolyze 2-O-α-d-glucosyl-d-galactose."]. That disaccharide is the
  one animals attach to collagen hydroxylysine.

- **Topology and structure.** UniProt: signal peptide 1-22, mature chain 23-783, N-domain
  (24-254), linker, A-domain (300-783) forming an (alpha/alpha)6 barrel; Ca2+ site; catalytic
  Asp501/Glu727 region with ACT_SITE 524 (proton donor) and 750 (proton acceptor) by
  similarity. Predicted periplasmic.

- **Quaternary structure.** Complex Portal CPX-2947 "YgjK glucosidase complex", a homodimer
  (stoichiometry 2), not predicted, built on PMID:18586271. This is the basis of the
  GO:1902687 `part_of` row.

## Why the trehalase annotations are wrong for this gene

GOA carries four trehalose rows (GO:0004555 x2, GO:0005991, GO:0005993). They come from the
GH37-trehalase InterPro signature IPR001661 and from the PANTHER family, which is named
TREHALASE. The evidence against them:

1. **CAZy puts YgjK in GH63, not GH37.** UniProt: `DR CAZy; GH63; Glycoside Hydrolase Family
   63.` The two families share the 6-hairpin glycosidase fold, which is why the signature and
   the PANTHER family match, but not the reaction.
2. **Trehalose hydrolysis was measured and was low**, well below nigerose [PMID:18586271].
3. **E. coli has dedicated trehalases.** TreA (P13482, periplasmic) and TreF (P62601,
   cytoplasmic), both EC 3.2.1.28, plus TreC (P28904) for trehalose-6-phosphate. The weak
   activity of a non-dedicated paralogue does not make it part of trehalose catabolism.
4. **The tree makes the point sharpest.** `ygjK-phylo.yaml` (PANTHER 19.0): the IBD sits at
   PTN004635776, the PTHR23403 family root, a horizontal-transfer node with 150 leaves in 92
   species and 8 subfamilies. ygjK is 5 steps below it across 2 duplications. Of the seeds,
   **none is an ortholog**: 2 paralogs and 7 (or 8, for the process row) xenologs. The nearest
   seed is TreA at **19% identity over 366 aligned columns, covering only 47% of ygjK**. In
   other words, the organism's own real trehalases are the seeds, and they are paralogues.

Against the verdict, the same summary records that the seeds bracket the node and that two of
them share ygjK's own branch below it. Those two are TreA and TreF, so the shared branch is the
Gammaproteobacteria clade that contains E. coli's genuine trehalases *and* ygjK; it shows that
the node is correctly placed for the family, not that the reaction transfers across a 19%-identity
duplication to an enzyme whose own assays put trehalose near the bottom of its substrate list.

PAINT losses could not be checked: `just paint-losses` reports that the PANTHER API serves
release 20 while this repo is pinned to 19.0, so the tree was not used.

**Family-review consequence.** `interpro/panther/PTHR23403/PTHR23403-review.yaml` assesses the
root IBDs for GO:0004555 and GO:0005993 as SOUND with FAMILY_WIDE scope, and places ygjK's
subfamily (PTHR23403:SF1) alongside TreA and human TREH. That family-level judgement is about
the trehalase clade and is not disputed here; the disagreement is confined to this one member,
which is a GH63 enzyme sitting inside a GH37-named family. `family_gene_crosscheck` did report
the disagreement (a conflict on GO:0005993 and an unresolved GO:0004555), and the fix was made
in this same change: a `member_exceptions` entry for P42592 on both term assessments, leaving
the FAMILY_WIDE scopes and SOUND verdicts intact. The shared file is declared as part of this
PR's slice, so it is delivered here rather than deferred.

**The homodimer is curated, not quoted.** `GO:1902687` is accepted on Complex Portal's
CPX-2947, which curates YgjK as a homodimer of P42592. That oligomeric state is not stated in
anything quotable here: the cached PMID:18586271 record is abstract-only and never mentions a
dimer, and `ygjK-uniprot.txt` has no `SUBUNIT` line, only the ComplexPortal cross-reference and
the `DR GO; GO:1902687` line that is the row under review. Eight of the nine X-ray entries
list two chains spanning nearly the whole mature protein (`A/B=24-783`, or `23-783` for 3D3I);
the ninth, 6XUX, has a single chain covering only residues 5-487. Two chains is consistent with
a dimer, but it is asymmetric-unit content rather than a solution measurement. The row therefore carries an open `full_text_request` (FIND_SUPPORT) on
PMID:18586271 rather than a quote that would only show a structure was solved. Deferring to the
Complex Portal curator is right; the gap is in what we can cite, not in the claim.

## Why the molecular function stays at `glucosidase activity`

The obvious refinement, GO:0090599 alpha-glucosidase activity, is **defined as "Catalysis of
the hydrolysis of terminal, non-reducing alpha-linked alpha-D-glucose residue with release of
alpha-D-glucose"** — that is, a retaining enzyme, matching EC 3.2.1.20. GH63 enzymes are
inverting and release beta-glucose [PMID:27688023]. Annotating YgjK to GO:0090599 would
therefore misstate the stereochemical outcome, so GO:0015926 glucosidase activity (its parent,
neutral on anomeric outcome) is as deep as the ontology allows. This is an ontology gap, not a
curation shortfall, and is recorded as a suggested question rather than as a knowledge gap.

Note also GO:0047402 protein-glucosylgalactosylhydroxylysine glucosidase activity
(EC 3.2.1.107), the mammalian activity that removes glucose from the collagen disaccharide. It
is defined on the **protein-bound** substrate ("protein alpha-D-glucosyl-1,2-beta-D-galactosyl-
L-hydroxylysine"), whereas YgjK was shown to cleave the **free** disaccharide. It must not be
applied to YgjK on present evidence.

## The collagen / galactosyl-hydroxylysine hypothesis (external, not a finding)

A conjecture page published by Anthropic at https://conjectures.claude.com/genome-gazing/32
(read 2026-12-18) proposes a pathway in which YgjK strips the glucose from the collagen
Glc-alpha1,2-Gal-hydroxylysine glycan in the periplasm, the YgjI permease imports the resulting
galactosyl-hydroxylysine, and the Ebg beta-galactosidase cleaves it in the cytoplasm. The YgjK
half of this is a reasonable reading of the published glycosynthase and structural work cited
above, and the keyword "collagen" is on PMID:23826932 itself. The downstream half rests on one
unpublished, unreplicated TLC experiment; see `genes/ECOLI/ebgA/ebgA-notes.md` for the full
provenance, the counter-evidence the page itself reports, and the patent disclosure. **No
annotation in this review rests on it.** What it does justify is the knowledge-gap entry: the
physiological substrate of YgjK is explicitly unsettled in the literature [source: PMID:18586271 "In contrast, the functions of the bacterial and archaeal GH63 proteins are unclear."].

## Annotation decisions

- `GO:0015926` glucosidase activity (IDA): ACCEPT, core. Not modified to alpha-glucosidase for
  the stereochemical reason above.
- `GO:0009313` oligosaccharide catabolic process (IDA): ACCEPT.
- `GO:1902687` glucosidase complex (IPI): ACCEPT on Complex Portal CPX-2947, a homodimer.
- `GO:0004555` alpha,alpha-trehalase activity (IBA, IEA): MARK_AS_OVER_ANNOTATED. Real but low
  in vitro activity in a paralogue of two dedicated trehalases.
- `GO:0005991`, `GO:0005993` trehalose metabolic/catabolic process (IEA, IBA): REMOVE. The
  pathway claim, unlike the activity claim, is not merely overstated: trehalose catabolism in
  E. coli runs through TreA, TreF and TreC, and nothing places ygjK in it.
- `GO:0006974` DNA damage response (IEP): MARK_AS_OVER_ANNOTATED. From a mitomycin C
  expression array in which "nearly 30% of all genes" responded [PMID:11967071].
- `GO:0005975`, `GO:0016787`: TOO_GENERAL beside the accepted specific terms.
