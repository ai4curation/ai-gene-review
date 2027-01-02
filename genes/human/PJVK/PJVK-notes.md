# PJVK (pejvakin, DFNB59) — research notes

Human UniProt Q0ZLH3, 352 aa, 39,913 Da (read off the `SQ` line of
`PJVK-uniprot.txt`: `SEQUENCE   352 AA;  39913 MW;`), gasdermin family
(`CC -!- SIMILARITY: Belongs to the gasdermin family. {ECO:0000305}.`),
PANTHER family PTHR15207 subfamily SF2 (PEJVAKIN), InterPro IPR040460
(Gasdermin_pore) and IPR042377 (GSDME), Pfam PF04598 (Gasdermin).
No transmembrane feature, no signal peptide and no peroxisomal targeting
signal is recorded in the entry's `FT` block; the only features are the
mature chain and ten variants.

## GOA snapshot being reviewed

22 annotation rows (23 lines in `PJVK-goa.tsv` including the header), none
experimental:

- 3 IBA rows (`GO_REF:0000033`, GO_Central): `GO:0005737` cytoplasm
  (`is_active_in`, node PTN001443877), `GO:0007605` sensory perception of
  sound (`involved_in`, node PTN000717083), `GO:0043025` neuronal cell body
  (`is_active_in`, node PTN000717083).
- 12 IEA rows: 9 Ensembl Compara projections from mouse Q0ZLH2
  (`GO_REF:0000107`), 1 UniProt combined-methods row (`GO_REF:0000120`),
  1 UniProt subcellular-location keyword row (`GO_REF:0000044`,
  `UniProtKB-SubCell:SL-0066` cilium), 1 InterPro2GO row
  (`GO_REF:0000002`, `InterPro:IPR042377` -> `GO:0012501`).
  `grep -c GO_REF:0000107 PJVK-goa.tsv` = 9.
- 7 ISS rows (`GO_REF:0000024`, UniProt), all with donor
  `UniProtKB:Q0ZLH2`: `GO:0005778` twice (dated 20200916 and 20240508) and
  `GO:0000302`, `GO:0000425`, `GO:0007605`, `GO:0097468`, `GO:1900063`
  once each.

Confirmed against QuickGO (`annotation/downloadSearch?geneProductId=Q0ZLH3`,
22 rows returned, descendant-inclusive counting not applied since the query
was by gene product, not by term). Every row therefore traces to one of
three sources: the mouse orthologue Q0ZLH2, the PANTHER family tree, or the
InterPro GSDME family signature. There are no human experimental GO rows.

## The mouse donor (UniProtKB Q0ZLH2) — what the human rows actually rest on

QuickGO for Q0ZLH2 gives the donor's own rows; assigners verified in the
`assignedBy` field rather than assumed:

| donor term | code | reference | assigned by |
|---|---|---|---|
| GO:0005778 peroxisomal membrane | IDA | PMID:26544938 | UniProt |
| GO:0005778 peroxisomal membrane | IEA | GO_REF:0000044 (SL-0203) | UniProt |
| GO:0000302 response to reactive oxygen species | IMP | PMID:30936319 | UniProt |
| GO:0000425 pexophagy | IMP | PMID:30936319 | UniProt |
| GO:0097468 PCD in response to ROS | IMP | PMID:30936319 | UniProt |
| GO:1900063 regulation of peroxisome organization | IMP | PMID:26544938, PMID:30936319 | UniProt |
| GO:0007605 sensory perception of sound (`acts_upstream_of_or_within`) | IMP | PMID:16804542, PMID:17329413, PMID:28089576 (two rows, different allele pairs), PMID:28209736 | MGI |
| GO:0007605 sensory perception of sound (`involved_in`) | IMP | PMID:26544938, PMID:30936319 | UniProt |
| GO:0043025 neuronal cell body | IDA | PMID:16804542 | MGI |
| GO:0035253 ciliary rootlet | IDA | PMID:28209736 | MGI |
| GO:0120044 stereocilium base | IDA | PMID:28209736 | MGI |
| GO:0030864 cortical actin cytoskeleton | IDA | PMID:28089576 | MGI |
| GO:0005737 cytoplasm | IDA | PMID:28209736 | MGI |
| GO:0005929 cilium | IEA | GO_REF:0000044 (SL-0066) | UniProt |
| GO:0120045 stereocilium bundle organization | IMP | PMID:28209736 | MGI |
| GO:0050910 detection of mechanical stimulus involved in sensory perception of sound | IMP | PMID:28089576 | MGI |
| GO:0005515 protein binding | IPI | PMID:28089576 (PR:P70336, PR:Q9JKF1, UniProtKB:P46940, UniProtKB:Q62868), PMID:28209736 (PR:Q99KW3) | MGI |
| GO:0005829 cytosol | TAS | Reactome:R-MMU-9659536, Reactome:R-MMU-9663360 | Reactome |

