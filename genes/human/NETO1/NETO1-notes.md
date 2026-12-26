# NETO1 (human, UniProtKB:Q8TDF5) — research notes

Reviewer notes for the GO annotation review. Scope: human NETO1 (neuropilin and
tolloid-like protein 1, gene symbol NETO1, synonym BTCL1), a single-pass type I
transmembrane CUB/LDLa protein that acts as an auxiliary subunit of ionotropic
glutamate receptors.

## 1. What the record itself says

From `NETO1-uniprot.txt` (UniProt 2026_04, entry version 185):

- 533 aa, 60191 Da (`SQ   SEQUENCE   533 AA;  60191 MW;`). Signal peptide 1-22,
  extracellular 23-344, `TRANSMEM 345..365` (helical), cytoplasmic 366-533.
  CUB 1 at 41-155, CUB 2 at 172-287, LDL-receptor class A at 291-327, and a
  C-terminal `MOTIF 531..533 /note="PDZ-binding"` — the sequence ends `...NTTRV`,
  i.e. the class I PDZ ligand TRV.
- Three isoforms. Isoform 3 (Q8TDF5-3) is displayed and is MANE-Select
  (`MANE-Select; ENST00000327305.11; ... NM_138966.5; NP_620416.2.`). Isoforms 1
  and 2 use an alternative leader exon (VSP_012853, residues 1-10 → MLAEPFPKV);
  isoform 1 is additionally truncated at residue 157 (VSP_012854/VSP_012855) and
  is the "soluble" sNETO1.
- Tissue specificity (ECO:0000269|PubMed:11943477): "Isoform 1 and isoform 2 are
  retina-specific. Isoform 3 is found in retina as well as at lower levels in
  adult and fetal brain."
- Every FUNCTION and SUBUNIT statement carries ECO:0000250 (by similarity): the
  record describes NETO1 only as an NMDAR accessory subunit and says nothing
  about kainate receptors (see §6 for the defect).
- `PE   1: Evidence at protein level;` rests on proteomics identification, not on
  a function assay.

GOA (`NETO1-goa.tsv`, 24 rows) contains **no experimental row at all**: 4 IBA
(GO_Central, PAINT node PTN002901489), 15 IEA (UniProt SubCell, Ensembl Compara,
ARBA, GOC inter-ontology) and 5 ISS (UniProt, GO_REF:0000024, donor
UniProtKB:Q8R4I7). There are no PMID, TAS/NAS or Reactome rows, so there is no
Reactome identifier on this gene to check against the local `reactome/` cache.
(`reactome/R-HSA-112316.md` exists, because Affinage grounds the gene to the
top-level "Neuronal System" pathway, but that entry holds only the pathway
summary and does not name NETO1.)

## 2. Who the propagation donors actually are (verified, not assumed)

The four IBA rows all come from PAINT node `PTN002901489`. The repo's PAINT
export `interpro/panther/PTHR24251/PTHR24251-paint.tsv` carries exactly four IBD
rows for that node, and the seed lists and dates match the GOA rows item by item
(GOA adds the node id itself to WITH/FROM):

| term | IBD seeds (paint.tsv) | date | GOA WITH/FROM | GOA date |
|---|---|---|---|---|
| GO:0098839 | MGI:MGI:1921763, MGI:MGI:2180216 | 20250618 | same + PANTHER:PTN002901489 | 20250618 |
| GO:0035255 | MGI:MGI:1921763, MGI:MGI:2180216 | 20211209 | same + PANTHER:PTN002901489 | 20211209 |
| GO:0098696 | RGD:1305310 | 20250618 | same + PANTHER:PTN002901489 | 20250618 |
| GO:0099645 | MGI:MGI:2180216, RGD:1305310 | 20250618 | same + PANTHER:PTN002901489 | 20250618 |

Identities checked against the EBI proteins API cross-references, not inferred
from the gene's name:

- `MGI:2180216` = **mouse Neto1** (UniProtKB:Q8R4I7, `MGI MGI:2180216 {'gene designation': 'Neto1'}`)
- `MGI:1921763` = **mouse Neto2** (UniProtKB:Q8BNJ6)
- `RGD:1305310` = **rat Neto2** (UniProtKB:C6K2K4) — *not* rat Neto1, which is
  RGD:1566269 (D4AAD6). So `GO:0098696` is seeded by the paralogue alone.
