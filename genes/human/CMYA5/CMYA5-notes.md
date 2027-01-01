# CMYA5 (myospryn / TRIM76) — review notes

UniProt Q8N3K9, 4069 aa, HGNC:14305, chromosome 5q14.1. Reviewed human entry, release 2026_04.

## Why this gene is in the batch

GOA (2026-12) carries **12 rows on Q8N3K9 and nothing experimental**: one IBA, five IEA from
the UniProt subcellular-location vocabulary (GO_REF:0000044) and six ISS from
GO_REF:0000024. All twelve are cellular-component rows on five distinct terms (nucleus,
cytoplasm, sarcoplasmic reticulum, M band, perinuclear region of cytoplasm). There is **no
molecular-function and no biological-process annotation at all**, and no ND row either. The
count was confirmed against QuickGO (`geneProductId=Q8N3K9`, 12 hits), so the GOA file is
complete, and the human entry has no `GO:0005515` row despite BioGRID listing 37 and IntAct 14
interactions for it.

That is a striking state for a protein with ~eight primary papers, two independent knockout
mouse lines and a 2025 single-channel study. PAN-GO has reviewed the gene
(`DR   PAN-GO; Q8N3K9; 1 GO annotation based on evolutionary models.`) and produced exactly one
assertion: `is_active_in cytoplasm`.

## Protein

Very large (4069 aa, ~450 kDa observed as "413 kDa" in the early papers), muscle-restricted,
and almost entirely disordered N-terminally (MobiDB-lite covers most of residues 1-3050 in
blocks). The C-terminal ~1000 residues carry the tripartite-motif-like module: an amphipathic
helix H1 (3517-3544), a B-box coiled-coil (3545-3672, with a predicted COILED 3544-3653), two
fibronectin type-III domains (3704-3805, 3806-3898) and a B30.2/SPRY domain (3880-4065).
There is **no transmembrane segment and no signal peptide**, so every membrane/organelle
association is peripheral. UniProt also records a region "Required for RYR2 clustering"
(3052-3365, by similarity to mouse Q70KF4) — note this is not the region the 2025 paper maps
(see below). PANTHER places human CMYA5 and mouse Cmya5 in the same subfamily,
`PTHR24099:SF7`, inside the midline/MuRF-related E3-ligase family PTHR24099; myospryn lacks the
RING domain, so it is not an E3 ligase
[file:interpro/panther/PTHR24099/PTHR24099-entries.csv]. Benson et al. make the point
explicitly [source: PMID:28740084 "This similarity does not encompass the RING domain of the midline proteins potentially negating the possibility that myospryn is an E3 ubiquitin ligase."].

Expression: skeletal muscle and heart, which UniProt records from PMID:11297942
[source: file:human/CMYA5/CMYA5-uniprot.txt "Expressed in skeletal muscle; at a strong level and in heart."]; HPA calls the gene "Group enriched (skeletal muscle, tongue)";
CMYA5 is among the top 100 most abundant transcripts in human skeletal muscle
[source: PMID:28740084 "these data place CMYA5 (myospryn) in the top 100 most highly expressed transcripts in skeletal muscle"]. Down-regulated in Duchenne muscular dystrophy muscle
[PMID:11297942].

## Where the existing rows actually come from

Both propagation sources had to be identified before the rows could be judged.

* `UniProtKB:A0A286XF80` — the donor of the nucleus, sarcoplasmic reticulum and perinuclear
  rows — is **guinea pig (*Cavia porcellus*) CMYA5**, an *unreviewed* TrEMBL entry of 3757 aa
  (EBI proteins API). Its own GOA (QuickGO, 4 rows total) carries exactly three IDA rows,
  `GO:0005634`, `GO:0016529` and `GO:0048471`, all from **PMID:28740084** and all assigned by
  **UniProt**. So the human ISS rows rest on one paper's confocal images of guinea pig
  cardiomyocytes.
