# SYT10 (human, UniProtKB:Q6XYQ8) — research notes

Reviewer notes for the GO annotation review. Everything below is sourced; where a claim
rests on rodent work that is said explicitly.

## 1. The protein

Read off the entry's own flat file (`SYT10-uniprot.txt`, UniProt release 2026_04, entry
version 160): `SQ   SEQUENCE   523 AA;  59127 MW;` — 523 residues, 59,127 Da. One
transmembrane helix at 56–76 (`ECO:0000255`), a vesicular N-terminal topological domain
1–55 and a cytoplasmic 77–523; two C2 domains, C2A at 231–352 and C2B at 363–496
(PROSITE-ProRule PRU00041); a "Cysteine motif" region at 13–35
(`ECO:0000250|UniProtKB:O35681`). Sixteen Ca(2+) `BINDING` feature lines over eleven distinct
residues — 262, 268, 320, 321, 322, 325, 328, 394, 400, 454 and 456 — all PROSITE-derived,
carrying four `/ligand_label` values, three of them on the C2A positions 262 to 328 and the
fourth on the C2B positions 394 to 456. The COFACTOR note on the same record says three
Ca(2+) ions per subunit, so the four labels and that count do not line up; both are
PROSITE-derived and nothing experimental on this protein resolves it, so the review quotes
the COFACTOR note and does not assert a site count of its own. `PE   1: Evidence at protein level`. PANTHER family
PTHR10024 SYNAPTOTAGMIN, subfamily PTHR10024:SF46 SYNAPTOTAGMIN-10
(`DR   PANTHER; PTHR10024:SF46; SYNAPTOTAGMIN-10; 1.`), confirmed in the repo's cached
family member list, which carries the human, mouse (Q9R0N4), rat (O08625) and orangutan
(Q5RCK6) SYT10 proteins in SF46, all 523 aa.

The topology matters for the review: a single-pass vesicle protein with both C2 domains on
the cytoplasmic side, so a vesicle-membrane location and a cytosol-facing Ca(2+)/lipid
sensor are the only arrangement the sequence allows.

## 2. Human-specific data: thin, and not neuronal

"Cloning and characterization of human synaptotagmin 10 gene." (PMID:14756426) [source: PMID:14756426 "RT-PCR result showed that it is expressed only in pancreas, lung and kidney."] The human gene was cloned from a
fetal brain cDNA library, yet the RT-PCR panel in the same paper detected it only in
pancreas, lung and kidney. The same paper gives the orthology distance:
[source: PMID:14756426 "It shares 94.6 and 94.8% homology to rat Syt 10 and mouse Syt 10 at protein level, respectively."].
This is the sole `ECO:0000269` experimental statement on the human entry
(`CC   -!- TISSUE SPECIFICITY: Expressed only in pancreas, lung and kidney.`), and it is a
single Northern/RT-PCR panel from 2003, so "only" means "only among the tissues tested".
Independent cross-references on the entry point the same way rather than to brain:
`DR   HPA; ENSG00000110975; Tissue enhanced (fallopian).`

The one piece of human *functional* data found anywhere in this search is
"BAIAP3, a C2 domain-containing Munc13 protein, controls the fate of dense-core vesicles in neuroendocrine cells." (PMID:28626000). Its primary screen was run in human pancreatic
neuroendocrine BON cells [source: PMID:28626000 "Pancreatic neuroendocrine BON cells contain numerous DCVs and exhibit Ca2+-triggered release of peptides"], and SYT10 came out as one of the 40
inhibitory siRNA pools [source: PMID:28626000 "and Synaptotagmin 10 (SYT10; Cao et al., 2011), were identified (Fig. S1 B), which validated the screen."]; the discussion places it among proteins that
[source: PMID:28626000 "SYT10 encoding a Ca2+ sensor for peptidergic granule fusion (Cao et al., 2011). These proteins operate directly in the docking, priming, and fusion steps of DCV exocytosis."].
Caveat recorded honestly: SYT10 was a *validating* hit at the z ≤ −2 threshold; the paper's
per-gene validation (individual duplexes, esiRNA, siRNA-resistant rescue, orthogonal
[3H]serotonin assay) was done for BAIAP3, not for SYT10, and the per-isoform z score sits in
Fig. S1 B and Table S2, which are not in the cached text. So this is good supporting human
evidence for involvement in Ca(2+)-triggered dense-core vesicle exocytosis and not a
substitute for a dedicated human experiment. It is cited on the human
GO:0017158/GO:0045956 rows rather than used to create duplicate NEW rows (batch policy).

