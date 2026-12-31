# hchA (Hsp31 / HchA, P31658) — curation notes

## Identity

- *Escherichia coli* K-12 `hchA` (synonyms `yedU`, `yzzC`, `b1967`). UniProt P31658,
  HCHA_ECOLI, 283 aa, PE1 (evidence at protein level).
- Member of the DJ-1/ThiJ/PfpI superfamily (PANTHER PTHR48094). Human ortholog is
  PARK7/DJ-1. Three paralogs in *E. coli*: YhbO, YajL, ElbB.
- Homodimer [PMID:11013210 n/a — see below]; large A domain + small P domain joined
  by a flexible linker whose thermal motion exposes the substrate site
  [UniProt CC DOMAIN].

## Established core activity: glyoxalase III (type-III glyoxalase / α-oxoaldehyde hydratase)

HchA converts methylglyoxal (MG) directly to D-/(R)-lactate in a single
glutathione-independent step (EC 4.2.1.130, RHEA:27754 = GO:0019172 glyoxalase III
activity). This is the robustly established, repeatedly reproduced activity.

- First purified from *E. coli* as "glyoxalase III"
  [source: PMID:7848303 "A single novel enzyme, glyoxalase III, which catalyses the conversion of methylglyoxal into D-lactate without involvement of GSH, has been detected in and purified from Escherichia coli"].
- Identified as the `hchA`/Hsp31 product, with kinetics and an in-vivo knockout
  phenotype [source: PMID:21696459 "We found that Hsp31 displays glyoxalase activity that catalyses the conversion of methylglyoxal (MG) to d-lactate without an additional cofactor. The glyoxalase activity was completely abolished in the hchA-deficient strain"];
  Km(MG)=1.43 mM, kcat=156.9 min⁻¹; Cys185 and Glu77 essential
  [source: PMID:21696459 "the Cys-185 and Glu-77 were essential for catalysis, whereas His-186 was less crucial"].
- 2024 re-analysis confirms the α-oxoaldehyde hydratase chemistry for HchA
  [source: PMID:38879013 "The E. coli DJ-1 homolog HchA possesses phenylglyoxalase and methylglyoxalase activities but lacks esterase activity"].
- Conserved across the family: *S. aureus* HchA has the same glyoxalase III activity
  and contributes to carbonyl/oxidative-stress defence and virulence
  [source: PMID:43077699 "HchA converts MG directly to lactate, confirming its function as glyoxalase III with similar kinetic parameters as HchA from Escherichia coli"].

Disruption accumulates MG and sensitises stationary-phase cells to MG and acid
[source: PMID:17158627 "Hsp31 plays an important role in the acid resistance of starved Escherichia coli"] (UniProt CC DISRUPTION PHENOTYPE).
So the glyoxalase III activity and its carbonyl-stress role are the core function.

## The deglycase controversy (protein and nucleotide/nucleic-acid deglycation)

The Richarme group reinterpreted the family as "Maillard deglycases" that hydrolyse the
early glyoxal/MG adducts (hemithioacetals, aminocarbinols/hemiaminals) on protein
Cys/Arg/Lys residues and on guanine in nucleotides/DNA/RNA, releasing lactate or
glycolate.

- Protein deglycation by Hsp31 in *E. coli*
  [source: PMID:26102038 "we show that Hsp31 repairs glyoxal- and methylglyoxal-glycated amino acids and proteins and releases repaired proteins and lactate or glycolate"],
  and they argue the reverse of the usual order:
  [source: PMID:26102038 "the apparent glyoxalase activity of Hsp31 reflects its deglycase activity"].
- Guanine glycation repair — the source of the 12 nucleotide/nucleic-acid RHEA
  reactions under review [source: PMID:28596309 "the parkinsonism-associated protein DJ-1 and its bacterial homologs Hsp31, YhbO, and YajL could repair methylglyoxal- and glyoxal-glycated nucleotides and nucleic acids ... Deglycase-deficient bacterial mutants displayed increased levels of glycated DNA and RNA and exhibited strong mutator phenotypes"].

This interpretation is contested. The competing view is that the DJ-1 family are
glyoxalases/α-oxoaldehyde hydratases acting on *free* MG/GO, and that apparent
"deglycase" activity is the spontaneous decomposition of adducts once free MG/GO is
pulled off by the glyoxalase — i.e. the opposite causal direction.

- [source: PMID:31653696 "removal of free MGO by DJ-1's glyoxalase activity forces immediate spontaneous decomposition of hemithioacetals due to the shift in equilibrium position. This spontaneous decomposition of hemithioacetals could be mistaken for deglycase activity of DJ-1 ... our results suggest that DJ-1 does not possess protein deglycase activity."].
  Andreeva et al. flag that the same caveat may apply to Hsp31.