- `ENSMUSP00000057340`, the Ensembl Compara WITH on every GO_REF:0000107 row, is
  the mouse Neto1 protein (Q8R4I7).

Human NETO1 and mouse Neto1 are both in PANTHER subfamily PTHR24251:SF27
(`PTHR24251-entries.csv`); mouse and rat Neto2 are in SF26. Both NETO1 and NETO2
are kainate-receptor auxiliary subunits, so a node spanning the Neto clade is a
reasonable place for these assertions; `just phylo` could not be run because
`data.pantherdb.org` is unreachable in this environment, so the node placement
itself was not inspected. No IBA row is overruled here, so no tree citation is
required.

Donor annotations, read from QuickGO with an unfiltered gene-product query, so
the counts are of rows the gene itself carries, to any term (`geneProductId=Q8R4I7`,
62 rows; `geneProductId=C6K2K4`, 27 rows), with the **assigner** read off the
`assignedBy` field rather than assumed:

- mouse Neto1: `GO:0007613` memory, `GO:0008542` visual learning, `GO:0048169`
  LTP regulation — all IMP from PMID:19243221, assigned by **UniProt**;
  `GO:0014069` postsynaptic density IDA (UniProt, PMID:19243221; MGI,
  PMID:21734292); `GO:0060076` excitatory synapse IDA (UniProt, PMID:19243221);
  `GO:0045202` synapse IDA (MGI, PMID:21734292); `GO:0035255` ionotropic
  glutamate receptor binding IPI ×4 (MGI, PMID:21734292, with PR:P39087 Grik2,
  PR:Q60934 Grik1, PR:Q8BMF5 Grik4, PR:P35438 Grin1); `GO:0098839`,
  `GO:0098978`, `GO:0099645`, `GO:0098685`, `GO:0140231` all assigned by
  **SynGO** (PMID:19243221, PMID:26720915, PMID:28680963). Also `GO:0005515`
  IPI with Grin2a (P35436/Q00959), Grin2b (Q01097/Q00960), Dlg4 (Q62108,
  P78352), Dlg3 (P70175) and Dlg2 (Q91XM9) from PMID:19243221.
- rat Neto2: `GO:0098696` IDA + IMP from PMID:28717010, assigned by **SynGO** —
  that is the sole experimental grounding of the GO:0098696 IBD, and it is a
  Neto2 paper (phosphorylation of Neto2 Ser-409 controlling GluK1 synaptic
  targeting).

Every ISS row's donor (Q8R4I7) **does** itself carry the transferred term
experimentally (memory, visual learning, GO:0048169, GO:0014069, GO:0060076), so
ISO would also have fitted; ISS is kept because the rows are UniProt's own
curator-judgment transfers (GO_REF:0000024) and recoding them is not this
review's business.

## 3. The literature

### 3.1 The NMDAR arm (mouse)

[PMID:19243221 Ng et al. 2009 PLoS Biol, full text cached] is the founding paper
and the source of most of the propagated rows. Mouse protein throughout.

- Domain architecture, confirming the human record: "Neto1 encodes a 533 amino
  acid polypeptide with an N-terminal ER signal sequence, two CUB domains, one
  low-density lipoprotein receptor domain class A (LDLa) motif, a transmembrane
  domain, and a cytoplasmic tail terminating in a class I PDZ binding tripeptide
  ligand (TRV-COOH) (Figure 1A)."
- Location: "Neto1 was prominently expressed in the crude synaptosomal (Figure
  2A, lane S2) and PSD fractions, but was absent from the synaptic vesicle
  fraction (Figure 2A, lane LP2)." → "Together, these findings demonstrate that
  Neto1 is a component of the PSD of excitatory synapses."
- PDZ binding: "Altogether, these findings indicate that Neto1 associates with
  PSD-95 in brain synapses through the binding of its C-terminal tripeptide with
  the PDZ domains of PSD-95." The interaction is TRV-dependent and maps to PDZ3.
