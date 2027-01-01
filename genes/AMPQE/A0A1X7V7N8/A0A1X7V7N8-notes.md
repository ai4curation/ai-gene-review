# A0A1X7V7N8 — *Amphimedon queenslandica* ERFAD-family flavoprotein

## What this entry is

`A0A1X7V7N8` is a 618-residue TrEMBL entry from the *Amphimedon queenslandica*
reference proteome (`UP000007879`), gene `LOC100632871`, model `XP_003385457.1`.
It has no gene symbol; the folder is named after the accession, per the project
convention for entries without one.

Three things about the entry matter for how much weight it can carry:

- **It is a prediction, not a characterised protein.** `PE 4: Predicted`. Its
  only literature reference is the genome paper itself [source: PMID:20686567 "Here we present the draft genome sequence of Amphimedon queenslandica, a demosponge from the Great Barrier Reef"], a large-scale sequencing deposit that says
  nothing about this gene.
- **Its name is machine generated.** `DE RecName: Full=FAD/NAD(P)-binding
  domain-containing protein {ECO:0008006|Google:ProtNLM}`. Under the project's
  rules a ProtNLM name is an unvetted prediction and is not evidence of anything.
- **It is in human FOXRED2's subfamily.** `DR PANTHER; PTHR43539:SF23;` and
  `DR Pfam; PF13738; Pyr_redox_3;` — the same subfamily and the same Pfam as
  `Q8IWF2`. `FT SIGNAL 1..20` (SignalP) puts it in the secretory pathway.

## The annotations under review

All four GOA rows are IEA from a single TreeGrafter graft (`GO_REF:0000118`,
node `PTN000545585`): `GO:0004497` monooxygenase activity, `GO:0050660` FAD
binding, `GO:0036503` ERAD quality control pathway, `GO:0005788` endoplasmic
reticulum lumen. There is no experimental annotation, in any aspect, from any
source. The entire functional record for this protein is one automated
propagation, so this review is an audit of that propagation.

**The graft node, and why the four rows are not one grounding.** The sponge
entry has no PANTHER tree placement of its own, but `FOXRED2-phylo.yaml` (from
`just phylo human FOXRED2`) resolves both the graft point and the nodes the four
terms come from. `PTN000545585` is not merely "the graft node": it is a
**SPECIATION node at taxon Deuterostomia with 30 leaves**
[source: file:human/FOXRED2/FOXRED2-phylo.yaml "{node: PTN000545585, event: SPECIATION, taxon: Deuterostomia, branch: 0.249, leaves: 30}"], so TreeGrafter has placed a
poriferan sequence inside a deuterostome-only clade. Above it the four terms
split into two groups:

- `GO:0004497` and `GO:0050660` are asserted at the family **root**,
  `PTN002461028`, "a speciation node at LUCA, with 752 leaves in 95 species and
  53 subfamilies", 8 nodes above the graft point.
- `GO:0036503` and `GO:0005788` are asserted at `PTN001125207`, "a speciation
  node at Metazoa-Choanoflagellida, with 40 leaves in 26 species and 1
  subfamily", 3 nodes above the graft point, whose only seed is human FOXRED2's
  own experimental annotation.

The ERAD and ER-lumen rows therefore rest on *better* propagation than the two
molecular-function rows, and the reasons for doubting them have to be specific to
the claims rather than to the strength of the source.

## No provider deep research

`just deep-research AMPQE A0A1X7V7N8 --provider perplexity` failed with
`Provider 'perplexity' not available. Available: openscientist, claude_code`.
No file named `-deep-research-<provider>.md` was written.

An OpenScientist hypothesis run was then attempted as an independent check on
the `GO:0004497` row, in the neutral function-assignment mode
(`just gene-hypothesis-research openscientist AMPQE A0A1X7V7N8
--annotation-term-id GO:0004497 --as-function-hypothesis`, job
`2443407d-7504-43a1-8fa1-9d9977a41748`). It returned no report: the job was
still at iteration 1 after the client's two-hour wall and was cancelled, having
produced no `result_summary`. No `A0A1X7V7N8-hypotheses/` directory is therefore
retained, and **no conclusion here rests on OpenScientist**. Every verdict below
rests on the motif scan in `A0A1X7V7N8-bioinformatics/`, the primary literature,
the PANTHER placement and the UniProt record.

## Family context: characterised monooxygenases exist, but they are plant YUCCAs in other subfamilies

The family-level monooxygenase evidence is real, and any argument about
`GO:0004497` has to start there rather than with "nobody has assayed it".
PTHR43539 is integrated by InterPro as **IPR050982 "Auxin biosynthesis and
cation transport"** — a cross-reference the sponge's own record carries
[source: file:AMPQE/A0A1X7V7N8/A0A1X7V7N8-uniprot.txt "InterPro; IPR050982; Auxin_biosynth/cation_transpt."] — and 15 of the 26 representative entries
InterPro lists for the family are plant YUCCA indole-3-pyruvate monooxygenases
(`interpro/panther/PTHR43539/PTHR43539-entries.csv`), beginning with
"Indole-3-pyruvate monooxygenase YUCCA1". The eight seeds behind the root-level
`GO:0004497` assertion are flavin monooxygenases of the YUCCA and FMO types from
plants, fungi, an insect and two bacteria, as the merged FOXRED2 review sets out
for the same node.

So the objection to the row is **granularity**, not absence of data: a node
spanning 53 subfamilies cannot say which flavin chemistry the ERFAD-like animal
branch performs. What follows below is about that branch, not the family.