Human genetic associations exist but are not annotatable: SYT10 is a heart-rate GWAS locus
([PMID:23583979], Nat Genet 2013) and appears in heart-rate-variability loci
([PMID:28613276]); these are non-coding association signals with no mechanism attached to
the protein, so nothing follows for GO.

## 3. The mouse evidence, which is what every GOA row on this entry rests on

Donor for all 6 ISS rows and all 14 Ensembl IEA rows is **UniProtKB:Q9R0N4 = mouse Syt10**
(confirmed in the cached PANTHER member list: `Q9R0N4,Synaptotagmin-10,protein,10090,Mus musculus,...,Syt10,523,PTHR10024:SF46`). Rat Syt10 is O08625 (RGD:62041), also 523 aa.

### 3.1 Cao, Maximov & Südhof 2011 (mouse) — the founding study
"Activity-dependent IGF-1 exocytosis is controlled by the Ca(2+)-sensor synaptotagmin-10." (PMID:21496647), full text cached and read (`full_text_available: true`).

- Ca(2+)-sensor function: [source: PMID:21496647 "Rescue experiments showed that the Ca2+-binding site mutation inactivated the ability of Syt10 to reverse the Syt10 KO phenotype (Figs."] — only wild-type
  Syt10, not Syt3/5/6 and not a Ca(2+)-binding-site mutant, rescued.
- Regulated secretion: [source: PMID:21496647 "Indeed, 15 mM K+ depolarization massively stimulated IGF-1 secretion; this increase was significantly decreased by the Syt10 KO, whereas the baseline secretion of IGF-1 was unaffected (Figs."] — stimulus-coupled, not constitutive.
- Vesicle identity and location: [source: PMID:21496647 "Thus, Syt10 is present on neuronal vesicles containing IGF-1 that are not enriched at synapses."] and [source: PMID:21496647 "These vesicles did not co-localize with any synaptic vesicle protein analyzed (Fig."]; the pHluorin reporter was inside an acidic
  lumen at rest and dequenched on depolarisation, i.e. the vesicles fuse —
  [source: PMID:21496647 "Thus, Syt10 is a vesicular Ca2+-sensor for IGF-1 containing vesicles that mediates rapid activity-dependent secretion of IGF-1."]
- Olfaction: [source: PMID:21496647 "Syt10 KO mice exhibited a significant increase in the time required to find hidden food, suggesting that their olfactory function is decreased (Fig 1B)."]
- **The key negative result for this review.** The synaptic phenotype of the KO (mIPSC
  frequency down ~40%, evoked IPSC amplitude down ~40%, sucrose-evoked release down ~50%)
  is entirely downstream of lost IGF-1: [source: PMID:21496647 "supplementation of the culture medium with synthetic IGF-1 from DIV7 onwards completely reversed the Syt10 KO phenotype, but had no effect on the properties of control neurons (Figs."] and [source: PMID:21496647 "Thus, a relative lack of IGF-1 secretion fully accounts for the overall Syt10 KO phenotype."]. The authors also separate it from
  Syt1 explicitly: [source: PMID:21496647 "These results show that Syt10 operates in a different pathway or by a different mechanism than Syt1."]

### 3.2 Liu et al. 2017 (mouse) — the SynGO source
"IGF1-Dependent Synaptic Plasticity of Mitral Cells in Olfactory Memory during Social Learning." (PMID:28683263), full text cached and read.

This is the paper behind every SynGO row on mouse Syt10, and it cuts two ways.

- It supports a synaptic *vicinity*: [source: PMID:28683263 "Immunohistochemistry of MOB sections revealed that Syt1 (Figure 4A, 4B, S4) and Syt10 (Figure 4C, 4D, S5) are abundantly expressed in the external plexiform layer that contains dendrodendritic M-G-M synapses."] and
  [source: PMID:28683263 "Approximately half of the presynaptic dendritic terminals of mitral cells, identified by vGlut1 staining, were positive for Syt10 (47 ± 11%, n = 3 mice; Figure 4E, 4F, S5), suggesting that a considerable proportion of Syt10-containing vesicles that mediate IGF1 exocytosis in mitral cells are in close proximity to reciprocal M-G-M synapses."]
  Note the authors' own wording: *in close proximity to*, not *at*.