* `UniProtKB:Q70KF4` — the donor of the cytoplasm ISS row and the seed (`MGI:MGI:1923719`) of
  the cytoplasm IBA — is **mouse Cmya5**. Its GOA has 23 rows (QuickGO, complete), including
  `GO:0004864` protein phosphatase inhibitor activity (IDA, PMID:21427212, MGI),
  `GO:0070885` and `GO:0014733` (IGI, PMID:21427212, MGI), `GO:0043034` costamere (IDA ×2,
  PMID:16407236 and PMID:18252718, MGI), `GO:0042802` identical protein binding (IPI) and six
  `GO:0005515` IPI rows. Assigners verified per row in QuickGO's `assignedBy`.
* `PANTHER:PTN002788052` — the IBA node. PANTHER's data host is unreachable here, so
  `just phylo` could not be run and the node was not inspected. The committed InterPro
  representative-member subset was read instead as a lead.

### The guinea pig paper, read in full

PMID:28740084 (Benson et al. 2017, Sci Rep, full text cached) is the single experimental
source behind three of the five CC terms.

* Species and preparation: [source: PMID:28740084 "Enzymatically isolated guinea pig ventricular cardiomyocytes were fixed and processed for confocal immunofluorescence microscopy using the indicated antibodies."]
* Sarcoplasmic reticulum, and specifically the junctional SR:
  [source: PMID:28740084 "showed that myospryn is associated with the junctional SR (j-SR) rather than the majority of the longitudinal SR (l-SR) that also contain SERCA2 and sarcalumenin"].
* Nucleus — this is the weak one. The paper says
  [source: PMID:28740084 "Myospryn immunoreactivity was also present diffusely throughout the myocyte and also in or around the nucleus as described previously"], i.e. *in or around*, which is
  exactly the ambiguity `GO:0048471` perinuclear region exists to resolve. The same paper's
  heterologous-cell experiment points the other way:
  [source: PMID:28740084 "We also observed that minispryn immunoreactivity was found in the nucleus whereas myospryn was apparently excluded."]
* Z-line: [source: PMID:28740084 "Punctate myospryn immunoreactivity also overlapped with the continuous α-actinin labelling at the Z-line of the cardiomyocyte"], and in skeletal muscle
  [source: PMID:28740084 "In skeletal muscle myospryn (and minispryn) punctate immunoreactivity is observed flanking the Z-line (at the A-I band interface) in close apposition to RyRs"] —
  *flanking*, not at, which matters for the M-band row.
* The myospryn complex in mouse heart contains RyR2 and minispryn/FSD2 (immunoaffinity
  purification + mass spectrometry), and myospryn clusters RyR2 in COS-7 cells
  [source: PMID:28740084 "Myospryn redistributes RyR2 into clusters when co-expressed in heterologous cells whereas minispryn lacks this activity."]. The clustering region was mapped to mouse
  residues 2731-3041.

## The modern function: the cardiac dyad

Three papers from the Pu lab establish what CMYA5 is for. All the in vivo work is **mouse**.

* PMID:35449169 (Nat Commun 2022, full text). Proximity proteomics in intact mouse hearts put
  CMYA5 near dyads; it co-localises with RYR2 and is within PLA range of it
  [source: PMID:35449169 "Punctate red signal, indicating close proximity of RYR2 and CMYA5, was observed when both RYR2 and CMYA5 antibodies were included, but not with either in isolation."]. `Cmya5` knockout mice lose dyad architecture and jSR positioning
  [source: PMID:35449169 "Collectively, these data indicate that CMYA5 is required for dyad architecture and positioning with respect to Z-lines."] and have deranged junctional Ca2+
  release [source: PMID:35449169 "KO cardiomyocytes had elevated Ca2+ spark frequency, which was strongly augmented by β-agonist"]. Importantly for two older claims, the same paper reports
  negative results: [source: PMID:35449169 "Although CMYA5 has been reported to interact with PKA and titin, we did not observe altered localization of PKA"] and no NFAT3 redistribution, i.e. no
  sign that the calcineurin-NFAT pathway is activated in the knockout heart.