So the two "mechanism" papers behind almost every human row are
PMID:26544938 (Cell 2015) and PMID:30936319 (PNAS 2019), both from the
Petit laboratory, and the two "cytoskeleton" papers are PMID:28209736 and
PMID:28089576, both from the Schwander laboratory. The two laboratories
disagree about where pejvakin is and what it does, and that disagreement
is the main interpretive problem in this entry.

## PANTHER / PAINT

`interpro/panther/PTHR15207/PTHR15207-paint.tsv` is the PAINT extract for
the family. Compared item by item with the GOA `WITH/FROM` and `DATE`
columns:

```
PTHR15207	PTN000717083	GO:0043025	C	IBD	false	MGI:MGI:2685847	taxon:40674	20170601
PTHR15207	PTN000717083	GO:0007605	P	IBD	false	MGI:MGI:2685847	taxon:40674	20170601
PTHR15207	PTN001443877	GO:0005737	C	IBD	false	MGI:MGI:2685847	taxon:32524	20201205
PTHR15207	PTN002689666	GO:0016020	C	IBD	false	UniProtKB:O60443	taxon:117571	20260508
PTHR15207	PTN002689666	GO:0022829	F	IBD	false	UniProtKB:O60443	taxon:117571	20260508
PTHR15207	PTN002689666	GO:0141201	P	IBD	false	UniProtKB:O60443	taxon:117571	20260508
```

- PTN000717083 (GO:0043025, GO:0007605) is seeded by exactly
  `MGI:MGI:2685847` and dated 20170601; the two human IBA rows for those
  terms carry `MGI:MGI:2685847|PANTHER:PTN000717083` and `DATE` 20170601.
  Seed list and date agree item for item; the extract neither adds nor
  drops a seed and does not post-date the rows.
- PTN001443877 (GO:0005737) is seeded by exactly `MGI:MGI:2685847` and
  dated 20201205; the human cytoplasm IBA row carries
  `MGI:MGI:2685847|PANTHER:PTN001443877` and `DATE` 20201205. Same
  agreement.
- PTN002689666 carries the pore-forming claims (`GO:0016020`,
  `GO:0022829` wide pore channel activity, `GO:0141201`) seeded by human
  GSDME `UniProtKB:O60443` at `taxon:117571`; PJVK receives none of them,
  i.e. PAINT already places the pore-forming function inside the
  gasdermin-E branch and not above pejvakin. This is the single most
  useful fact in the extract for this review and it argues directly
  against the InterPro2GO `GO:0012501` row.
- No PAINT loss (no negated row) is recorded anywhere in the family, so no
  kept row sits under a loss.

`PTHR15207-entries.csv` lists five representative members (human and mouse
GSDME, horse GSDME, mouse and human pejvakin); it is a representative
subset, not the PAINT extract, and is cited only as a lead on family
composition. `data.pantherdb.org` is blocked in this environment, so the
tree itself (`just phylo`) could not be fetched and no
`PJVK-phylo.yaml` exists; every IBA row here is kept rather than
overruled, so no tree quote is required.

## Reactome

`PJVK-uniprot.txt` cross-references Reactome `R-HSA-9662360` (Sensory
processing of sound by inner hair cells of the cochlea) and
`R-HSA-9662361` (Sensory processing of sound by outer hair cells of the
cochlea). Neither has a cached entry under `reactome/` in this checkout
(`ls reactome/R-HSA-96623*.md` returns nothing), so nothing is quoted from
them. GOA carries no Reactome row on Q0ZLH3 at all, although the mouse
orthologue has two Reactome `TAS` `GO:0005829` cytosol rows; the absence of
the corresponding human rows is a curation asymmetry worth a question, not
a defect in this entry.