- It refutes a transmission role in vivo: [source: PMID:28683263 "the Syt10 KO had no effect on basal transmission at G-M synapses (Figure 4H), consistent with previous observations indicating that Syt10 is not a Ca2+-sensor for neurotransmitter release (Cao et al."]
- What the KO does block is plasticity: [not found word for word in our copies: oth of which did not induce LTP at these synapses; Figure 4J, 4K), but that the Syt10 KO blocked the STFP-induced LTP at G-M synapses of M72-associated mitral cells that is sensitive to Acp (Figure 4L).]

### 3.3 Tucker et al. 2003 (mouse constructs, rat cells) — the biochemistry
"Identification of synaptotagmin effectors via acute inhibition of secretion from cracked PC12 cells." (PMID:12860971), full text cached and read. Species is explicit:
[source: PMID:12860971 "cDNA encoding mouse syts II and V–XI (Fukuda et al."], and the syt X construct is
C2A residues 1–357 ([source: PMID:12860971 "Syts lacking the C2B domain were prepared as follows: I, 1–265; II, 1–267; III, 1–423; IV, 1–280; V, 1–349; VI, 1–273; VII, 1–260; VIII, 1–234; IX, 1–232; X, 1–357; and XI, 1–283"]). Roman numeral X = Syt10.

- Function-blocking: [source: PMID:12860971 "The C2A domains derived from syts I–XI exhibited distinct abilities to interfere with exocytosis: III, V, VII, and X were the most effective inhibitors (>35% at 10 μM; Fig"] in Ca(2+)-triggered catecholamine release from cracked PC12 cells.
- Effector binding: [source: PMID:12860971 "We note that in our studies, all of the C2 domains that bound to t-SNAREs also bound to PIP2 and vice versa (r2 values range from 0.651–0.786, depending on the assay system used)"]; the abstract's summary is that inhibition correlated with
  syntaxin–SNAP-25 and PIP2 binding.
- Caution for the phosphatidylserine row: the paper's own conclusion is
  [source: PMID:12860971 "These results suggest that inhibitory domains affect release via interactions with PIP2 but not PS."]. The per-isoform PS value for syt X is in Fig. 2 C, which the cache renders as a
  legend only, so the IDA the curator made for GO:0001786 cannot be re-read here. It is not
  contradicted either — kept, as non-core.

This paper is the source of the mouse IDA rows for GO:0000149 SNARE binding, GO:0001786
phosphatidylserine binding and GO:0005546 PIP2 binding (all ParkinsonsUK-UCL) and of the
mouse IMP for GO:0017158 (ParkinsonsUK-UCL).

### 3.4 Fukuda, Kanno & Mikoshiba 1999 (mouse) — the dimers
"Conserved N-terminal cysteine motif is essential for homo- and heterodimer formation of synaptotagmins III, V, VI, and X." (PMID:10531343), abstract only in the cache
(`full_text_available: false`, checked). [source: PMID:10531343 "we demonstrate that a subclass of synaptotagmins (III, V, VI, and X) (Ibata, K"] ... [source: PMID:10531343 "forms beta-mercaptoethanol-sensitive homodimers"] ... [source: PMID:10531343 "heterodimer formation between Syts III, V, VI, and X"].
Source of the mouse GO:0042803 IDA (BHF-UCL) and the IntAct GO:0005515/GO:0042802 IPI rows.

Nomenclature check, done because UniProt's SUBUNIT block names different partners than the
paper: the IntAct partners on the mouse row are O35681 (mouse Syt3), Q9R0N8 (mouse Syt6)
and Q9R0N9, and Q9R0N9 is `SYT9_MOUSE` whose UniProt alternative names are *both*
"Synaptotagmin IX" and "Synaptotagmin V". So Fukuda's "Syt V" is mouse Syt9, which is why
the human entry's `CC   -!- SUBUNIT` says SYT9. It also says SYT7, which this subclass does
not contain and which no cited record here supports — raised as a question, not asserted as
a defect.

### 3.5 Cao, Yang & Südhof 2013 (mouse)
"Complexin activates exocytosis of distinct secretory vesicles controlled by different synaptotagmins." (PMID:23345244) [source: PMID:23345244 "whereas synaptotagmin-10 localizes to a distinct class of peptidergic secretory vesicles containing IGF-1."] Abstract only
(`full_text_available: false`, checked). Also [source: PMID:23345244 "Rescue experiments revealed that only the activating but not the clamping function of complexins was required for IGF-1 exocytosis controlled by synaptotagmin-10."] This independently names the compartment a *peptidergic
secretory vesicle*, which is the strongest single support for the transport/secretory
vesicle membrane location.

