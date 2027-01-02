# Phl p 5b (UniProtKB:Q40963, MPA5B_PHLPR) — curation notes

Timothy grass (*Phleum pratense*) group 5 pollen allergen, isoallergen 5.0201
("Phl p Vb"). Reviewed for the ALLERGENS cohort (issue 4033), which ranks targets by
intervention pressure × function uncertainty. Group 5 is the most IgE-reactive grass
pollen allergen group and the backbone of recombinant grass-pollen immunotherapy, so
the "what would we lose if we removed it" question has real weight — and the answer,
after thirty years, is still open.

## Provenance of this file

No provider deep-research file exists for this entry and none could be generated:
this environment has no Perplexity, OpenAI or FutureHouse/Falcon credentials, so
`just deep-research PHLPR Q40963` cannot run. Per the repository convention these
notes are my own and are **not** named `-deep-research-<provider>.md`. Everything
below is sourced from the cached UniProt flat file and from papers fetched into
`publications/` with `ai-gene-review fetch-pmid`. Seven of the nine papers are cached
abstract-only; the two with full text (PMID:28103252, PMID:25262820) are marked as
such where used.

## The entry

- 284 aa, `Flags: Precursor; Fragment;` with `NON_TER 1` — the cDNA (EMBL Z27083) is
  5'-incomplete, so the signal peptide is partial: `FT   SIGNAL          <1..19`
  (predicted, ECO:0000255). Nothing in the literature read for this review adds to
  what that flag already records, so no `gene_model_issues` entry is filed.
- One interchain disulfide at Cys205 and a disulfide-linked homodimer
  [source: file:PHLPR/Q40963/Q40963-uniprot.txt "SUBUNIT: Homodimer; disulfide-linked."].
- Family: Poa p IX/Phl p VI allergen family (Pfam PF01620 ×2, InterPro IPR002914,
  CDD cd12805, Gene3D 1.20.120.320 ×2)
  [source: file:PHLPR/Q40963/Q40963-uniprot.txt "SIMILARITY: Belongs to the Poa p IX/Phl p VI allergen family."].
- Structure: PDB 1L3P, X-ray 1.98 Å, chain A covering residues 150–251 — i.e. the
  C-terminal of the two tandem repeats.
- Exactly one GOA row: `GO:0004540` RNA nuclease activity, IDA, PMID:7729555,
  assigned by CACAO, dated 2013-10-27.

## The nuclease claim, and why it does not stand as this protein's function

### What was actually shown

The 1995 cloning paper is the sole primary source for the activity, and it reports two
lines. First, recombinant protein
[source: PMID:7729555 "It was discovered for the first time that the recombinant Phl p Vb pollen allergen after expression and purification has ribonuclease activity."].
Second, a zymogram of native pollen extract
[source: PMID:7729555 "By RNase activity gel of natural pollen extract of timothy grass and consecutive Western blot analysis of the excised proteins, the RNase active bands were shown to be group V allergens."].
The authors generalised the activity to the whole group
[source: PMID:7729555 "High homology of Phl p Vb to other group V allergens in grass pollen indicates similar function."]
and proposed a defence role, partly because a homologue in the vegetative plant was
salicylate-inducible
[source: PMID:7729555 "Additionally it was demonstrated that an homologous protein to Phl p Vb in the mother plant could be induced by salicylic acid."]
[source: PMID:7729555 "This indicates that group Vb allergens may be involved in host-pathogen interactions because in pollen they are quickly exported RNases and in the mother plant they depend on a hormone which is related to expression of plant resistance genes."].

### Why the recombinant line is weak

The protein was made in *E. coli* and was not conformationally stable
[source: PMID:8910284 "The allergen was expressed in Escherichia coli and subsequently purified."]
[source: PMID:8910284 "Spontaneous conversion of these preparations to a mixture of various forms with molecular sizes between 10 and 29 kDa was consistently observed."].
The decisive observation is what happened to the specific activity when that mixture
was fractionated by crystallisation. The crystals contained only the C-terminal 13-kDa
piece, whose allergenicity matched the holo-allergen, but
[source: PMID:8910284 "RNase activity of the crystallized C-terminal form was 23 times higher than that of the full-length parent allergen."].
A 23-fold rise in specific activity on going from the intact protein to one of its
proteolytic fragments has two readings: the full-length protein autoinhibits, or the
activity is not a property of the allergen at all and tracks a minor co-purifying
species that concentrates in the crystallisation liquor. *E. coli* lysates are a
classic source of spurious nuclease activity, and the second reading needs no
autoinhibition mechanism in a protein for which none has ever been described.

### Why the native-pollen line is weak