- [source: PMID:27903648 "we realized the cysteine deglycase activity can be attributed to the TRIS buffer ... This caveat might also need to be considered when interpreting data relating to the deglycase activity of other proteins such as Hsp31"].
- 2024/2026: the field now frames HchA and YhbO as α-oxoaldehyde hydratases/glyoxalases
  [PMID:38879013] "YhbO is a DJ-1 family glyoxalase and α-oxoaldehyde hydratase" (PMID:42372922); the 2026 YhbO study finds endogenous CML/CEL adducts do NOT accumulate in a yhbO/hchA double knockout under steady-state, with Glo1/2 the dominant detoxifier
  [source: PMID:42372922 "Dysfunction of both yhbO and hchA had no effect, as there was no increase in peptides with CML or CEL modifications"].

Our PARK7 review marks the human deglycase annotations UNDECIDED for this reason.
For *E. coli* HchA the glyoxalase III activity itself is not in doubt; what is contested
is (a) whether a true enzyme-catalysed deglycation of macromolecule-bound adducts occurs
or the observation is a glyoxalase artifact, and (b) the in-vivo primacy of the
nucleotide/nucleic-acid repair role. Accordingly the deglycase/repair rows are kept
(the activities are curator-asserted and I have not read all full texts) but marked
non-core, with the controversy stated; glyoxalase III is the core MF.

## RHEA reactions under review and the term-structure decision

UniProt P31658 carries 12 nucleotide/nucleic-acid deglycase reactions (all ECO:0000305
or ECO:0000269 from PMID:28596309), none of which has a GO molecular-function term. They
fall into two groups:

Free guanine nucleotides (8): RHEA:57244 (dGTP+MG), 57248 (dGTP+GO), 57252 (GTP+GO),
57256 (GTP+MG), 57260 (GDP+MG), 57264 (GDP+GO), 57268 (GMP+MG), 57304 (GMP+GO).

Guanine in nucleic acids (4): RHEA:57288 (guanosine in RNA+MG), 57292 (guanosine in
RNA+GO), 57296 (2'-deoxyguanosine in DNA+GO), 57300 (2'-deoxyguanosine in DNA+MG).

The existing MF term GO:0036524 "protein deglycase activity" is explicitly restricted to
L-Arg/L-Lys/L-Cys residues *in proteins* (narrowMatch to the six protein RHEA reactions
49548/49552/49556/57188/57192/57196) and so cannot carry any of the 12.

Decision: two sibling class terms, parsimonious (one term per substrate class, each with
narrowMatch rows to its member reactions; no reaction-specific exactMatch), paralleling
how GO:0036524 is one class over six protein reactions:

1. **nucleotide deglycase activity** — the 8 free-nucleotide reactions.
2. **nucleic acid deglycase activity** — the 4 polymer (DNA/RNA) reactions.

Both are placed under GO:0016811 (hydrolase, C-N bonds in linear amides), the chemistry
parent of GO:0036524. The nucleic-acid term additionally belongs under GO:0140640
(catalytic activity, acting on a nucleic acid), as GO:0036524 sits under GO:0140096
(acting on a protein); I note this for the curator rather than forcing a second parent.
Keeping free-nucleotide (pool sanitisation) and polymer (direct DNA/RNA repair) separate
matches GO's usual split between nucleotide-acting and nucleic-acid-acting enzymes and
mirrors the BP side, where GO:0106044 "guanine deglycation" is placed under DNA repair.

The term requests document a genuine ontology-coverage gap for curated Rhea/UniProt
reactions; they are not an endorsement of the in-vivo primacy of nucleotide/nucleic-acid
deglycation for HchA (see controversy above).

## Gap check (go-ontology master go-edit.obo, origin/master 1fa35227b, 2026-12-08)

Searched a read-only copy at /tmp/claude-0/s/324487373401/scratchpad/go-edit.obo with a
stanza-aware matcher (`stanza_grep.py`, which prints the id+name of every `[Term]` stanza
matching a regex).

- POSITIVE CONTROLS (query returns a known term):
  - `RHEA:27754` → GO:0019172 glyoxalase III activity (1 hit). Query works.
  - `RHEA:49548` → GO:0036524 protein deglycase activity (1 hit). Query works.
  - `name: .*glyoxalase` → GO:0019172, GO:1990422 (2 hits). Query works.