- Receptor binding: NR1/NR2A/NR2B co-IP from synaptosomes; the ectodomain, and
  specifically CUB1, is sufficient: "These results indicate that the
  Neto1:NMDAR extracellular interaction is dependent on the first CUB domain of
  Neto1." And, importantly for GO:0035255: "We therefore conclude that Neto1 is a
  component of the NMDAR complex but is not a general component of ionotropic
  glutamate receptor complexes." (AMPAR GluR2 did not co-IP; the kainate arm was
  found two years later.)
- Phenotype: NR2A reduced ~1/3 in hippocampal PSD, NR2A puncta down ~60%, NR2B
  and PSD-95 unchanged — "Neto1 is required to establish or maintain the normal
  abundance of NR2A-containing NMDARs in the PSD"; tbLTP at Schaffer
  collateral-CA1 reduced ~50%; spatial learning and memory impaired and rescued
  by the ampakine CX546.
- Two controls matter for the behaviour terms: the visible-platform pretraining
  was normal ("indicating that the lack of Neto1 had no detectable adverse
  effects on the visual and motor functions required for this task") and
  "Neto1-null mice were not impaired in novel object recognition."

[PMID:23621516 Cousins et al. 2013 J Neurochem, abstract only] places Neto1 in an
APP695/GluN1/GluN2 trafficking complex, maps the interaction to the **GluN2
intracellular tail** (not the ectodomain, contradicting Ng et al.'s CUB1 mapping
in heterologous cells) and reports that Neto1 *reduces* NMDAR surface
expression. Note "Neto1(HA) did not co-immunoprecipitate APP695(FLAG)" — APP is a
complex co-member, not a direct partner.

### 3.2 The kainate-receptor arm (mouse, rat and — once — human)

[PMID:21734292 Tang et al. 2011 J Neurosci, abstract only] establishes the KAR
role in mouse: "We found that Neto1 and KARs coimmunoprecipitated from brain
lysates, from postsynaptic densities (PSDs) and, in a manner dependent on Neto1
CUB domains, when coexpressed in heterologous cells."; ~50% reduction of
GluK2-KARs in hippocampal PSDs in the null; "Neto1 strongly localized to CA3
stratum lucidum, and loss of Neto1 resulted in a selective deficit in
KAR-mediated neurotransmission at mossy fiber-CA3 pyramidal cell (MF-CA3)
synapses"; Neto2 null had no such effect.

[PMID:21623363 Straub et al. 2011 Nat Neurosci, full text] is the paper Affinage
omits and the one that creates the apparent conflict: in mouse, Neto1 sets the
high-affinity kainate binding pattern and the slow kinetics of native KARs, but
"These results show that Neto1 modulates the channel properties, but not surface
expression, of KARs." ("Utilizing this assay, we found no significant
differences in the surface expression of GluK2/3 and GluK5 between wild-type and
Neto1-knockout littermates".)

[PMID:24403160 Wyeth et al. 2014 J Neurosci, full text] resolves it by electron
microscopy at MF-CA3: "Fewer MF–CA3 synapses were labeled in Neto-null mice
(11%) than in the wild types (26%), reducing the density of postsynaptic
Immunogold by half". **The two results are compatible**: total surface
expression is unchanged (Straub) while the *synaptic/PSD* share falls (Tang,
Wyeth). Wyeth also found GluN2A immunogold unchanged but postsynaptic GluN2B
"robustly increased" at MF-CA3 in Neto-null mice, i.e. the NMDAR
subunit-composition effect holds at that synapse even though the GluN2A loss
Ng et al. saw at CA1 does not.

[PMID:26720915 Sheng et al. 2015 eLife, full text; SynGO's source for
GO:0099645] — "Both Neto1 and Neto2 profoundly increase GluK1 surface expression
and also drive GluK1 to synapses", with the two steps separable. Assays were done
by biolistic transfection into **rat** hippocampal slice cultures.

[PMID:26277340 Fisher 2015 Neuropharmacology, full text] — **the only study in
this corpus that assayed the human protein.** Methods: "Cells were transfected
using calcium-phosphate precipitation with full-length cDNAs for rat GluK1-2a(Q)
... rat GluK2(Q) ... mouse Neto1 ... human Neto1 and/or rat Neto2 ... in
mammalian expression vectors", and the Results say plainly "The present studies
were performed with a human Neto1 subunit while the initial report used a mouse
clone (Copits et al. 2011)." With human NETO1 co-expressed with rat GluK1 in
HEK-293T cells: glutamate EC50 fell from 124.6 ± 16.2 µM to 4.4 ± 0.4 µM;
"Addition of Neto1 significantly increased the peak amplitude of the second
response relative to the first ..., indicating a substantial increase in the
recovery from desensitization"; inward rectification by cytoplasmic polyamines
was relieved; macroscopic desensitization of partially occupied receptors was
reduced while saturated-receptor desensitization stayed fast. A mouse-clone
control gave the same result: "Thus, no substantial functional differences were
apparent between the mouse and human Neto1 subunits in their interaction with
GluK1 under these recording conditions." Chimeras placed the Neto1/Neto2
difference in "the extracellular N-terminal region containing the two CUB
domains".

Other recombinant work, all with Neto1 of unstated or rodent origin:
[PMID:22973017 Fisher & Mott 2012] — Neto subunits reduce voltage-dependent
polyamine block of GluK2(Q); the **LDLa** domain mediates the desensitization
effects while the **intracellular C-terminal** positive residues mediate the
rectification effect, and the two are genetically separable.
[PMID:23798491 Fisher & Mott 2013] — Neto1 with GluK2/GluK5 essentially
eliminates desensitization at micromolar glutamate and speeds recovery, with
qualitatively similar effects on GluK1/K5, GluK3/K5 and GluK2/K4; no domain
mapping in that paper. [PMID:34634333 Vinnakota et al. 2021] — purified Neto1
ectodomain is monomeric, binds GluK2 with micromolar affinity, ~2.8-fold weaker
for desensitized receptors, and its shape is calcium-sensitive.
[PMID:41197725 Saunders & Niu 2025, full text] — laser-pulse photolysis in
HEK-293 cells: "NETO1 slows the channel-opening and channel-closing rate by
∼2-fold, whereas NETO2 slows these rates by ∼7-fold and ∼3-fold, respectively";
the NETO plasmids came from the Tomita laboratory and **the paper does not state
their species**, so no species claim is made for this result here.

### 3.3 Trafficking and development (rodent)

[PMID:28680963 Orav et al. 2017 eNeuro, full text; SynGO's source for GO:0140231
and GO:0098685] — in Neto1-/- mouse hippocampal cultures axonal targeting of most
KAR subunits is reduced and GluK1c selectively so; presynaptic GluK1 KAR tonic
inhibition at immature CA3-CA1 synapses is lost; synaptophysin puncta density
falls and is rescued by GluK1c. NETO1's own axonal localisation rests on
over-expressed tagged protein: "NETO1-HA was detected in MAP2 negative axonal
processes" and, in the discussion, "When overexpressed in cell cultures, both
NETO1 and NETO2 were detected in axons".

[PMID:31044365 Orav et al. 2019 Mol Neurobiol, full text] — NETO1, not NETO2, is
needed for dendritic delivery of KAR subunits and for formation of
KAR-containing synapses in cultured GABAergic neurons; postsynaptic and
metabotropic KAR signalling is impaired in Neto1 knockout CA3 stratum radiatum
interneurons.

[PMID:30421168 Jack et al. 2019 Mol Neurobiol, abstract only] — NETO1
over-expression promotes dendritic growth of interneurons, not pyramidal cells,
in rat visual cortex organotypic cultures. Over-expression gain-of-function in
rat; not used to support any annotation here.

[PMID:11943477 Stöhr et al. 2002 Gene, abstract only] — the cloning paper, human
and mouse. It is the authority for the isoforms and the only source behind the
"Secreted" statement: "Usage of the internal exon 5 is restricted to the retinal
tissue and generates a truncated transcript that codes for a putative soluble
protein, termed sNETO1, with only one copy of the CUB domain while lacking the
LDLa module." Note *putative*; no soluble NETO1 protein has been demonstrated.

### 3.4 Human-specific data

Apart from the human NETO1 construct in PMID:26277340, searches of Europe PMC
(`"NETO1" AND "human"`, `"NETO1" AND "variant"`, `"NETO1" AND ("schizophrenia"
OR "autism" OR "epilepsy")`, `"NETO1" AND "expression" AND "brain"`) returned no
study of the endogenous human protein: no human knockout/knockdown, no human
tissue immunolocalisation, no Mendelian disease association. UniProt records
`HPA; ENSG00000166342; Group enriched (brain, retina).` and `Pharos; Q8TDF5; Tbio.`
Human relevance therefore rests on (i) 95% protein identity to mouse Neto1 over
an identical 533-residue architecture with the TRV motif conserved, and (ii) the
one human-construct electrophysiology study.

## 4. Verdict summary

Core claim accepted: NETO1 is an auxiliary subunit of ionotropic glutamate
receptors — kainate receptors above all — which binds the receptor through its
CUB domains, is anchored at the postsynaptic density membrane through a C-terminal
TRV/PDZ interaction with DLG-family scaffolds, modulates receptor gating
(agonist potency, desensitization onset and recovery, polyamine block,
opening/closing rates), and sets the receptor's synaptic and axonal/dendritic
complement.

- ACCEPT: GO:0035255 (×2), GO:0098839 (×2), GO:0098978, GO:0098685, GO:0098696,
  GO:0099645 (×2), GO:0140231.
- KEEP_AS_NON_CORE: GO:0005886; GO:0014069 (×2); GO:0060076 (×2); GO:0007613
  (×2); GO:0008542 (×2); GO:0048169 (×2) — the behaviour and plasticity terms are
  organismal read-outs of a synaptic molecular role, and the PSD/excitatory-synapse
  location rows are coarser statements of the accepted PSD-membrane location.
- TOO_GENERAL: GO:0045202 synapse — "which synapse?" is answered on the gene by
  GO:0098839, GO:0098978, GO:0060076, GO:0098685 and GO:0014069, every one of
  which is a descendant (checked in QuickGO).
- MARK_AS_OVER_ANNOTATED: GO:0005576 extracellular region (an untested,
  isoform-1-only prediction applied entry-wide) and GO:1904115 axon cytoplasm (a
  GOC inter-ontology inference placing a type-I membrane protein in the axoplasm).
- NEW (4): GO:0099602 (IDA, PMID:26277340, human protein), GO:0030165 (ISS),
  GO:0032983 (ISS, part_of), GO:0098686 (ISS, is_active_in).

Ancestry checks done in QuickGO before any of this: GO:0098696 is **not** a
descendant of GO:0099645 (its ancestors are regulation-of-localisation terms, so
the two rows are distinct claims, neither redundant on the other); GO:0098686 is
**not** a descendant of GO:0098978 (it sits under GO:0098984 neuron to neuron
synapse) but **is** a descendant of GO:0045202, which is why that row is
TOO_GENERAL rather than removed; GO:0098839 has GO:0014069, GO:0045211 and
GO:0005886 among its ancestors.

### Why GO:0008542 visual learning is kept

The phenotype behind it is spatial (Morris water maze, delayed matching-to-place,
displaced object), and the two explicitly visual controls in PMID:19243221 — the
visible-cued platform and novel object recognition — were normal, so on its face
"visual learning" looks like the wrong modality. It is kept because **GO:0008542
carries "spatial learning" as a related synonym** (checked in the QuickGO term
record), i.e. GO has deliberately made this term the home for water-maze
phenotypes, and because the maze is learned from repeated exposure to distal
visual cues, which satisfies the term's definition. Proposing a separate spatial
learning term would be arguing with a decision GO has already taken, so the point
is raised as a question for the ontology editors instead.

### Why GO:0099602 is proposed as IDA and not ISS

The human protein itself was assayed in PMID:26277340 (glutamate potency,
desensitization recovery, polyamine block, with a mouse-clone control). Comparator
check: GO:0099602 has only 5 annotations in GOA, one of them *Drosophila* stg1 by
IDA (FlyBase) — a TARP-type auxiliary subunit in exactly the same role — so the
term is not withheld from auxiliary subunits by convention; the query returns
positives, so the near-absence is not a malformed-query artefact. The term is not
an ancestor or descendant of GO:0035255 (binding) and is not on the gene or in
its ancestry.

### Why GO:0032983 part_of is proposed

Comparator check: human CACNG2 carries `part_of GO:0032281` AMPA glutamate
receptor complex (ISS/IBA/IEA) and rat Cacng8 carries it by IDA
(PMID:19265014), so GO does put iGluR auxiliary subunits in the receptor complex;
no Neto in any species carries the kainate-receptor complex term, which is a
curation gap rather than a convention. GO:0032983 is a descendant of GO:0005886,
which the gene carries as a `located_in` row — a different kind of claim
(membership of a complex vs. residence in a membrane), and GO places complex
terms under the membrane they sit in, so the overlap is structural, not
redundancy.

## 5. Open questions and curation gaps

- Does human NETO1 associate with human NMDARs at all? Every NMDAR result is
  mouse, the ectodomain/intracellular-tail mapping is contradictory between
  PMID:19243221 and PMID:23621516, and PMID:21623363 found no KAR-trafficking
  effect where PMID:21734292 did. A human-neuron (iPSC) interactome would settle
  the species question in one experiment.
- Is sNETO1 (isoform 1) ever made as a protein, and does a soluble NETO1
  ectodomain act in trans on retinal KARs? The purified ectodomain binds GluK2
  (PMID:34634333), so the question is not idle, but the only evidence for the
  secreted form is a splice prediction.
- Curation gaps (not knowledge gaps): mouse Neto1 has no `GO:0032983` or
  `GO:0030165` row although PMID:21734292 and PMID:19243221 support both, and
  rat Neto1 (RGD:1566269, D4AAD6) carries no annotation from the rodent Neto1
  literature at all. Human NETO1 carries no experimental row although
  PMID:26277340 assayed the human protein.
- Ontology note: GO:0099645's definition reads "A process in which a
  neurotransmitter is transported to, or maintained in, a location within the
  membrane adjacent to a postsynaptic specialization (e.g. postsynaptic
  density)." — the term is about the *receptor*, not the neurotransmitter. Worth
  reporting to the ontology editors.

## 6. Source defects filed

UniProt (UniProtKB:Q8TDF5):
1. `CC SUBUNIT` reads "Interacts with PLZ domains of DLG2, DLG3 and DLG4" — PLZ
   should be PDZ.
2. `CC SUBCELLULAR LOCATION` gives "Postsynaptic density membrane" to **isoform
   2** and only "Cell membrane" to isoform 3, yet the same record's tissue
   specificity makes isoforms 1 and 2 retina-specific and isoform 3 the brain
   isoform, and the mouse Neto1 donor's N-terminus (MIYGRSLFHII…, checked at the
   EBI proteins API) matches isoform 3 (MIHGRSVLHIV…), not isoform 1/2's
   MLAEPFPKV. The synaptic location belongs on the brain isoform.
