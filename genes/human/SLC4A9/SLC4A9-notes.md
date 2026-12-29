# SLC4A9 (AE4, Q96Q91) — research notes

Human anion exchange protein 4. These notes record what was read, what each source
shows, and how each GOA row was judged. Species is stated for every experiment:
almost all of the functional work is rodent, and only one experiment in the whole
literature was done on the human protein.

## The entry itself

Read off `SLC4A9-uniprot.txt` (UniProt 2026_04, entry version 185):

- 983 aa, 108,248 Da (SQ line), 11 predicted TRANSMEM helices, all
  `ECO:0000255` (no experimental topology), the membrane region annotated
  `REGION 415..983 /note="Membrane (anion exchange)"`.
- Four alternative-splicing isoforms. The MANE Select transcript is
  `NM_031467.3` / `NP_113655.2`, which the DR lines map to isoform **Q96Q91-3**
  (`VSP_007085`, missing residues 77-100). This matters below: the only
  experiment ever done on the human protein used `NM_031467`.
- `PE 2: Evidence at transcript level`. The endogenous human protein has never
  been detected. Every statement about where human AE4 sits is inference, by
  similarity from rodent immunolocalisation.
- `CC SUBCELLULAR LOCATION: Basolateral cell membrane {ECO:0000250|UniProtKB:A0A494BA31}`
  — i.e. transferred from mouse, not observed in human.
- `CC TISSUE SPECIFICITY: Kidney specific. {ECO:0000269|PubMed:11305939, ECO:0000269|Ref.7}`.
- `CC FUNCTION` is an electroneutral Cl(-)/HCO3(-) antiporter favouring chloride
  entry with efflux of bicarbonate and sodium, with `ECO:0000269|PubMed:27114614`,
  plus four `By similarity` reactions in which K+, Li+, Rb+ or Cs+ replaces Na+,
  and the clause "Does not contribute to Cl(-)/HCO3(-) exchanger in the apical
  membrane of the upper villous epithelium (By similarity)".
- The curated reaction, Rhea:RHEA:72739, is
  `2 hydrogencarbonate(out) + chloride(in) + Na(+)(out) = 2 hydrogencarbonate(in) + chloride(out) + Na(+)(in)`.
  That is, verbatim, the definition of **GO:0140892 sodium,bicarbonate:chloride
  antiporter activity** as QuickGO gives it. The term and the entry agree exactly.
- Family: `PANTHER PTHR11453 ANION EXCHANGE PROTEIN`, subfamily `PTHR11453:SF52
  ANION EXCHANGE PROTEIN 4`; `NCBIfam TIGR00834 ae`; `TCDB 2.A.31.2.13`.

## Key papers

Ordered by how much weight they carry for this review.

### PMID:27114614 — Peña-Münzenmayer et al. 2016, J Gen Physiol (full text cached)

The decisive mechanism paper, and the only one that touches the human protein.
Mouse Ae4 and human AE4 cDNAs (OriGene) were expressed in CHO-K1 cells:
"Plasmids encoding Mus musculus Ae4 (Slc4a9) transcript variant 3 (GenBank
accession no. NM_172830) and Homo sapiens AE4 (SLC4A9) transcript variant 2
(GenBank accession no. NM_031467) were obtained from OriGene." The human
construct `NM_031467` is the MANE transcript, which UniProt maps to isoform
Q96Q91-3; the paper's "transcript variant 2" is RefSeq's variant numbering, not
UniProt's isoform numbering, and the two do not coincide. This is a numbering
mismatch between two databases, not an error in either.

What was shown on the **human** protein (Fig. 2 C): "Fig. 2 C shows that CHO-K1
cells expressing the human AE4 protein displayed Cl−/HCO3− exchanger activity
that was strongly dependent on extracellular Na+, demonstrating that the Na+
dependence displayed by mouse Ae4 is conserved in the human AE4 orthologue."
That is one pHi experiment. Everything else below is **mouse**.

What was shown on **mouse** Ae4, in native Ae2−/− submandibular-gland acinar
cells and in CHO-K1:

- Na+ moves with HCO3−, opposite to Cl−, and the cycle is electroneutral:
  "Moreover, Ae4 activity did not generate a change in the membrane potential,
  demonstrating that Ae4 mediates an electroneutral, Na+ transport-dependent
  exchange of Cl− and HCO3−."