- GAP queries (no MF term for the reactions under review):
  - `RHEA:5724[4-8]|RHEA:5725[0-9]|RHEA:5726[0-9]|RHEA:572(88|9[0-9])|RHEA:57304` → 0 hits.
  - `nucleotide.*deglyc|deglyc.*nucleotide|nucleic acid deglyc` → 0 hits.
  - `deglyc` → 16 hits, all protein deglycation/deglycosylation or guanine *deglycation*
    (BP: GO:0106044 guanine deglycation is_a DNA repair; GO:0106046 glyoxal removal). The
    only MF deglycation term is GO:0036524 protein deglycase activity, protein-restricted.
  - `glycated (nucleotide|guanine|DNA|RNA)` → only the BP guanine-deglycation terms.

Conclusion: GO has BP terms for guanine deglycation but no molecular-function term for
nucleotide or nucleic-acid deglycase activity; the 12 RHEA reactions have no GO MF term.

## Annotation decisions (summary)

- Glyoxalase III (GO:0019172, EXP/IDA/IBA/IEA) → ACCEPT; core MF. IBA node PTN005163920 is
  the family root (before LUCA); hchA is a seed and sits inside the seed clade
  (`hchA-phylo.yaml`), so the IBA is sound.
- Protein deglycase (GO:0036524) and protein deglycation/protein repair BP rows →
  KEEP_AS_NON_CORE, controversy noted; not removed (curator-asserted, full text not read).
- Guanine deglycation / DNA repair / RNA repair (GO:0106044, GO:0006281, GO:0042245) →
  KEEP_AS_NON_CORE, controversy noted (these are the processes the 12 RHEA reactions serve).
- thiolester hydrolase activity (GO:0016790, IEA UniRule) → MARK_AS_OVER_ANNOTATED:
  esterase/thioesterase activity was specifically looked for and NOT found in E. coli
  HchA [PMID:38879013].
- hydrolase C-N linear amides (GO:0016811, IEA UniRule) → KEEP_AS_NON_CORE, the broad class
  of the deglycase chemistry, kept non-core consistent with the disputed deglycase rows.
- zinc ion binding (GO:0008270, IEA UniRule) → KEEP_AS_NON_CORE: Zn modulates
  oligomerisation/chaperone activity [PMID:29709570] but Zn inhibits the glyoxalase
  activity and is not a catalytic cofactor (Cys-His-Glu triad).
- protein homodimerization (GO:0042803, IDA) → KEEP_AS_NON_CORE (quaternary state).
- cytoplasm/cytosol rows (prokaryote; cytoplasm is informative per CYTOPLASM.md) → cytosol
  IDA/HDA ACCEPT; cytoplasm IBA/IEA KEEP_AS_NON_CORE.
- bare protein binding (GO:0005515, IPI) → REMOVE (protein-binding policy; uninformative).

## Revision 2026-12-09 (PR 8021 review)

The decisions above were revised after review; the summary list above records the first pass.

- Deglycase rows: GO:0036524 (EXP/IDA/IEA), GO:0036525, GO:0030091 (IDA/IEA), GO:0106044,
  GO:0006281 (IEA/IMP) and GO:0042245 are now UNDECIDED, harmonised with the PARK7 review.
  KEEP_AS_NON_CORE asserted the claim as true and only peripheral, but the dispute is whether
  the reaction is enzyme-catalysed at all [PMID:31653696], and I have not read every
  Richarme-lab full text. Each repair-process row rests only on the deglycase claim: an
  indirect effect of losing glyoxalase activity (more free MG/GO, so more adducts) would give
  the same mutator and glycated-DNA/RNA phenotypes, so none has independent support. The
  strongest in-vivo negative is the yhbO hchA double knockout
  [source: PMID:42372922 "Dysfunction of both yhbO and hchA had no effect, as there was no increase in peptides with CML or CEL modifications"],
  now in `references`.
- GO:0016811 is also UNDECIDED. It is the only existing term covering the 12
  nucleotide/nucleic-acid reactions, but on HchA its only basis is the deglycase chemistry
  (glyoxalase III is a hydro-lyase, EC 4.2.1.130, not a C-N hydrolase).
- GO:0051596 methylglyoxal catabolic process is ACCEPTed as the core BP and added to
  `core_functions.directly_involved_in`. Glyoxalase III converting MG to D-lactate is MG
  catabolism, shown on the E. coli protein
  [source: PMID:21696459 "glyoxalase activity that catalyses the conversion of methylglyoxal (MG) to"].
  The IBA seeds lie outside hchA's clade, so the acceptance rests on the direct assay.
  GO:0051595 response to methylglyoxal stays non-core (deletion phenotype), as does
  response to acidic pH.
- Both term-request justifications now say that enzyme catalysis itself is disputed, and that
  a new term would propagate family-wide through UniRule/ARBA, so curators should weigh the
  dispute before adopting it. The requests stay, because Rhea curates the reactions and
  Swiss-Prot carries them on P31658.
- core_functions rests only on glyoxalase III; nothing in it depends on deglycase.