3. `CC FUNCTION` describes only the NMDAR role and omits the kainate-receptor
   auxiliary-subunit role, which is the better-evidenced one.
4. The `GO:0005576` GAF row propagates an isoform-1-only, ECO:0000305
   "Secreted" statement to the whole entry with no isoform qualifier.

GOC: the GO_REF:0000108 inter-ontology inference `involved_in GO:0140231` →
`located_in GO:1904115 axon cytoplasm` cannot hold for the integral-membrane
subunits of the transported complex, which face the axoplasm but are not in it.

Affinage (https://affinage.wi.mit.edu/api/gene/NETO1):
5. `molecular_activity` grounds NETO1 to GO:0060089 molecular transducer
   activity; NETO1 transduces nothing, and the fitting term is GO:0099602.
6. `localization` stops at plasma membrane and omits the postsynaptic density
   membrane, which is the compartment the whole corpus is about.
7. `partners` lists APP although its own cited paper states "Neto1(HA) did not
   co-immunoprecipitate APP695(FLAG)".
8. `citations` omit PMID:21623363 (Straub 2011) and PMID:24403160 (Wyeth 2014),
   the two papers that define and then resolve the trafficking controversy the
   narrative asserts one side of.
9. The narrative attributes the CUB-domain basis of desensitization control to
   PMID:23798491, which maps no domains, and drops the LDLa result of
   PMID:22973017.

Otherwise the Affinage record is accurate: its eleven dated findings match their
abstracts, and the kainate-receptor sentence it carries is relied on here.