### 3.6 Woitecki et al. 2016 (mouse) — NPAS4 effector
"Identification of Synaptotagmin 10 as Effector of NPAS4-Mediated Protection from Excitotoxic Neurodegeneration." (PMID:26936998), full text cached and read. Results:
[source: PMID:26936998 "This analysis revealed that Syt10 deficiency strongly aggravated neuronal cell death ( Fig. 2 B ), whereas it had no impact on the survival of GFAP-positive glial cells ( Fig. 2 C )."]
and, decisively for whether a neuron-death term belongs on this gene,
[source: PMID:26936998 "Syt10 KO neurons that had been exposed to KA in the presence of secreted factors from WT neurons had a significantly higher survival rate than neurons that were treated with KA alone ( Fig. 3 A )."]
The protection is carried by a **secreted factor**; Syt10's contribution is the release
step. By the participation test in CLAUDE.md the neuroprotective term belongs to whatever
is secreted, not to the sensor that releases it, so no neuron-death annotation is proposed.
Recorded instead as a knowledge gap (the factor is unidentified) and a suggested experiment.
No GOA row on either the human or the mouse entry cites this paper — a curation gap.

### 3.7 Expression beyond the olfactory bulb (mouse)
"Synaptotagmin10-Cre, a driver to disrupt clock genes in the SCN." (PMID:21921292) [source: PMID:21921292 "They inserted the Cre recombinase cDNA into the Synaptotagmin10 (Syt10) locus, a gene strongly expressed in the SCN."] Abstract only. Relevant
only as context: the mouse gene is not olfactory-bulb-exclusive.

## 4. Donor annotation audit (QuickGO, 2026-12-25)

`annotation/search?geneProductId=Q9R0N4` returns 35 annotations on mouse Syt10. Every one
of the 6 terms transferred by ISS is present on the donor, so none of the ISS rows needs the
"donor does not carry the term" clause:

| human ISS row | donor row on Q9R0N4 | assigner |
|---|---|---|
| GO:0005509 | IMP, PMID:21496647 | UniProt |
| GO:0007268 | IMP, PMID:21496647 (+ IBA) | UniProt |
| GO:0007608 | IMP, PMID:21496647 | UniProt |
| NOT GO:0016079 | NOT\|involved_in IMP, PMID:21496647 | UniProt |
| GO:0045956 | IMP, PMID:21496647 | UniProt |
| GO:0070382 | IDA located_in, PMID:21496647 (+ IBA) | UniProt |

Assigners verified from QuickGO's `assignedBy` field, not from reputation (batch-5 lesson).
The synaptic rows on the donor are **SynGO**, not MGI: GO:0098793 presynapse (IDA ×2),
GO:0098978 glutamatergic synapse (IMP + IDA ×3) and GO:0099525 presynaptic dense core
vesicle exocytosis (IMP + IDA), all from PMID:28683263. The lipid/SNARE rows are
**ParkinsonsUK-UCL** (PMID:12860971), the homodimer row is **BHF-UCL** (PMID:10531343), and
the protein-binding rows are **IntAct**.

### 4.1 An upstream contradiction on the mouse entry
QuickGO's is_a/part_of ancestor closure for **GO:0099525** contains **GO:0016079**. Mouse
Syt10 therefore carries `involved_in GO:0099525` (SynGO) and `NOT|involved_in GO:0016079`
(UniProt) at the same time — a positive child under a negated parent. Both rows look
defensible on their own papers; the collision is in the ontology, where a dense-core vesicle
term was placed under a term whose definition is "Fusion of intracellular membrane-bounded
vesicles with the pre-synaptic membrane of the neuronal cell resulting in release of
neurotransmitter into the synaptic cleft." Raised in `suggested_questions`. It is also the
reason no GO:0099525 row is proposed for human here, on top of the redundancy bar below.

## 5. Ancestry checks (QuickGO `ontology/go/terms/{id}/ancestors?relations=is_a,part_of`)

Every ancestry statement in the review was fetched, per the batch-11 instruction to use
QuickGO and not OLS. The ones that decided a verdict:

- GO:0030658 transport vesicle membrane and GO:0005886 plasma membrane are both is_a/part_of
  descendants of **GO:0016020 membrane** → GO:0016020 is TOO_GENERAL.