- The cation site is **not** selective for sodium: "the cation transport pathway
  of Ae4 appears be nonselective as Li+, Rb+, and Cs+ ions also drive
  Ae4-mediated Cl−/HCO3− exchange", and K+ works as well as Na+ (nearly
  identical EC50, Rmax and Hill coefficients). In acinar cells the authors
  propose the physiological mode is Cl− uptake in exchange for KHCO3 efflux.
- Pure Na+/HCO3− cotransport is a non-physiological mode: "We also found that
  Ae4 can produce net Na+-HCO3− cotransport under nonphysiological Cl−-free
  conditions."
- On the disagreement with the kidney study: "Although our findings differ from
  those reported by Chambrey et al. (2013) regarding the activity encoded by Ae4
  (i.e., Cl−/NaHCO3 exchange vs. NaHCO3 cotransport), both studies are in
  agreement with Na+ ions being transported by Ae4 in the same direction as
  HCO3− ions." The authors say explicitly that the Cl− dependence of Ae4 in
  β-intercalated cells has not been characterised.

### PMID:23610411 — Chambrey et al. 2013, PNAS (full text cached)

The kidney paper, and the source of the mouse `GO:0008510` IMP that every
sodium:bicarbonate symporter row on the human entry ultimately rests on. Mouse,
in vivo and in isolated microperfused cortical collecting ducts.

- Localisation, antibody validated on knockout tissue: "The staining was
  completely abolished in kidney sections from Slc4a9 −/− mice demonstrating the
  specificity of the antisera generated", and "Ae4 labeling was exclusively
  detected at the basolateral membrane of renal epithelial cells that were
  identified as β-ICs because of apical expression of pendrin", confirmed by
  immunogold EM.
- The rabbit apical report was re-tested in the same paper and did not hold:
  "colocalization studies of Ae4 with zona occludens protein 1 (ZO-1), a marker
  of the tight junction that delimits apical vs. lateral domains of epithelial
  cells, confirmed that, similar to mouse, Ae4 staining is restricted to the
  basolateral membrane of the cells".
- Function: Na+ removal from the peritubular bath acidified intercalated cells;
  "mice, Na + -dependent pH i changes were dramatically decreased independently
  of the presence of or absence of CO 2 /HCO 3 −" in Slc4a9−/− CCDs; and
  amiloride-resistant transepithelial NaCl absorption was abolished. Conclusion:
  "these experiments demonstrate that Ae4 mediates basolateral Na + -HCO 3 −
  cotransport when expressed in its normal environment and that it mediates
  sodium extrusion from renal β-ICs."
- **What the paper did not do** is test the Cl− dependence of that flux. A
  Na+-coupled Cl−/HCO3− exchanger run in the Na+/HCO3−-efflux direction produces
  exactly the Na+-dependent pHi changes that were measured. The two papers are
  therefore not in head-on contradiction about the ions moved, only about whether
  a counter-ion is obligatory — which is what separates GO:0008510 from
  GO:0140892.

### PMID:25745107 — Peña-Münzenmayer et al. 2015, J Biol Chem (abstract only)

Mouse salivary gland. "saliva secretion was reduced by 35% in Ae4(-/-) mice",
the fall tracked reduced Cl− uptake under β-adrenergic/cAMP stimulation, and
Cl−/HCO3− exchanger activity was nearly abolished in Ae2/Ae4 double knockouts.
This is the sole evidence behind the mouse `GO:0046541 saliva secretion` IMP and
hence behind the human saliva-secretion row. Rodent, whole-animal.

### PMID:12225984 — Ko et al. 2002, Am J Physiol Cell Physiol (abstract only)

Rat AE4 cloned and characterised; the donor evidence for the rat ISS rows.
"Expression in HEK-293 and LLC-PK(1) cells showed that AE4 is targeted to the
plasma membrane", "Measurement of intracellular pH (pH(i)) revealed that AE4
indeed functions as a Cl(-)/HCO(-)(3) exchanger", and "In the rat and mouse CCD
and the mouse SMG duct AE4 was in the basolateral membrane." The abstract also
assigns AE4 to **alpha**-intercalated cells in rat and rabbit, where Chambrey
2013 later put mouse and rabbit Ae4 in **beta**-intercalated cells; the cell-type
assignment is unsettled, the membrane domain is not. Note the Affinage record
states the alpha-IC assignment as "rat and mouse", while the abstract says "the
rat and rabbit CCD".

