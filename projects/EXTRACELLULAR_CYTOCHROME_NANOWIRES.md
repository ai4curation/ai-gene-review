---
title: "Extracellular Cytochrome Nanowires"
maturity: IN_PROGRESS
tags: [BIOLOGY_DOMAIN, PIPELINE]
species: [GEOSL, SHEON]
genes: [omcS, omcE, omcZ]
# Symbols on this page that are not the gene the autolinker would reach for.
#   III   the oxidation state in Fe(III), not the BPM13 phage gene of that name.
#   SF1   a PANTHER subfamily designator (PTHR30333:SF1), not ARATH splicing factor 1.
#   MtrA  the Shewanella decaheme cytochrome, not METJA mtrA, a methanogenesis
#         methyltransferase subunit that happens to share the symbol.
#   NrfA  the nitrite reductases measured here are from G. sulfurreducens (Q747W1),
#         D. desulfuricans (1OAH), D. vulgaris (2J7A) and E. coli (3L1T). The only
#         NrfA review in the corpus is DESPS, a fifth organism, so a bare link would
#         send a reader to a protein this page never discusses.
autolink_exclude: [III, SF1, mtrA, nrfA]  # spelled as the gene directory, not as the prose
index_group: BACTERIA
manifest:
  artifacts:
    - href: https://claude.ai/artifact/J6iDADErEjrJXDAc3SwtJS
      title: Project brief
---

# Extracellular Cytochrome Nanowires

**Bottom line:** some bacteria and archaea respire on solid surfaces they cannot
bring inside — iron and manganese oxides, electrodes, and other cells — by
polymerising a multiheme c-type cytochrome into a filament micrometres long and
passing electrons along its stacked hemes. The filaments were taken for type IV
pili for nearly two decades until cryo-EM showed otherwise in 2019, and they are
now reported across both prokaryotic domains. **GO has no term for any of this**:
no cellular component for the filament, and no biological process for
extracellular electron transfer, direct interspecies electron transfer or
dissimilatory metal reduction. The whole field is annotated with three generic
terms. This project collects the reviews, proposes the missing terms, and records
why the sequence-based classification resources fail on this particular class.
Three *Geobacter sulfurreducens* filament cytochromes are reviewed so far; two of
them had **no GOA annotations at all** before review.

We did this because the class is defined by a property that sequence homology
does not capture. OmcE and OmcS share no detectable sequence or backbone
similarity yet build filaments with the same heme geometry, so the resources that
drive automated annotation either misplace these proteins or miss them entirely —
and the missing GO terms mean even a correct classification would have nothing to
assign.

## The ontology gap, stated precisely

Checked against GO via OLS on 2026-11-10:

| What the biology needs | What GO has |
|---|---|
| the filament, as a cellular component | nothing |
| extracellular electron transfer (process) | nothing |
| direct interspecies electron transfer (DIET) | nothing |
| dissimilatory metal reduction | nothing |

The nearest cellular-component terms are all wrong in a way that matters.
`GO:0009289` pilus and `GO:0009288` bacterial-type flagellum describe
pilin- and flagellin-based appendages, and mistaking cytochrome filaments for
pili is the exact error the structural work corrected; annotating to them would
re-introduce it. `GO:0070069` cytochrome complex is for membrane respiratory
complexes such as bc₁, not for a micrometre-long homopolymer of a single subunit.
The children of `GO:0030312` external encapsulating structure are cell wall,
outer membrane, glycocalyx, S-layer and extracellular matrix — none of them a
discrete conductive appendage.

So reviewers are left with `GO:0009055` electron transfer activity, `GO:0019645`
anaerobic electron transport chain and `GO:0009986` cell surface. All three are
true, none is informative, and that is what every gene review in this project has
had to use.

## What the class is

The defining feature is **heme packing, not sequence**. Baquero et al. 2023
solved two archaeal extracellular cytochrome nanowires (ECNs) and found:

[source: PMID:37290436 "The ECN protein subunits lack similarities in their folds; however, they share a common heme arrangement, suggesting an evolutionarily optimized heme packing for efficient electron transfer"]

Their closing clause is the inference this project disputes; the fold-versus-packing
observation ahead of it is not in dispute. The same paper reports homologs across
methane-oxidising Methanoperedenaceae, alkane-degrading Syntrophoarchaeales and
the giant extrachromosomal Borg elements, and closes on what that suggests:

[source: PMID:37290436 "may be a common and widespread mechanism for long-range electron transfer in both prokaryotic domains of life"]

Wang et al. reached the same conclusion from the bacterial side when they solved
OmcE: it and OmcS have no overall sequence or structural similarity, yet both polymerise into
filaments sharing one feature. The authors put it this way:

[source: PMID:35798889 "share a conserved haem packing arrangement in which haems are coordinated by histidines in adjacent subunits"]

They go on to propose a broad class of conductive bacterial appendages with conserved haem
packing rather than sequence homology.

That cross-subunit heme-histidine ligation — a heme in one subunit coordinated by
a histidine from the next — recurs in OmcS, OmcE and the archaeal filaments, and
the OmcE authors describe it as unique among c-type cytochrome structures solved
to date. It is the best candidate for a structural definition of the class.

### The invariant, measured

Both statements above are geometric claims about deposited coordinates, so they can
be measured rather than quoted. Reading the heme irons out of the deposited mmCIF
files and taking each one's distance to its nearest neighbour
([`heme_geometry.py`](EXTRACELLULAR_CYTOCHROME_NANOWIRES/heme_geometry.py),
[results](EXTRACELLULAR_CYTOCHROME_NANOWIRES/RESULTS.md)):

| PDB | Protein | Hemes / protomer | Median nearest-neighbour Fe–Fe |
|---|---|---:|---:|
| 7TFS | OmcE | 4 | 10.4 Å |
| 6NEF | OmcS | 6 | 9.3 Å |
| 7LQ5 | OmcZ | 8 | 9.2 Å |
| 8D9M | OmcZ, independent deposition | 8 | 9.4 Å |
| 8E5F | PcECN (`A3MW92`), archaeal | 4 | 10.4 Å |
| 8E5G | AvECN (`F2KMU8`), archaeal | 4 | 9.4 Å |
| 9YUQ | DsECN (`A0A0M4DKA8`), bundled | 4 | 8.7 Å |

Six proteins, four six and eight hemes, two domains of life, differing folds, and the
medians fall in a band about 1.7 Å wide. "No sequence or fold similarity" is how an earlier
revision put it and it was too strong: every one of the six carries InterPro `IPR036280`, a
multiheme cytochrome *homologous* superfamily, and Baquero et al. relate AvECN to the c552
family by profile-profile HMM search, concluding

[source: PMID:37290436 "that at least some ECNs have evolved from non-filamentous multi-heme cytochrome proteins"]

What the structural searches failed to find is a structural homolog; common ancestry is not
excluded and is in part asserted. The two independent OmcZ
depositions agree to 0.2 Å, which is the control showing the spread between proteins is
not deposition noise. The two archaeal filaments were measured after the bacterial band
was fixed and land inside it, so they are an out-of-sample confirmation rather than part
of the fit. Fe–Fe is a proxy for the edge-to-edge distances the papers quote, which are
smaller.

**The band is real but it is not diagnostic.** Measured against non-filament multiheme
cytochromes, three independent NrfA nitrite reductases give 9.7 Å — inside this band.
That rules the spacing out as a classifier; the autoclassification section below
treats it in full, as does
[RESULTS.md](EXTRACELLULAR_CYTOCHROME_NANOWIRES/RESULTS.md).

## The three *Geobacter sulfurreducens* filaments

| | hemes | structure | established role | GOA before review |
|---|---|---|---|---|
| OmcS (`UniProtKB:Q74A86`) | 6 | PDB 6EF8, 6NEF | Fe(III) oxide reduction; essential for DIET | 10 rows |
| OmcE (`UniProtKB:Q74FJ0`) | 4 | PDB 7TFS | Fe(III) oxide reduction only | **none** |
| OmcZ (`UniProtKB:Q74BG5`) | 8 | PDB 7LQ5, 8D9M | high-current-density anode biofilms | **none** |

Their deletion phenotypes barely overlap, which is the most useful curation fact
about them: OmcZ owns the electrode and is dispensable for Fe(III) oxide; OmcE is
confined to insoluble iron and is dispensable on anodes; OmcS covers both iron and
interspecies transfer. Why one organism maintains three unrelated polymerising
cytochromes with such different specificities is open.