The zymogram assignment is by co-migration plus immunoreactivity, not by purification
of native protein to homogeneity. Pollen is rich in ribonuclease activity, group 5
allergens are among the most abundant proteins in grass pollen, and a gel band
containing group V allergens is therefore expected to contain other pollen proteins
too. It is also a claim about "group V allergens" as a class; nothing in it resolves
Phl p 5b (Q40963) from the 5a/5.0101 isoallergens (Q40962, Q40960) of the same
species.

### The authors themselves reclassified the activity

The 1999 follow-up from the same laboratory does not describe a ribonuclease
[source: PMID:10494854 "Here evidence is presented that the allergen is a single-stranded, sugar-nonspecific nuclease with topoisomerase activity."],
localises it to the same C-terminal region
[source: PMID:10494854 "It turned out that the C-terminal portion of this molecule was the biologically active domain."],
and reports a point mutant that lost it
[source: PMID:10494854 "An isomerase-specific active site was identified, and a non-active mutant was constructed by site directed mutagenesis, and showed no nucleolytic activity."].
The mutant is the strongest argument *for* an intrinsic activity — but the same
sentence pair undercuts it, because the mutation also destroyed the quaternary
structure
[source: PMID:10494854 "In contrast to the wild type (WT), the mutant did not dimerize."],
so a folding/assembly effect is not separable from an active-site effect. The paper
ends by leaving the biology open
[source: PMID:10494854 "Whether the enzymatic activity is responsible for the induction of the allergic sensitization and inflammation remains an open question."].
On the authors' own final account the activity is sugar-nonspecific, so
`GO:0004540` RNA nuclease activity ("Catalysis of the cleavage of phosphodiester bonds
in chains of RNA", OLS, 2027-01-02; exact synonym "ribonuclease activity") describes at
most half of it.

### The structure of the implicated domain shows no nuclease

The same group then crystallised precisely the domain they had assigned the activity to
[source: PMID:12077438 "the structure of the C-terminal key domain of Phlp 5b has been determined at 2.0 A resolution and refined to an R value of 19.7%."]
and found an all-α fold
[source: PMID:12077438 "This is the first known allergen composed entirely of alpha-helices."]
[source: PMID:12077438 "The protein forms a dimer stabilized by one intermolecular disulfide bridge."],
which they extended to the whole of groups 5 and 6
[source: PMID:12077438 "Sequence homology suggests that at least all group V and group VI grass-pollen allergens belong to this new class of 'four-helix-bundle allergens'."].
An independent laboratory reached the same fold for the *other* repeat
[source: PMID:12364577 "The rPhl p 5(56-165) fold consists of a four-helix bundle held together by hydrophobic interactions between the aromatic"]
and also saw the instability
[source: PMID:12364577 "we show conclusively that the fragment forms a compact globular domain which is, however, prone to degradation with time."].
So both halves of Phl p 5 are four-helix bundles. A bare four-helix bundle is not a
nuclease fold, and no catalytic residue, metal requirement or kinetic constant for this
protein has been published by anyone. (The 2002 paper is abstract-only in our cache; it
reports no active site in the abstract, but I have not read its full text and do not
claim it explicitly excludes one. A `full_text_request` is filed on that point.)

### Comparator check — and its control

If the activity were a family property, as PMID:7729555 proposed, it would have spread.
Queried through the UniProt REST API on 2027-01-02, InterPro IPR002914 has **13**
reviewed members — Phl p 5b, Phl p 5.0101, Phl p 5a, Phl p 6, Lol p 5a, Lol p 5b,
Poa p 9 ×3 (KBG 31/41/60), Pha a 5.1–5.4. Of these, Q40963 is the **only** one with
any molecular-function annotation; Q40960 and Q40962 carry `GO:0005576` alone and the
other ten carry nothing (QuickGO annotation search per accession, same date). The
InterPro entry itself carries no GO mappings at all (InterPro API, same date), so
nothing is propagating the claim; and the entry's own description traces the
ribonuclease statement back to this one paper, which makes the "two ribonuclease
(pollen allergen) domains" labelling in the comparative-genomics literature
[source: PMID:28103252 "Group 5 allergens encode two ribonuclease (pollen allergen) domains."]
circular rather than independent.

**Control, because a negative comparator result is the fragile one:** the same query
shape did return positives — `GO:0005576` on Q40960 and Q40962, and `GO:0009828`
(plant-type cell wall loosening, ISS) plus `GO:0005576` on P14948, the group 3
ryegrass allergen Lol p 3, which is outside this family and was queried as the
positive control — so the absence of nuclease terms across the 13 family members is a
real absence and not an empty-filter artefact.

## What is actually known about the protein

- **Pollen-specific, and evolutionarily young.** Group 5 arose as a lineage-restricted
  pollen gene, not by recruitment from an enzyme family
  [source: PMID:28103252 "The genomic evidence suggests that gene encoding the group 5 allergen, the most potent trigger of hay fever and allergic asthma originated as a pollen specific orphan gene in a common grass ancestor of Brachypodium and Triticiae clades."]
  (PLoS One, full text in cache). That is consistent with a pollen-coat or
  pollen-delivery role and inconsistent with descent from a nuclease family.
- **Position in the grain, and release.** Immunogold field-emission SEM on anhydrously
  fixed native timothy pollen places the Phl p 5 molecule in the cytoplasm and on the
  exine, with Phl p 1 in the intine
  [source: PMID:10224462 "Phl p 5 was found in the cytoplasm and on the exine, Phl p 1 in the intine."];
  the same study quantified its release from hydrated grains by ELISA. The antibodies
  do not resolve 5a from 5b, so this is a molecule-level not an entry-level
  observation. With the entry's predicted signal peptide
  [source: file:PHLPR/Q40963/Q40963-uniprot.txt "FT   SIGNAL          <1..19"]
  and the primary paper's description of group V as "quickly exported", the
  extracellular claim is well grounded even though no experiment here is
  isoform-resolved.
- **Dimer.** Disulfide-linked homodimer, seen crystallographically (PDB 1L3P) and
  recorded in the entry's SUBUNIT line. The 1999 mutant's loss of dimerisation links
  assembly to whatever the reported nucleolytic activity is.
- **IgE architecture, and the one isoform-resolved study.** Monoclonal human IgE maps
  independent epitope clusters onto both repeats
  [source: PMID:25262820 "Despite its small size of 29 kDa, four independent epitope clusters on isoallergen Phl p 5.0101, two in each domain, were recognized by human IgE."]
  and this is the rare paper that separates our entry from its sister
  [source: PMID:25262820 "Isoallergen Phl p 5.0201 carried two of these epitopes."]
  — Phl p 5.0201 is Q40963 (Allergome 567). Relevant to the cohort's
  intervention-pressure axis, not to native function
  [source: PMID:25262820 "Our results reveal the presence of a large number of independent IgE epitopes on the Phl p 5 allergen explaining the high allergenic activity of this protein and its ability to induce severe allergic symptoms."]
  (full text in cache).

## Curation decisions

| Row | Action | Why |
|---|---|---|
| `GO:0004540` RNA nuclease activity (IDA, PMID:7729555, CACAO) | MARK_AS_OVER_ANNOTATED | Reported in vitro activity whose relevance is unestablished: recombinant *E. coli* material, 23-fold activity enrichment in a proteolytic fragment, reclassified by its own authors as sugar-nonspecific, an all-α fold in the implicated domain, no independent replication in thirty years, and no propagation across the 13-member family. Not REMOVE: the experiment is reported and a point mutant lost the activity, so the claim is unreplicated and structurally unsupported rather than contradicted. Not MODIFY to `GO:0004518` nuclease activity: generalising would keep an unreplicated catalytic claim as this protein's sole molecular function, and granularity is not what is wrong with the row. |
| `GO:0005576` extracellular region | NEW (ISS) | Predicted signal peptide on this entry; both sister isoallergens of the same species are curated Secreted and carry the term; native Phl p 5 is on the exine and is released from hydrated grains. Conservative localisation claim, not a functional one. |

No molecular function is asserted in `core_functions`: the honest answer is that the
activity of Phl p 5b is unknown, and that is recorded as an `MF_DARK` knowledge gap
with a suggested experiment (a clean-expression-system assay with a catalytically dead
control) that would settle it either way.

One source defect is filed against UniProt: the entry's `CC FUNCTION` line asserts
"Has ribonuclease activity" unhedged and with no evidence attribution, while the
laboratory that reported it superseded the description in PMID:10494854 — a paper the
entry does not cite. `OUTDATED_STATEMENT`, `requested_change: CHECK`.

## Open questions for experts

1. Has any laboratory other than Borstel ever assayed a group 5 grass pollen allergen
   for nuclease activity? A single published negative would settle this row.
2. Does GO want a class for a sugar-nonspecific single-stranded nuclease? `GO:0004540`
   and `GO:0004536` force a substrate choice the enzymology of this class does not make.
3. Is the pollen-coat/orphan-gene framing the right prior for group 5 — i.e. should
   absence of an enzyme-family ancestry count against a reported catalytic activity in
   a lineage-restricted pollen protein?