### PMID:11102437 — Tsuganezawa et al. 2001, J Biol Chem (abstract only)

The original rabbit AE4 cloning, and the origin of the apical model:
"immunohistological studies revealed that this novel anion exchanger is present
on the apical membrane of beta-intercalated cells, although some
beta-intercalated cells were negative for AE4 staining". Sodium-independent,
DIDS-insensitive in COS-7 and oocytes. Superseded on all three counts (apical,
Na+-independent, DIDS-insensitive) by Ko 2002, Chambrey 2013 and
Peña-Münzenmayer 2016; cited here only because it is the plausible intended
reference for an apical annotation.

### PMID:17170027 — Simpson et al. 2007, Am J Physiol Gastrointest Liver Physiol (abstract only)

The source of UniProt's "does not contribute to apical Cl(-)/HCO3(-) exchange"
clause. Mouse duodenum, knockouts of three candidate exchangers: "Under basal
conditions, Cl(-)/HCO(3)(-) exchange activity was reduced by 65-80% in the
PAT-1(-) duodenum, 30-40% in the DRA(-) duodenum, and <5% in the AE4(-) duodenum
compared with the WT duodenum." Negative evidence against an apical role, in a
tissue other than kidney or salivary gland.

### PMID:11302728 — Parker et al. 2001 (abstract only) and PMID:11305939 — Lipovich et al. 2001 (full text)

The two cloning papers, and the two the Reactome event cites.

- Parker: "The AE4 gene maps to chromosome 5q23-31 and encodes a 104 kDa protein
  expressed mainly in the kidney." The broader tissue list in the same abstract —
  "The BTR1 gene maps to chromosome 20p12 and encodes a 100 kDa protein
  predominantly expressed in the kidney, salivary glands, testis, thyroid glands,
  and trachea" — belongs to **BTR1 (SLC4A11)**, not to AE4. Reactome attributes
  that list to SLC4A9 (see defects below). The entry's own SQ line gives 983 aa
  and 108,248 Da for the displayed isoform, so "104 kDa" is the 2001 prediction
  and not a figure to repeat.
- Lipovich: a genomic-annotation and cDNA paper. "SLC4A9 was initially
  discovered by genomic sequence annotation and further characterized by
  sequencing of long-insert cDNA library clones", "Its expression is largely
  restricted to the kidney", and the function is inferred from "high sequence
  similarity to other NBCs". **No transport assay of any kind.** The paper that
  Reactome cites for the consensus that SLC4A9 is a Na+/HCO3− cotransporter
  measured no transport.

### Papers read and not used for any row

- PMID:34585968 (2021, abstract only): PKA stimulates mouse Ae4; the activating
  site is "S173A" in mouse Ae4 numbering, assigned "according to a homology model
  of Ae4". The equivalent human residue was not determined there and is not
  asserted here; human Q96Q91 position 173 is an alanine in the displayed
  isoform, and the isoform numbering shifts by 24 after residue 76, so the mouse
  number cannot be carried across without an alignment, which was not done. A
  phosphosite is not a GO annotation for this gene in any case.
- PMID:16159312 (Foxi1 activates the Ae4 promoter) and PMID:19544066 (Ae4
  promoter drives expression in type B intercalated cells): transcriptional
  control of the gene, not function of the product.
- PMID:24990900 (rabbit, acidosis regulates AE4 in β-ICs): expression regulation.
- PMID:14592810 (Praetorius et al. 2004): about the **SLC4A10** gene product, not
  SLC4A9; see the apical defect below.

## Orthologues, donors and seeds — all verified, none assumed

Every accession below was resolved through the EBI proteins API or, for the
PANTHER seed ids, read off the repository's own `genes/human/SLC4A1/SLC4A1-phylo.yaml`,
which resolves the same seed lists.