## Key papers

### PMID:26544938 — Delmaghani et al., Cell 2015 (abstract only in cache; `full_text_available: false`)

The founding mechanistic paper. Mouse `Pjvk(-/-)` plus human patients.
[source: PMID:26544938 "Subcellular analysis revealed that pejvakin is associated with peroxisomes and required for their oxidative-stress-induced proliferation."]
[source: PMID:26544938 "Direct sound or electrical stimulation show that the cochlear sensory hair cells and auditory pathway neurons of Pjvk(-/-) mice and patients are exceptionally vulnerable to sound."]
[source: PMID:26544938 "Noise exposure rapidly upregulates Pjvk cochlear transcription in wild-type mice and triggers peroxisome proliferation in hair cells and primary auditory neurons."]
[source: PMID:26544938 "Pjvk(-/-) cochleas display features of marked oxidative stress and impaired antioxidant defenses, and peroxisomes in Pjvk(-/-) hair cells show structural abnormalities after the onset of hearing."]

Note on species: the hypervulnerability result covers mice *and* patients,
so that part is human as well as rodent; the subcellular localisation
sentence does not state its species and the abstract's experimental system
is the mouse, so the peroxisome association is recorded here as rodent.
The abstract says "associated with peroxisomes", not "in the peroxisomal
membrane"; the membrane wording appears only in the curated UniProt line.

### PMID:30936319 — Defourny et al., PNAS 2019 (abstract only; `full_text_available: false`)

The mechanism. Mouse plus transfected cells.
[source: PMID:30936319 "sound overstimulation induces an early and rapid selective autophagic degradation of peroxisomes (pexophagy) in auditory hair cells from wild-type, but not pejvakin-deficient (Pjvk-/-), mice"]
[source: PMID:30936319 "Noise overexposure triggers recruitment of the autophagosome-associated protein MAP1LC3B (LC3B; microtubule-associated protein 1 light chain 3β) to peroxisomes in wild-type, but not Pjvk-/-, mice."]
[source: PMID:30936319 "We also show that pejvakin-LC3B binding involves an LC3-interacting region within the predicted chaperone domain of pejvakin."]
[source: PMID:30936319 "cysteine mutagenesis experiments demonstrated the requirement for both C328 and C343, the two cysteine residues closest to the C terminus of pejvakin, for reactive oxygen species-induced pejvakin-LC3B interaction and pexophagy"]
[source: PMID:30936319 "They suggest that pejvakin acts as a redox-activated pexophagy receptor/adaptor, thereby identifying a previously unknown function of gasdermin family proteins."]

The human relevance is unusually direct. Residues 328 and 343 of the human
sequence are both cysteines (counted on the `SQ` block of
`PJVK-uniprot.txt`: positions 301-352 read
`NHNIPKGPCILCGMGNFKRETVYGCFQCSVDGQKYVRLHAVPCFDIWHKRMK`, giving C309,
C312, C325, C328 and C343), and C343S is a recorded DFNB59 variant
(`FT VARIANT 343 /note="C -> S (in DFNB59; dbSNP:rs569088856)"`,
PMID:22617256 and PMID:35052489). So the residue the mouse work shows to
be needed for the ROS-triggered LC3B interaction is the residue whose
substitution causes progressive deafness in humans.

### PMID:28209736 — Kazmierczak et al., J Neurosci 2017 (abstract only; `full_text_available: false`)

The competing localisation.
[source: PMID:28209736 "Pejvakin binds to and colocalizes with the rootlet component TRIOBP at the base of stereocilia in injectoporated hair cells, a pattern that is disrupted by deafness-associated PJVK mutations."]
[source: PMID:28209736 "loss of pejvakin in hair cells, but not in neurons, causes profound hearing loss and outer hair cell degeneration in mice"]
[source: PMID:28209736 "pejvakin localizes to stereociliary rootlets in hair cells and is required for stereocilia maintenance and mechanosensory function of the hair bundle"]
[source: PMID:28209736 "we demonstrate that pejvakin in auditory neurons is not essential for normal hearing in mice"]

