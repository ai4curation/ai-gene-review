# PGLYRP1 (O75594) — curation notes

Journal for the GO annotation review of human PGLYRP1 (peptidoglycan recognition
protein 1; PGRP-S; Tag7). 40 GOA rows reviewed plus one proposed row. Provenance
is inline as `[source: PMID:nnnn "verbatim text"]`; every quote below was checked against
the cached `publications/` entry, the cached `reactome/` entry or the named file in
this folder with the repository's own quote matcher.

## 1. What the protein is

A 196-residue precursor with a predicted signal peptide
[source: file:human/PGLYRP1/PGLYRP1-uniprot.txt "SIGNAL 1..21"] and a single PGRP /
type-2-amidase domain
(`DOMAIN 53..180`) [source: file:human/PGLYRP1/PGLYRP1-uniprot.txt "N-acetylmuramoyl-L-alanine amidase"],
secreted as a disulfide-linked homodimer
[source: PMID:16354652 "are secreted as 89-115-kDa disulfide-linked homo- and heterodimers"],
with one N-glycosylation site whose occupancy is needed for killing
[source: file:human/PGLYRP1/PGLYRP1-uniprot.txt "N-glycosylated. N-glycosylation is required for bactericidal activity. {ECO:0000269|PubMed:16354652}."].
Expression is dominated by bone marrow
[source: PMID:11461926 "PGRP-S in bone marrow (and to a lesser extent in neutrophils and fetal liver)"],
consistent with synthesis during granulopoiesis and storage in the mature cell.
UniProt's curated location is
[source: file:human/PGLYRP1/PGLYRP1-uniprot.txt "SUBCELLULAR LOCATION: Secreted {ECO:0000269|PubMed:16354652}. Cytoplasmic granule {ECO:0000250}."];
note that the granule half of that statement carries only `ECO:0000250`
(by similarity), whereas the human granule localisation is in fact shown directly
in Cho et al.
[source: PMID:15956276 "PGRP-S is located with other antimicrobial proteins, such as lysozyme, in the granules of human neutrophils."].

The crystal structure (1YCK, 1.70 Å) is the PGRP fold with an extra groove on the
face opposite the PGN cleft
[source: PMID:15769462 "This groove, which may constitute a binding site for effector or signaling proteins, is less hydrophobic and deeper in PGRP-S than in PGRP-IalphaC"].

## 2. The amidase question — the central annotation issue

Three rows in GOA assert catalysis or peptidoglycan breakdown: `GO:0008745`
N-acetylmuramoyl-L-alanine amidase activity by IBA and by InterPro2GO IEA, and
`GO:0009253` peptidoglycan catabolic process by InterPro2GO IEA. All three are
wrong for this protein, and the refutation is direct, not inferential.