- `UniProtKB:A0A494BA31` = **mouse** Slc4a9, 952 aa, reviewed, `MGI:MGI:2443384`.
- `UniProtKB:Q8K4V2` = **rat** Slc4a9, 953 aa, `RGD:628811`. This is rat, not
  mouse; two human ISS rows take their donor from the rat entry and two from the
  mouse entry, and the review says which is which on each row.

Donor rows checked in QuickGO with their `assignedBy` field (not inferred from
the orthologue's reputation):

| donor | term | code | reference | assignedBy |
|---|---|---|---|---|
| mouse A0A494BA31 | GO:0140892 | IDA | PMID:27114614 | UniProt |
| mouse A0A494BA31 | GO:0140892 | IDA | PMID:34585968 | UniProt |
| mouse A0A494BA31 | GO:0140900 | IMP | PMID:25745107 | UniProt |
| mouse A0A494BA31 | GO:0008510 | IMP | PMID:23610411 | UniProt |
| mouse A0A494BA31 | GO:0046541 | IMP | PMID:25745107 | UniProt |
| mouse A0A494BA31 | GO:0016323 | IDA | PMID:12225984, PMID:23610411 | UniProt |
| mouse A0A494BA31 | GO:0045177 | IDA + ISS | PMID:14592810 | **MGI** |
| rat Q8K4V2 | GO:0140900 | IDA | PMID:12225984 | UniProt |
| rat Q8K4V2 | GO:0035725 | IDA | PMID:12225984 | UniProt |
| rat Q8K4V2 | GO:0016323 | IDA | PMID:12225984 | RGD |

So every ISS and Ensembl-projection row on the human entry traces to a real
experimental donor row. The one exception is the apical row, dealt with below.

### PANTHER nodes behind the six IBA rows

`data.pantherdb.org` is blocked here, `just phylo` cannot be run, and there is no
`SLC4A9-phylo.yaml`; `interpro/panther/PTHR11453/` holds only
`PTHR11453-entries.csv` (a representative-entry subset, not a PAINT extract) and
`PTHR11453-metadata.yaml`, and there is no family review for PTHR11453, so the
family/gene cross-check has nothing to disagree with. What could be checked is
that two of the four nodes, behind three of the six rows, also serve SLC4A1's
IBA rows, and `genes/human/SLC4A1/SLC4A1-phylo.yaml` (PANTHER release 19.0)
describes them.
Its distances and ortholog calls are computed relative to SLC4A1 and do **not**
transfer to SLC4A9; only the node-level facts and the seed resolutions do.

- **PTN004260927** (GO:0005886, 36 gene seeds; GO:0055085, 8 gene seeds). "PAINT
  node PTN004260927 is the family root, a duplication node before Eukaryota, with
  553 leaves in 92 species and 37 subfamilies." Its seeds span plants, yeast,
  Dictyostelium, worm, fly, fish and mammals. A node that deep can assert that
  the family works at a membrane; it cannot say which membrane domain, which is
  why `GO:0055085 transmembrane transport` from it is uninformative here.
- **PTN000894302** (GO:0015701, 6 gene seeds). "PAINT node PTN000894302 is a
  speciation node at Eumetazoa, with 235 leaves in 34 species and 13
  subfamilies." Seeds: mouse Slc4a1 (P04919) and Slc4a4 (O88343), human SLC4A1
  (P02730), SLC4A3 (P48751), SLC4A8 (Q2Y0W8) and SLC4A4 (Q9Y6R1).
- **PTN000155503** (GO:0008510, 15 gene seeds; GO:0051453, 8 gene seeds). Not in
  SLC4A1's extract. Its GO:0008510 seeds are the Na+-coupled clade: mouse Slc4a4,
  Slc4a5, Slc4a7, Slc4a10 **and Slc4a9**; rat Slc4a4 (RGD:68936 → Q9JI66,
  resolved through UniProt's RGD cross-reference after an NCBI eutils text search
  returned an unrelated amphibian gene), rat Slc4a7 and Slc4a10; human SLC4A4,
  SLC4A5, SLC4A7, SLC4A8 and SLC4A10; bovine SLC4A4; and one fly gene. The
  gene's own mouse orthologue is a seed, so this node is not a pure
  paralogue-to-paralogue transfer: part of its grounding is the Chambrey IMP on
  mouse Slc4a9. Its GO:0051453 seed list (mouse Slc4a4, Slc4a7, Slc4a8, Slc4a10;
  rat Slc4a8; human SLC4A4, SLC4A7, SLC4A8) contains no Slc4a9 orthologue.
- **PTN008322057** (GO:0016323, 13 gene seeds). Not in SLC4A1's extract. Seeds
  include **both** mouse Slc4a9 (MGI:MGI:2443384) and rat Slc4a9 (RGD:628811),
  i.e. the basolateral node is grounded on this gene's own orthologues.

No IBA row is overruled in this review, so no `GENE-phylo.yaml` quote is required
for any of them; the one IBA row whose term is changed is changed laterally, and
the node itself is recorded as supporting the transfer.

## How each claim was judged

### The symporter/antiporter question (four GO:0008510 rows)

`GO:0008510 sodium:bicarbonate symporter activity` is on the entry four times:
IBA from PTN000155503, Ensembl IEA from mouse, UniProt ISS from mouse, and
Reactome TAS. QuickGO's is_a/part_of closures put GO:0008510 under GO:0015293
symporter activity and GO:0140892 under GO:0015297 antiporter activity; neither
term is an is_a/part_of ancestor or descendant of the other, so replacing one
with the other is a **lateral** correction, not a refinement, and the 2026-11-14
ruling about MODIFY needing the row's own evidence does not bar it.

All four rows are therefore MODIFY → GO:0140892, which is already on the entry as
an Ensembl projection of a mouse IDA. The argument, strongest leg first:

1. The only study that tested whether a counter-ion is obligatory found that it
   is. Removing external Cl− abolished the flux, and net Na+-HCO3− cotransport
   appeared only "under nonphysiological Cl−-free conditions" (PMID:27114614,
   mouse and human constructs).
2. UniProt's curated reaction for this entry, from that paper, is the GO:0140892
   reaction verbatim.
3. The kidney study that produced the symporter IMP (PMID:23610411, mouse) never
   varied Cl−, and its authors' own later statement is that both studies agree
   only that Na+ moves with HCO3−.

This follows the treatment already in the repository for the sibling gene:
`genes/human/SLC4A8` MODIFYs its three GO:0008510 rows to GO:0140892 and calls it
"a lateral refinement to the correct, complete term" for NDCBE, whose mechanism
is the same shape. Two things are deliberately not claimed: that the kidney
mechanism is settled (it is not — see the suggested questions), and that the
symporter rows were unreasonable when made.

Where this review departs from the older SLC4A8 precedent is on the generic
InterPro rows: SLC4A8 MODIFYs `GO:0005452` and `GO:0008509` to GO:0140892, while
under the 2026-11-14 ruling an InterPro2GO row whose signature cannot name the
substrate has no evidence of its own for the specific term, so here those rows are
TOO_GENERAL.

### The apical row (GO:0045177)

The human `GO:0045177 apical part of cell` row is an Ensembl projection of a
mouse MGI row whose only reference is PMID:14592810. That paper is titled "A
SCL4A10 gene product maps selectively to the basolateral plasma membrane of
choroid plexus epithelial cells"; its abstract is about the SLC4A10 gene product
and NBCn1 and reports both at the **basolateral** membrane. It never mentions
AE4, and it reports no apical localisation of anything.

A reference-level view in QuickGO shows what was made from that paper: eight
rows across five gene products. Seven of the eight were made by MGI on
2008-09-26 and the eighth by UniProt in 2024. Five of the eight are `GO:0016323
basolateral plasma membrane` — on mouse and rat Slc4a10, the paper's subject (the
rat one being the 2024 UniProt row, coded EXP), and on mouse and rat Slc4a2 — and
one is a glycosylation process term on mouse Slc4a10. The remaining two are this
annotation: `GO:0045177` on mouse Slc4a9, once as IDA and once as ISS from the
rat entry. They are the only rows from the paper that are neither basolateral nor
on Slc4a10. RGD then propagated the apical term to rat Slc4a9 by ISO, and Ensembl
projected it to human, where it is one row.

