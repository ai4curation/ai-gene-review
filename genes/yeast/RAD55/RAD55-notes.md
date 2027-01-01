# RAD55 (YDR076W, P38953) — curation notes

Budding-yeast Rad51 paralogue. Reviewed for the yeast DNA-repair/chromatin queue
(issue 3963, mismatch-repair/HR arm). 406 aa, Walker A P-loop at 43–50, no other
mapped features; disordered C-terminal tail 385–406.

No provider deep-research file could be generated for this gene: the repository
environment this review was prepared in has no Perplexity/OpenAI/Falcon
credentials, so `just deep-research` and the Falcon recipes are unavailable. The
machine-fetched SGD curated description is present as
`RAD55-deep-research-sgd.md` and is assessed in the review's `reference_review`
for `file:yeast/RAD55/RAD55-deep-research-sgd.md`. Everything below was read from
the cached `publications/` entries and from PubMed records; it is my own work,
not provider output.

## What the protein is

Rad55 is one of the two budding-yeast Rad51 paralogues. It shares the RecA/Rad51
ATPase core but not Rad51's N- and C-terminal extensions, and the sequence paper
put the closest resemblance in the ATP-binding part of the core
[source: PMID:8181742 "Similarity was strongest in the region of RecA that interacts with ATP cofactor"].

Rad55 and Rad57 form an obligate, very tight heterodimer
[source: PMID:9159392 "RAD55- and RAD57-encoded products are shown here to exist as a stable heterodimer, with a dissociation constant of <2 x 10(-10) M"].
Complex Portal holds it as CPX-3139 (RAD55-RAD57 complex). GO's `GO:0033065`
carries Rad55-Rad57 complex as an exact synonym, and its definition covers a
complex of the Rad51 paralogs RAD51C and XRCC3 or orthologs thereof, so that term
*is* the Rad55-Rad57 complex, not a human-only class — this matters, because the
superficially similar `GO:0033063` (BCDX2) is a four-subunit human complex and is
not. (Both terms were read from the QuickGO ontology service on 2027-01-01; they are
stated here rather than quoted, because a GO term definition is not a source this
repository caches, so a marker naming one could not be checked.)

Budding yeast has only two paralogues
[source: PMID:22020281 "the budding yeast Saccharomyces cerevisiae contains two clearly identifiable paralogs, Rad55 and Rad57"].

## What it does

**It is not a recombinase and not a nuclease.** The shared ATPase core does not
come with Rad51's activities
[source: PMID:33421364 "Although Rad55 and Rad57 contain the RecA/Rad51 ATPase core domain, they do not form filaments on ssDNA or carry out strand exchange them-selves and display only weak ATPase activity that, unlike Rad51, is not stimulated by DNA cofactors (Sung, 1997)"].
No nuclease activity has ever been reported for Rad55-Rad57, and
Holliday-junction resolution in *S. cerevisiae* is carried out by Mus81-Mms4,
Yen1 and Sgs1-Top3-Rmi1.

**It is a recombinase mediator / activator.** Purified Rad55-Rad57 lets Rad51
perform strand exchange on RPA-coated ssDNA, which Rad51 alone cannot do
[source: PMID:9159392 "Inclusion of the Rad55-Rad57 heterodimer with Rad51 and RPA results in a marked stimulation of strand exchange, providing evidence for a role of the Rad55-Rad57 heterodimer in overcoming the inhibitory effect of RPA"].
Single-molecule work puts a number on it
[source: PMID:33421364 "Rad55-Rad57 strongly stimulates the rate of Rad51 filament assembly at physiological ratios of Rad51 to Rad55-Rad57 and also leads to more extensive coverage of ssDNA by Rad51"],
and so does bulk reconstitution
[source: PMID:40691144 "Addition of the Rad51 paralog Rad55-Rad57 enhances Rad51 binding by ~60%"].

**In vivo it is needed for Rad51 filament assembly.** In meiosis the breaks alone
are not enough
[source: PMID:9679065 "DSBs are not sufficient for the appearance of Rad51 foci; Rad52, Rad55, and Rad57 are also required"].
In mitosis the requirement is partially redundant with Rad52 and
temperature-dependent
[source: PMID:11459983 "In meiosis, both Rad52 and Rad55/57 are required, whereas either Rad52 or Rad55/57 is sufficient to promote assembly of Rad51 in irradiated mitotic cells. Rad52 promotes normal amounts of Rad51 assembly in the absence of Rad55 at 30 degrees C but not 20 degrees C, accounting for the cold sensitivity of rad55 null mutants"].
At an HO-induced break the defect is in loading and strand invasion
[source: PMID:12887906 "The absence of Rad55p delays Rad51p binding to ssDNA and prevents strand invasion and localization of Rad51p to HML alpha"].