* PMID:39237710 (Nat Biomed Eng 2024, full text) adds the **only human experimental data on
  this protein beyond cell lines**: endogenous CMYA5 co-immunoprecipitates with RYR2 from human
  cardiac lysates [source: PMID:39237710 "In human cardiac lysates, the largest two CMYA5 immunoreactive bands co-immunoprecipitated with RYR2 (Supplementary Fig. 1e)."], CMYA5
  protein (not mRNA) is reduced in human dilated-cardiomyopathy ventricles, and human
  myocardium shows CMYA5 in a Z-line pattern [source: PMID:39237710 "As in the murine TAC model, CMYA5 localization in a Z-line pattern was similar between human HF and control myocardium"]. The
  authors' summary is the clearest statement of the molecular role
  [source: PMID:39237710 "Together, these data indicate that human DCM and murine TAC share reduced levels of CMYA5 protein capable of binding RYR2 and bridging between cardiac Z-lines and jSR."]. A miniaturised NT+MD9 fusion ("miniCMYA5") delivered by AAV restores dyads in mice
  and initiates dyad assembly in human iPSC-derived cardiomyocytes.
* PMID:41115167 (Circulation 2025, research letter, full text). The RYR2-interaction domain
  (CMYA5RID = residues 2731-3041 in the **mouse** numbering used by this series) is sufficient
  for direct channel inhibition
  [source: PMID:41115167 "Bacterially produced CMYA5RID but not GFP sharply decreased RYR2 open probability (PO) (Fig. 1E–G), demonstrating that CMYA5RID directly inhibits RYR2 activity."].
  Overexpression suppresses arrhythmia in Ryr2-R176Q mice and aberrant Ca2+ release in human
  iPSC-CMs carrying RYR2-S404R or RYR2-G3946S. Note the construct and the bilayer assay are
  rodent; the hiPSC-CM work tests the rodent fragment in human cells, not the human protein.

Direction of effect is consistent across the two: knockout *raises* spark frequency, the
isolated domain *lowers* RYR2 open probability. So CMYA5 restrains RYR2.

## The other binding partners, and what each is worth for human

| Partner | Paper | Species of the assay | Status here |
|---|---|---|---|
| dysbindin (DTNBP1) | PMID:14688250 | Y2H + co-IP from muscle extracts; species not stated in the abstract | not annotated; no GO row proposed |
| alpha-actinin-2 | PMID:16407236 | mouse | not annotated |
| PKA RIIalpha / dystrophin | PMID:18252718 | mouse (dystrophic muscle) | AKAP claim; contradicted in the KO heart by PMID:35449169 |
| desmin | PMID:17872945 (mouse neonatal cardiomyocytes, desmin-null hearts); PMID:30658136 (**human** CMYA5 aa 3859-4069 vs desmin aa 30-103, Y2H + SPR) | mouse / **human** | basis of the NEW `GO:0019215` row |
| M-band titin, CAPN3 | PMID:20634290 | not stated in the abstract (full text not cached) | M-band row kept non-core |
| calcineurin (PPP3CA) | PMID:21427212 | mouse C2C12 + transgenic mice overexpressing the TRIM-like domain | deliberately not proposed (below) |
| FHL2 | PMID:35176204 | in vitro pull-down, rat myocytes, mouse KO | perinuclear row supported |
| RYR2, FSD2/minispryn | PMID:28740084 (mouse heart, guinea pig imaging), PMID:35449169, PMID:39237710 (**human** co-IP), PMID:41115167 | mouse, guinea pig, **human** | basis of the NEW `GO:0044325` and `GO:0019855` rows |

PMID:30658136 is worth spelling out because it is human-on-human. The Methods clone the CMYA5
bait from NM_153610 (the human MANE transcript) nt 11648-12279 and desmin from NM_001927
(human *DES*) nt 174-395; the Results name the bait explicitly
[source: PMID:30658136 "However, full-length peripherin and vimentin did not interact with the c-terminus region of human myospryn (aa. 3859–4069)"] and report
[source: PMID:30658136 "Desmin (aa. 30–103) interacted with myospryn, and the amino acid change did not abolish the binding"]. The schizophrenia-associated Pro4063Leu (rs10043986, UniProt
VAR_042497) sits inside that binding site and the Leu allele binds desmin *more* strongly
[source: PMID:30658136 "The major allele (Pro or C allele) showed weaker binding compared to the minor allele (Leu or T allele)"], confirmed by SPR. Peripherin and vimentin do not bind, so the
specificity is for desmin among type III intermediate filaments. Caveats: fragments, and the
SPR proteins came from *E. coli* inclusion bodies with no post-translational modification (the
authors say so).