Two things follow. First, the localisation is of *injectoporated*
(exogenously delivered) protein in native hair cells — better than a
heterologous cell line, weaker than endogenous staining, and the authors
themselves say "candidate" in the title. Second, the structure described is
the **stereociliary** rootlet, at the base of stereocilia. Stereocilia are
actin-based projections with no basal body, whereas `GO:0035253` ciliary
rootlet is defined (QuickGO, verbatim) as "A cytoskeleton-like structure,
originating from the basal body at the proximal end of a cilium, and
extending proximally toward the cell nucleus. Rootlets are typically 80-100
nm in diameter and contain cross striae distributed at regular intervals of
approximately 55-70 nm." `GO:0120044` stereocilium base is defined as "The
tapered base of the stereocilium adjacent to where it joins the hair cell
body. This region contains a rootlet comprised of bundled actin filaments
which spans the joint and stabilizes the stereocilium." MGI made *both*
rows from this one paper; only the second fits what the paper reports.
QuickGO ancestry confirms that `GO:0035253` is under `GO:0005929` cilium
(`ancestors` for GO:0035253 include GO:0005929), so the cilium IEA row is
downstream of the same reading.

### PMID:28089576 — Harris et al., Neuroscience 2017 (`full_text_available: true`)

Source of the mouse cortical actin cytoskeleton IDA. The relevant result,
quoted from the full text rather than the abstract:
[source: PMID:28089576 "When co-expressed in HeLa cells, Gsdm-PJVK-FLAG and IQGAP1-GFP co-localized along cortical actin filaments around the cell periphery"]
That is an overexpressed N-terminal fragment (aa 1-240) of pejvakin plus
overexpressed GFP-IQGAP1 in a heterologous cell line; "cortical" appears
nowhere else in the paper. The same paper also reports, against the
neuronal story:
[source: PMID:28089576 "By in situ hybridization, we detected Pjvk expression in sensory hair cells (Fig. 1B and C, arrowheads) of the cochlea at postnatal (P) day 4 but not in spiral ganglion neurons (asterisks)."]
and notes the targeting problem explicitly:
[source: PMID:28089576 "although no peroxisomal targeting sequence has been detected in its primary sequence"]

### PMID:23407324 — Liu et al., Cochlear Implants Int 2013 (abstract only)

The only human localisation study.
[source: PMID:23407324 "The expression of pejvakin was located in the cell bodies of all spiral ganglion neurons rather than the nerve fibers that were labeled with Tuj 1 antibody."]
[source: PMID:23407324 "No labeling was seen in the structures within the organ of Corti and the stria vascularis."]
Surgically obtained human cochleae with normal preoperative thresholds.
This supports `GO:0043025` neuronal cell body directly in human, and at the
same time fails to find pejvakin in human hair cells — the mirror image of
Harris et al.'s mouse in situ result. It is the human line that the two
`GO:0043025` rows have been lacking.

### PMID:34996441 — Angosto-Bazarra et al., BMC Biol 2022 (`full_text_available: true`)

Decides the gasdermin question with human protein.
[source: PMID:34996441 "The predicted lack of pore forming functionality of hs-PJVK was confirmed through ectopic expression of the full length of hs-PJVK or its N-terminal sequence up to the E235 residue in HEK293 cells."]
[source: PMID:34996441 "This did not induce loss of membrane integrity, loss of membrane pores, or cell death as was evidenced by measurements of Yo-Pro-1 uptake, LDH release, or IL-1β release (in stable HEK293 cells for IL-1β expression)"]
[source: PMID:34996441 "Given that homo-oligomerization is essential for pore formation, this suggests that PJVK is a membrane protein which does not form pores, a finding that is congruent with the established role of PJVK in peroxisomes/peroxophagy"]
[source: PMID:34996441 "We show that pejvakin from cartilaginous fish and mammals lost the pore-forming functionality and thus its role in cell lysis."]
This is a readable, human, negative result against the InterPro2GO
`GO:0012501` programmed cell death row. Note that the same sentence has a
positive half — "PJVK is a **membrane protein**" — which is the only line in the
cached literature arguing for membrane engagement, so it is quoted and answered
on the first `GO:0005778` MODIFY row rather than left standing: the residue
comparison it rests on (66% of the family's lipid-binding residues, 47% of its
membrane-insertion residues, 26% of its oligomerisation residues) is a
lipid-binding and insertion motif inherited from a lytic family, which is
neither the transmembrane segment nor the tail anchor that
`projects/ORGANELLES.md` rule 10 requires, and the same paper's assays find no
permeabilisation at all. Whether the residual fold binds peroxisomal lipid is
carried as a `suggested_questions` entry. Note also the arithmetic: 47% is not
"most", so the review says "two thirds of the lipid-binding residues and about
half of the membrane-insertion residues" wherever this comparison is summarised.