Reviews: [omcS](https://github.com/ai4curation/ai-gene-review/blob/main/genes/GEOSL/omcS/omcS-ai-review.yaml) ·
[omcE](https://github.com/ai4curation/ai-gene-review/blob/main/genes/GEOSL/omcE/omcE-ai-review.yaml) ·
[omcZ](https://github.com/ai4curation/ai-gene-review/blob/main/genes/GEOSL/omcZ/omcZ-ai-review.yaml)

## Why the classification resources fail here

This is the part with consequences beyond these three genes. Checked 2026-11-09/10:

Names in this table are transcribed rather than quoted from prose, and they come from three places: each gene's `-uniprot.txt`, `interpro/panther/panther.obo` for the PANTHER family and subfamily names, and `interpro/panther/PTHR35038/PTHR35038-metadata.yaml` for that family's InterPro name. An elision inside one, such as OmcS's subfamily name, is marked with an ellipsis. The CDD cell is the exception and is not a transcription: CDD's own name for `cd21555` is `OmcS-like`, and the longer description is this project's, written in `rules/curated/CR-0007.yaml`.

| | PANTHER | InterPro family | CDD | TCDB |
|---|---|---|---|---|
| OmcS | `PTHR30333:SF1` "…NAPC" — wrong | `IPR051174`, the same PANTHER family | **`cd21555`**, CDD name `OmcS-like` (our description in `CR-0007`) | **`5.B.3.1.1`** G-NET |
| OmcE | `PTHR35038` : `SF6` "SURFACE LOCALIZED DECAHEME CYTOCHROME C LIPOPROTEIN" — the subfamily name is wrong on heme count and lipid anchor; on the family itself see below | `IPR010177`, a paired-CXXCH domain, not a family | none | none |
| OmcZ | none | Ig-like and multiheme superfamily, both on the C-terminus that maturation cleaves off | none | none |
| PcECN (`A3MW92`) | none | `IPR036280` superfamily only | none | none |
| AvECN (`F2KMU8`) | **`PTHR35038`** — the same family as OmcE | `IPR036280` superfamily only | none | none |

Only CDD and TCDB get any of it right, and only for OmcS. Both are hand-curated
rather than HMM-derived, which is the pattern to notice: the discriminating
feature is not in the sequence, so a curator who looked at the structure
succeeded where an automated family assignment did not.

Two pieces of work follow from this:

- **[PTHR30333 family review](https://github.com/ai4curation/ai-gene-review/blob/main/interpro/panther/PTHR30333/PTHR30333-review.yaml)**
  records the family as HETEROGENEOUS. Its core is the NapC/NirT/NrfH inner-membrane
  quinol dehydrogenases, which all carry the NapC/NirT N-terminal domain
  (`PF03264` / `IPR005126`); OmcS matches neither and has no transmembrane anchor.
  The split crosses subfamily boundaries, since OmcS sits in SF1 beside NapC itself,
  so quinol-dehydrogenase activity is scoped `RESIDUE_DETERMINED` against a curated
  residue site rather than granted by membership. Both PAINT IBD rows at
  `PTN001251186` are nonetheless assessed SOUND: only generic terms were placed
  there, and that restraint is what keeps them safe for OmcS.
- **[CR-0007](https://github.com/ai4curation/ai-gene-review/blob/main/rules/curated/CR-0007.yaml)**
  assigns heme binding and electron transfer activity on `cd21555`. The model is
  unintegrated in InterPro and CDD carries no GO of its own, so it reaches GOA by no
  route at all: 52 of its 56 members lack a heme binding annotation despite every one
  being a c-type cytochrome. See [NCBIFam](NCBIFam.md) for the measurement and for why
  a blanket authored `cdd2go` is not worth building.

`PTHR35038`, OmcE's family, is still not reviewed, and a correction belongs here. An
earlier revision of this page called it "wrong on heme count, lipid anchor and family",
and the first two hold — its `SF6` holds OmcE alongside MtrA and a hydroxylamine
oxidoreductase, and its single PAINT node carries only `GO:0016491` oxidoreductase
activity, seeded by NrfB. The third does not. The string UniProt's `DR PANTHER` line
reproduces
[source: file:ARCVS/Arcve_0081/Arcve_0081-uniprot.txt "DISSIMILATORY SULFITE REDUCTASE SIRA"]
is a poor and in one case hazardous label — *A. veneficus* respires sulfite, so a reader could mistake the family name for a
functional assignment that matches the organism — but **InterPro's own name for the same
family is
[source: file:interpro/panther/PTHR35038/PTHR35038-metadata.yaml "Multiheme Cytochrome Electron Transporters"]**
(`interpro/panther/PTHR35038/PTHR35038-metadata.yaml`), which describes it accurately. So
the grouping is not what is wrong; a stale name on one cross-reference is.

That matters more than a naming quibble, because **`PTHR35038` now holds both four-heme ECN
subunits that have a family at all**: Geobacter OmcE and the archaeal AvECN. If the grouping
is sound, it is the only family-level classification found anywhere in this project that
spans ECN subunits across both prokaryotic domains — against OmcS, misplaced in a NapC-like
subfamily, and OmcZ and PcECN, which have no family. That makes reviewing `PTHR35038` the
most informative family review left, and it is the one place where a resource may have got
this class partly right. PANTHER family names are frequently dominated by one member, so the
names alone are not evidence against the placement.

## Could this be autoclassified, and would AlphaFold help?

Worth setting out, because the obvious answers are both wrong in the same way.

**A sequence HMM cannot see it**, which is the whole problem above. **Foldseek cannot
either**, and for the same reason: it matches backbone fold, and the fold is precisely
what the papers say is *not* conserved. A structural search inherits the HMM's blind
spot rather than fixing it.

**Plain AlphaFold does not solve it on its own.** AFDB models are apo monomers. They
give you the backbone — the part that varies — and no hemes at all. Worse, the
published signature of the class is *inter*-subunit: a heme ligated by a histidine from
the neighbouring subunit. A monomer model cannot show that by construction.

**There is a route, but not the one this page first proposed.** The hemes are
covalently attached at CXXCH motifs, which are in the sequence and findable by regex. A
predicted monomer places those cysteines and the axial histidines in three dimensions,
and a heme iron sits in a near-fixed position relative to its own CXXCH plus its distal
ligand. So pseudo-iron positions can be placed on an apo model without predicting the
ligand at all, and the resulting distance matrix examined. In the terms of
[STRUCTURE_FUNCTION](STRUCTURE_FUNCTION.md) this is a Level 2 local-motif search, but
keyed on a **cofactor geometry** rather than a catalytic site, which is why M-CSA /
EnzyMM and PARSE do not cover it off the shelf.

**What the distance matrix must not be asked is whether the spacing is ~9–10 Å.** That
was the proposal here, and measuring the out-of-class controls refuted it
([RESULTS.md](EXTRACELLULAR_CYTOCHROME_NANOWIRES/RESULTS.md)). The cytochrome c3
look-alikes the literature offers do separate — 11.4–11.7 Å, above the band — but the
pentaheme nitrite reductases do not: NrfA measures **9.7 Å in three independent
structures from three organisms**, between OmcS's 9.3 and OmcE's 10.4. NrfA is exactly
what the sequence screen yields as its hardest false positive, so a spacing filter
would add nothing precisely where precision is needed.

**The feature that does separate them is continuity through the subunit interface**, and
the papers named it all along:

[source: PMID:35798889 "coordinated by histidines in adjacent subunits"]

Measured as the closest inter-subunit Fe–Fe over the intra-subunit spacing, all three
multi-subunit filament depositions sit at **1.00×**: the chain does not notice the
interface. Every non-filament is ≥1.10×, and not one chain of any of them is continuous
at the 1.05× factor — including the NrfHA complex, where electrons genuinely do cross a
subunit interface during catalysis and the junction is still 10% longer than the spacing
either side of it. That is the difference between a relay with a junction and a wire.

The chain-level topology makes it plainer still. In the 7-subunit OmcS filament the
chains in heme contact form a single unbranched run — contacts per chain 2, 2, 2, 2, 2,
1, 1, which is a wire with two ends and nothing else; the 3-subunit OmcZ gives 2, 1, 1.
The 18-chain NrfHA complex gives **zero** chain pairs in contact. The third filament,
the bundled antiparallel *Desulfuromonas* ECN (`9YUQ`), reaches 1.00× on its minimum but
only 4 of 16 chains individually, because most of the bundle is laterally packed at
11.3–12.3 Å rather than in axial register; that count is threshold-sensitive (2/16 to
6/16 across factors of 1.03–1.07) and is reported as indicative, while the minimum is
the statistic that separates. One tempting generalisation was tried and discarded:
asking whether the hemes form a single connected component under a fixed distance cutoff
fails in both directions, since NrfA's dimer links into one component at 14 Å while the
real `9YUQ` filament fragments into three.

Caveats, stated plainly, and one of them is now much heavier. The method is still
untested. The proteins are loop-rich and partly disordered, so predicted confidence may
be poor exactly where it matters. And the discriminating feature is a property of the
**polymer, not the subunit** — which is the same wall the AFDB paragraph above hits, now
reached from the other side: it is not merely that a monomer model happens to omit the
inter-subunit contact, it is that the only feature known to separate this class from its
look-alikes lives in that contact. Until polymer prediction is good enough, the honest
position is that the sequence screen is a candidate generator with no automated second
stage, and the second stage is the cryo-EM work the papers did by hand. The continuity
threshold rests on three filaments against five non-filaments, which is a small test
set; `9YUQ` was added after the threshold was set and did not move it, and that is the
only out-of-sample test it has had, so it remains provisional.

### The cheap baseline, run

Before building anything structural, the alternative had to be eliminated: a
pure-sequence filter of **at least four covalent heme motifs, a signal peptide, and no
transmembrane segment** catches all three characterised subunits, and if it were
specific enough on its own the structural work would be unnecessary. So it was run
([`filament_baseline.py`](EXTRACELLULAR_CYTOCHROME_NANOWIRES/filament_baseline.py),
[results](EXTRACELLULAR_CYTOCHROME_NANOWIRES/BASELINE.md)), over the whole
*G. sulfurreducens* proteome:

| | ≥4 motifs | 4–8 motifs |
|---|---:|---:|
| of 3,402 proteins, with that many heme motifs | 63 | 36 |
| … and a signal peptide | 55 | 29 |
| … and no transmembrane segment | **52** | **27** |

**Recall is perfect**: OmcS, OmcE, OmcZ and OmcT all pass, and the inner-membrane
cytochromes that must not be caught — ImcH (`Q747K6`) and CbcL (`Q74GH2`) — are both
excluded by the transmembrane clause. The periplasmic nitrite reductase NrfA (`Q747W1`)
is not: four motifs, a signal peptide and no TM segment carry it through this stage. **Precision is not**: 52 candidates against three characterised
subunits. The upper bound is worth having and is not arbitrary, since the known
subunits carry 4, 6, 6 and 8 motifs while the false positives run to 34, 27 and 26 —
they are the large outer-membrane polyheme cytochromes. Capping at eight nearly halves
the set with no loss of recall.

Of the remaining 27, four are CDD `cd21555` members — though two of those are OmcS and
OmcT, already known positives, so only two are genuinely plausible extras. The rest are
not: the set still holds three nitrite reductases, NrfA among them.

That settles the question the experiment was for. The filter is a good **candidate
generator** — 3,402 down to 27, a 126-fold cut with nothing lost — and not a
classifier, because nothing in the sequence separates a pentaheme nitrite reductase
from a filament subunit. What separates them is where the hemes end up. The structural
half is worth building.

**Two further sequence rules buy precision for free.** Inspecting the 27 survivors
gave a mechanistic rule, *not a lipoprotein* (a lipid-anchored protein is tethered,
not a free polymer subunit), and a classification rule, *no named InterPro family*
(the characterised subunits carry only superfamilies and structural domains, while
the false positives are already classified as Cytochrome c552, Octaheme c-type
cytochrome and the like). An objection recorded here against that second rule has been
**withdrawn**: it held that the paper derives AvECN from the *c552 family* the rule excludes, so
the screen discards a family a true positive descends from. Those are two families sharing a
trivial name. The screen removes `IPR003321` Cytochrome c552 (`PF02335`), the NrfA catalytic
family carried by our own nitrite-reductase control; the paper's c552 is the *T. tepidum*
reaction-centre cytochrome, whose N-terminal domain is Pfam-13435, which InterPro resolves as
Cytochrome c554 and c-prime under `IPR023155` (read from Pfam, not cached here).
`BASELINE.md` records the lookup and its date.

A weaker form of the objection does survive, and it is not the same point from the other side: the
paper's conclusion is that at least some nanowires evolved from non-filamentous multiheme
cytochromes, and the *T. tepidum* c552 it points to is itself a classified family, whatever entry
it carries. So the rule discards classified multiheme cytochromes while a true positive is argued
to descend from a classified multiheme cytochrome lineage. That tension is real. What was false was never that the
screen removes `IPR003321` — it does, as above — but the identification of `IPR003321` as the
family AvECN descends from. The rule's
other weakness is that it keeps a protein because InterPro has not named it. That
is the same annotation-coverage dependence as the transmembrane clause in
[BASELINE.md](EXTRACELLULAR_CYTOCHROME_NANOWIRES/BASELINE.md), and it is the clearest reason to
keep calling this the weakest of the two rules. Fitting two rules to four positives is an obvious way to
fool yourself, so they were tested on two Geobacteraceae not used to derive them:

| Proteome | base 4–8 | refined | known members kept |
|---|---:|---:|---|
| *G. sulfurreducens* (tuned on) | 27 | **17** | 4 / 4 |
| *C. bemidjiense* (held out) | 24 | **12** | 4 / 5 |
| *G. daltonii* (held out) | 19 | **14** | 2 / 2 |

Precision improves by about a third at no cost in recall: every known member that
entered the refinement came out of it. The one miss belongs to the *base* filter —
*C. bemidjiense* `B5EHF0` (omcS-3) has no signal-peptide annotation in UniProt at all,
so the screen never sees it, even though its InterPro profile is exactly the positive
one.

**That pointed at running SignalP, and measuring first made it unnecessary.** Simply
dropping the signal-peptide requirement costs about 25% more candidates (17→21, 12→16,
14→17) and buys complete recall, 11/11 known members instead of 10/11. It also
excludes none of the known negatives: ImcH and CbcL are caught by their transmembrane
segments and NrfA by the named-family rule, each attribution checked by removing one
clause at a time rather than asserted. The clause was
costing a real positive while contributing nothing against the negatives it appeared
to be catching, so the recommended setting is `--no-require-signal` and no
signal-peptide predictor is needed.

### Tested on the archaea, where it broke

Everything above comes from one bacterial family. Baquero et al. 2023 (PMID:37290436)
solved two archaeal ECNs by cryo-EM and, unusually, **named every protein they
considered in each proteome and why they rejected it** — the only published negative
reasoning for this class, and so the sharpest available test.

It began by validating the tool: the paper's CXXCH counts for the four *P. calidifontis*
multiheme proteins are 4, 3, 8, 8, and the script reproduced them exactly, as it does
the paper's proteome-wide screen size (4 = 4). It now returns 4, 4, 8, 8 by design: the
`CXCH` finding below showed the paper's 3 counts canonical motifs where the structure shows a
shorter one, so the counter departs from the paper exactly where the record documents a motif
the paper did not count. That validation then **caught a bug** —
`A3MW92` came out at 4 motifs against the paper's 3, because a long-linker match was
being counted on a histidine already used by a shorter motif. Measured consequences, not
assumed: 20 of 3,402 *G. sulfurreducens* proteins mis-counted, no known positive or
negative affected, no final candidate count changed, four numbers in the tables above
moved by one and are corrected. A second bug surfaced the same way — a number that would
not repeat. The InterPro lookup behind the named-family rule swallowed its errors, so a
transient network failure silently made the filter *more permissive*; it now caches,
retries and fails loudly.

Then the real result. **A floor of four hemes lost the PcECN entirely.** `A3MW92` binds
four hemes through only three *canonical* CXXCH motifs. The stated cause was that motif count
must underestimate heme count in a filament, and that was wrong: its heme 3 is attached
by a `CXCH` at 113–116, one residue shorter than canonical and fully in the sequence, with
only its other axial ligand coming from the neighbouring subunit, which the motif reading takes
to be the distal one. The hole was in the
counter's pattern vocabulary, which covered everything longer than canonical and nothing
shorter. With `CXCH` added a floor of 4 finds it; the floor stays at 3 as the safe setting.
At `--min-hemes 4` and the old pattern set the screen returned **nothing at all** from a proteome
that demonstrably contains an ECN. At `--min-hemes 3` it returns **one candidate, and it
is the PcECN**. The floor is now 3, which costs about 20% more candidates elsewhere and
loses no recall anywhere:

| Proteome | proteins | candidates | reduction | known kept |
|---|---:|---:|---:|---|
| *G. sulfurreducens* PCA | 3,402 | 25 | 136× | 4 / 4 |
| *C. bemidjiense* Bem | 4,042 | 19 | 213× | 5 / 5 |
| *G. daltonii* FRC-32 | 3,798 | 25 | 152× | 2 / 2 |
| *P. calidifontis* VA1 | 2,151 | **1** | **2151×** | 1 / 1 |
| *A. veneficus* SNP6 | 2,065 | 7 | 295× | 1 / 1 |
| *D. soudanensis* WTL | 3,469 | 7 | 496× | 1 / 1 |

These candidate counts are a reading taken on 2026-12-30, not constants: the named-family stage
queries InterPro live, and the three bacterial counts moved by one in the six weeks before that
date. `BASELINE.md` records the drift and how it was isolated to that stage.

**14 / 14 recall across two domains of life.** Both rules derived from four bacterial
positives survive an archaeal test they were never tuned on: all seven proteins the paper
considered carry only `IPR036280`, a homologous superfamily, and no named family, so the
family rule keeps every one; the transmembrane clause carries *P. calidifontis* by itself.
Counting only **solved** filaments — OmcE, OmcS, OmcZ, PcECN, AvECN and DsECN — recall is
6 / 6; the other eight positives are OmcS's unsolved paralog OmcT and seven cd21555 model
members, so they test propagation rather than truth. The *D. soudanensis* row was added
after a third solved filament turned up during the geometry work, with no rule or
threshold touched for it.

**And the paper supplies the argument for the structural stage.** In *A. veneficus*,
`F2KMU7` and `F2KPF5` pass this filter and sit among its seven candidates; the authors
excluded them only after building them into the cryo-EM map, on a helix-rich region and a
too-short loop. In *P. calidifontis*, `A3MW89` — the only protein in that proteome with
four CXXCH motifs, and so the obvious sequence-level answer — was excluded because its
AlphaFold fold does not match the map. Nothing in the sequence separates any of them from
the real subunit. An independent group needed cryo-EM to make precisely the
discrimination this project proposes to make computationally, which is the strongest
evidence yet that the structural half is the half that matters — and, read together with
the out-of-class geometry result, the clearest sign of how hard that half is: the
discriminating feature lives in the subunit interface, which is the part a monomer model
does not have.

## Proposed GO terms

The primary deliverable. One term is already proposed in two gene reviews; this page
is its single narrative home.

**`extracellular cytochrome filament`** (cellular component), proposed parent
`GO:0099080` supramolecular complex, `part_of` `GO:0005576` extracellular region.
A helical, non-membrane-bounded protein polymer outside the cell, built from
repeating subunits of a secreted multiheme c-type cytochrome, whose hemes stack
along the filament axis so that electrons can travel its length between the cell
and extracellular acceptors or donors.

On the name: the field's own term is **extracellular cytochrome nanowire (ECN)**,
used by Baquero et al. and by the ANME structural work. "Nanowire" is a metaphor and
is contested when it is taken to assert metallic-like conductivity — one 2024
perspective is titled "To be or not to be a cytochrome: electrical characterizations
are inconsistent with Geobacter cytochrome 'nanowires'" (PMID:38633696). The
descriptive label therefore seems the safer primary, with *extracellular cytochrome
nanowire* and *ECN* as exact synonyms so the term is findable under the name the
literature uses. This is a judgement worth a curator's opinion before submission.

Three further gaps are recorded but not yet drafted as terms, because each needs
thought about scope:

- **extracellular electron transfer** — the process the whole field is about.
- **direct interspecies electron transfer** — resists the usual single-organism
  framing of a biological process, since it is a property of a two-cell electrical
  connection.
- **dissimilatory metal reduction** — distinct from assimilatory iron uptake, which
  GO does cover.

## The conductivity dispute, recorded not adjudicated

How fast electrons move along these filaments, and by what physics, is contested.
Measurements of about 30 S/cm for OmcZ filaments (PMID:32807967) are disputed by
structure-based calculations predicting far smaller redox currents (PMID:37552847)
and by an argument that the electrical characterisations are artefactual
(PMID:38633696). A separate long-running thread holds that the conductive filaments
are PilA-based e-pili rather than cytochromes at all.

None of the annotations in this project depends on resolving any of that. That these
proteins carry electrons is not disputed — they have four to eight redox-active
hemes, deliver electrons to acceptors in vitro, and have clean genetic phenotypes.
The molecular-function annotations stay at `GO:0009055` and make no claim about
conduction mechanism, which is one practical reason to prefer the term *filament*
over *nanowire*.

## The two archaeal filaments, now curated

Both solved archaeal ECN subunits had no gene review until 2026-12-28, which was the
clearest gap on this page: two published structures, two empty GOA files, nothing curated.

| | review | GOA before | added |
|---|---|---|---|
| PcECN | PYRCJ/Pcal_1490 (`A3MW92`, PDB 8E5F) | empty | `GO:0020037` IDA, `GO:0051258` IDA |
| AvECN | ARCVS/Arcve_0081 (`F2KMU8`, PDB 8E5G) | empty | `GO:0020037` IDA, `GO:0051258` IDA |

**Neither review proposes `GO:0009055` electron transfer activity, and that is the point of
curating them.** The Geobacter members all carry it — OmcZ by IDA from a direct measurement,
OmcS by an accepted IBA, OmcE by `IC` resting on a heme-chain structure *plus* a genetic
phenotype that only makes sense if electrons move. For the archaeal pair there is neither a
measurement nor a phenotype, and the discovering authors say so themselves:

[source: PMID:37290436 "have not been able to directly measure the conductivity of the PcECN and AvECN"]

The inference that would have filled the gap — read the activity off the heme packing — is
the one this project has measured and rejected. The same nearest-neighbour spacing occurs in
pentaheme nitrite reductases, which are not wires. The authors report the same observation:

[source: PMID:37290436 "Similar four-heme arrays can also be identified in multi-heme enzymes, implying that this arrangement is an optimal path for efficient electron transfer"]

That observation is the authors' own and it does cut against the arrangement being
wire-specific, which is why it belongs here. What they infer from it is a different question
from ours: they read the recurrence as showing the arrangement is an efficient path, where
this project asks what the arrangement can distinguish.

Where the two genuinely part is one step earlier, and the authors are explicit about it:

[source: PMID:37290436 "given the quaternary structure of the ECNs and the highly conserved heme packing, it is very likely that the two archaeal ECNs function in long-distance electron transfer"]

That is reading activity off packing, which is the inference this project has measured and
rejects. The geometry places these proteins in the class structurally while establishing
nothing about their activity — this project's conclusion, not theirs — and both
reviews record the conductivity as a `knowledge_gaps` entry with a suggested experiment
instead. Neither proposes a cellular-component row either: the Sec
signal peptide shows export, but nothing separates a surface-anchored appendage from a
released filament, and the Geobacter reviews could use `GO:0009986` only because shearing
intact cells recovered the protein.

## What the cryo-EM exclusions do and do not license

Baquero et al. named every protein they considered in each proteome and why they rejected it,
which is the only published negative reasoning for this class. Those rejections are now a
structured record rather than a Python literal:
[`structural_exclusions.yaml`](EXTRACELLULAR_CYTOCHROME_NANOWIRES/structural_exclusions.yaml).

| protein | motifs | passes the sequence screen? | rejected because |
|---|---:|---|---|
| `A3MW89` *P. calidifontis* | 4 | no — but only on its TM segment | AlphaFold fold does not match the map |
| `F2KMU7` *A. veneficus* | 5 | **yes** | helix-rich region 120–150 unexplained |
| `F2KPF5` *A. veneficus* | 4 | **yes** | loop 131–151 too short for the density |

`A3MW89` deserves emphasis: at the sequence level it was the **best** candidate in its
proteome, the only protein there with four canonical CXXCH motifs where the map shows four
hemes — and the real subunit has three. It is excluded from the screen by a transmembrane
segment, which is luck rather than discrimination. The two *A. veneficus* near-misses are not
excluded at all; one of them is the real subunit's genomic neighbour.

**These are not GO NOT annotations, and the file says why.** Each is positive evidence that a
named protein is not the subunit of the filament that was solved, which is close to but not
the same as a negated annotation. Two things block it. There is no term to negate —
`extracellular cytochrome filament` is proposed below and does not exist in GO, and a NOT row
cannot be made against a term that has not been created. And the evidence supports a narrower
claim than a NOT row would state: what was shown is that the protein is not the subunit of
*this* filament from cells grown in *these* conditions, where a NOT row asserts the gene
product lacks the function. Neither organism was tested under a second growth regime. If the
component term is created, `A3MW89` is the entry whose rejection would carry a negated row;
the other two rest on a single local feature each, one of them a 21-residue loop against a
29-residue one.

Across this corpus there are 598 NOT rows in 391 gene reviews and every one came from GOA;
this project has authored none, and would not start with the weaker two.

## Open tasks

- Review `PTHR35038` and `PTHR30333` follow-up on OmcT. `PTHR35038` is now the most
  informative of the two: it holds both AvECN and OmcE, so it may be the one family-level
  grouping that spans this class across domains, and the question is whether the placement
  is sound and only the names are stale.
- Review the archaeal OmcZ-type cytochromes from the ANME work. Its structure is cited in
  that paper as PDB accession `10RP`, which does not resolve at RCSB and appears unreleased,
  so this is blocked on the deposition rather than on curation.
- Curate `A0A0M4DKA8` (*Desulfuromonas soudanensis*, PDB 9YUQ), the sixth solved subunit.
  Its proteome and its geometry are already measured; the gene review is not written.
- Build the extracellular electron transfer module. Modules model reusable
  mechanisms, and this one — secretion through the PilA-N/PilA-C filament,
  proteolytic maturation, polymerisation, conduction to an acceptor — is a good fit.
  There is currently no EET module in `modules/`.
- Draft the three process terms above and submit the component term.
- Decide whether a structural condition type belongs in `rules/curated`. No rule can
  currently fire on OmcE or OmcZ, because neither has a usable sequence signature and,
  if the class really is defined by heme packing, neither may ever get one. The family
  review schema already understands structure (`site_source: STRUCTURE`, residue sites
  with contact atoms and PDB entries), so the machinery exists one level up. Related:
  [STRUCTURE_FUNCTION](STRUCTURE_FUNCTION.md), which argues that fold and site geometry
  persist where sequence HMMs fail and found it added nothing for lanmodulin; this
  class is the counter-case.

## Key references

| Reference | What it establishes |
|---|---|
| PMID:30951668 | OmcS filament structure; the conductive appendages are cytochrome polymers, not pili |
| PMID:35798889 | OmcE filament; no sequence or fold similarity to OmcS, same heme packing |
| PMID:36732469 | OmcZ structure; OzpA-controlled assembly; homologs in bacteria and archaea |
| PMID:36062910 | Independent OmcZ structure; cytochrome polymers arose more than once |
| PMID:37290436 | Two archaeal ECNs; the class spans both prokaryotic domains |
| DOI:10.1038/s41467-026-78976-x | Archaeal OmcZ-type nanowire at 3.3 Å from electrode-grown ANME; six phylogenetic groups |
| PMID:16332857 | Founding genetics for omcS and omcE |
| PMID:19461962 | Founding genetics for omcZ; omcE dispensable on anodes |
| PMID:34471289 | Export of OmcS and OmcZ requires the PilA-N/PilA-C filament |
