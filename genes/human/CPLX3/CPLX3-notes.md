# CPLX3 (human, UniProtKB:Q8WVH0) — research notes

Reviewer working notes for the GO annotation review. Everything here is my own
synthesis; the provider record `CPLX3-deep-research-affinage.md` is a separate,
unedited source and is assessed in `references[].reference_review` of the review file.

## 1. The protein, read off its own record

From `CPLX3-uniprot.txt` (UniProt 2026_04, entry version 150):

- 158 aa precursor, `SQ   SEQUENCE   158 AA;  17557 MW;`. `CHAIN 1..155` plus
  `PROPEP 156..158` ("Removed in mature form"), i.e. the C-terminal `-HVM` of the
  CAAX box is cleaved. `MOD_RES 155` cysteine methyl ester and `LIPID 155`
  S-farnesyl cysteine, both `ECO:0000250|UniProtKB:Q8R1B5`. Human sequence ends
  `...SAEKCHVM`, so the CAAX box is C155-H156-V157-M158 and the farnesylated cysteine
  is Cys155. Reim et al. describe their mouse mutant as "C156S in CPX III"; the mouse
  entry Q8R1B5 is also 158 aa and also ends with the cysteine at 155, so the paper's
  number matches neither entry and is presumably numbered on their EGFP-fusion
  construct. Do not carry either number across — state Cys155 for this entry only.
- No transmembrane segment: `grep -c '^FT   TRANSMEM'` returns 0. Two MobiDB-lite
  disordered regions (13–47, 74–99) and one coiled coil (39–74). So the protein is a
  small, largely disordered, singly lipid-anchored peripheral protein.