## Verdicts

* **Cytoplasm ×3 (IBA `is_active_in`, IEA, ISS)** — `TOO_GENERAL`. `projects/CYTOPLASM.md`:
  never ACCEPT in a eukaryote, never MODIFY a propagated row. Perinuclear region, sarcoplasmic
  reticulum, M band and the NEW costamere row are all `is_a`/`part_of` descendants of
  `GO:0005737` (QuickGO ancestors), asserted with `located_in`; and `core_functions.locations`
  names `GO:0016529`, which the policy reads as `is_active_in`, so the `is_active_in` IBA row
  is entailed too and not just the `located_in` pair.
* **Nucleus ×2 rows (IEA + collapsed ISS)** — `MARK_AS_OVER_ANNOTATED`. The guinea pig IDA
  behind the ISS rests on "in or around the nucleus" in a paper that also reports myospryn
  excluded from the nucleus of transfected cells; a 4069-residue, ~450 kDa protein with no NLS
  has no obvious route in; UniProt's own note says "Found predominantly at the periphery of the
  nucleus". Not REMOVE, because endogenous myospryn does give nuclear signal in cultured cells
  including human T98G [PMID:30658136]. `GO:0048471` is the term that carries the real claim.
* **Sarcoplasmic reticulum ×2 (IEA + collapsed ISS)** — `ACCEPT`, core. The one location where
  the dyad function happens, supported in guinea pig (IDA donor), mouse and human.
  Deliberately **not** refined to `GO:0014701` junctional SR membrane: that term is a membrane
  term and CMYA5 has no transmembrane segment or lipid anchor, and the rows' own evidence
  (a keyword mapping; a donor row that stops at SR) does not resolve a sub-compartment, so
  MODIFY is unavailable under the 2026-11-14 ruling. `GO:0016529` is formally a descendant of
  `GO:0005783` endoplasmic reticulum, so no separate ER row is wanted either.
* **M band (IEA)** — `KEEP_AS_NON_CORE`. Real but minor and contested: UniProt's own note
  hedges ("Occasionally present at the M-band level"), Benson's guinea pig skeletal muscle put
  the signal flanking the Z-line rather than at the M band, and the Pu lab saw no titin
  mislocalisation in the knockout. The interesting part is the evidence code — see defects.
* **Perinuclear region ×2 (IEA + ISS)** — `KEEP_AS_NON_CORE`. Well supported (guinea pig IDA,
  desmin-dependence in mouse, FHL2-dependent redistribution in rat/mouse) but it is not where
  the dyad function is exercised.

### Duplicate ISS rows

GOA holds `GO:0005634` ISS and `GO:0016529` ISS **twice each**, identical in every column except
DATE (2018-07-27 and 2021-01-27). `GO:0048471` ISS appears only once (2018) and the mouse-donor
`GO:0005737` ISS only once (2021). The repo's seeding step already collapsed each pair into one
row in the stub, and this review keeps that collapse. The same doubling is present on the mouse
entry Q70KF4 (`GO:0005634` ISS ×2 and `GO:0016529` ISS ×2, same donor A0A286XF80), which reads
as a re-annotation pass that did not retire the older rows rather than anything gene-specific —
filed as a SUSPECTED defect with `requested_change: CHECK`, not as a deletion request.

## Deliberate non-proposals