### PMID:17329413 — Schwander et al., J Neurosci 2007 (`full_text_available: true`)

The *sirtaki* allele.
[source: PMID:17329413 "We conclude that the mechanical activity of outer hair cells across the entire analyzed frequency spectrum is functionally impaired in sirtaki mice."]
[source: PMID:17329413 "The mutation creates a stop codon, which leads to the deletion of the last 62 amino acids of the predicted 352 amino acid-containing protein"]
[source: PMID:17329413 "pejvakin contains in its C-terminal portion a domain with weak homology to zinc-fingers"]
The last line is the basis for calling the C-terminus a zinc finger; UniProt
records no `ZN_FING` feature, so "weak homology" is the accurate wording.

### PMID:41556359 — Marcos-Almaraz et al., Genesis 2026 (abstract only)

A partial challenge to the localisation.
[source: PMID:41556359 "In order to further clarify the localization of Pjvk, we introduced amino- and carboxy-terminal tags in its cDNA which failed to confirm its presence in peroxisomes but is likely to be due to mis-targeting of the protein."]
[source: PMID:41556359 "Our study thus confirms the requirement of Pjvk for maintenance of hair cells and intact hearing and a specific role in peroxisomes upon exposure to cellular stress."]
[source: PMID:41556359 "A cell line carrying a deletion of Pjvk exon 3 revealed upregulation of the peroxisomal enzyme catalase upon oxidative stress."]
The authors discount their own negative, but a tagged construct that does
not reach peroxisomes is a second reason (after the absent PTS) to keep the
peroxisome claim at the organelle root rather than at the membrane.

### PMID:36278489 — Lee et al., JCI Insight 2022 (`full_text_available: true`)

Therapeutic proof of concept, and a caution about the cell-type question.
[source: PMID:36278489 "We observed robust exogenous pejvakin expression in the hair cells and neurons of the cochlea and vestibular organs."]
[source: PMID:36278489 "Pejvakin is expressed in inner hair cells (IHCs), outer hair cells (OHCs), supporting cells, and SGNs in the inner ear"]
Anc80L65-delivered PJVK restored spiral ganglion neuron density, hair cells and
balance function in Pjvk p.G292R knock-in mice, with partial hearing recovery.
Because the vector transduces hair cells and neurons together, the rescue cannot
tell which population needs the protein, so it does not resolve the dispute
above. Cited in the review on the cell-type knowledge gap only.

### Human genetics

The entry's `CC -!- DISEASE` block cites nine DFNB59 reports with
`ECO:0000269` (PMID:16804542, 17301963, 17329413, 17373699, 17718865,
22617256, 25631766, 26544938, 35052489).
PMID:22617256 adds the conservation argument for the key residue:
[source: PMID:22617256 "The p.C343 residue is fully conserved among orthologs from different vertebrate species."]
PMID:35052489 is the largest recent cohort and frames the phenotype split:
[source: PMID:35052489 "Phenotypes are not homogeneous, as a few subjects show auditory neuropathy spectrum disorder (ANSD), while others show cochlear hearing loss."]
Human genetic evidence of this kind shows that the gene is *required*; on
its own it does not say which process the protein participates in. Every
process verdict below therefore rests on the mouse and cell experiments,
with the genetics used to argue that the same residues and the same
requirement hold in human.

## The auditory-neuropathy versus hair-cell question

- Petit laboratory: pejvakin is in hair cells **and** auditory pathway
  neurons; noise triggers peroxisome proliferation in both
  (PMID:26544938); patients and mice are both hypervulnerable to sound.
- Schwander laboratory: `Pjvk` transcript is in hair cells and not in
  spiral ganglion neurons (PMID:28089576, in situ and qPCR); deleting
  pejvakin in hair cells but not in neurons causes the hearing loss
  (PMID:28209736).