The human row is REMOVEd. Four lines bear on it and all point the same way: the
cited paper reports basolateral localisation of another transporter; both the
human and mouse UniProt entries give basolateral cell membrane as their only
subcellular location; Chambrey 2013 found mouse Ae4 exclusively basolateral with
an antibody validated on knockout tissue, and specifically re-tested the rabbit
apical claim in rabbit CCDs and found basolateral there too; and the human entry
carries a curated statement that AE4 does not contribute to apical Cl−/HCO3−
exchange in the duodenal villus (PMID:17170027, mouse knockout). Against that,
apical AE4 was genuinely reported in rabbit in 2001 (PMID:11102437), and the full
text of PMID:14592810 could not be read here, so the donor defect is filed as a
query rather than a correction, naming both candidate fixes.

### Locations kept

`GO:0005886 plasma membrane` (three rows) and `GO:0016323 basolateral plasma
membrane` (three rows) are both accepted. The basolateral refinement rests on
rodent immunolocalisation (rat and mouse, PMID:12225984; mouse and rabbit,
PMID:23610411) plus UniProt's by-similarity statement for the human entry; the
human protein's polarity has never been assayed, and the human protein has never
been detected at all (`PE 2`). `core_functions.locations` names only the
basolateral term, since naming both would put a term beside its own descendant.
`GO:0016020 membrane` is TOO_GENERAL: it is the "which membrane?" case the rule
names.

