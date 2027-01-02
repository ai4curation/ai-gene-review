# MSP1 (Plasmodium falciparum 3D7, Q8I0U8, PF3D7_0930300) — curation notes

**Provenance note:** automated deep research was **not available** in this environment
(Falcon authentication failed and the OpenAI key was invalid), so no
`*-deep-research-*.md` file was generated. The notes below are my own **manual
literature review**, built from the UniProt flat file, the cached publications in
`publications/`, and additional PMIDs I fetched into that cache
(`uv run ai-gene-review fetch-pmid`). Every assertion carries an inline citation with a
verbatim quote where possible.

## 1. What the protein is

MSP1 is the most abundant GPI-anchored protein of the *P. falciparum* merozoite surface
coat, made as a ~190–200 kDa precursor (1720 aa in 3D7) during schizogony
[source: file:PLAF7/MSP1/MSP1-uniprot.txt "RecName: Full=Merozoite surface protein 1"].
It has no orthologues outside *Plasmodium*
[source: PMID:26468747 "MSP1 has no orthologs outside Plasmodium and structural information is sparse"],
so electronic family-based transfer has little to offer here — the annotation base is
almost entirely direct experimental work on the parasite itself.

GPI anchoring is established biochemically rather than merely predicted
[source: PMID:8992312 "Detailed structural analysis of the core-glycans showed that the GPI-anchors of both proteins possess an extra alpha 1-2 linked mannose at the conserved trimannosyl-core-glycan"].

## 2. Proteolytic maturation defines its states

Two ordered processing steps generate the functional forms:

- **Primary processing by SUB1**, in the parasitophorous vacuole minutes before egress,
  cuts the precursor into p83/p30/p38/p42, which stay non-covalently associated on the
  merozoite surface
  [source: PMID:19214190 "We show that just before egress, all undergo proteolytic maturation by PfSUB1."].
  The order of cleavage matters for viability
  [source: PMID:20735778 "Our findings show that correct spatiotemporal regulation of MSP1 maturation is crucial for the function of the protein and for maintenance of the parasite asexual blood-stage life cycle."].
- **Secondary processing by SUB2** during invasion cleaves p42 into p33 + p19; the whole
  complex is shed except GPI-anchored p19
  [source: PMID:16322767 "Erythrocyte invasion by merozoites of the malaria parasite Plasmodium falciparum requires the shedding of ectodomain components of two essential surface proteins, called MSP1 and AMA1."]
  [source: PMID:1694225 "During erythrocyte invasion only a small fragment from this complex is retained on the parasite surface and carried into the newly infected red cell."].

Note for review purposes: in the SUB1/SUB2 papers MSP1 is the **substrate**, not the
protease — those references support MSP1's *location* (surface, then shed/extracellular),
not any peptidase activity of MSP1.

## 3. Core function 1 — egress via host spectrin

The best-defined mechanistic role. SUB1 processing converts MSP1 into a spectrin-binding
form, and loss of surface MSP1 blocks egress:

- [source: PMID:26468747 "Processing modifies the secondary structure of MSP1 and activates its capacity to bind spectrin, a molecular scaffold protein that is the major component of the host erythrocyte cytoskeleton."]
- [source: PMID:26468747 "Parasites expressing an inefficiently processed MSP1 mutant show delayed egress, and merozoites lacking surface-bound MSP1 display a severe egress defect."]
- [source: PMID:26468747 "Our results indicate that interactions between SUB1-processed merozoite surface MSP1 and the spectrin network of the erythrocyte cytoskeleton facilitate host erythrocyte rupture to enable parasite egress."]
- Direct binding, with affinity, confirmed structurally:
  [source: PMID:34078606 "KD values of 31 ± 5 nM (n = 4, red squares) and 100 ± 10 nM (n = 2, blue triangles) were found for the hdMSP-1–spectrin and MSP-1–spectrin complexes, respectively."]
  and [source: PMID:34078606 "MSP-1 also interacts with the erythrocyte cytoskeleton protein spectrin (24, 25) and plays a role in egress (25)."]