- Human: pejvakin protein is in spiral ganglion neuron cell bodies and was
  not detected in the organ of Corti (PMID:23407324).
- Clinically both phenotypes occur, and the split tracks allele type rather
  than being an artefact: missense `p.T54I`/`p.R183W` give ANSD-like
  findings, truncating alleles give cochlear loss (PMID:35052489,
  PMID:17329413).

For GO purposes the consequence is narrow: the `located_in GO:0043025`
claim is well supported in two species including human, while the
`is_active_in GO:0043025` claim that the PANTHER node propagated rests on a
localisation IDA and is contradicted in mouse by the cell-type-specific
deletions. That is a qualifier problem, not a reason to drop the row.

## Verdict summary (22 rows)

- ACCEPT (8): `GO:0007605` x2, `GO:0000302` x2, `GO:0000425` x2,
  `GO:1900063` x2.
- MODIFY (3): all three `GO:0005778` peroxisomal membrane rows to
  `GO:0005777` peroxisome.
- KEEP_AS_NON_CORE (3): `GO:0043025` x2, `GO:0120044` x1.
- TOO_GENERAL (2): both `GO:0005737` cytoplasm rows.
- MARK_AS_OVER_ANNOTATED (3): `GO:0005929` cilium, `GO:0035253` ciliary
  rootlet, `GO:0030864` cortical actin cytoskeleton.
- REMOVE (3): `GO:0012501` programmed cell death, `GO:0097468` x2.
- NEW (1): `GO:0160247` autophagy cargo adaptor activity, ISS, donor
  `UniProtKB:Q0ZLH2`.

### Why `GO:0005778` goes to the root

The row's own evidence is the mouse `GO:0005778` IDA from PMID:26544938,
whose abstract says "associated with peroxisomes". UniProt's own curated
note hedges the membrane reading:
`Note=Associates with the peroxisomal membrane; it is unclear whether it is
embedded or just associated with the peroxisomal membrane.` The protein has
no transmembrane feature, no tail anchor and no PTS, no integral
peroxisomal partner has been named that tethers it, the recruitment is
redox-regulated rather than constitutive, and a tagged construct failed to
reach peroxisomes (PMID:41556359). `projects/ORGANELLES.md` rule 10 requires
"the protein's own TM or tail anchor plus the endogenous protein at the
peroxisome" for `GO:0005778`, and rule 7's tethering route needs a named
integral partner whose loss releases the protein. Neither is met, so the
claim belongs at `GO:0005777`. Generalising a term that is overly specific
for its own evidence is the `MODIFY` case in the `ActionEnum` docstring, and
`GO:0005777` is an ancestor of `GO:0005778` (QuickGO ancestry: GO:0005778's
ancestors include GO:0005777), so a `NEW GO:0005777` row would have been
barred by CLAUDE.md's ancestor/descendant rule. GO has no cytoplasmic-side
peroxisomal membrane term (searched QuickGO for "cytoplasmic side of
peroxisomal membrane": the hits are `GO:0098562` cytoplasmic side of
membrane, `GO:0098574` lysosomal, `GO:0098548` Golgi, `GO:0010009`
endosome, `GO:0009898` plasma membrane — none peroxisomal), which matches
what `projects/ORGANELLES.md` rule 7 already records; no term is proposed
here because the membrane association itself is unresolved.

### Why `GO:0097468` is removed rather than kept

`GO:0097468` is defined (QuickGO, verbatim) as "Cell death resulting from
activation of endogenous cellular processes and occurring as a result of a
reactive oxygen species stimulus." The evidence behind the mouse IMP is
that `Pjvk-/-` hair cells die after noise while wild-type cells, which
perform pejvakin-dependent pexophagy, do not. Pejvakin is therefore what
**prevents** the death, and `involved_in` the death process inverts the
sign. The live GO terms for the correct direction are limited:
`GO:1903201` regulation of oxidative stress-induced cell death and
`GO:1903202` negative regulation of oxidative stress-induced cell death are
both **obsolete** (checked in QuickGO: `isObsolete: true` for both), so
neither can be a `MODIFY` target; `GO:1902176` negative regulation of
oxidative stress-induced intrinsic apoptotic signaling pathway asserts an
apoptotic signalling pathway that no paper has shown here. No replacement is
proposed, and no `NEW` negative-regulation row is proposed either: pejvakin's
own work is removing damaged peroxisomes, and cell survival is the downstream
consequence, which CLAUDE.md's `NEW` bar excludes as an indirect effect. The
question is raised for the GO editors instead.