- Every functional and localisation statement in the entry is `By similarity` from
  mouse Q8R1B5: FUNCTION, SUBUNIT ("Binds to the SNARE core complex containing
  SNAP25, VAMP2 and STX1A"), SUBCELLULAR LOCATION ("Synapse ... Cell membrane;
  Lipid-anchor"), PTM ("Farnesylation mediates presynaptic targeting"). **There is
  no human experimental statement in the record.** `PE 1: Evidence at protein level`
  rests on proteomics (`KW ... Proteomics identification`), which is not evidence of
  function.
- Family: `DR   InterPro; IPR008849; Synaphin.`, `DR   PANTHER; PTHR16705; COMPLEXIN`,
  subfamily `PTHR16705:SF5; COMPLEXIN-3`. `SIMILARITY: Belongs to the complexin/synaphin family.`
- `DR   HPA; ENSG00000213578; Group enriched (brain, heart muscle, lymphoid tissue,
  prostate, retina).` — pancreas is **not** on that list (relevant to the insulin row below).

## 2. GOA inventory (counted from `CPLX3-goa.tsv`)

20 data rows, 16 distinct GO terms, 7 BP / 10 CC / 3 MF. By evidence code:
6 IBA, 13 IEA, 1 ISS. By reference:

| reference | n | what it is |
|---|---|---|
| GO_REF:0000033 | 6 | PAINT/IBA, GO_Central |
| GO_REF:0000107 | 10 | Ensembl Compara ortholog projection from mouse Q8R1B5 |
| GO_REF:0000120 | 2 | UniProt combined automated annotation (SubCell keyword + ortholog) |
| GO_REF:0000002 | 1 | InterPro2GO, IPR008849 |
| GO_REF:0000024 | 1 | UniProt curator ISS from Q8R1B5 |

Four terms appear on two rows each (GO:0000149, GO:0016079, GO:0031630, GO:0045202),
always under two different evidence codes. `sort | uniq -d` over the data rows returns
nothing, so **there is no byte-identical duplicate row** and no DUPLICATE_ASSERTION
defect is warranted.

**No experimental row of any kind on the human gene.** No ND row either, so the
NO_DATA policy does not apply here.

## 3. Where every row actually comes from

### 3.1 The PAINT nodes (checked against the local export)

`interpro/panther/PTHR16705/PTHR16705-paint.tsv` carries exactly six IBD rows, matching
the six IBA rows one for one, on two nodes:

- **PTN000422952** (`taxon:33213`, Bilateria): GO:0043195 (20170509), GO:0031630
  (20240402), GO:0050804 (20241120), GO:0016079 (20260828).
- **PTN001047612** (`taxon:6072`, Eumetazoa): GO:0031201 and GO:0000149 (both 20210905).

Seed lists compared item by item against each row's WITH/FROM column: identical in
every case, the GOA column additionally carrying the node CURIE itself (which the
export holds in its own `node` column). **One date discrepancy:** the export's
GO:0016079 line is dated 20260828 while the GOA row is dated 20250903, i.e. the extract
post-dates the row; the seed set is nevertheless the same five ids. The other five
lines carry the same date as their GOA rows.

Seeds resolved (NCBI eutils; FlyBase, ZFIN, RGD and Alliance are unreachable here):

- `MGI:MGI:104726` → **mouse Cplx2** (GeneID 12890; confirmed from the gene XML's
  `<Dbtag_db>MGI</Dbtag_db> … MGI:104726`). A loose eutils text search for the bare
  string "MGI:MGI:104726" returns Pik3cb — that is a search artefact, not the mapping.
- `MGI:MGI:104727` → mouse **Cplx1** (GeneID 12889)
- `MGI:MGI:2384571` → mouse **Cplx3** (GeneID 235415) — the gene's own one-to-one orthologue
- `MGI:MGI:2685803` → mouse **Cplx4** (GeneID 225644)
- `FB:FBgn0041605` → *Drosophila melanogaster* **cpx** (GeneID 64877, locus `cpx`, "complexin")
- `ZFIN:ZDB-GENE-060526-116` → zebrafish **cplx4a** (GeneID 768157, "complexin 4a")
- `RGD:70944` → rat **Cplx1** (`UniProtKB:P63041`, CPLX1_RAT); `RGD:70945` → rat
  **Cplx2** (`UniProtKB:P84087`, CPLX2_RAT). rest.rgd.mcw.edu is refused by this
  environment's network policy, but **EBI dbfetch is reachable** and carries the RGD
  cross-reference in the UniProt XML:
  `https://www.ebi.ac.uk/Tools/dbfetch/dbfetch?db=uniprotkb&id=P63041,P84087&format=uniprotxml&style=raw`
  returns `<dbReference type="RGD" id="70944">` on P63041 and `id="70945"` on P84087
  (2026-12-25). Both appear on the two PTN001047612 rows and on GO:0016079. This
  matters for the GO:0031201 verdict: rat Cplx2 is not just an identifier that resolves,
  it carries `GO:0031201` `part_of` by **IDA from PMID:11751907 (RGD)** and a second RGD
  IDA from PMID:19132534, so two of that row's three gene seeds have experimental rows of
  their own (see § "The one MARK_AS_OVER_ANNOTATED").

`PTHR16705-entries.csv` (22 lines; a representative-entry subset, so a lead and not
proof) places human Q8WVH0 and mouse Q8R1B5 together in subfamily **PTHR16705:SF5
COMPLEXIN-3**, with CPLX1 in SF6, CPLX2 in SF9 and CPLX4 in SF7. That is consistent
with MGI:MGI:2384571 being the one-to-one orthologue seed, and with human CPLX3 sitting
inside the clade both nodes span.

### 3.2 The donor: mouse Cplx3 (UniProtKB:Q8R1B5), read in QuickGO

QuickGO returns 80 annotations on Q8R1B5 (descendant-inclusive counting is not in play
here: this is the raw annotation list for the accession). Every one of the ten human
GO_REF:0000107 rows, the two GO_REF:0000120 rows and the one ISS row has a matching
row on the donor, so Ensembl and UniProt projected faithfully and the defects below sit
on the mouse rows, not on the projection:

| term | mouse evidence | assigned by | reference |
|---|---|---|---|
| GO:0000149 SNARE binding | IDA | MGI | PMID:15911881 |
| GO:0005326 neurotransmitter transmembrane transporter activity | **IMP** | **UniProt** | PMID:15911881 |
| GO:0005829 cytosol | IDA | MGI | PMID:15911881 |
| GO:0005886 plasma membrane | IDA | MGI | PMID:15911881 |
| GO:0016020 membrane | IDA | UniProt | PMID:15911881 |
| GO:0016079 synaptic vesicle exocytosis | IMP | UniProt | PMID:15911881 |
| GO:0030073 insulin secretion | **IMP** | **UniProt** | PMID:15911881 |
| GO:0030672 synaptic vesicle membrane | IDA/IMP/IEP | **SynGO** | PMID:15911881 |
| GO:0048787 presynaptic active zone membrane | IDA/IMP/IEP | **SynGO** | PMID:15911881 |
| GO:0098684 photoreceptor ribbon synapse | IDA/IMP | **SynGO** | PMID:27239031 |
| GO:0031630 reg. SV fusion to PAZ membrane | IDA/IMP | **SynGO** | PMID:27239031 |
| GO:0045202 synapse | IDA / EXP | MGI / UniProt | PMID:15911881 / PMID:22694764 |

Assigners were read off QuickGO's `assignedBy` field, not assumed: the synaptic CC and
GO:0031630 rows are **SynGO**, the two bad MF/BP rows are **UniProt**, and the 2005
localisation and binding rows are **MGI**.

The donor also carries two rows that did **not** project and are worth recording:
`GO:0046928 regulation of neurotransmitter secretion` (IDA, MGI, PMID:15911881,
`acts_upstream_of_or_within`) and `NOT|located_in GO:0005634 nucleus` (IDA, MGI, same
paper — the HEK293 imaging showed wild-type CPX III "excluded from the nucleus").

**ISS donor check (the settled convention cuts both ways).** The human ISS row
(GO:0045202, GO_REF:0000024, WITH/FROM `UniProtKB:Q8R1B5`) transfers a term the donor
**does** carry, twice over (MGI IDA from PMID:15911881 and a UniProt EXP from
PMID:22694764), and the donor also carries four descendants of it (GO:0098684,
GO:0048787, GO:0043195, GO:0030672). ISO would therefore also fit. I keep ISS because
GO_REF:0000024 is by definition a curator's sequence-similarity judgement and recoding
somebody's documented curation route is not a claim this review can support.

### Human / mouse sequence comparison (my own check)

Mouse Q8R1B5 was fetched from EBI dbfetch
(`https://www.ebi.ac.uk/Tools/dbfetch/dbfetch?db=uniprotkb&id=Q8R1B5&format=fasta&style=raw`)
and compared position by position with the SQ block of `CPLX3-uniprot.txt`. Both are
158 aa, no gaps needed:

- **151/158 identical = 95.6 %.**
- The seven differences are T7S, M94L, E118D, N133D, G135S, A143T, V157I (human first).
- None lies inside the predicted coiled coil at 39–74 that carries the SNARE-binding
  helix. The only difference inside the CAAX box is V157I, at an `A` position; the
  cysteine (155) and the terminal methionine (158) that specifies farnesylation rather
  than geranylgeranylation are identical.

This is a stronger statement than the one the founding paper makes ("over 91% identity
at the amino acid level", for CPX III and IV orthologues together), and it is the basis
for treating mouse evidence as transferable here while still labelling it as rodent.

## 4. Literature

Papers read and cached. Full-text availability was checked with
`grep full_text_available: publications/PMID_*.md` before any "abstract only" wording:
15911881 **true**, 27239031 **true**, 37892145 **true**, 32783205 **true**,
38481472 **true**; 19386896 **false**, 25740533 **false**, 22694764 **false**,
27335398 **false**, 15126625 **false**.

### PMID:15911881 — Reim et al. 2005, J Cell Biol (full text). The founding paper.

Cloned CPX III/IV, mouse and human. Nearly every experimental row on the mouse
orthologue traces to it. What it actually shows:

- Expression: [source: PMID:15911881 "CPXs I and II mRNAs were found in brain and retina whereas CPXs III and IV transcripts were only detectable in retina (Fig. 2 A)."]
  and at protein level `["CPX III was most strongly expressed in rat retina and much less in rat brain (Fig. 3 B)"]` (rat).
- Retinal localisation: `["The merge of the stainings confirms the presence of CPX III at cone (G, arrows) and rod ribbon synapses, and of CPX IV at rod ribbon synapses (H)."]` (mouse).
- Fractionation (rat cortex): `["CPX III is associated with both, the cytosolic synaptic fraction (LS2) and membranes, where it is enriched in the light membrane pellet (P3) but also detectable in the crude synaptic vesicular fraction (LP2), and in synaptic membranes (LP1 and SPM; Fig. 3 E)"]`.
- Farnesylation in vivo: `["only wt proteins were 14C-labeled (Fig. 6, top), indicating that CPXs III and IV are farnesylated in vivo"]`; heterologous distribution `["wt CPXs III and IV were partially plasma membrane associated, present in granular structures in the cytosol, and excluded from the nucleus"]`; targeting `["These data indicate that CPXs III and IV are specifically targeted to synaptic terminals in a farnesylation dependent manner."]`.
- SNARE binding: `["CPXs I and III bound similar amounts of syntaxin 1, SNAP-25, and synaptobrevin 2"]` (GST-mCPX III cosedimentation from rat brain and retina extracts; syntaxin 3 also bound).
- Function: rescue of Cplx1/Cplx2 DKO mouse hippocampal autapses — `["fully rescued CPX I/II DKO neurons, demonstrating that CPXs III and IV can act as positive regulators of neurotransmitter release in hippocampal neurons"]`.

What it does **not** contain (checked by grep over the whole cached full text):
`insulin` 0 hits, `islet|pancrea|beta.cell|INS-1|MIN6` 0 hits, `transmembrane` 0 hits.
That is the basis of the two REMOVE verdicts and their source defects.

### PMID:27239031 — Mortensen et al. 2016, Cell Reports (full text). The single-KO paper.

Mouse `Cplx3−/−`, rod bipolar (RB) → AII amacrine ribbon synapses in the **inner**
plexiform layer. Both signs measured in one preparation:

- Evoked release falls: `["At Cplx3−/− synapses, RB Ca currents (ICa) were unchanged, but EPSC amplitudes were reduced ~3-fold relative to WT (Figures 1A and 1B)."]`, and `["Thus, Cplx3 deletion disrupts nanodomain control of exocytosis."]`.
- Spontaneous release rises: `["Spontaneous mEPSC frequency was doubled at Cplx3−/− synapses, although mEPSC amplitude and time course were unchanged (Figures 2A–2C)."]`, concluded as `["We conclude that Cplx3 does not affect constitutive, Ca2+-independent exocytosis but rather exerts a clamping effect on spontaneous, Ca2+-mediated vesicle fusion."]`.

**Important for the GO:0098684 row.** This paper contains no photoreceptor
localisation: over the whole cached full text, `outer plexiform` 0 hits,
`immunostain` 0, `immunolab` 0, `antibod` 0, and the six `photoreceptor` hits are a
sentence about where coordinated multivesicular release is observed and the optics of
the light stimulus. SynGO nevertheless keyed its mouse `GO:0098684 photoreceptor ribbon
synapse` row to it. The *claim* is true (Reim 2005, Landgraf 2012), the *reference* is
the wrong one — filed as a WRONG_REFERENCE query against SynGO, PROBABLE and CHECK
rather than CONFIRMED, because a figure image could in principle carry staining the
extracted text does not name.

### PMID:27335398 — Babai et al. 2016, J Neurosci (abstract only). **Missing from Affinage.**

Cplx3/Cplx4 **double** KO, recordings from horizontal cells, i.e. the photoreceptor
output synapse. `["Our results indicate a suppressing and a facilitating action"]` of
Cplx3/4 on Ca2+-dependent tonic and evoked release respectively, plus
`["Cplx3/4 increased synaptic vesicle release evoked by electrical stimulation."]` and
`["Cplx3/4 decreased the frequency of tonic events and"]`. This is the paper behind
UniProt's human CC FUNCTION sentence about suppressing tonic activity and baseline
"noise" while facilitating evoked release. Being a DKO it cannot separate Cplx3 from
Cplx4 — that separation comes from Mortensen 2016 (Cplx3 alone) and Lux 2024 (Cplx4 alone).

### PMID:19386896 — Reim et al. 2009, J Cell Sci (abstract only).

Cplx3/Cplx4 single and double KO. `["and Cplx4, are specifically localized to retinal ribbon synapses."]`;
structural phenotype `["Cplx3 and Cplx4, with a significant proportion of photoreceptor terminals"]`
`["containing spherical free-floating ribbons."]`; conclusion
`["Our results show that Cplx3 and Cplx4 are essential regulators of"]` transmitter
release at retinal ribbon synapses, with behavioural vision deficits.

### PMID:22694764 — Landgraf et al. 2012, Eur J Neurosci (abstract only).

Refines the cell-type map, and it is the EXP source for the donor's GO:0045202 row:
`["We now show that rod spherules contain only Cplx 4."]`,
`["both Cplx 3 and Cplx 4 co-localize in cone pedicles"]`,
`["In the inner\nplexiform layer, Cplx 3 is present in rod bipolar cell terminals and in amacrine\ncell processes."]`,
and Cplx3 at the lobular appendages of AII amacrine cells. So **CPLX3's photoreceptor
pool is at cone pedicles, not rod spherules** — GO:0098684's definition ("a ribbon
synapse between a retinal photoreceptor cell (rod or cone) and a retinal bipolar cell",
QuickGO) covers cones, so the term still holds. This partially qualifies Reim 2005's
report of CPX III at rod ribbon synapses as well.

### PMID:25740533 — Vaithianathan et al. 2015, J Neurosci (abstract only).

Acute interference with the Cplx3 SNARE-binding domain in isolated mouse ON bipolar
terminals: `["The inhibitory peptide, but not control\npeptides, increased spontaneous synaptic vesicle fusion"]`,
consistent with `["acting as a brake on the SNARE complex to prevent spontaneous fusion"]`
while facilitating evoked release. Mortensen 2016 notes the peptide effect is ~10-fold
larger than the genetic one and attributes the difference to dissociation of the cells.

### PMID:37892145 — Nishad et al. 2023, Biomolecules (full text).

Reconstituted assay with **recombinant mouse** protein — `["We produced His6-Mm_Cpx III (clone pJM 480) and His6-Mm_Cpx IV (clone pJM 393)"]`,
so "Mm" = *Mus musculus*, not human. Direct binding:
`["Using a liposome co-flotation assay, we found that both Cpx III (Figure 4A,B) and Cpx IV (Figure 5A,B) bound to the fully assembled cis-SNARE complexes formed between syntaxin3B, SNAP25, and soluble VAMP2 (CDV)."]`
and direct clamping: `["When either Cpx III (Figure 4D,E) or Cpx IV (Figure 5D,E) was incubated with syntaxin3B-containing t-SNARE proteoliposomes and v-SNARE proteoliposomes, lipid mixing was reduced in a concentration-dependent manner."]`
This is the cleanest evidence that the protein itself, with no other machinery, acts on
the SNARE complex — it is what makes GO:0000149 a core function rather than a bystander
interaction.

### PMID:32783205 — Liu et al. 2021, J Comp Neurol (full text).

Cone-specific *Bmal1* knockout mouse. `["We found that CPLX3 expression level was decreased"]`
twofold, and `["that CPLX3 expression is regulated at the transcriptional level by the cone"]`
clock. **Direction matters:** CPLX3 is an *output* of the clock, not a component of it.
Affinage's grounding of a Reactome "Circadian clock" pathway on this gene inverts that.

### PMID:38481472 — Lux et al. 2024, Front Mol Neurosci (full text).

`["we established Complexin 4 as the predominant Complexin in the"]` light-dependent
regulation of release at **rod** photoreceptor ribbon synapses. Together with Landgraf
2012 this makes the rod pool Cplx4's and the cone pool Cplx3's. No new CPLX3 annotation
follows; it is the species/paralogue control for not reading rod data onto CPLX3.

### PMID:15126625 — Abderrahmani et al. 2004, J Cell Sci (abstract only).

`["Complexin I regulates glucose-induced secretion in pancreatic beta-cells"]`. Cited
only to name the complexin for which an insulin-secretion claim does exist. A Europe
PMC search of `TITLE_ABS:(complexin AND (insulin OR "beta cell" OR islet))` returns 10
records, all about complexin **1** or **2**; the same search restricted to
"complexin 3"/"complexin III"/CPLX3 returns one record, a nucleus-accumbens
transcriptomics paper with no insulin-secretion assay on this gene.

### Searched and not used

Europe PMC `TITLE_ABS:("complexin 3" OR "complexin III" OR CPLX3 OR Cplx3)` returns 45
records. The majority are subplate/layer-6b neuron marker papers (CPLX3 is a widely used
subplate marker) and 15q24 microdeletion case reports in which CPLX3 lies inside a
deleted interval with no gene-level attribution. PMID:20809954 (zebrafish cplx3/cplx4
targeting) is cached and identifies the ZFIN seed's family, but zebrafish cplx4a is not
this gene's orthologue and I did not build any verdict on it. The ALS preprint cited by
Affinage (`PMID:bio_10.1101_2025.08.26.672029`) is an unrefereed preprint with a
malformed identifier and is not annotatable.

## 5. Verdicts and why

**9 ACCEPT · 6 KEEP_AS_NON_CORE · 2 TOO_GENERAL · 2 REMOVE · 1 MARK_AS_OVER_ANNOTATED = 20.**
Terms carried on two rows get the same action on both (GO:0000149 ACCEPT/ACCEPT,
GO:0016079 ACCEPT/ACCEPT, GO:0031630 ACCEPT/ACCEPT, GO:0045202 non-core/non-core).

### The two REMOVEs

**GO:0005326 neurotransmitter transmembrane transporter activity.** The definition
(QuickGO, verbatim) is "Enables the directed movement of a neurotransmitter into, out
of or within a cell, or between cells." The protein has no transmembrane segment and
is anchored only by a C-terminal farnesyl cysteine; the donor row is a mouse UniProt
IMP from Reim 2005, which assays rescue of *release*, not transport, and never uses the
word transmembrane. This looks like the term being picked from a label that reads as
"neurotransmitter release" while its definition says transport across a membrane —
cause `LABEL_WITHOUT_DEFINITION`, CONFIRMED, DELETE_ROW against UniProt.

**GO:0030073 insulin secretion.** Same donor paper, same UniProt curation batch
(20060616), zero insulin content anywhere in its cached full text, and CPLX3 is not
expressed in pancreas on HPA's own tissue list in the entry. The insulin-secretion
claim belongs to CPLX1. CONFIRMED, DELETE_ROW against UniProt.

Both rows are Ensembl Compara projections of those two mouse rows; Ensembl copied them
faithfully, so the fix is upstream at UniProt and no defect is filed against Ensembl.

### The one MARK_AS_OVER_ANNOTATED

**GO:0031201 SNARE complex, `part_of`, IBA at PTN001047612.** The definition is explicit
about what the complex is made of: "a stable ternary complex consisting of a four-helix
bundle, usually formed from one R-SNARE and three Q-SNAREs". Complexin contributes no
helix to that bundle; it binds the assembled bundle, which is exactly GO:0000149 SNARE
binding, asserted on this gene twice and experimentally grounded on the orthologue.

Comparator check, run by term id so a false clean negative would show up. **The first run
was scoped wrongly**: `taxonId=9606,10090` excludes rat, and two of this row's three gene
seeds (`RGD:70944` rat Cplx1, `RGD:70945` rat Cplx2) are rat genes — a correctly executed
query over the wrong universe. Re-run with rat added (QuickGO,
`goId=GO:0031201&goUsage=exact&taxonId=9606,10090,10116` with experimental ECO codes,
2026-12-25): **121 annotations, 81 distinct gene/evidence/assigner combinations, 57
distinct gene/taxon pairs**. The cohort is still overwhelmingly the bundle's own
constituents — STX1A, STX3, STX4, STX5, STX6, STX7, STX11, STX12, STX16, STX17, SNAP23,
SNAP25, SNAP29, SNAP47, VAMP2, VAMP3, VAMP4, VAMP7, VAMP8, Vti1b, Bet1, Gosr2, Sec22b,
Use1, Ykt6, Napa, Napb, BNIP1, SNX4, Syn2 — but the complexins are **not one lone
outlier**: mouse **Cplx1** carries it by IDA from PMID:15126625 (UniProt) and rat
**Cplx2** by IDA from PMID:11751907 (RGD), with a second RGD IDA from PMID:19132534, and
the rat Cplx1 accession additionally shows the mouse row on its identical sequence (IDA
PMID:7553862, assigned by MGI). The other canonical regulators split by scope:
Munc18/STXBP1 carries **no** experimental row in any of the three taxa, and the
synaptotagmins are absent from human and mouse, but rat **Syt1** carries the term by IDA
from PMID:23663838 and rat **Doc2b** by two UniProt IDA rows. So the convention is a
strong tendency, not an exceptionless rule.

**The verdict stands, and the re-run arguably strengthens it.** PMID:11751907 is titled
"Rapid and selective binding to the synaptic SNARE complex suggests a modulatory role of
complexins in neuroexocytosis", so the rat row, like the mouse one, rests on **binding to
the assembled complex plus a modulatory role** rather than on membership of it. Two
curators at two resources made the same role conflation, and PAINT then carried it from
the node to every complexin — so the earlier note that "one curator made the Cplx1 row"
was both wrong and the weaker version of the argument. The two seed rows also route to
two different resources, which is why the defect now names both as the place to look
first: UniProt for the mouse IDA, RGD for the rat one. Not REMOVE: complexin does form a stable, structurally
defined co-complex with the bundle — the family's own representative structure in
`PTHR16705-metadata.yaml` is PDB 5w5c, "Crystal structure of the primed
SNARE-Complexin-Synaptotagmin-1 C2AB complex" — so `part_of` overstates a real
association rather than inventing one. Filed as a CHECK query against GO_CENTRAL on
node PTN001047612, PROBABLE, because the PANTHER host is blocked and the tree itself
could not be inspected (`just phylo` cannot run; no `CPLX3-phylo.yaml` exists). The
expected `missing_tree_evidence` warning is quoted from `PTHR16705-paint.tsv` instead,
which is the real PAINT seed export for this family.

### The two TOO_GENERALs

**GO:0016020 membrane** is the paradigm case CLAUDE.md names ("which membrane?"). The
review asserts GO:0005886 plasma membrane, GO:0030672 synaptic vesicle membrane and
GO:0048787 presynaptic active zone membrane, each of which has GO:0016020 among its
is_a/part_of ancestors (QuickGO).

**GO:0006836 neurotransmitter transport** is an is_a/part_of ancestor of GO:0016079
synaptic vesicle exocytosis (QuickGO ancestor list for GO:0016079 contains GO:0006836),
and GO:0016079 sits on two rows of this gene with the same `involved_in` qualifier.
MODIFY is barred: the row's own evidence is an InterPro2GO mapping from the Synaphin
signature, which supports only the family-level term.

I did **not** file a defect against the IPR008849 → GO:0006836 mapping. It is not wrong:
GO genuinely places synaptic vesicle exocytosis under neurotransmitter transport, so a
complexin-family signature mapping to the parent is a correct, if uninformative, call.

### Why plasma membrane and synapse are KEEP_AS_NON_CORE and not TOO_GENERAL

Both name a definite compartment, so neither is imprecise in the way "membrane" is —
the 2026-11-14 maintainer ruling reserves TOO_GENERAL for terms that are imprecise on
their own. Plasma membrane additionally carries content the active-zone term does not:
the farnesyl anchor targets the protein to the plasma membrane in HEK293 cells that
have no synapse at all. MODIFY is barred for both, since each is a keyword/ortholog
propagation with no evidence of its own resolving the sub-compartment.

## 6. NEW rows: none, and why

Every refinement the single-KO data would justify is blocked by CLAUDE.md's flat
redundancy rule, which I checked rather than assumed (QuickGO,
`ancestors?relations=is_a,part_of`):

- `GO:1904049 negative regulation of spontaneous neurotransmitter secretion` — the
  precise term for Mortensen 2016's doubled mEPSC frequency and Nishad 2023's
  dose-dependent fusion inhibition. Its ancestor list **contains GO:0050804**, which the
  gene already carries. Barred.
- `GO:0046928 regulation of neurotransmitter secretion` (which the mouse orthologue does
  carry, MGI IDA) — ancestor list also contains GO:0050804. Barred.
- `GO:0048792 spontaneous exocytosis of neurotransmitter` — descendant of GO:0016079. Barred.
- `GO:0061669 spontaneous neurotransmitter secretion` — descendant of GO:0006836. Barred,
  and in any case it names the event, not the regulator.
- `GO:0019905 syntaxin binding` — descendant of GO:0000149. Barred.
- `GO:0048786 presynaptic active zone`, `GO:0098978 glutamatergic synapse`,
  `GO:0031234 extrinsic component of cytoplasmic side of plasma membrane` — all
  descendants of GO:0045202 or GO:0005886, both on the gene. Barred. (The flat rule is
  not restricted to process terms; its stated ground is redundancy.)

Two further candidates I declined on their merits rather than on the rule:

- **`GO:0099172 presynapse organization` / maintenance of synaptic ultrastructure.**
  Reim 2009's free-floating ribbons and UniProt's "Required for the maintenance of
  synaptic ultrastructure in the adult retina" are real, but the phenotype comes from a
  Cplx3/Cplx4 *double* knockout and so attributes to neither gene alone, and necessity
  is not participation: complexin binds SNARE complexes, it does not build or anchor the
  ribbon. The disorganisation is most parsimoniously downstream of chronically deranged
  fusion, which is the indirect/pleiotropic case the NEW enum excludes. Raised as a
  question instead.
- **`GO:0007601 visual perception.`** Comparator check run by term id and confirmed able
  to return positives (QuickGO, `goId=GO:0007601&goUsage=exact&taxonId=9606,10090`: 559
  annotations across 102 symbols). The cohort is phototransduction (opsins, PDE6, GNAT1/2,
  CNG channels, GRK1), the visual cycle (RLBP1, RDH11/12, RBP3, IMPG1/2), crystallins,
  and a few channel/Ca-buffer components at the photoreceptor synapse (CACNA1F, CABP1/2/5,
  SLC24A1, GPR179). The vesicle-release machinery of the ribbon synapse is systematically
  absent — **CPLX4 is not there**, nor STX3, RIMS2, CTBP2, BSN, SNAP25 or VAMP2. A
  systematic absence across the gene's nearest comparator is a convention to identify,
  not a gap to fill.

## 7. Ontology gaps (proposed terms, not annotations)

1. **A ribbon synapse of a retinal bipolar cell.** `GO:0097470 ribbon synapse` has
   exactly three children in QuickGO: `GO:0098682 arciform density` (part_of),
   `GO:0098683 cochlear hair cell ribbon synapse` and `GO:0098684 photoreceptor ribbon
   synapse`. The best single-gene functional data for CPLX3 (Mortensen 2016) is at rod
   bipolar → AII amacrine ribbon synapses, for which no term exists; SynGO had to use
   the photoreceptor term, which is a sibling and not a parent of what was assayed.
2. **A molecular-function term for regulating the SNARE complex's fusogenic activity.**
   GO:0000149 SNARE binding is a binding term; it records that complexin touches the
   complex, not that it clamps and accelerates its fusion activity, which is what the
   reconstituted assay measures directly.

Both are recorded as `proposed_new_terms`, not as knowledge gaps: CLAUDE.md reserves
`knowledge_gaps` for biological unknowns and forbids an entry whose only `gap_kind` is
ONTOLOGY or CURATION.

## 8. Curation gaps (not knowledge gaps, recorded here per CLAUDE.md)

- The mouse orthologue's `GO:0046928 regulation of neurotransmitter secretion` (IDA, MGI,
  PMID:15911881) and `NOT|located_in GO:0005634 nucleus` did not project to human. The
  first is blocked for this review anyway by the redundancy rule; the negation is the
  more interesting omission, since the HEK293 imaging that supports it is the same
  experiment that supports the plasma-membrane and cytosol rows that did project.