So MSP1 itself does work in egress (it binds and perturbs the host cytoskeletal lattice);
it is not merely required for it. This passes the participation test for a process term,
and the host-directed nature of the act makes the symbiont/host branch
(`GO:0052039`, `GO:0035891`) the right place for it.

## 4. Core function 2 — adhesion to host erythrocyte during invasion

- MSP1-42/19 binds the exofacial 5ABC segment of host band 3 (SLC4A1), sialic
  acid-independently
  [source: PMID:12692305 "A major segment of the band 3 receptor (5ABC) bound to native MSP1(42) and blocked the interaction of native MSP1(42) with intact RBCs in vitro."]
  [source: PMID:12692305 "These findings suggest that the chymotrypsin-sensitive MSP1-band 3 interaction plays a role in a sialic acid-independent invasion pathway and reveal the function of MSP1 in the Plasmodium invasion of RBCs."]
- MSP9 and MSP1-42 form a co-ligand complex on the same receptor
  [source: PMID:14630931 "Native MSP9 and MSP1(42), the two ligands binding to the 5ABC receptor, existed as a stable complex."]
- The N-terminus binds host glycophorin A
  [source: PMID:25778531 "Mapping of the binding domains established a direct interaction between malaria MSP1 and human GPA within a region of MSP1 known to potently inhibit P falciparum invasion of human RBCs."]
- Band 3 engagement also involves rhoptry RhopH3 in complex with MSP1-19
  [source: PMID:25157665 "RhopH3 formed a complex with MSP119 and the 5ABC region of band 3, and a recombinant segment of RhopH3 inhibited parasite invasion in human erythrocytes."]
- Anti-p19 antibodies block invasion
  [source: PMID:36202833 "Naturally acquired antibodies targeting p19 prevent merozoite invasion of RBCs and are associated with protection from clinical malaria12,23–27 and protection appears to be FcγRI-mediated in a transgenic rodent malaria model for MSP-128."]

These justify a host-directed molecular function term, `GO:0046789 host cell surface
receptor binding`, which GOA currently lacks for this gene (it only has bare
`GO:0005515`).

## 5. Core function 3 — scaffold for the merozoite surface coat

MSP1 nucleates a large peripheral surface complex:

- [source: PMID:16940297 "Both MSP-6(36) and MSP-7 bind only to MSP-1 subunits that are shed, but although MSP-6(36) contacts just subunit p38, MSP-7 interacts with p83, p30, and p38."]
- [source: PMID:25074930 "This demonstrates that the MSP1 complex acts as a platform for display of MSPDBL1 and MSPDBL2 on the merozoite surface for binding to receptors on the erythrocyte and invasion."]
  — note MSP1 itself did **not** bind erythrocytes in that assay
  [source: PMID:25074930 "In addition, MSPDBL1 and MSPDBL2, but not MSP1, bound directly to human erythrocytes."],
  which is a genuine tension with the band 3 / GPA binding literature (different
  fragments, different assay formats) and worth flagging to experts.
- [source: PMID:29511044 "Among the proteins of MSP-1 complex, PfMSP-6 and PfMSP-9 bound to human erythrocytes."]
- Rhoptry proteins co-purify with MSP1 on the merozoite surface
  [source: PMID:21175202 "Proteomic analysis identified a major malaria surface protein, PfRhopH3 interacting with PfMSP-1(42)."]

## 6. Accessory activities

- **p33 sequesters host S100P**:
  [source: PMID:22431641 "MSP1(33) blocks S100P-induced NFκB activation in monocytes and chemotaxis in neutrophils."]
  — host-directed immune dampening; the appropriate branch is
  `GO:0052170 symbiont-mediated suppression of host innate immune response`. Evidence is
  in vitro with recombinant protein, so it is a defensible but non-core addition.
