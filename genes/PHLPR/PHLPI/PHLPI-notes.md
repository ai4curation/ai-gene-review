# Phl p 1 (PHLPI, P43213) — timothy grass pollen group-1 allergen / β-expansin

Review notes. ALLERGENS project (`projects/ALLERGENS.md`), continuing the
UniProt KW-0020 worklist into the grass pollens.

## Provenance of this file

No provider deep research is available for this gene: `just deep-research PHLPR PHLPI
--provider perplexity` failed in this environment ("Provider 'perplexity' not available.
Available: claude_code"), so no `-deep-research-*.md` file was written. The literature
below was searched by hand through PubMed (E-utilities), as was done for
`genes/ALTAL/ALTA1` in the same project. Publications are cached in `publications/`;
all are abstract-only except PMID:16984999.

## What the protein is

- 263-residue precursor, 23-residue signal peptide, mature chain 24-263, one N-glycan
  (Asn-32), three disulfides; the entry is Swiss-Prot reviewed with protein-level
  evidence [file:PHLPR/PHLPI/PHLPI-uniprot.txt].
- Two-domain architecture, which is the expansin architecture: an N-terminal
  double-psi beta-barrel "expansin-like EG45" domain (FT DOMAIN 61..167, PROSITE
  PS50842) and a C-terminal Ig-like "expansin-like CBD" domain (FT DOMAIN 181..262,
  PROSITE PS50843). UniProt places it in the expansin family, expansin B subfamily
  [source: file:PHLPR/PHLPI/PHLPI-uniprot.txt "SIMILARITY: Belongs to the expansin family. Expansin B subfamily."]. PANTHER: PTHR31692, subfamily SF21.
- Cloned as the major timothy allergen in 1994 [source: PMID:7930302 "We isolated and sequenced a timothy grass pollen cDNA coding for the major allergen Phl p I."], with IgE binding
  in 87% of grass-pollen-allergic patients for the recombinant fusion protein
  [source: PMID:7930302 "A recombinant Phl p I-beta-galactosidase fusion protein, which bound to IgE in 87% of patients with grass pollen allergy, was produced in Escherichia coli."].
  Group-1 grass allergens as a class are bound by IgE in >95% of grass-pollen-allergic
  patients [source: PMID:10429184 "These grass group I allergens, to which more than 95% of patients allergic to grass pollen possess IgE antibodies, are highly immunologically crossreactive glycoproteins exclusively expressed in pollen of all grasses."].
- The C-terminal 40% is a stable, independently folded, major IgE-reactive domain
  [source: PMID:15634345 "Domain elucidation by limited proteolysis and mass spectrometry of the purified recombinant glycoprotein indicates that the C-terminal 40% of Phl p 1, a major IgE-reactive segment, represents a stable domain."], and shares 43% identity with the
  group-2/3 grass allergens — i.e. group 2/3 allergens are free-standing copies of this
  expansin CBD domain.

## What it does: β-expansin, non-enzymatic wall loosening

The function was established for the group-1 class in 1997 and for the timothy protein
itself in 2001.

- Group-1 allergens are expansin-related wall-loosening agents; maize pollen extract has
  potent expansin-like activity selective for grass walls, attributable at least partly
  to the maize group-1 allergens [source: PMID:9177257 "Group I allergens are the major allergens of grass pollen, but their biological function is unknown. These proteins are shown here to be structurally related to expansins, which are able to induce extension (creep) of plant cell walls."].
- **Native, purified Phl p 1 itself has wall-loosening activity.** Li & Cosgrove assayed
  native Phl p 1, Lol p 1 and Zea m 1 side by side: "The proteins had substantial wall
  loosening activity, but no detectable proteolytic activity"
  [source: PMID:11488915 "First, we evaluated three purified native group I allergens from timothy grass, ryegrass and maize (Phl p 1, Lol p 1, Zea m 1) using five proteinase assays with a variety of substrates. The proteins had substantial wall loosening activity, but no detectable proteolytic activity."]. This is direct evidence on *this* gene product for
  GO:0009828, which GOA currently carries only as an ISS from maize EXPB9 (Q07154).
- Mechanism, from the maize orthologue EXPB1/Zea m 1: domain 1 is GH45-like but has lost
  the catalytic base, the protein binds wall xylans, and hydrolytic assays are negative
  [source: PMID:16984999 "However, EXPB1 lacks a second aspartate that serves as the catalytic base required for hydrolytic activity in GH45 enzymes."] [source: PMID:16984999 "EXPB1 binds to maize cell walls, most strongly to xylans, causing swelling of the cell wall. Tests for hydrolytic activity by EXPB1 with various wall polysaccharides proved negative."].
  β-Expansin treatment of maize silk walls solubilises matrix polysaccharides, dominated
  by glucuronoarabinoxylan, in a process that is not enzymatic
  [source: PMID:21749508 "Several tests for lytic activities by β-expansin were negative and polysaccharide solubilization had weak temperature dependence, which indicated a non-enzymatic process."].
- The grass-pollen β-expansin branch (EXPB-I) arose within the Poales and its
  substrate-contact surface is fast-evolving [source: PMID:25353668 "Accelerated evolution in this branch has remodeled the protein surface in contact with the substrate, potentially for binding highly substituted arabinoxylan."]. Note "potentially": the target polysaccharide
  of the timothy protein has never been measured.

### A refuted claim worth recording

Grobe et al. reported that recombinant and native Phl p 1 are papain-related cysteine
proteinases and proposed proteolysis as the wall-loosening mechanism
[source: PMID:10429184 "The recombinant allergen exhibited proteolytic activity when assayed with various test systems and substrates, which was also subsequently demonstrated with the natural protein, nPhl p 1."], and followed it with a cathepsin-B-relatedness argument
including a His104 mutagenesis result [PMID:11985585]. Li & Cosgrove refuted it directly
on purified native Phl p 1 with five proteinase assays, showed that proteinases do not
induce wall extension, and showed that proteinase inhibitors block neither activity
(PMID:11488915, quoted above). The non-enzymatic mechanism was then independently
supported structurally and biochemically in the maize orthologue (PMID:16984999,
PMID:21749508). No peptidase GO term is annotated to P43213, so there is nothing to
remove — but the 1999/2002 papers are flagged `DISPUTED` in `reference_review` so a future
curator does not annotate `cysteine-type peptidase activity` from them.

## Where it sits in the pollen grain: the intine

The one protein-specific, species-specific localisation of Phl p 1 in its native tissue is
an immunogold study on anhydrously fixed timothy pollen: Behrendt et al. imaged the two
major allergens by field emission scanning electron microscopy after immunogold silver
staining and reconstructed them in three dimensions
[source: PMID:10224462 "Localization of major allergens Phl p 5 and Phl p 1 was visualized by field emission scanning electron microscopy after anhydrous fixation and immunogold silver staining in a three-dimensional reconstruction"],
and the two allergens came out in different compartments of the same grains
[source: PMID:10224462 "Phl p 5 was found in the cytoplasm and on the exine, Phl p 1 in the intine"].
The intine is the inner, pectocellulosic layer of the pollen grain wall, and the internal
contrast — Phl p 5 cytoplasmic and on the exine in the same experiment — argues against a
staining artefact. It also fits the biology: a wall-loosening agent held in the grain's own
inner wall layer, released on hydration onto the stigma.

This review therefore adds `GO:0043678 intine` as a `NEW` IDA row (`located_in`) **beside**
the `GO:0005576 extracellular region` row rather than substituting for it: the two describe
different pools of the protein, and the pool that performs the core function is the one
released from the grain. Because it rests on a single study, intine is proposed rather than
asserted, and is not listed in `core_functions.locations`.

What the paper does **not** settle is how much Phl p 1 is mobilised. Its release
measurements are for Phl p 5 — total protein in the supernatant plus Phl p 5 by ELISA
[source: PMID:10224462 "Besides total protein measurements in the supernatant, major allergens were determined by immunoblot, Phl p 5 was quantitated by ELISA"]
— so the quantitative release of Phl p 1 specifically remains open (knowledge gap 3).

## Annotations under review (2 rows)

| Term | Evidence | Source | Verdict |
|---|---|---|---|
| GO:0005576 extracellular region | IEA | GO_REF:0000120, InterPro IPR005795/IPR007118 + SubCell SL-0243 | ACCEPT |
| GO:0009828 plant-type cell wall loosening | ISS | GO_REF:0000024, from UniProtKB:Q07154 (maize EXPB9) | ACCEPT |

The ISS donor is sound: Q07154 (EXPB9_MAIZE) carries GO:0009828 by IDA from PMID:9177257
and PMID:12913162 (QuickGO, checked 2026-12-30), and the same claim is independently
demonstrated for Phl p 1 itself in PMID:11488915. The honest remark on this row is not
that it is weak but that it is *under-coded*: the evidence for timothy Phl p 1 is direct.

## Terms considered and NOT proposed

Comparator check (QuickGO, by term id, 2026-12-30), run before proposing anything:

- `GO:0071669 plant-type cell wall organization or biogenesis` — carried by IDA by both
  maize β-expansins (P58738, Q07154). Rejected: it is an **ancestor** of GO:0009828, which
  Phl p 1 already carries, so it adds no coverage.
- `GO:2001062 xylan binding` — **1** annotation in all of GO (a *Clostridium* protein,
  IDA); `GO:2001068 arabinoxylan binding` — **0** annotations. Neither maize β-expansin
  carries either, although xylan binding by EXPB1 is published (PMID:16984999). Rejected:
  Phl p 1's own binding has never been assayed, and the systematic absence across the
  family is a convention, not a gap.
- A pollination / pollen-tube process term (e.g. GO:0009856, GO:0009860). The
  stigma-penetration role is explicitly a proposal [source: PMID:9177257 "We propose that group I allergens facilitate invasion of the pollen tube into the maternal tissues by loosening the cell walls of the grass stigma and style."], no loss-of-function experiment exists
  in any grass pollen β-expansin, and neither maize β-expansin carries such a term.
  Rejected; recorded as a knowledge gap instead.
- `GO:0005199 structural constituent of cell wall` — the one MF used anywhere in the
  expansin family (Arabidopsis EXPA10, Q9LDR9). Rejected: Phl p 1 is not a constituent of
  its own wall; it is a soluble agent that acts transiently on *another plant's* wall.
- An allergy/IgE term. Allergenicity is a property of the sensitised human immune system,
  not an evolved function of a grass pollen protein (same position taken in
  `genes/ALTAL/ALTA1`).

GO therefore has **no molecular function term** for what expansins do. The core function
uses `proposed_molecular_function` with a `proposed_new_terms` entry rather than forcing an
ill-fitting id, per CLAUDE.md.

## A probable mis-keyed citation in UniProt P43213

Entry P43213 cites PubMed:9130496 for "X-RAY CRYSTALLOGRAPHY, GLYCOSYLATION AT ASN-32, AND
SUBUNIT", and tags `CC SUBUNIT: Homodimer` and `FT CARBOHYD 32` to it. That paper is
"X-ray crystal structures of birch pollen profilin and Phl p 2"; its abstract reports
structures of birch profilin and **Phl p 2** and says nothing about Phl p 1. The Phl p 1
structure in the entry's `DR PDB` line is 1N10, 2.90 Å, chains A/B = 23-263 — a two-chain
asymmetric unit, which is where "Homodimer" comes from. RCSB gives 1N10's primary citation
as "X-ray Crystal Structure of Phl p 1, a Major Timothy Grass Pollen Allergen" with **no
PubMed id** (unpublished), deposited by Fedorov, Ball, Valenta and Almo — the same authors
as PubMed:9130496. The published paper that matches the crystals is PMID:15634345, which
reports insect-cell Phl p 1 "crystals that diffract to 2.9 A resolution".

So this is filed as a **query, not a correction** (`PROBABLE`, `requested_change: CHECK`):
the 1997 paper is from the same group and its full text, which is not cached here, could
contain preliminary Phl p 1 crystallography. The two candidate corrections named in the
defect are PMID:15634345 and the unpublished 1N10 deposition; `corrected_value` is
deliberately left unset. A `full_text_request` on PMID:9130496 records what needs reading.

## Knowledge gaps (wet-lab closable)

1. **The wall target of timothy Phl p 1 is unmeasured.** Xylan binding and
   glucuronoarabinoxylan solubilisation are maize EXPB1 results; the fast-evolving
   substrate-contact surface of the EXPB-I branch means the timothy protein's preference
   cannot simply be assumed (PMID:25353668). MF_DARK.
2. **No loss-of-function anywhere in the grass-pollen β-expansin group.** The pollen-tube
   penetration role rests on in vitro wall weakening plus the anatomy of pollination; no
   knockout, knockdown or complementation in any grass has tested it. BP_DARK.
3. **How much Phl p 1 a hydrating grain actually releases is unmeasured.** Where the
   protein is stored *is* now established for timothy — PMID:10224462 places it in the
   intine by immunogold EM (see above), and this review annotates that as a NEW IDA row.
   What that study does not measure is Phl p 1 release: its quantitation is of total
   protein and of Phl p 5 by ELISA, with Phl p 1 only on immunoblot. So the size and
   kinetics of the mobilisable Phl p 1 pool, and how they vary with pollen provenance,
   are open. Relevant to how much allergen an inhaled grain delivers.