- No human CPLX3 experiment exists at all. Every row on this entry is phylogenetic,
  orthology-projected or family-signature based.
- PMID:27335398 (Babai 2016), the paper behind UniProt's human CC FUNCTION sentence, is
  not cited by any GOA row on either species' entry.

## 9. Affinage record: assessment

Useful and broadly right on the biology; three concrete defects, all filed as
structured `source_defects` so `just export-source-defects` carries them:

1. `molecular_activity: GO:0140096 catalytic activity, acting on a protein`. Flatly
   wrong — the protein is a 158-residue, largely disordered, non-catalytic SNARE-binding
   regulator with no EC number, no catalytic domain and no catalytic residue anywhere in
   its UniProt record. The companion grounding, GO:0098772 molecular function regulator
   activity, is defensible.
2. `pathway (Reactome): ... R-HSA-9909396 Circadian clock`. Direction inverted: the paper
   it rests on (PMID:32783205, whose own title is "The SNARE regulator Complexin3 is a
   **target** of the cone circadian clock") shows CPLX3 expression is controlled by the
   clock, not that CPLX3 participates in it. Filed as a CHECK, PROBABLE, because
   reactome.org is unreachable here and there is no cached `reactome/R-HSA-9909396.md`,
   so the event's participant list could not be inspected. (There is no cached Reactome
   entry for anything on this gene; the gene carries no Reactome row in GOA either.)