- **p19 marks and may build the food (digestive) vacuole** after invasion:
  [source: PMID:18769730 "This protein is the first marker for the biogenesis of the food vacuole; it is rapidly endocytosed into small vacuoles in the ring stage, which coalesce to form the single food vacuole containing hemozoin, and persists into the discarded residual body."]
  [source: PMID:18769730 "The food vacuole is marked by the presence of both MSP1(19) and the chloroquine resistance transporter (CRT) as components of the vacuolar membrane."]
  UniProt is careful here — "May play a role in the biogenesis and/or function of the food
  vacuole" is flagged `ECO:0000305` (Probable). So the **location** (vacuolar membrane) is
  solid; the **process** (food vacuole biogenesis) is not, and I do not propose a process
  term for it.
- **PFD6 (prefoldin subunit 6) interaction** is reported
  [source: PMID:33145997 "This looks intriguing that how a small prefoldin subunit of molecular mass 13 kDa associates and stabilizes a large protein (MSP1) of mass ~ 200 kDa, which is indispensable for invasion of the red cell by the parasite."]
  but UniProt records it as "May interact", and it is not in GOA; not proposed.

## 7. Protist-specific checks performed

- **No animal/plant-only terms** present in the GOA set — nothing to strip on taxon grounds.
- **Organelles**: the only organellar term is `GO:0005774 vacuolar membrane`, which here
  means the **food/digestive vacuole** membrane (PMID:18769730), a real apicomplexan
  compartment. GO has `GO:0020020 food vacuole` but **no** "food vacuole membrane" term —
  recorded as a `proposed_new_terms` entry rather than forcing a bad id. No apicoplast,
  rhoptry or microneme claim is made for MSP1 (the rhoptry proteins RhopH3/RAP1 are
  *partners*, not evidence that MSP1 is in a rhoptry).
- **Host vs symbiont**: all host-directed activity is annotated to the symbiont/host
  branch (`GO:0085017`, and proposed `GO:0046789`, `GO:0035891`, `GO:0052039`,
  `GO:0052170`), never to the plain host-cell-biology terms.
- **Paralog family**: MSP1 is a single-copy, *Plasmodium*-restricted gene; the MSP3/MSP7
  "families" are distinct genes, not MSP1 paralogs, so there is no paralog-family
  over-annotation risk. The single IEA from InterPro (IPR010901, `GO:0016020 membrane`)
  is merely uninformative, not wrong.

## 8. Curation decisions taken

(Revised after coordinator review; the earlier draft of this section is superseded.)

- All four `GO:0005515 protein binding` rows are `MODIFY`, never kept as bare binding:
  the PMID:21175202 (RhopH3/RAP1/CLAG9) and PMID:25074930 (MSPDBL1) rows to
  `GO:0140378 protein complex scaffold activity`; the PMID:25157665 row (MSP1-19 with
  RhopH3 on the band 3 5ABC segment) to `GO:0046789 host cell surface receptor binding`;
  the PMID:22431641 row to `GO:0044548 S100 protein binding`.
- `GO:0005886 plasma membrane` accepted on all seven rows (core location); the extra
  specificity from the GPI-anchor biochemistry (PMID:8992312) is added as a separate `NEW`
  row for `GO:0009897 external side of plasma membrane` (see the correction note below).
- `GO:0005576 extracellular region` kept but non-core: the shed complex is real but not
  where MSP1 does its work.
- **Both `GO:0005774 vacuolar membrane` rows downgraded to `KEEP_AS_NON_CORE`.** The
  localisation is directly observed by two methods, so it is not an artefact to remove or
  mark over-annotated, but it is the *post-invasion fate* of the GPI-anchored p19 remnant,
  carried there by endocytic uptake of the surface coat — the paper offers a functional
  role only as a possibility ("a potential role", "may play a significant role") and
  UniProt flags it `ECO:0000305` Probable. Not a core location.
- The proposed new term "food vacuole membrane" has been **dropped**: with this
  localisation judged non-core and possibly a trafficking endpoint, MSP1 is not a good
  basis for proposing the term, and `GO:0005774` is adequate for the claim being made.
- `GO:0016020 membrane` (IEA/InterPro) marked `TOO_GENERAL` — entailed by the accepted
  plasma membrane term.
