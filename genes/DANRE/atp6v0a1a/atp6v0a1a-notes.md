# atp6v0a1a notes (DANRE, A0A8M2BB25, ZFIN:ZDB-GENE-030131-3027)

## 2026-12-27 session log

- Source files were prepared before this session: `atp6v0a1a-uniprot.txt` (EBI dbfetch; rest.uniprot.org is
  blocked here), `atp6v0a1a-goa.tsv` (QuickGO via the repo's fetch code, 16 rows) and the review stub with one
  entry per GOA row. `interpro/panther/PTHR11629/` already held `-metadata.yaml`, `-entries.csv` (45 reviewed
  members) and `-paint.tsv`; two tables made from QuickGO in the session, not committed, held
  `atp6v0a1a-PTN000179511-members.tsv` (the node's 88 receiving proteins) and `PTHR11629-iba-nodes.tsv`.
- No deep-research file exists for this gene; literature work was done by hand from the GOA-cited papers plus
  Europe PMC REST searches (`zebrafish AND "atp6v0a1"`, `zebrafish AND atp6v0a1b`,
  `CITES:18510934_MED AND (atp6v0a1a OR atp6v0a1b OR "atp6v0a1")`, `zebrafish microglia tcirg1b`,
  `(V100 OR Vha100) AND Drosophila AND (autophagy OR autophagosome) AND "V-ATPase"`,
  `(ATP6V0A1 OR Atp6v0a1) AND ("autophagosome-lysosome fusion" OR "autophagic flux")`,
  `Mauvezin "Autophagosome-lysosome fusion is independent of V-ATPase-mediated acidification"`).
- Newly cached publications (via `pubs.py`): PMID:38873931 (full text), PMID:25959678 (full text),
  PMID:26156798, PMID:25903133, PMID:20513768, PMID:22875945, PMID:23375000, PMID:32001091 (abstract only),
  PMID:18632794, PMID:23908015 (abstract only), PMID:25811491.
- `just phylo` could not run and data.pantherdb.org is blocked, so no `atp6v0a1a-phylo.yaml` exists: no claim
  below depends on the tree's event, taxon or node positions, and the tree still has to be read for the GO:0097352
  IBA row. zfin.org is blocked, so ZFIN's own record of the morpholino
  (ZDB-MRPHLNO-081021-1) could not be read. The full text of PMID:18510934 is not open access and
  www.cell.com is not reachable from this environment, so that paper is abstract-only here.
- GO ids authored in this review were checked live on QuickGO (all current, none obsolete): GO:0001845
  phagolysosome assembly, GO:0030670 phagocytic vesicle membrane, GO:0046961, GO:1902600, GO:0007035,
  GO:0016471. GO:0061909 autophagosome-lysosome fusion and GO:0090385 phagosome-lysosome fusion were checked
  as candidate replacements and rejected (see below).

## Identity and paralogues

- 840 aa (RefSeq XP_005163855.2 form), six predicted transmembrane helices, V-ATPase 116 kDa subunit a family
  [source: file:DANRE/atp6v0a1a/atp6v0a1a-uniprot.txt "Belongs to the V-ATPase 116 kDa subunit family"],
  PANTHER PTHR11629:SF91. The older cDNA-derived entry for the same gene, Q6NY92 (BC066692, 834 aa), carries
  the same ZFIN id, and both accessions receive the ZFIN IMP rows (QuickGO by reference PMID:18510934 returns
  A0A8M2BB25 and Q6NY92). A0A8M2BB25 is the accession that carries both the experimental and the IBA rows.
- Zebrafish a-subunit family: atp6v0a1a (this gene), atp6v0a1b (ZDB-GENE-050522-215; Q502H9/A0A8M3AYX3,
  PTHR11629:SF68), atp6v0a2a, atp6v0a2b, tcirg1a, tcirg1b and si:ch73-173p19.2
  (A0A8M9P680, SF90). Pairwise identity of A0A8M2BB25 to a1b
  (A0A8M3AYX3) is 87% over 839 aligned positions, to human ATP6V0A1 83%, ATP6V0A4 62%, ATP6V0A2 57%,
  TCIRG1 49%, fly Vha100-1 66% (global Gotoh alignment computed in this session).
- Which paralogue the published perturbations hit: the CRISPR null of PMID:38873931 is **atp6v0a1a**. Its
  guide sequence (5'-GTCTGATCGCT-3', exon 10) matches the atp6v0a1a cDNA BC066692 exactly (position 1026) and
  the atp6v0a1b cDNA BC095691 with 2 mismatches; the genotyping forward primer
  (GTGCTGAACCAGACAGAGGATCAC) matches a1a exactly and a1b with 7 mismatches; and the "zebrafish Atp6v0a1
  subunit (Arg737)" of its rescue construct is the arginine of the ASYLR motif in the 834-aa a1a reading frame
  (the same residue is 743 in the 840-aa form and 742 in a1b). Sequences from ENA; mapping done in this
  session. The morpholino shared by PMID:18510934 and PMID:24802872 is described only as the
  "atp6v0a1 intron/exon boundary (v0a1-MO)" [PMID:24802872], so its target could not be confirmed from the
  sequence; ZFIN files it against atp6v0a1a, and the a1a null phenocopies the morphant
  [source: PMID:38873931 "Consistent with previous morphant results"], which is consistent with a1a being the target.
- atp6v0a1b has no experimental functional annotation (its only non-IBA row is an IDA for GO:0071466 from a
  whole-organism chemogenomics screen, PMID:18618001), so nothing is known about the division of labour
  between the two a1 copies; recorded as a knowledge gap.

## What the literature shows for this gene

- Microglia, morpholino [source: PMID:18510934 "In vivo imaging reveals that digestion of neurons occurs in compartments arising from the progressive fusion of vesicles. We demonstrate that this fusion is mediated by the v0-ATPase a1 subunit."] and [source: PMID:18510934 "we show that the a1 subunit mediates fusion between phagosomes and lysosomes during phagocytosis, a function that is independent of its proton pump activity"].
  Abstract only; the word autophagy does not occur in title or abstract.
- Microglia, CRISPR null (same gene) [source: PMID:38873931 "about 40% of Atp6v0a1 was colocalized with Eea1, and 60% of Atp6v0a1 was colocalized with Rab7 in wild-type microglia"], [source: PMID:38873931 "the Atp6v0a1 and the lysosomal marker Lamp1 hardly colocalized"], [source: PMID:38873931 "about 59% of Xla.Tubb2b/NBT:mcherry -labeled phagosomes were colocalized with Rab7, 8% with Lamp1, and 80% with Eea1"], [source: PMID:38873931 "which suggests that late phagosome-lysosomal fusion was not affected in atp6v0a1"], [source: PMID:38873931 "We found that acidification was not affected in atp6v0a1"], [source: PMID:38873931 "but Atp6v0a1 R737K -mCherry failed to do so"],
  [source: PMID:38873931 "although V-ATPase Atp6v0a1 and Tcirg1b/Atp6v0a3 subunit can synergistically regulate acidity"].
- Autophagy in the same cells belongs to the a3 subunit, not to a1a: [source: PMID:38873931 "The data showed that about 60% and 80% of Lc3 + puncta were colocalized with Lamp1 in wild type and atp6v0a1 -/- mutant, respectively."] and [source: PMID:38873931 "which suggests that loss of the V-ATPase Tcirg1b/Atp6v0a3 subunit, but not Atp6v0a1, impaired autophagy"]. The two subunits are not interchangeable
  [source: PMID:38873931 "These results suggested that V-ATPase Atp6v0a1 and Tcirg1b/Atp6v0a3 subunits may play different roles in phagosome maturation."].
- Neural crest, same morpholino [source: PMID:24802872 "In zebrafish embryos deficient in Rbc3a, or its associated v-ATPase subunit Atp6v0a1, many NC cells fail to migrate and misregulate expression of cadherins."],
  [source: PMID:24802872 "Taken together, these data suggest Rbc3a and V0a1 act together to regulate endocytosis and NC cell migration."]. Acidification again intact in that cell type, but not in all
  [source: PMID:24802872 "V0a1 does regulate intracellular acidification of zebrafish hair cells of the lateral line"] (that hair-cell work is PMID:22875945, which studies rbc3a mutants and uses an atp6v0a1 cDNA whose
  paralogue identity I did not establish, so it is cited only as context).
- Family background used for the judgement below: fly V100/Vha100-1
  [source: PMID:20513768 "V100 is required for the acidification of a neuronal subset of late endosomal and autophagosomal compartments"] and the AV accumulation in its mutant photoreceptors
  [source: PMID:25811491 "Loss of the Vacuolar H+ ATPase 100 kD subunit 1 (Vha100-1) (Q8IML5.1), a protein required for endosomal acidification ... also results in accumulation of AVs in the photoreceptor terminals"];
  mouse a3 [source: PMID:23908015 "Transmission electron microscopy reveals that R740S/R740S osteoclasts do not polarize, lack ruffled borders, and contain fewer autophagosomes"]; human a1 variants
  [source: PMID:33833240 "These data suggested that all ATP6V0A1 missense variants impaired lysosomal acidification in cell lines."]; and the two papers that argue the V-ATPase is not a fusion factor
  [source: PMID:25959678 "V-ATPase-deficient lysosomes remain competent to fuse with autophagosomes and endosomes"],
  [source: PMID:25903133 "Hence, our data do not suggest a fusion-promoting role of the v-ATPase in the formation of phagolysosomes."].

## Seed and node

### The sole-seeded IBA: PTN000179511, GO:0097352 autophagosome maturation

What the rows show. The node carries one seed, `ZFIN:ZDB-GENE-030131-3027`, which is this gene itself, dated
20260218, and spreads `involved_in GO:0097352` to 88 proteins in 22 species (`PTN000179511-members.tsv`); the
PAINT row in `PTHR11629-paint.tsv` records it as `IBD`, not negated, `taxon:33511`. The receivers include
human ATP6V0A1 (Q93050), ATP6V0A2 (Q9Y487), ATP6V0A4 (Q9HBG4) and TCIRG1 (Q13488), mouse Atp6v0a1 (Q9Z1G4),
*Xenopus laevis* atp6v0a1 (Q8AVM5) and all seven zebrafish a subunits including both tcirg1 copies — QuickGO
returns the row live for each of those accessions, with `PTN000179511|ZDB-GENE-030131-3027` in WITH/FROM. The
seed is the gene's own experimental row, which is expected for a PAINT node and is not circularity; the
problem is what that single row says.

Verdict: **the seed does not hold for this term, and the node should go.** Three independent reasons.

1. *The paper is about phagosomes.* PMID:18510934 followed microglia digesting apoptotic neurons in living
   brains and concluded that the a1 subunit mediates phagosome-lysosome fusion. The same curator recorded that
   finding on the same day, from the same morpholino, as `GO:0001845 phagolysosome assembly` — the row this
   review keeps. Autophagy appears nowhere in the title or abstract. (The full text is not reachable here, so
   the review carries a `full_text_request` on this point rather than asserting that no autophagy figure
   exists; the ZFIN curator read more than I could.)
2. *The term drifted under the annotation.* The row is dated 2008-10-28, but `GO:0097352` was created in 2012
   and in 2015 absorbed `GO:0000046` "autophagosome fusion" (it is still an alt_id), so a 2008 fusion
   annotation ends up here mechanically. In 2017 the class was redefined from "The process in which
   autophagosomes ... fuse with a vacuole (yeast) or lysosome" to "Removal of PI3P and Atg8/LC3 after the
   closure of the phagophore and before the fusion with the endosome/lysosome", the fusion sense moving to the
   new class `GO:0061909 autophagosome-lysosome fusion` (QuickGO term history for both ids, read this
   session). As now defined the row asserts a phagophore protein-recycling step that no experiment on any
   V-ATPase a subunit addresses.
3. *The null mutant of this gene contradicts the autophagy reading.* PMID:38873931 made the atp6v0a1a
   knockout in the same cell type and organism and found Lc3 puncta accumulating only in `tcirg1b` mutants,
   Lc3-Lamp1 colocalisation in the a1 mutant at 80% against 60% in wild type, and autophagosomes by TEM only in
   the a3 mutant. The autophagy-relevant a subunit in microglia is a3.

Spread: **the spread would fail even if the seed stood.** The receiving set includes the a2 and a3 clades,
and in the one cell type where a1 and a3 have been compared head to head they are not interchangeable
(cross-overexpression rescues neither mutant) and only a3 affects autophagy. The family's real autophagy
evidence is a3-specific and PAINT carries it separately: `PTN002614972` holds `GO:0000045
autophagosome assembly` seeded by `MGI:MGI:1350931`, whose underlying evidence is the mouse a3 R740S mutant
(PMID:23908015, fewer autophagosomes, reduced LC3II). The PTHR11629 family review (REMOVE_IBD) and the human
TCIRG1 review (REMOVE) reject that row too, as a downstream effect of lost acidification, so it is not support
for an autophagy role of the family. So a node asserting autophagosome *maturation* across
the whole deuterostome a-subunit set, seeded only by a fish phagosome row, is the anomaly in this family, not
a summary of its biology. Proposed PAINT action: **REMOVE_IBD** on PTN000179511 / GO:0097352 (not MOVE_IBD:
after the seed is repointed to GO:0001845 there is no descendant evidence for this term anywhere below any
node of PTHR11629, so there is no target node). The family review of PTHR11629, merged on 2026-12-28
after this assessment was written, proposes the same action independently (WRONG_NODE, REMOVE_IBD), and its tree
extract could not match the seed's ZFIN id to a leaf, though the family's `survey.tsv` lists this gene's own leaf
(A0A8M2BB25, PTN000179621, in subfamily SF91).

Collateral: the same correction removes the basis for the GO:0097352 IBA rows on human ATP6V0A1, ATP6V0A2,
ATP6V0A4 and TCIRG1, mouse Atp6v0a1, *Xenopus* atp6v0a1 and the six other zebrafish a subunits. The repo's
human ATP6V0A2 and TCIRG1 reviews, merged on 2026-12-28, REMOVE the same IBA row. The human ATP6V0A1 and ATP6V0A4 reviews
do not contain it. For the family's other inherited rows this review follows the closest human orthologue, ATP6V0A1: ACCEPT for
`GO:0046961`, `GO:0007035` and `GO:0016471`, KEEP_AS_NON_CORE for `GO:0005886` and `GO:0051117`. The other human
reviews differ in places: ATP6V0A2 has `GO:0007035` as KEEP_AS_NON_CORE, ATP6V0A4 and TCIRG1 ACCEPT
`GO:0005886`, and ATP6V0A4 ACCEPTs `GO:0051117`. ATP6V0A1 and ATP6V0A2 also carry a different autophagy-adjacent
term (`GO:0016241 regulation of macroautophagy`, from PMID:22982048); nothing in this review touches it.

What the repoint does **not** claim: that the curator misread the paper (the phagosome finding is sound and is
kept on `GO:0001845`), that the gene has no role in degradative traffic (it clearly does), or that no
V-ATPase subunit ever affects autophagy (a3 does, and fly V100 is required for acidification of autophagosomal
compartments in neurons, PMID:20513768 — but that is acidification, not GO:0097352 as defined).

### The other nodes this gene receives

Read from the GOA rows and `PTHR11629-paint.tsv`; written before the family's tree extract was on main, so nothing below is a
statement about node placement.

- `PTN000179505`: `GO:0046961` (3 seeds: yeast VPH1, STV1, Dictyostelium vatM), `GO:0051117` (2 human seeds)
  and `GO:1902600` (8 seeds across plant, mouse, yeast, human). Sound; kept.
- `PTN000179507`: `GO:0016471` (9 seeds) and `GO:0007035` (3 fungal seeds), recorded as `taxon:2759`. Sound;
  kept, and vacuolar acidification is core for this gene given the a1a/a3 double-mutant acidity data.
- `PTN000907964`: `GO:0005886` (11 seeds across fly, worm, rat, mouse and all four human a subunits). Sound at
  family level; kept as non-core here because this gene's documented sites are phagosomal and endosomal.
- `PTN000179592` (`GO:0097401 synaptic vesicle lumen acidification`, seeded by mouse Atp6v0a1) and
  `PTN002614972`/`PTN002614956` (a3- and a4-specific terms) do not reach this gene, which is consistent: the
  a1-specific synaptic node covers tetrapod a1 orthologues only, by the members list.

## What could not be checked

- The full text of PMID:18510934 (closed access; www.cell.com unreachable here), so the proposed repoint of
  its GO:0097352 row is `PROBABLE`, not `CONFIRMED`, and carries an open `full_text_request`.
- This gene's own tree extract (`data.pantherdb.org` blocked). The node facts quoted come from
  `PTHR11629-tree-nodes.yaml`, so the GO:0097352 IBA row was judged without it.
- ZFIN records (zfin.org blocked): the morpholino ZDB-MRPHLNO-081021-1 sequence and target could not be read;
  the paralogue assignment above rests on the CRISPR guide and primers of PMID:38873931 instead.
- Whether atp6v0a1b is expressed in microglia or neural crest, and whether PMID:22875945's hair-cell
  atp6v0a1 construct is a1a or a1b.

## Second review, 2026-12-27

An independent agent reviewed the files. Changes: GO:0097352 did not exist in 2008, so the wording on the term history was corrected; the
ZFIN request is a CHECK, because the 2008 paper was read as an abstract only; the IBA row says what would reopen it. The
assignment of the 2024 knockout to atp6v0a1a comes from comparing the printed guide and primers with the two cDNAs by hand in this session;
no script or alignment is kept, so it should be repeated before anyone relies on it.

## Pull request review, 2026-12-31

The GO:0097352 IBA row was REMOVE while the IMP row that is its only seed was MODIFY to GO:0001845. Both rows make the same claim about
this gene on the same evidence, so the IBA row is now MODIFY to GO:0001845 too. The proposal for the node (REMOVE_IBD) has not changed.