## Within the ERFAD-like branch, the one characterised relative does halogen chemistry

The decisive new context is the oroidin pathway [PMID:41506867]. Working in
*Axinella corrugata*, the authors found a biosynthetic cluster (GenBank
`PX316405`) for pyrrole-imidazole alkaloids, and characterised **OroF**
(`YHI42577.1`) as a brominating enzyme:

> "Nonetheless, when OroF was incubated with pyrrole-2-carboxylic acid, FAD,
> NADPH, and KBr, with or without E. coli flavin reductase SsuE, both mono- and
> dibromopyrrole-2-carboxylic acid were detected"

OroF is not a distant relative of the protein reviewed here. It is in the same
family, and the authors place it in the same family as human ERFAD explicitly
[source: PMID:41506867 "Instead, OroF belongs to the endoplasmic reticulum flavoprotein associated with degradation- (ERFAD)-like family of FMO proteins, distributed throughout the animal kingdom."], at [source: PMID:41506867 "OroF shares 43% amino acid sequence identity with human ERFAD (NP_001095841.1), which facilitates dislocation of certain endoplasmic reticulum-associated degradation (ERAD) substrates to the cytosol, potentially via a redox-based mechanism."] and an
AlphaFold3 TM-score of 0.85 against it.

Two consequences follow for the rows under review.

1. **The ERFAD-like branch is functionally heterogeneous.** One member is an ERAD
   component (human ERFAD, by IMP) and another is a secondary-metabolite
   halogenase. The authors are explicit that ERFAD's own chemistry is unsolved
   [source: PMID:41506867 "class of halogenase that is related to ERFAD, an essential enzyme but for which no enzymatic reaction has been characterized."]. This is
   a statement about ERFAD and its close relatives, not about PTHR43539 as a
   whole, whose plant members are characterised monooxygenases.
2. **Monooxygenase is the wrong specific activity even for the one member of this
   branch whose chemistry is known.** The family name PANTHER carries
   ("FLAVIN-BINDING MONOOXYGENASE-LIKE PROTEIN") describes a fold shared with the
   plant YUCCAs, not a reaction demonstrated for any animal member.

The paper also reports the gene-copy pattern [source: PMID:41506867 "At least two versions of ERFAD-like genes were detected in PIA-producing sponges, while only one was found non-PIA producers,"]. *A. queenslandica* was not one of the eight
species examined, so it is **not** a tested non-producer; it simply has a single
copy in UniProt. I have not tried to place it in that scheme.

## What the sequence can and cannot support

See `A0A1X7V7N8-bioinformatics/RESULTS.md` for the reproducible scan. Three
results bear on the rows.

**ER-lumen residence is not supported.** The protein has a signal peptide but
lacks the C-terminal ER-retention signal (PROSITE `PS00014`). Human FOXRED2 is
the only one of the four family members scanned that carries it (`KEEL`,
`FT MOTIF 681..684` "Prevents secretion from ER"); both *Axinella* proteins lack
it too, which the primary authors also note [source: PMID:41506867 "However, OroF lacks the canonical KEEL/KDEL motif required for endoplasmic reticulum retention, suggesting possible secretion or divergent subcellular localization."]. A signal
peptide gives transit through the ER; residence in the lumen needs retention.
The caveat is that this is read off an automated gene model, so a truncated
C-terminus would look the same — but two independently deposited *Axinella*
proteins agree, which makes a shared artefact less likely.

**FAD binding is supported.** The N-terminal Rossmann motif is present at
residue 27, at a position consistent across all four family members, and FAD
binding is experimentally demonstrated for the human member [source: PMID:19706418 "Our studies show that ERFAD is a flavoprotein."].

**The group-A halogenase test is uninformative in this family, and that is a
real result rather than a caveat.** OroF, a demonstrated FAD-dependent
brominase, carries no `WxWxIP` and no `WxW` at all, so it fails the group-A
discriminator exactly as FOXRED2 and this sponge protein do. The authors say the
same from structure [source: PMID:41506867 "In contrast, OroF shows no structural similarity with known FAD-dependent halogenases and lacks the conserved halide-binding motifs characteristic of this enzyme class, suggesting a novel catalytic mechanism that remains to be elucidated."]. Any argument of the form
"this protein lacks the halogenase motif, therefore it is not a halogenase" is
invalid for this family.

## Curation decisions

- `GO:0050660` FAD binding — **ACCEPT**. Family-defining, so exactly what a
  root-level node can carry; motif present, experimentally demonstrated for the
  human member, which is itself one of the two seeds for that node.
- `GO:0004497` monooxygenase activity — **MARK_AS_OVER_ANNOTATED**. The same
  root-level node, but a reaction claim: the seeds are plant YUCCA and microbial
  FMO enzymes from other subfamilies, and within the ERFAD-like branch the one
  characterised reaction is halogenation. Granularity, not absence of data.
- `GO:0005788` ER lumen — **MARK_AS_OVER_ANNOTATED**. Transit is not residence;
  the retention signal is absent.
- `GO:0036503` ERAD — **UNDECIDED**. The best-propagated of the four, from a
  single-subfamily metazoan node seeded by the human IMP. What leaves it
  undecided is the missing ER-retention signal, which puts the compartment in
  doubt, not any weakness at the source.

No `NEW` rows are proposed. Nothing here identifies an activity for this protein,
and proposing a halogenase term on the strength of a 43%-identical relative in
another sponge would be exactly the substrate-style over-reach the project's
rules on `NEW` warn against.