3. `n_discoveries: 6` with `citation_count: 6`, and the citation list omits
   **PMID:15911881** — the paper behind essentially every experimental annotation on the
   mouse orthologue and the source of the farnesylation, SNARE-binding, retinal
   localisation and rescue data — as well as PMID:27335398 and PMID:22694764. For a
   record whose narrative is built on CPLX3's ribbon-synapse biology, omitting the
   founding paper is a substantive gap, filed as MISSING_STATEMENT / ADD.

Its sixth "finding" is an unrefereed bioRxiv preprint carrying a malformed identifier
(`PMID:bio_10.1101_2025.08.26.672029`), correctly marked Low confidence; I neither used
nor filed it. Its narrative also presents the 2023 fusion-assay result without saying
the assayed protein was recombinant **mouse** Cpx III.

## 10. Residual uncertainties

- Whether SynGO's `GO:0098684` row rests on something in PMID:27239031's figures that the
  text extraction does not name. Hence PROBABLE/CHECK rather than CONFIRMED/REPOINT.
- Whether GO intends `part_of GO:0031201` to cover accessory regulators. The comparator
  pattern says no, but only a GO_Central curator can settle it, hence CHECK.
- Whether human CPLX3's non-retinal expression (HPA lists brain, heart muscle, lymphoid
  tissue and prostate alongside retina; Reim 2005 found rat CPX III in hippocampus,
  olfactory bulb, cortex, inferior colliculus, thalamus and striatum) corresponds to a
  function there. Nothing in GOA addresses it and no annotation is proposed for it.