Wang et al. established the activity for the paralogue PGLYRP2 (PGRP-L)
[source: PMID:14506276 "We report that human PGRP-L is a Zn2+-dependent N-acetylmuramoyl-l-alanine amidase (EC 3.5.1.28)"]
and tested the other three human family members in the same study
[source: PMID:14506276 "The other members of the human PGRP family, PGRP-Ialpha, PGRP-Ibeta, and PGRP-S, do not have the amidase activity."].
They went further and showed that restoring the catalytic configuration is not
enough to make PGRP-S an enzyme
[source: PMID:14506276 "These amino acids, although required, are not sufficient for the amidase activity, because changing them to the ... configuration does not convert PGRP-S into an active amidase."] (the words left out are the paper's own quoted adjective, active).
That is an assay plus a gain-of-function mutagenesis experiment, both negative.

The residue basis agrees. The amidase zinc triad is a curated site in the family
and PGLYRP2 carries it as explicit UniProt zinc-binding features
(`BINDING 530`) [source: file:human/PGLYRP2/PGLYRP2-uniprot.txt "Zn(2+)"];
the repository's PANTHER 19.0 alignment reads two of the three off as substituted
in PGLYRP1
[source: file:human/PGLYRP1/PGLYRP1-phylo.yaml "PANTHER:PTHR11022#zn_triad (Zn(2+) catalytic triad): in the PANTHER 19.0 family alignment PGLYRP1 has S60 at anchor UniProtKB:Q96PD5 H410 (substituted), H170 at H522 (retained) and S178 at C530 (substituted)."].
Checked against the entry's own sequence, position 60 is Ser, 170 is His and 178
is Ser, so the alignment call is arithmetically right in PGLYRP1's own numbering.
Two caveats I record rather than hide: His61 sits immediately next to Ser60, so
the first substitution depends on alignment register (the provider research makes
the same point and prefers the Ser178 call
[source: file:human/PGLYRP1/PGLYRP1-deep-research-claude-code.md "PGLYRP1 has Ser178 at the position equivalent to PGLYRP2 Cys530."]);
and the Cys→Ser swap at the third ligand is the firm one, matching the Cys that
Wang et al. showed to be required in PGLYRP2
[source: PMID:14506276 "The Zn2+ binding amino acids (conserved in PGRP-L and T7 amidase) and Cys-419 (not conserved in T7 amidase) are required for the amidase activity of PGRP-L"].

UniProt itself only claims family membership, not activity
[source: file:human/PGLYRP1/PGLYRP1-uniprot.txt "SIMILARITY: Belongs to the N-acetylmuramoyl-L-alanine amidase 2 family."],
and there is no `CC CAUTION` and no `BINDING` feature anywhere in O75594 — the
entry has no zinc site at all, unlike Q96PD5. So the InterPro2GO mappings
(IPR002502 Amidase_domain, IPR006619 PGRP_domain_met/bac, IPR036505
Amidase/PGRP_sf) are transferring an ancestral enzymatic activity onto a
fold-retaining non-enzyme. Recorded as `source_defects` against INTERPRO on the
two InterPro-sourced rows, with `requested_change: CHECK` rather than a blanket
deletion, because the same mappings are right for the amidase members of the
family and the separation needs a member-level condition.

Mechanistically the field's position is the opposite of hydrolysis
[source: Reactome:R-HSA-6789072 "PGRPs are thought to kill bacteria by interacting with cell wall peptidoglycan and by inducing lethal stress response in bacteria, rather than a hydrolysis of peptidoglycan or permeabilizing bacterial membranes as other antibacterial peptides do"],
with the stress-response mechanism worked out in
[source: PMID:21602801 "Peptidoglycan recognition proteins kill bacteria by activating protein-sensing two-component systems"].

### Phylogeny for the amidase IBA

`just paint-losses human PGLYRP1` reports "No IRD or IKR loss on this gene's
lineage", so PAINT has not pruned this assertion and the REMOVE argues against a
live PAINT decision. The tree facts that stand *against* the removal are quoted
in the row itself and are real: PGLYRP1 is inside the clade the seeds span and
four seeds share its own branch below the node. The facts that stand for it: for
this term alone among the five IBA rows, PGLYRP1 is **not** itself a seed
(`self_seed: false`, against `true` on the other four), the seeds are the human
amidase PGLYRP2, three zebrafish amidase-subfamily proteins and three fly PGRPs,
the node is as deep as Bilateria, and the PGLYRP1 lineage reaches it across two
duplications. That is the signature of an ancestral activity retained in the
amidase subfamilies and lost in the PGRP-S subfamily — and in PGLYRP1 the loss
has been assayed, not merely inferred.

## 3. What it does instead

**Binds peptidoglycan.** The founding survey bound all four human PGRPs to PGN and
to Gram-positive organisms
[source: PMID:11461926 "All four human PGRPs bind peptidoglycan and Gram-positive bacteria."].
Specificity is set by the third stem-peptide residue
[source: PMID:15956276 "Here we show that human PGRP-S binds to and inhibits the growth of Staphylococcus aureus (containing lysine-type PGN) and Escherichia coli (containing mesodiaminopimelic acid-type PGN)."],
with a reported preference for the DAP type
[source: file:human/PGLYRP1/PGLYRP1-deep-research-claude-code.md "PGLYRP1 prefers peptidoglycan with *meso*-diaminopimelic acid (DAP) in the stem peptide over the lysine type"].
The 2025 glycan-array work adds that the disaccharide motif is what is read
[source: PMID:39984444 "we show that PGLYRP1 is a receptor for the disaccharide motif of lysine N-acetylglucosamine N-acetylmuramic tripeptide (GMTriP-K)"].

**Kills bacteria directly, both Gram types, zinc-dependently.**
[source: PMID:17312159 "we demonstrate that human PGLYRP-1, PGLYRP-3, PGLYRP-4, and PGLYRP-3:4 have Zn(2+)-dependent bactericidal activity against both Gram-positive and Gram-negative bacteria at physiologic Zn(2+) concentrations found in serum, sweat, saliva, and other body fluids"],
and the zinc requirement is itself Gram-type dependent
[source: PMID:17312159 "The requirement for Zn(2+) can only be partially replaced by Ca(2+) for killing of Gram-positive bacteria but not for killing of Gram-negative bacteria."].
Killing is not membrane permeabilisation
[source: PMID:16354652 "In contrast to antimicrobial peptides, PGLYRPs kill bacteria by interacting with their cell wall peptidoglycan, rather than permeabilizing their membranes."]
and is synergistic with the neutrophil's other effectors
[source: PMID:17312159 "PGLYRPs and antibacterial peptides (phospholipase A(2), alpha- and beta-defensins, and bactericidal permeability-increasing protein), at subbactericidal concentrations, synergistically kill Gram-positive and Gram-negative bacteria."]
and with lysozyme
[source: PMID:15956276 "the antimicrobial effect of PGRP-S against E coli is synergistic with lysozyme, and lysozyme and PGRP-S colocalize in neutrophil extracellular traps (NETs)"].

**Where the killing happens.** Both inside and outside the cell
[source: PMID:15956276 "these results indicate that human PGRP-S plays a role in innate immunity in the context of neutrophils by contributing to the killing of intracellular and extracellular bacteria"];
the mouse knockout localises the intracellular half to the phagosome
[source: PMID:12649138 "Neutrophils from PGRP-S-/- mice have normal phagocytic uptake of bacteria but are defective in intracellular killing and digestion of relatively nonpathogenic gram-positive bacteria."]
[source: PMID:12649138 "Therefore, mammalian PGRP-S functions in intracellular killing of bacteria."].

**Agonist ligand for TREM-1.**
[source: PMID:25595774 "We identified complexes between peptidoglycan recognition protein 1 (PGLYRP1) and bacterially derived peptidoglycan that constitute a potent ligand capable of binding TREM-1 and inducing known TREM-1 functions."],
with crosslinking rather than the bacterial product as the trigger
[source: PMID:25595774 "multimerization of PGLYRP1 bypassed the need for peptidoglycan in TREM-1 activation, demonstrating that the PGLYRP1/TREM-1 axis can be activated in the absence of bacterial products"].
In this axis PGLYRP1 is the extracellular ligand and TREM-1 is the transducer.

**The Tag7 literature** (one group, Institute of Gene Biology, Moscow): a 1:1
complex with Hsp70
[source: PMID:14585845 "The peptidoglycan recognition protein Tag7 is shown to form a stable 1:1 complex with the major stress protein Hsp70."]
that is cytotoxic only as the complex
[source: PMID:14585845 "Neither protein is cytotoxic by itself, but their complex induces apoptotic death in several tumor-derived cell lines even at subnanomolar concentrations."]
and signals through TNFR1
[source: PMID:26183779 "Both of these cytotoxic processes are initiated by the involvement of TNFR1, a receptor for TNF-α."];
and a chemoattractant complex with S100A4
[source: PMID:26654597 "Here we show that Tag7-Mts1 complex causes chemotactic migration of lymphocytes, with NK cells being a preferred target."].
Treated throughout as genuine but non-core: the experiments are direct, but I
found no independent replication outside that group, and the activities are
properties of heterocomplexes rather than of PGLYRP1 alone.

## 4. Decisions that needed an explicit argument

### Altitude of the defense-response rows

`GO:0050830` defense response to Gram-positive bacterium is the specific term, not
a general one, and all four of its rows are accepted: the IBA (tree sound, gene is
its own seed), two IDAs and the ARBA IEA. I did **not** pull any of them up to
`GO:0042742`, and `GO:0042742` is not in the GOA set, so there is no general
bacterial-defense row to judge.

`GO:0006955` immune response (IBA) is the one genuinely uninformative process term
here: `GO:0045087` innate immune response is asserted and accepted on two rows and
is its descendant, so the row is `TOO_GENERAL` — term-level, not a complaint about
the IBA, which is sound. It is not `MODIFY`, because an IBA stops at the node's
term by construction and this row's own evidence reaches no deeper.

`GO:0045087` innate immune response is kept at face value: nothing asserted in this
review is more specific than it in the is_a sense (`GO:0050830`, `GO:0019731` and
`GO:0061844` all sit outside its subtree), so calling it too general would have
nothing to point at.

`GO:0061844` antimicrobial humoral immune response mediated by antimicrobial
peptide is the one altitude error in the set, and it is lateral rather than
vertical: the paper the IDA cites concludes the opposite of what the term says
[source: PMID:16354652 "they are a new class of bactericidal and bacteriostatic proteins that have different structures, mechanism of actions, and expression patterns than antimicrobial peptides"],
and the mechanism is explicitly contrasted with antimicrobial peptides
[source: PMID:17312159 "killing of bacteria by PGLYRPs, in contrast to killing by antibacterial peptides, does not involve permeabilization of cytoplasmic membrane"].
PGLYRP1 is a 196-residue glycoprotein, not a peptide, so the mediation clause is
false. MODIFY to `GO:0019731` antibacterial humoral response, which the row's own
evidence does support: a secreted bactericidal protein acting in body fluids.
Checked: `GO:0019731` is not an ancestor of `GO:0061844` (their common ancestor is
`GO:0019730`), so this is a correction and not a generalisation.

### `GO:0050829` as a NEW row

**Participation.** PGLYRP1 performs the killing itself — it is the effector, not
something the process consumes or acts on. The Gram-negative demonstration is a
bactericidal assay on the purified human protein with an LD99 in the sub-to-low
micromolar range, plus independent growth inhibition of *E. coli*
[source: PMID:15956276 "Here we show that human PGRP-S binds to and inhibits the growth of Staphylococcus aureus (containing lysine-type PGN) and Escherichia coli (containing mesodiaminopimelic acid-type PGN)."].

**Comparator check.** Query, verbatim:

```
https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0050829&taxonId=9606&limit=200
```

Positive-control leg of the same query (`...&limit=1`, reading `numberOfHits`)
returns **197**, so the query can and does return positives — it is not the silent
empty-filter failure that the CLAUDE.md GZMB case warns about. Among those 197,
the same-role comparators — other neutrophil-granule or secreted antibacterial
effectors — carry the term: AZU1 (IDA), ELANE (IDA), CTSG (IDA), LTF (IMP),
DEFA4 (IDA), LYZ (IBA), BPI (IBA/IEA), CAMP (IBA/IEA), RNASE3 (IDA), RNASE7
(IBA/IDA). So the convention is to annotate a bactericidal granule effector to the
Gram type it kills, and PGLYRP1's absence is a gap rather than a convention I had
failed to identify. The term's parents are the defense-response branch, which names
whatever mounts the response, i.e. this protein. Proposed as IDA on PMID:17312159.

A second comparator query was run for `GO:0016019` to check the family convention
before accepting three rows on it:

```
https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0016019&evidenceCode=ECO%3A0000314&limit=100
```

It returns exactly four IDA rows — PGLYRP1, PGLYRP2, PGLYRP3 and PGLYRP4, all from
PMID:11461926. That is a deliberate reference-level practice across the family
rather than a slip on one entry, which is why the term is accepted even though it
sits under `GO:0038023` signaling receptor activity and PGLYRP1 is soluble: the
"receptor" sense intended is soluble pattern recognition, and the signal is passed
on by TREM-1 (and, in the 2025 report, NOD2).

### ER and the secretory pathway — nothing added

There is **no** ER, Golgi or ER-membrane row in this gene's GOA set, and I added
none. The temptation to add one comes from the 2025 intracellular-sensing paper
[source: PMID:39984444 "PGLYRP1 localizes to the endoplasmic reticulum and interacts at the Golgi with NOD2 upon GMTriP-K stimulation."],
but the experiment behind that sentence is
[source: PMID:39984444 "Representative confocal microscopy images of HEK 293T cells expressing untagged (UT) or Flag-tagged PGLYRP1"]
— transfected HEK293T cells, not endogenous protein in a neutrophil or macrophage.
For a signal-peptide protein that is demonstrably secreted, that is the textbook
transit-versus-residence confound, and per the repository's ER policy a row
resting on an overexpressed protein would be `MARK_AS_OVER_ANNOTATED` if it
existed and must not be created where it does not. Raised instead as a
`suggested_question` and a `suggested_experiment`. The same caution applies to the
Golgi release route reported for the Tag7-Hsp70 complex
[source: PMID:14585845 "being assembled within the cell and released into the medium through the Golgi apparatus by a mechanism different from the commonly known granule exocytosis"],
which is a secretion route, not a residence claim.

The vesicle and granule rows were judged on what the assay showed. The two
`GO:0070062` extracellular exosome rows are HDA from bulk urinary and
expressed-prostatic-secretion vesicle proteomes; neither cached record names
PGLYRP1 in its retrievable text, neither study separates cargo from co-isolating
abundant secreted protein, and the provider research reaches the same verdict
[source: file:human/PGLYRP1/PGLYRP1-deep-research-claude-code.md "Extracellular exosome | High-throughput proteomics only | Peripheral"].
Marked over-annotated, not removed — the protein really is extracellular, and
these preparations really do contain it.

`GO:1904724` tertiary granule lumen is accepted on the strength of the direct
mouse granule assignment plus the human granule demonstration; `GO:0035580`
specific granule lumen is kept as non-core, because Reactome places PGLYRP1 in
both and the human subtype has not been resolved — Cho et al. say "granules" and
co-stain with lysozyme, and Reactome's own text notes the two fractions are
distinguished only by buoyant density
[source: Reactome:R-HSA-6798749 "Secondary (specific) granules are peroxidase-negative and rich in antimicrobial substances (Joiner et al. 1989, Rorvig et al. 2012)."].

### The PMID:16354652 attribution question

Five IDA/EXP rows cite Lu et al. 2006, whose abstract is entirely about PGLYRP3
and PGLYRP4. The provider research flags this
[source: file:human/PGLYRP1/PGLYRP1-deep-research-claude-code.md "The abstract of PMID:16354652 describes only PGLYRP3 and PGLYRP4. UniProt cites the full paper for PGLYRP1 dimerization, glycosylation and secretion."].
No mis-attribution is asserted here: the cache holds the abstract only, UniProt
cites this paper for PGLYRP1's own subunit, glycosylation and secreted location
with `ECO:0000269`, and the unread full text could perfectly well contain the
PGLYRP1 data — this is the "it could, so the claim is a query at most" case. The
rows are accepted and `full_text_request` entries record what someone with the PDF
should check. The same reasoning covers the `GO:0042834` IDA from PMID:17502600,
whose abstract reports the PGRP-Iβ (PGLYRP4) co-crystal: peptidoglycan binding by
PGLYRP1 is established several times over elsewhere, so the claim is right whoever
the figure was of.

### No bare `GO:0005515`

The protein-binding policy has no target in this gene: there is no bare
`GO:0005515` row. `GO:0030544` Hsp70 protein binding is a specific, informative
child with a direct 1:1 complex behind it, so it is kept (non-core), not removed.

## 5. Support pass

All 102 `supporting_text` entries were re-read against the sentence each sits
under, asking not whether the quote is verbatim (the tooling settles that) but
whether it establishes the claim. Six were repointed:

- `GO:0005576` (TAS, Reactome:R-HSA-6798749): the second quote was Cho et al. on
  granule localisation, which supports a granule claim and not an extracellular
  one. Replaced with the curated UniProt Secreted statement.
- `GO:0006955` (IBA, TOO_GENERAL): the second quote was the generic opening
  sentence of Liu et al. about pattern recognition receptors in general, which
  says nothing about this protein. Replaced with the Cho et al. conclusion that
  human PGRP-S plays a role in innate immunity in neutrophils.
- `GO:0042834` (IDA, PMID:17502600): the corroborating quote from PMID:15769462
  was about the overall fold and intracellular killing, while the sentence it sat
  under was about the peptidoglycan-binding cleft of PGRP-S being modelled from a
  PGRP-Ialpha complex. Replaced with the docking sentence that actually says that.
- `GO:0050830` (IBA): the second quote was "mouse PGRP-S is present in neutrophil
  tertiary granules", a localisation statement under a defense-response claim.
  Replaced with the knockout susceptibility sentence from the same paper, which is
  Gram-positive specific and is the relevant result.
- `GO:0045087` (IEA and NAS rows): both carried the same generic innate-immunity
  opening sentence. Replaced with the Liu et al. sentence that names PGRP-S and
  defines the family as human pattern recognition molecules, which is the author
  statement the NAS row actually rests on.

One wording error was also caught: the Lu et al. mechanism sentence reads
[source: PMID:16354652 "In contrast to antimicrobial peptides, PGLYRPs kill bacteria by interacting with their cell wall peptidoglycan, rather than permeabilizing their membranes."]
(PGLYRPs, not PGRPs), and was corrected before the quote was used.

Quotes that are the best available but imperfect say so in the relevant `reason`:
the Lu et al. abstract sentences speak of the PGLYRPs collectively rather than of
PGLYRP1 alone; the Wang et al. bactericidal sentence names PGLYRP-1 explicitly but
reports the LD99 as a range for the four proteins assayed in parallel; the two
Reactome granule-event summaries describe the granule class rather than this
protein; and the UniProt HSPBP1 line cited on the Hsp70-binding row asserts the
PGLYRP1-HSPA1A complex indirectly, by naming what blocks it, with the direct
evidence carried by the PMID:14585845 quote beside it.

## 6. Publications fetched for this review

`just fetch-pmid` was run for PMID:17312159, PMID:15956276, PMID:12649138,
PMID:15769462, PMID:9707603, PMID:21247889, PMID:30713770, PMID:21602801,
PMID:39984444 and PMID:37828379, so that every PMID named anywhere in this review
has a cached entry. Abstract-only for all but PMID:21602801, PMID:39984444 and
PMID:37828379, which cached with full text.