* **`GO:0004864` protein phosphatase inhibitor activity / `GO:0070885` negative regulation of
  the calcineurin-NFAT cascade.** The mouse donor carries both (IDA and IGI, PMID:21427212,
  MGI), and UniProt's human FUNCTION block repeats the claim by similarity
  [source: file:human/CMYA5/CMYA5-uniprot.txt "May attenuate calcineurin ability to induce slow-fiber gene program in muscle and may negatively modulate skeletal muscle regeneration (By similarity)."], so an ISS row would pass
  mechanically. It is not proposed because the evidence is an overexpressed TRIM-like domain in
  C2C12 cells and in transgenic mice, and because the best-powered test since then looked for
  the pathway in the straight knockout and did not find it
  [source: PMID:35449169 "measurement of nuclear and cytoplasmic NFAT3 did not support the activation of the hypertrophic calcineurin pathway"]. Recorded as a question instead.
* **`GO:0060315` negative regulation of ryanodine-sensitive calcium-release channel activity.**
  Comparator check (QuickGO, exact term, taxon 9606): the term has 2 human annotations, CALM1
  and CALM2, both IDA. The proteins that inhibit RYR2 and are annotated for it — FKBP1B and
  GSTM2, both IDA — carry the molecular function `GO:0019855` and *not* this process term. The
  query returns positives, so the absence is informative: it is a convention, not a gap. The MF
  row is proposed and the BP row is not.
* **`GO:0030018` Z disc.** Every description in the literature is "flanking", "adjacent to" or
  "in a Z-line pattern", and the dyad sits beside the Z-line rather than in it. `located_in`
  would overstate it. Raised as a question.
* **`GO:0030314` junctional membrane complex** (the dyad itself) and **`GO:0033292` T-tubule
  organization.** The first is a complex term and CMYA5's membership has not been shown as
  such; the second is a downstream consequence of jSR mispositioning in the knockout, not work
  CMYA5 does. Both left out; the dyad-assembly gap is recorded as a proposed term instead.
* **Protein binding rows for dysbindin, alpha-actinin, titin, CAPN3, dystrophin, FHL2.** All
  rodent or species-unstated, and bare `GO:0005515` is not wanted (repo policy). The
  interactions are recorded in the reference findings.

## Ontology gap

GO has no term for the assembly of the cardiac dyad — the apposition of junctional SR to the
T-tubule beside the Z-line. `GO:0030314` names the structure, `GO:0033292` names T-tubule
organization, and `GO:0051640`/`GO:0051657` are generic organelle localization. The process
CMYA5 actually performs ("anchors jSR to Z-lines", the first step of dyad assembly) is not
expressible, which is why this review proposes no BP row for the gene's central activity and
files a `proposed_new_terms` entry instead.

## Curation gaps (for the record, not knowledge gaps)

* Mouse Cmya5 has no `GO:0043034`-independent MF row for RYR2 binding: the 2017 and 2022
  interactions are recorded as bare `GO:0005515` IPI (PMID:28740084, with
  `UniProtKB:Q8BZ52` = mouse Fsd2), so no orthologue carries `GO:0044325`.
* Neither mouse nor guinea pig carries `GO:0019855` or `GO:0019215`, checked
  against the complete QuickGO row lists for both accessions (23 and 4 rows), so descendants
  cannot be hiding.
* Human Q8N3K9 has no `GO:0005515` row at all despite 37 BioGRID and 14 IntAct interactions.
* PMID:20634290 is not cached in full; UniProt tags its M-line statement `ECO:0000269` on the
  human entry but the abstract does not say which species was immunostained. A full-text
  request is attached to that quote.

## Open questions

1. Which species was immunostained at the M band in PMID:20634290, and does the human protein
   have a genuine M-band pool distinct from the Z-line-flanking dyadic pool?
2. Does full-length human CMYA5 inhibit human RYR2 in a bilayer, or is the activity a property
   of the isolated RID fragment?
3. Is the nuclear signal seen in cultured cells (C2C12, N18TG2, T98G) a real nuclear pool, a
   perinuclear rim read as nuclear, or antibody background?
4. Does CMYA5 inhibit calcineurin in human skeletal muscle, given the negative NFAT result in
   the mouse heart?
5. What does the schizophrenia-associated Pro4063Leu do to dyad assembly, as opposed to desmin
   affinity measured with fragments?