**It binds the filament, not naked or RPA-coated ssDNA.** Single-molecule imaging
saw no binding to the RPA-ssDNA complex
[source: PMID:33421364 "Interestingly, Rad55-Rad57 did not bind the RPA-ssDNA complexes, as shown in the wide-field images (Figure 1E) and kymographs of individual RPA-ssDNA molecules (Figure 1F)"].
Immunogold EM localised Rad55 on the Rad51 filament itself [PMID:22020281].

**Mechanism: the roadblock model was corrected.** Liu et al. proposed that the
co-filament stops Srs2 moving
[source: PMID:22020281 "The Rad51-Rad55-Rad57 co-filament resists disruption by the Srs2 antirecombinase by blocking Srs2 translocation, involving a direct protein interaction between Rad55-Rad57 and Srs2"].
Single-molecule imaging refuted the roadblock and replaced it with a
chaperone/re-assembly model
[source: PMID:33421364 "Contrary to the current model, we find that Rad55-Rad57 does not physically block the movement of Srs2. Instead, Rad55-Rad57 promotes rapid re-assembly of Rad51 filaments after their disruption by Srs2"],
with the binding itself transient
[source: PMID:33421364 "Rad55-Rad57 binds to Rad51 filaments in a transient burst coinciding with the earliest stages of filament assembly, and the vast majority then quickly dissociates"].
The *genetic* antagonism with Srs2 is not in
dispute — `srs2Δ` fully suppresses `rad55Δ` IR sensitivity [PMID:22020281] — only
the physical roadblock is. Recorded in the review as a `finding_review` with
`finding_status: OVERTURNED` on the Liu roadblock finding.

**ATP.** Rad55's Walker A lysine matters in vivo, and Rad57's does not
[source: PMID:33421364 "cells expressing the ATP hydrolysis-deficient mutants Rad55-K49R or -K49A are sensitized to IR, whereas cells that express the equivalent ATP hydrolysis-deficient rad57 mutants are not"].
K49 is the lysine of the `GPPGIGKT` P-loop at 43–50 in
`RAD55-uniprot.txt`. So ATP binding/hydrolysis is real and regulatory (it
controls release from the filament), but it is *not* a DNA-modifying ATPase.

**Phosphorylation.** Three N-terminal serines are needed under genotoxic stress
[source: PMID:16966380 "the phosphorylation on serines 2, 8, and 14 (S2,8,14) of the Rad55 protein is specifically required for survival as well as for normal growth under genome-wide genotoxic stress"],
with `rad55-S2,8,14A` slow through S phase when damaged
[source: PMID:16966380 "a very slow traversal of S phase under DNA-damaging conditions"].
This is the checkpoint-to-HR link and the strongest evidence that Rad55 acts at
stalled forks.

**Replication-associated roles.** The Shu complex recruits it for error-free
damage tolerance
[source: PMID:24339919 "we conclude that like the Shu complex, the Rad55–Rad57 complex is also a component of error-free DDT and the two complexes function in the same pathway"],
through one subunit
[source: PMID:24339919 "only Csm2 has a physical interaction with Rad55 as well as Rad51"].
On UV-induced gaps it keeps the Rad51 filament stable against the translesion
polymerases
[source: PMID:36749784 "the Rad55-Rad57 complex is essential to promote Rad51 filament stability on single-strand DNA gaps, notably to counteract the error-prone TLS polymerases and mutagenesis"].
Rtt107/Esc4 binds it too
[source: PMID:16569515 "We show that Esc4 interacts with several proteins involved in the repair and processing of stalled or collapsed replication forks, including the recombination protein Rad55"],
and a 2026 paper takes that further [PMID:42139978].

**Localisation.** Nuclear DNA-repair foci
[source: PMID:33421364 "GFP-tagged Rad55-Rad57 forms DNA repair foci in vivo in response to IR"],
and they are dynamic
[source: PMID:33421364 "Companion cell biological analysis has verified that Rad55-Rad57 behaves as a highly dynamic component of DSB repair foci in vivo"].
UniProt records the nucleus by curator inference (the ECO:0000305 tag below; sequence
similarity would be ECO:0000250)
[source: file:yeast/RAD55/RAD55-uniprot.txt "SUBCELLULAR LOCATION: Nucleus {ECO:0000305}"].

## Reading the IBA rows (`RAD55-phylo.yaml`)

All seven IBA rows come from one PAINT node, **PTN000534385, which is the root of
PTHR46239** (speciation node at Eukaryota, 84 leaves in 79 species). RAD55 sits 7
steps below it with no duplications on the path. That one node placement is doing
a lot of work, and the rows split cleanly in two by what seeds it:

- **Rows seeded by RAD55 itself, or bracketed by orthologs** — `GO:0033065`
  (self-seed, target inside the seed clade), `GO:0000707` (self-seed),
  `GO:0007131` (three one-to-one orthologs in both branches below the node, so
  the node *is* their common ancestor). These are sound.
- **Rows seeded by human RAD51C (O43502) alone, 16 steps below the node** —
  `GO:0000400`, `GO:0008821`, `GO:0033063`, `GO:0005657`. Here a single
  human-specific result has been placed at the eukaryotic root of the family. The
  tree calls O43502 a one-to-one ortholog of RAD55, and that is not in dispute;
  what the tree cannot license is that the *activities measured in human* existed
  at LECA. `GO:0033063` is the clearest case: the BCDX2 complex is defined by
  four distinct paralogues (RAD51B/C/D, XRCC2) that arose by later duplications
  and simply do not exist in the 79-species clade below the node — budding yeast
  has two paralogues, not five.

`GO:0005657` goes the same way as the other three, as `MARK_AS_OVER_ANNOTATED`
rather than `REMOVE`. The fork/gap *role* is independently established
[PMID:16966380; PMID:36749784] — that part is not in doubt — but the row is a
component claim with `is_active_in`, and nothing shows the heterodimer acting at
the fork junction. Its substrates are resected double-strand-break ends and
post-replicative gaps. The phenotypic evidence does not discriminate: the paper
itself offers both readings
[source: PMID:16966380 "which is likely due to the slower recovery of stalled replication forks or the slower repair of replication-associated DNA damage"],
and the second is recombinational repair away from the fork. Rtt107/Esc4 does not
supply a location either — the fork association is proposed for *Esc4*
[source: PMID:16569515 "we propose that Esc4 associates with ssDNA of stalled forks and acts as a scaffolding protein to recruit and/or modulate the function of other proteins required to reinitiate DNA synthesis"],
and Rad55's presence at a fork is the hypothesis, not the observation. Keeping a
fork localisation on the same lone-human-seed node that the BCDX2 and
crossover-junction rows were removed on would have been inconsistent. The two
facts from the extract that run the other way (the one-to-one ortholog call and
`seeds_on_target_branch: 1`) are quoted on the row and answered there: both bear
on inheritance of the family function, which this review keeps as core, and
neither says where in the nucleus the activity happens. `GO:0006281`,
`GO:0000730` and the nucleus rows carry the real content.

## Decisions taken

- Core MF is missing from GOA. Rad55 carries `DNA binding`, `ATP binding`,
  `ATP-dependent activity acting on DNA` and `ATP-dependent DNA damage sensor
  activity` — i.e. nothing that says what it does. Proposed `GO:0120230`
  recombinase activator activity (`contributes_to`, IDA) as a `NEW` row.
  Comparator check first: `GO:0120230` is carried by HOP2/PSMC3IP orthologs
  (including yeast HOP2) and RAD51AP1 — accessory factors in the *same role*,
  binding and stimulating a recombinase — so the convention exists and Rad55's
  absence from it is a gap, not a signal that the term means something else. Rad55
  does the work itself: it binds the Rad51 filament directly (immunogold EM,
  single-molecule) and the stimulation is measured with purified protein.
- `GO:0008094` (ISS from RAD51) and `GO:0140664` (InterPro IPR020588): removed.
  Rad55 modifies no DNA and senses no damage; both rows read the shared RecA
  ATP-binding region as if it were Rad51's DNA-stimulated ATPase.
- `GO:1903112` says *single-strand break* repair; Liu et al.'s assays are IR and
  DSB/gap repair, so modified laterally to `GO:1905168`.
- `GO:0006302` (both rows): `TOO_GENERAL`. The informative term is `GO:0000724`
  (DSB repair via HR) — rad55's DSB-repair defect is in the HR arm, RAD52
  epistasis group — but no row is proposed for it, because the accepted
  `GO:0000730` DNA recombinase assembly is a descendant of `GO:0000724` and
  already asserts both. I first marked the IMP row `MODIFY` to `GO:0000724` and
  left the ARBA row `TOO_GENERAL`, on the reading that only the IMP row's own
  evidence reaches the route; validation flags that as an inconsistent pair on
  one term, and it is also redundant, so both rows now carry the same action.

## Open questions

- What DNA does Rad55-Rad57 actually bind? It binds DNA in EMSA
  [PMID:22020281] but not RPA-ssDNA [PMID:33421364], and no specificity (ssDNA
  vs dsDNA vs branched) has been resolved — hence no `GO:0003697` row here.
- Is Rad55-Rad57's ATP hydrolysis a genuine catalytic cycle or a
  conformational switch? K49R changes filament turnover [PMID:33421364] but the
  measured rate is weak and DNA-independent.
- Whether the Rtt107-Rad55-Rad57 assembly is a distinct functional complex
  [PMID:42139978].