- GO:0042803 protein homodimerization activity is a descendant of **GO:0042802 identical
  protein binding** (via GO:0046983).
- GO:0045956 is a descendant of **GO:0017158**.
- GO:0016079 is a descendant of **GO:0007268** (so the NOT row sits under the positive
  chemical-synaptic-transmission rows, which is the direction action_consistency permits).
- **GO:0005544 calcium-dependent phospholipid binding is NOT an ancestor of GO:0001786 or
  GO:0005546.** All three are children of GO:0005543 phospholipid binding, so GO:0005544 is a
  sibling of the PS and PIP2 terms and TOO_GENERAL does not apply to it.
- **GO:0061891 calcium ion sensor activity is NOT a descendant of GO:0005509 calcium ion
  binding.** Its closure is GO:0140784 → GO:0140299 molecular sensor activity → GO:0098772
  molecular function regulator activity; GO:0005509 sits under GO:0005488 binding. The two
  are independent branches, which is why both can stand as separate rows.
- GO:0098793 presynapse and GO:0098978 glutamatergic synapse are **siblings** under
  GO:0045202 synapse (and GO:0030054 cell junction); neither is an ancestor of the other.
- GO:0016192 vesicle-mediated transport has **no is_a/part_of descendant asserted positively
  on this gene** (the only descendant present, GO:0016079, is the negated row), so it is
  KEEP_AS_NON_CORE and not TOO_GENERAL.

All 21 GOA terms plus GO:0099525, GO:0017156, GO:0099501, GO:0030667, GO:0031410,
GO:0099503 and GO:0030133 were checked with QuickGO on 2026-12-25: none is obsolete.

## 6. Why there are no NEW rows