### Processes

- `GO:0015701 bicarbonate transport` (IBA + Reactome TAS) and `GO:1902476
  chloride transmembrane transport` (GOC inference from the GO:0140900 row) are
  the two process terms that name what the protein actually moves, and both are
  core.
- `GO:0051453 regulation of intracellular pH` (IBA) is accepted and core. It is
  what the Chambrey microperfusion experiments measure directly in mouse, and the
  β-intercalated cell is the nephron's bicarbonate-secreting cell. Its node's seed
  list contains no Slc4a9 orthologue, which is recorded on the row.
- `GO:0035725 sodium ion transmembrane transport` (ISS from rat) is kept as
  non-core. Sodium really is translocated, but the cation site is nonselective —
  K+, Li+, Rb+ and Cs+ all substitute, with K+ as potent as Na+ — and the authors
  propose KHCO3 efflux as the physiological mode in acinar cells. Cl− and HCO3−
  are the obligate, specific substrates and are the ones named in the core
  functions; sodium is one interchangeable partner among five.
- `GO:0046541 saliva secretion` (Ensembl projection of a mouse IMP) is kept as
  non-core. The evidence is a 35% fall in salivation in Ae4−/− **mice**; the human
  gene is curated as kidney specific, and human salivary-gland expression is not
  established (the broader tissue list often quoted for SLC4A9 is BTR1's). The
  protein does do part of the work of the process — basolateral Cl− uptake is the
  rate-limiting step of acinar fluid secretion — so this is a real role in rodent,
  not a necessity-only claim, but it is peripheral to the kidney function and
  rests entirely on rodent data.
- `GO:0055085`, `GO:0006820` and `GO:0098656` are TOO_GENERAL: each is an
  is_a/part_of ancestor (QuickGO) of GO:1902476 or GO:0140892, which are asserted
  here.

### Why there are no NEW rows

Three candidates were considered and all three are barred or unsupported.

1. `GO:0030321 transepithelial chloride transport`. Chambrey 2013 showed
   amiloride-resistant transepithelial Na+ and Cl− absorption abolished in
   Slc4a9−/− mouse CCDs, which is the best process evidence in the literature.
   But QuickGO puts GO:0030321 under `GO:0006820 monoatomic anion transport`,
   which the gene already carries, so CLAUDE.md's flat redundancy bar applies.
   The participation test is also not clearly met in the kidney: in the β-IC
   model Ae4 extrudes Na+ and HCO3− basolaterally while Cl− leaves through
   ClC-K2, so the Cl− that crosses the epithelium is not obviously carried by
   AE4. The question is recorded in `suggested_questions` instead.
2. A potassium transport term. Mouse Ae4 drives K+-dependent Cl−/HCO3− exchange
   and K+ efflux (PMID:27114614), and UniProt carries the K+ reaction by
   similarity, so the claim is real for the rodent protein. Every candidate
   (`GO:0071805` and its relatives) is an is_a/part_of descendant of the
   `GO:0055085` row the gene already carries, so the same bar applies.
3. Anything from the human literature. The only human experiment is the single
   Fig. 2 C pHi trace, and under the batch convention human experimental support
   for a term GOA already carries is cited on the existing row rather than added
   as a duplicate. It is cited on the GO:0140900 and GO:0140892 rows.

### Source defects filed

1. **MGI**, on the mouse `GO:0045177` row (record `UniProtKB:A0A494BA31`):
   either the term or the reference is wrong; filed as a query because the full
   text of PMID:14592810 was not available here.
2. **Reactome**, on `R-HSA-425483`: the summation states that "Consensus has
   emerged that it is indeed a Na+/HCO3- co-transporter (Lipovich et al. 2001)",
   citing a paper that performed no transport assay, and against which the
   functional literature now describes a cation-coupled Cl−/HCO3− exchanger. The
   event name also asserts a 1 Na+ : 3 HCO3− stoichiometry where UniProt's
   curated reaction is 1 Na+ : 2 HCO3− : 1 Cl−.
3. **Reactome**, on the same event: the tissue list "predominantly expressed in
   the kidney, salivary glands, testes, thyroid glands and trachea (Parker et al.
   2001)" is BTR1's (SLC4A11's) expression profile from that abstract; Parker
   reports AE4 as expressed mainly in the kidney. This one is provable from the
   abstract alone.
4. **Affinage**, three defects in the structured grounding of
   `SLC4A9-deep-research-affinage.md`: `GO:0140104 molecular carrier activity`
   for a membrane antiporter (the term's definition and all seven of its children
   are soluble carriers — protein, lipid, oxygen, sulfur, nucleocytoplasmic
   carriers and metallochaperones — so this is a label read without its
   definition); the Reactome pathway grounding `R-HSA-162582 Signal Transduction`,
   which nothing places SLC4A9 in; and the narrative's renal claim, cited to two
   salivary-gland papers, with the one kidney paper that supports it
   (PMID:23610411) missing from the record's citation list altogether.

Otherwise the Affinage record is accurate and well cited: each of its eight
dated findings is anchored to the right paper and is substantially faithful to it,
with the one slip noted above (the 2002 row gives the alpha-intercalated-cell
assignment as rat and mouse, where the abstract says rat and rabbit), and it is
the only source that assembled the whole literature. Its weakness is that the opening narrative merges rabbit, rat,
mouse and human results into statements about "SLC4A9 (AE4)" without species,
which is exactly the trap this gene sets. Its findings table does give the species
per row.

## Open questions

Recorded in `suggested_questions` / `suggested_experiments`: whether the kidney
mechanism is cotransport or Cl−-coupled exchange (nobody has varied Cl− in
β-intercalated cells); whether human AE4 is expressed outside kidney at all,
given `PE 2` and the BTR1 conflation in the secondary literature; whether the
transepithelial-transport term should be reachable despite the redundancy bar;
and which cation the human protein prefers, since only Na+ was tested on it.

## Verdict tally

All 26 GOA rows are reviewed; actions are consistent across rows sharing a term.

| action | rows | terms |
|---|---|---|
| ACCEPT | 13 | GO:0140892 (1), GO:0140900 (2), GO:0005886 (3), GO:0016323 (3), GO:0015701 (2), GO:1902476 (1), GO:0051453 (1) |
| TOO_GENERAL | 6 | GO:0005452, GO:0008509, GO:0016020, GO:0055085, GO:0006820, GO:0098656 |
| MODIFY → GO:0140892 | 4 | GO:0008510 (IBA, Ensembl IEA, UniProt ISS, Reactome TAS) |
| KEEP_AS_NON_CORE | 2 | GO:0035725, GO:0046541 |
| REMOVE | 1 | GO:0045177 |

No NEW rows, and no proposed new terms: the one activity GO cannot express (a
cation-nonselective anion exchanger) is raised as a question rather than as a term
request, because the shape of that request depends on how GO wants to handle
promiscuous cation sites across the SLC4 and SLC26 families.

Six source defects are filed: one against MGI (the apical donor row), two against
Reactome (the mechanism claim and the BTR1 expression conflation in R-HSA-425483)
and three against Affinage (the molecular carrier grounding, the Signal
Transduction pathway grounding, and the missing kidney citation).