- Three `NEW` rows only, all passing the participation test: `GO:0009897` (location),
  `GO:0030507 spectrin binding` (two labs, orthogonal methods) and
  `GO:0035891 exit from host cell` (MSP1 itself binds and engages the host spectrin lattice
  that must give way; loss of surface MSP1 gives a severe egress defect).
- **Dropped from the earlier draft:** `GO:0052170 symbiont-mediated suppression of host
  innate immune response` (rests on a single in vitro study — now a `suggested_question`,
  with the binding itself retained as `GO:0044548`) and
  `GO:0052039 symbiont-mediated perturbation of host cytoskeleton` (the perturbation is
  inferred from binding plus the rupture phenotype, never measured — now a
  `suggested_question` paired with the membrane-mechanics experiment). The `GO:0046789`
  and `GO:0140378` `NEW` rows were also dropped as redundant once they became
  `proposed_replacement_terms` on the protein-binding rows.
- No `REMOVE` anywhere: nothing in the GOA set is contradicted by the literature.
- Validation (`just validate PLAF7 MSP1`) passes with no errors and no protein-binding
  warnings.

## 9. Corrections

**Correction (2026-11-23, issue #6783)** — obsolete GO term on a `NEW` row.

The `NEW` cellular-component row in this review asserted `GO:0031362 anchored component
of external side of plasma membrane`. GO obsoleted that term on 2022-08-26 with the
comment "This term was obsoleted because it represents protein topology, not a cellular
component", and recorded `replaced_by GO:0009897 (external side of plasma membrane)`
(verified against the QuickGO term history for GO:0031362, 2026-11-23; the id returned
was GO:0031362 itself, not a silently resolved merge target). Because
`existing_annotations[].term.id` is deliberately not hard-validated — GOA ids are trusted
— nothing flagged this, and the row still carried the pre-obsoletion label.

Choice made: **keep the row and swap the term to `GO:0009897 external side of plasma
membrane`**, rather than dropping it. The replacement is weaker than the original: it
asserts only that MSP1 occupies the outer leaflet of the plasma membrane, and says
nothing about *how* it is held there. That remaining claim is still real and still
non-redundant here — MSP1's GOA set contains only `GO:0005886 plasma membrane` (seven
rows) and no sidedness term, and `GO:0009897` is a `part_of` descendant of `GO:0005886`,
so the row continues to add the one fact those rows omit. This is the case that differs
from the comparable merge handled in PR #6268, where the replacement simply restated a
term the gene already carried and the row was therefore dropped; here it does not.

What was lost by the swap, and where it now lives: the GPI-anchoring topology (a protein
tethered to the membrane only by a covalent lipid anchor) is exactly what GO decided is
not a cellular component. It is no longer asserted as an annotation. It remains recorded
in prose — in the `reason` of the `GO:0005886` row supported by PMID:8992312, in the
`reason` of the new `GO:0009897` row, and in section 2 of these notes — and is supported
by PMID:8992312 (anchor structure confirmed by tritiated-precursor labelling plus
enzymatic and chemical treatments) and PMID:18769730 (p19 "still attached to the
merozoite via its GPI-anchor"). No evidence, `supported_by` quote or reference was
removed; `core_functions` was unaffected, since all three core functions already use
`GO:0005886` as their location.

## Review follow-up (2026-11-23, PR #6790 round 2)

Reviewer suggestion 5: after the `GO:0031362` -> `GO:0009897` swap, the surviving claim on
that `NEW` row is sidedness (outer leaflet), while both `supported_by` quotes established
GPI anchoring, leaving the sidedness argument in `summary` — surface-protease and antibody
accessibility — with no quote behind it. The reviewer offered either `IC` or a
surface-accessibility quote.

`IDA` is kept and two verbatim quotes from PMID:18769730 were added, because the sidedness
is observed and not merely inferred from the anchor: MSP1 "is processed into four fragments
on the parasite surface" and, on invasion, "most of the protein is shed from the surface
except for the C-terminal 19-kDa fragment". Both require the bulk of the protein to be
exposed outside the intact merozoite, which is the external-side claim; the GPI anchor then
says which leaflet carries it. The `reason` now states this explicitly and says why `IC`
was not used. No term, qualifier or reference was changed.