Three candidates were worked through and all three fail the flat redundancy bar in
CLAUDE.md ("Reject a term that is an ancestor or descendant of another you are proposing, or
of one the gene already carries"):

1. **GO:0099525 presynaptic dense core vesicle exocytosis.** The best-fitting process term
   for what this protein actually does, and the donor carries it experimentally. Its QuickGO
   closure contains GO:0016192 and GO:0007268, both already on the gene (and GO:0016079,
   which the gene carries negated). Barred.
2. **GO:0017156 calcium-ion regulated exocytosis.** Closure contains GO:0016192. Barred.
3. **GO:0099501 exocytic vesicle membrane**, which the topology (single TM at 56–76) plus the
   curated secretory-vesicle-membrane location would justify. Closure contains both
   GO:0030658 and GO:0070382, which the gene carries. Barred.

All three are recorded in `suggested_questions` instead. No MODIFY route exists either: the
rows that carry the broad terms are IBA (GO:0016192), InterPro IEA (GO:0016020) and
SubCell IEA (GO:0030658), and none of those rows' own evidence reaches a deeper term.

A fourth candidate, a neuron-death term from PMID:26936998, was declined on the
participation test (§3.6).

## 7. Comparator check for the chemical-synaptic-transmission verdict

Run by term id so that a malformed query could not return a clean false absence, and with a
positive control built in (the query returns plenty of hits). QuickGO
`annotation/search?goId=GO:0007268&goUsage=exact&taxonId=9606,10090,10116` with experimental
evidence codes (ECO:0000314/315/316/353/269, descendant usage), 2026-12-25:

- **121 annotations on the exact term**, spanning 93 distinct gene symbols. Of those 93, the
  only synaptotagmin is **mouse Syt10** (IMP, UniProt). Descendant-inclusive the same query
  returns 1,188 annotations.
- Re-run on **GO:0016079 and its is_a/part_of descendants**, same taxa and codes: 300
  annotations over 34 symbols, and the release sensors are all there — mouse Syt1
  (GO:0016079 IMP by MGI; GO:0098746 IDA+IMP by ParkinsonsUK-UCL; GO:0099502 IDA/IEP/IMP by
  SynGO), rat Syt1 (GO:0031629 and GO:0099502 IDA by RGD), mouse Syt2 (GO:0099502 IDA/IEP/IMP
  by SynGO), rat Syt12 (GO:0048792 IDA by GO_Central).

So the convention is clear and the absence is not an artefact: synaptotagmins that trigger
neurotransmitter release are annotated to GO:0016079 or below. The single synaptotagmin
sitting on the *parent* GO:0007268 is the one isoform whose own entry carries
`NOT|involved_in GO:0016079`. That is the shape of an over-annotation, not of a convention.

## 8. PANTHER, PAINT and Reactome: what could not be read

- `just phylo` cannot run: `data.pantherdb.org` is blocked in this environment, there is no
  `SYT10-phylo.yaml`, and `interpro/panther/PTHR10024/` holds only `-entries.csv` (a
  representative-member subset, 22,113 family members in total per the metadata) and
  `-metadata.yaml`. There is **no `PTHR10024-paint.tsv`** and **no `PTHR10024-review.yaml`**,
  so there is no PAINT seed export to compare against the WITH/FROM columns and no family
  review to cross-check (`family_gene_crosscheck` has nothing to run against for this gene).
  The `missing_tree_evidence` warning on the overruled IBA row is therefore expected.
- `reactome.org` is blocked and the local cache has **no** `reactome/R-HSA-6794361.md`,
  `reactome/R-HSA-9768919.md` or `reactome/R-HSA-5653656.md`. The first two are the entry's
  own Reactome cross-references ("Neurexins and neuroligins"; "NPAS4 regulates expression of
  target genes"), the third is the pathway the Affinage record names. Nothing is quoted from
  any of them and no verdict rests on them. Note that GOA carries **no** Reactome TAS row for
  this gene, so no row is affected.

## 9. PAINT seeds, resolved

Two PANTHER nodes appear: **PTN000001283** on seven of the eight IBA rows, and
**PTN000001623** on the GO:0007268 row alone. Seeds resolved through NCBI eutils (MGI, FB,
WB) and, for RGD, through the EBI proteins API's RGD cross-references, because
`rest.rgd.mcw.edu` is blocked and an NCBI Gene free-text search on "RGD:nnnn" returned
unrelated human genes (HLA-C for RGD:3803, TTN for RGD:62013) and was discarded:

MGI:MGI:99667 Syt1 · MGI:MGI:99666 Syt2 · MGI:MGI:99665 Syt3 · MGI:MGI:101759 Syt4 ·
MGI:MGI:1926368 Syt5 · MGI:MGI:1859544 Syt6 · MGI:MGI:1859545 Syt7 · MGI:MGI:1926373 Syt9 ·
**MGI:MGI:1859546 Syt10** · MGI:MGI:1859547 Syt11 · MGI:MGI:2159601 Syt12 ·
MGI:MGI:1933945 Syt13 (all *Mus musculus*)

RGD:3803 Syt1 (P21707) · RGD:3804 Syt2 (P29101) · RGD:3805 Syt3 (P40748) ·
RGD:3806 Syt5 (P47861) · RGD:62012 Syt6 (Q62746) · RGD:62013 Syt7 (Q62747) ·
RGD:621169 Syt9 (Q925C0) · RGD:62042 Syt11 (O08835) · RGD:621876 Syt12 (P97610) ·
RGD:68397 Syt4 (P50232) (all *Rattus norvegicus*; rat Syt10 is RGD:62041/O08625 and is **not**
a seed on any row here)

FB:FBgn0004242 Syt1 · FB:FBgn0028400 Syt4 · FB:FBgn0039900 Syt7 · FB:FBgn0261089 Sytalpha
(*Drosophila melanogaster*); WB:WBGene00004921 snt-1 · WB:WBGene00004923 snt-3 ·
WB:WBGene00018468 cla-1 (*Caenorhabditis elegans*); UniProtKB:Q5T7P8 human SYT6 ·
UniProtKB:P21579 human SYT1.

Mouse Syt10 (this gene's one-to-one orthologue in SF46) is itself a seed on five of the
eight IBA rows — GO:0000149, GO:0016192, GO:0070382, GO:0007268 and GO:0017158. Per
CLAUDE.md that is expected and is a marker of experimental grounding on the target lineage,
never circularity, and it is not marked CIRCULAR_OR_REDUNDANT anywhere. It is **not** a seed
on GO:0005886, GO:0061891 or GO:0005544, which are family-level inferences seeded by other
isoforms.

## 10. Verdict summary

| Term | Rows | Action |
|---|---|---|
| GO:0061891 calcium ion sensor activity | 1 IBA | ACCEPT (core MF) |
| GO:0000149 SNARE binding | IBA + IEA | ACCEPT |
| GO:0005544 Ca-dependent phospholipid binding | 1 IBA | ACCEPT |
| GO:0005509 calcium ion binding | IEA + ISS | ACCEPT |
| GO:0005546 PIP2 binding | 1 IEA | ACCEPT |
| GO:0001786 phosphatidylserine binding | 1 IEA | KEEP_AS_NON_CORE |
| GO:0042802 identical protein binding | 1 IEA | KEEP_AS_NON_CORE |
| GO:0042803 protein homodimerization activity | 1 IEA | KEEP_AS_NON_CORE |
| GO:0046982 protein heterodimerization activity | 1 IEA | KEEP_AS_NON_CORE + reference defect |
| GO:0017158 regulation of Ca-dependent exocytosis | IBA + IEA | ACCEPT (core BP) |
| GO:0045956 positive regulation of Ca-dependent exocytosis | IEA + ISS | ACCEPT (core BP) |
| GO:0016192 vesicle-mediated transport | 1 IBA | KEEP_AS_NON_CORE |
| GO:0007608 sensory perception of smell | IEA + ISS | KEEP_AS_NON_CORE |
| GO:0016079 synaptic vesicle exocytosis (NOT) | 1 ISS | ACCEPT |
| GO:0007268 chemical synaptic transmission | IBA + IEA + ISS | MARK_AS_OVER_ANNOTATED ×3 |
| GO:0070382 exocytic vesicle | IBA + IEA + ISS | ACCEPT (core location) |
| GO:0030658 transport vesicle membrane | 1 IEA | ACCEPT (core location) |
| GO:0005886 plasma membrane | 1 IBA | KEEP_AS_NON_CORE |
| GO:0098793 presynapse | 1 IEA | KEEP_AS_NON_CORE |
| GO:0098978 glutamatergic synapse | 1 IEA | KEEP_AS_NON_CORE |
| GO:0016020 membrane | 1 IEA | TOO_GENERAL |

30 rows, 21 distinct terms: 11 molecular-function rows on 9 terms, 11 biological-process
rows on 6 terms, 8 cellular-component rows on 6 terms. By code: 8 IBA (GO_REF:0000033), 16
IEA (14 Ensembl GO_REF:0000107 + 1 InterPro GO_REF:0000002 + 1 UniProt SubCell
GO_REF:0000044) and 6 ISS (GO_REF:0000024). No byte-identical duplicate rows
(`sort | uniq -d` on the data lines returns nothing), so no DUPLICATE_ASSERTION defect.

Two rows are marked non-core partly on the repo's own open question about dimerization
terms: `projects/PROTEIN_DIMERIZATION_TERMS.md` records two GO tracker requests to retire
GO:0042803 and GO:0046982 while keeping GO:0042802. Because that project is scoped and not
ratified and all three terms are live, GO:0042802 is kept rather than marked TOO_GENERAL on
the strength of a child the repo may ask GO to retire.

## 11. SubCell mapping note

The GO:0030658 row comes from `UniProtKB-SubCell:SL-0245`, whose own definition in UniProt's
`subcell.txt` is "The membrane surrounding secretory vesicles." with synonym "Secretory
granule membrane." and GO mapping `GO:0030658; transport vesicle membrane`. The entry's own
curated location is `Cytoplasmic vesicle, secretory vesicle membrane`, so the row is a
faithful mapping; the coarseness is in the controlled vocabulary's GO target, not in the
annotation. GO:0030667 secretory granule membrane is **not** a descendant of GO:0030658
(checked in QuickGO: its closure runs through GO:0030141 secretory granule), so the mapping
genuinely chooses one of two possible destinations. Recorded as a question.

## 12. Open questions carried into the review file

1. Should GO:0099525 be proposed for human SYT10 despite being a descendant of three terms
   the gene already carries, and should it stay under GO:0016079?
2. Is GO:0099501 exocytic vesicle membrane the right CC target given the single TM helix?
3. Does SubCell SL-0245 → GO:0030658 lose the secretory-granule distinction?
4. Why does UniProt's SUBUNIT block name SYT7 among the heterodimer partners?
5. Is the mouse GO:0046982 row's reference (PMID:10531344) a transposition of PMID:10531343?
6. Should the olfactory-memory result (loss of STFP-induced LTP at granule-to-mitral
   synapses) support a plasticity annotation, given that the candidate terms sit under the
   chemical-synaptic-transmission branch this review marks as over-annotated here?
7. What is the secreted factor behind the NPAS4–Syt10 neuroprotection?
8. Is human SYT10 a neuroendocrine protein rather than a neuronal one?