### Curation gaps noticed (for the notes, not for `knowledge_gaps`)

- Mouse Q0ZLH2 carries no `GO:0160247` autophagy cargo adaptor activity row
  even though PMID:30936319 is the paper that establishes it and is already
  cited on the mouse `GO:0000425` and `GO:1900063` rows. The human `NEW` row
  here is `ISS` from that orthologue under the repo's settled convention: ISS
  (`ECO:0000250`) records a curator's inference from a similar protein's
  experimental data, whereas `ISO` (`ECO:0000266`) would require the donor to
  carry the term. The donor's missing row is an MGI/UniProt curation gap.
- Mouse Q0ZLH2 has no molecular function row at all except five bare
  `GO:0005515` protein binding IPIs, and human Q0ZLH3 has none.
- The mouse orthologue carries two Reactome `TAS` `GO:0005829` cytosol rows
  with no human counterpart, although the human entry cross-references the
  two corresponding human Reactome pathways.
- MGI's `GO:0035253` ciliary rootlet row and its `GO:0120044` stereocilium
  base row come from the same paper and the same figure panel; only the
  latter matches the structure the paper describes.
- The two `GO:0005778` ISS rows (20200916, 20240508) are the same assertion
  from the same donor. The donor carries two `GO:0005778` rows of its own
  (an IDA and a SubCell IEA), so the pair plausibly reflects one transfer per
  donor annotation rather than a curator error; it is filed as a `SUSPECTED`
  duplicate query, not a confirmed defect, and the review collapses the pair
  by giving both rows the same verdict.

## Assessment of the Affinage record

`PJVK-deep-research-affinage.md` (run 2026-06-10,
`self_evaluation_pairwise: loss`, 5 discoveries, 6 citations) is thin and
systematically skewed towards the human genetics literature. What it gets
right: the 352-residue length, the DFNA5/GSDME paralogy, the localisation to
cell bodies of afferent auditory pathway neurons, the hair-cell plus
supporting-cell distribution, the p.C312Wfs*19 residue (position 312 of the
human sequence is indeed a cysteine), and the AAV rescue result
(PMID:36278489). What it misses or misstates:

1. **It omits the peroxisome entirely.** Neither PMID:26544938 (Cell 2015)
   nor PMID:30936319 (PNAS 2019) is cited, and its own mechanism profile
   records `molecular_activity: (none)`, `localization: (none)`,
   `pathway (Reactome): (none)`, `partners: (none)`. It then states "The
   biochemical activity of pejvakin at the molecular level has not been
   characterized in the available corpus", which is true of its corpus and
   false of the literature: the pexophagy receptor/adaptor mechanism, the
   MAP1LC3B interaction and the two required cysteines were published in
   2019. This is the record's main defect and it is filed as a
   `MISSING_STATEMENT` against AFFINAGE.
2. **It calls the C-terminal region a "zinc-finger domain" without
   qualification.** PMID:17329413 describes "a domain with weak homology to
   zinc-fingers"; UniProt records no `ZN_FING` feature and no metal binding
   has been measured. The claim is a lead, not an established domain.
3. **Its 2007 row is one-sided on cell type.** It states the protein "is
   required for hair cell function as well as neural function" on the basis
   of the human truncating-mutation phenotype; the direct cell-type evidence
   (PMID:28209736, PMID:28089576, PMID:23407324) is not cited, and that
   evidence points the other way in each species.

Nothing in the record was used as the sole support for a verdict. It is
cited on the two `GO:0043025` rows, where its neuronal-cell-body narrative
is accurate and matches both the mouse IDA and the human IHC study.

## Suggested questions and experiments

Carried into the review file: whether GO should restore a live
negative-regulation term for oxidative-stress-induced cell death; whether
InterPro should narrow IPR042377 or drop its `GO:0012501` mapping; whether
MGI's ciliary rootlet row should be repointed; whether the `is_active_in`
qualifier on the PANTHER neuronal cell body node should be weakened; and
what holds a protein with no TM, no tail anchor and no PTS on the
peroxisomal surface.
