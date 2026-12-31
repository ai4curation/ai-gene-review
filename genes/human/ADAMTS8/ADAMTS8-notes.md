# ADAMTS8 (Q9UP79, METH-2) research notes

## Summary

ADAMTS8 is a 889-residue secreted zinc metalloendopeptidase of the ADAMTS family
(signal peptide 1-26, furin-removable propeptide 27-213, peptidase M12B catalytic domain
219-429 with the HEXXHXXGXXH zinc site His363/Glu364/His367/His373, disintegrin-like
domain 438-525, central TSP type-1 repeat 526-581, cysteine-rich and spacer domains
690-831, and a C-terminal TSP type-1 repeat 833-888). It is the closest relative of
ADAMTS15 and sits in the ADAMTS1/4/5/15 "proteoglycanase" cluster by sequence, but it is
**not** a proteoglycanase in practice. Expression is highest in lung and heart.

GOA (2026-12) holds **17 rows and not one experimental evidence code**: four IBA rows from
one PAINT node, seven InterPro/ARBA/GOC IEA rows, one ISS row from the pig orthologue, four
legacy PINC TAS rows, and nothing from any paper published after 1999. None of the modern
ADAMTS8 literature has been curated into GO at all (QuickGO by reference, 2026-12-22:
PMID:34687701, PMID:31556812 and PMID:15296936 each return 0 annotations in any species).
The mouse orthologue P57110 has 10 annotations, all IBA/IEA, and no experimental row either.

## Key primary literature (human protein unless stated)

- **PMID:10438512** (Vazquez 1999, JBC; abstract only in cache, `full_text_available: false`).
  The METH-1/METH-2 paper that defines the gene. Recombinant human METH-2 (= ADAMTS8) is a
  secreted, proteolytically processed protein [source: PMID:10438512 "Both METH-1 and METH-2 represent single copy genes, which encode secreted and proteolytically processed proteins."] that suppresses
  FGF-2-induced corneal vascularisation and VEGF-induced CAM angiogenesis [source: PMID:10438512 "METH proteins suppressed fibroblast growth factor-2-induced vascularization in the cornea pocket assay and inhibited vascular endothelial growth factor-induced angiogenesis in the chorioallantoic membrane assay."], more potently than TSP-1 or endostatin on a molar basis, and it inhibits
  endothelial but not fibroblast or smooth-muscle proliferation [source: PMID:10438512 "METH-1 and METH-2 were shown to inhibit endothelial cell proliferation, but not fibroblast or smooth muscle growth."]. The host species of the cornea and CAM assays is not stated in the cached
  abstract, so it is not asserted here. This is the direct evidence behind the two NEW/MODIFY
  verdicts below.
- **PMID:10610729** (Georgiadis 1999, Genomics; abstract only). Cloning of **mouse** Adamts8
  cDNA and chromosomal mapping (mouse chr 9 ~11 cM, human 11q25). Defines the family as zinc
  metalloendopeptidases [source: PMID:10610729 "A disintegrin-like and metalloprotease domain with thrombospondin type I modules (ADAM-TS) describes a novel family of zinc metalloendopeptidases."] and gives
  the lung/heart expression [source: PMID:10610729 "Adamts8 is expressed at low levels throughout development and in adult mouse lung and heart."]. It contains **no transport assay of any kind** - see the
  GO:0009673 defect below.
- **PMID:34687701** (Santamaria 2021, JBC; **full text cached**). The definitive biochemical
  characterisation. Recombinant human WT ADAMTS8 and its active-site mutant [not found word for word in our copies: its active site mutant (E364Q, hereafter designated as EQ)] were expressed in HEK293T and purified.
  Findings used here:
  - Enzymatically active: cleaves α2-macroglobulin [source: PMID:34687701 "ADAMTS8-mediated proteolysis of α2M was observed, confirming its enzymatic activity."].
  - ECM-bound: [source: PMID:34687701 "These results suggest that ADAMTS8 remains bound to the cell-ECM monolayer unless heparin is added."]; [source: PMID:34687701 "Once secreted, ADAMTS8 binds to the ECM, where it can be released by heparin"]. First direct human evidence for the GO:0031012 rows.
  - Zymogen plus furin-activated mature forms [source: PMID:34687701 "corresponding to the predicted size of zymogen and furin-cleaved mature (activated) forms of the enzyme"]; autolysis at six sites
    (Ala734-Leu735, Tyr742-Leu743, Gln789-Leu790, Leu790-Leu791, Met816-Gln817, Ser818-Ser819),
    all in the spacer domain.
  - **Not a proteoglycanase**: no aggrecan cleavage to 500 nM [source: PMID:34687701 "neither ADAMTS1 nor ADAMTS8 was able to significantly cleave aggrecan even at concentrations up to 500 nM"], no biglycan
    [source: PMID:34687701 "ADAMTS8 did not appreciably cleave biglycan even upon 24 h incubation at 500 nM"], no
    versican [source: PMID:34687701 "In contrast, ADAMTS8 did not show any proteolytic activity in these assays."],
    and the authors' conclusion [source: PMID:34687701 "our results strongly suggest that aggrecan is not a physiologically relevant substrate for ADAMTS8"].
  - **Osteopontin (SPP1) is the one validated substrate**: cleaved at an enzyme/substrate ratio
    of 0.07 [source: PMID:34687701 "we found that ADAMTS8 cleaved OPN at a minimal enzyme/substrate molar ratio of 0.07"], with EQ-mutant specificity control [source: PMID:34687701 "Importantly, the same OPN species was absent in the presence of ADAMTS8 EQ, thus demonstrating the specificity of proteolysis."]; ten sites
    mapped by LC-MS/MS (Tyr33-Asn34, Asn53-Leu54, Asp217-Asp218, Ser225-His226, His226-Lys227,
    Gln228-Ser229, Ser229-Arg230, Glu251-Leu252, Glu263-Phe264, Phe264-His265).
  - Inhibited by TIMP-3 and, unusually for an ADAMTS, TIMP-2 [source: PMID:34687701 "TIMP-3 was the most potent inhibitor of ADAMTS8 activity, followed by TIMP-2"]; **not** cleared by LRP1 endocytosis.
- **PMID:15296936** (Collins-Racie 2004, Matrix Biol; abstract only). Reported aggrecanase
  activity at Glu373-Ala374 using the anti-NITEGE373 neoepitope antibody [source: PMID:15296936 "used to demonstrate the ability of ADAMTS-8 to cleave aggrecan at the aggrecanase-susceptible Glu373-Ala374 peptide bond"]. **Superseded**: PMID:34687701 repeated the assay at a 7.5-fold more
  favourable enzyme:substrate ratio and saw nothing. Recorded as `finding_status: OVERTURNED`
  with `superseded_by: PMID:34687701`. (The two papers use different aggrecan numbering -
  Glu373-Ala374 in the 2004 paper is Glu392-Ala393 in current human P16112 numbering, which is
  the bond the 2021 paper tested.)
- **PMID:38006215** is **not** the paper the Affinage record describes. Affinage lists it as a
  "Methods in molecular biology (Clifton, N.J.)" protocol reporting recombinant ADAMTS8
  expression in HEK293T and OPN validation. The PubMed record fetched by `just fetch-pmid` is
  Ma et al. 2024, *Acta Biochim Biophys Sin (Shanghai)* 56:440-451, "HSFAS mediates fibroblast
  proliferation, migration, trans-differentiation and apoptosis in hypertrophic scars via
  interacting with ADAMTS8" - a different paper in a different journal. It is about ADAMTS8
  (the lncRNA HSFAS suppresses ADAMTS8 expression, and ADAMTS8 knockdown rescues the
  HSFAS-knockdown fibroblast phenotype), so the gene is right and the finding is wrong; nothing
  is annotated from it, because the evidence is lncRNA/knockdown epistasis in hypertrophic-scar
  fibroblasts rather than an assay of ADAMTS8 activity. Recorded as a `WRONG_REFERENCE` defect
  against the Affinage record; the intended protocol paper could not be identified and is not
  guessed.
- **PMID:31556812** (Omura 2019, Circ Res; abstract only). ADAMTS8 is upregulated in PAH; in
  **mouse** (rodent) smooth-muscle- and cardiomyocyte-specific knockouts, hypoxic pulmonary
  hypertension and RV failure are attenuated, and [source: PMID:31556812 "In addition, ADAMTS8ΔαMHC mice showed enhanced angiogenesis and reduced RV ischemia and fibrosis."]. Critically for the
  GO:0008285 rows, in **pulmonary artery smooth muscle cells ADAMTS8 *promotes* proliferation**
  [source: PMID:31556812 "ADAMTS8 overexpression increased PASMC proliferation with downregulation of AMPK (AMP-activated protein kinase)."], the opposite sign from its effect on endothelial cells.
  Also [source: PMID:31556812 "Moreover, recombinant ADAMTS8 induced endothelial dysfunction and matrix metalloproteinase activation in an autocrine/paracrine manner."].
- **PMID:24184540** (Choi 2014, Mol Cancer Res; abstract only). Tumour-suppressor behaviour in
  carcinoma lines: [source: PMID:24184540 "ADAMTS8 as a secreted protease inhibited epidermal growth factor receptor (EGFR) signaling along with decreased levels of phosphorylated MEK and ERK."], apoptosis
  induction, promoter CpG methylation silencing.
- **PMID:35149432** (Zhang 2022, BBRC; abstract only). Lung-cancer cells: ADAMTS8 suppresses
  VEGFA and, in a HUVEC assay, [source: PMID:35149432 "knockdown of ADAMTS8 induced tube formation and migration of HUVECs and upregulation of ADAMTS8 inhibited this"]; xenografts [source: PMID:35149432 "upregulation of ADAMTS8 in nude mice inhibited tumor growth and also suppressed VEGFA and CD31 in tumors"]. Second,
  independent line for anti-angiogenesis (indirect, via VEGFA expression).
- **PMID:25510509** (Rossier 2015, Mol Psychiatry; full text cached). **Mouse** in-situ and
  single-cell RT-PCR: Adamts8 is enriched in cortical parvalbumin fast-spiking interneurons
  enwrapped by the perineuronal net. Expression only; the perineuronal-net role is the
  authors' inference, not an assay, and no annotation follows from it.
- **PMID:19734141** (Apte 2009, JBC minireview; full text cached). Used for the ADAMTS
  disintegrin-like domain: [source: PMID:19734141 "the disintegrin-like module is functionally a part of the protease domain"]. Relevant to the GO:0005178 integrin-binding row.
- **PMID:22261194** (Barallobre-Barreiro 2012, Circulation; abstract only). Porcine cardiac
  ECM proteomics, [source: PMID:22261194 "ECM proteins were sequentially extracted and identified by liquid chromatography tandem mass spectrometry."]. The cached abstract does **not** name ADAMTS8 -
  the >100 ECM proteins are in the supplementary tables - but QuickGO (2026-12-22) shows
  BHF-UCL made the HDA row on the pig protein F1S6D3 (`colocalizes_with GO:0031012`) from this
  paper, and the human Q9UP79 row is the ISS transfer of it, also by BHF-UCL. Donor verified
  as *Sus scrofa* ADAMTS8, TrEMBL, via the EBI proteins API. The donor **does** carry the term,
  so the ISS is a well-formed transfer and is not challenged.

## Evidence for and against each annotation

### Molecular function
- **GO:0004222 metalloendopeptidase activity** (IBA GO_REF:0000033; IEA InterPro:IPR001590).
  Supported on three independent lines: the PAINT node, the InterPro M12B signature with an
  intact ZINC_PROTEASE PROSITE pattern and HEXXHXXGXXH site, and - new since GOA - direct
  human biochemistry (α2M cleavage, EQ-mutant-controlled OPN cleavage). **ACCEPT, core.**
  Following batch policy, the human experimental evidence is cited on these existing rows
  rather than added as a duplicate NEW row; an IDA row on PMID:34687701 would be justified.
- **GO:0008237 metallopeptidase activity** (IEA InterPro:IPR013277+IPR024079; TAS PMID:10438512).
  True, but GO:0004222 is its strict descendant (QuickGO ancestors of GO:0004222 include
  GO:0008237) and is asserted on this gene. **TOO_GENERAL** on both rows. Not MODIFY: the IEA
  row's evidence is an InterPro signature and the TAS row's abstract says only "metalloprotease
  and disintegrin-like domains", neither of which distinguishes endo- from exopeptidase; the
  2026-11-14 maintainer ruling requires the row's *own* evidence for the deeper term.
- **GO:0008270 zinc ion binding** (IEA InterPro:IPR013277). Real (catalytic zinc, three
  histidines, E364Q abolishes activity), but a cofactor-binding term rather than the
  informative function. **KEEP_AS_NON_CORE.**
- **GO:0005178 integrin binding** (TAS PMID:10438512, PINC). The cited abstract reports
  angio-inhibition and endothelial-proliferation assays and no binding assay of any kind; the
  only integrin-adjacent thing in it is the phrase "disintegrin-like domains". The ADAMTS
  disintegrin-like module is not a true disintegrin - it has no RGD loop and folds as part of
  the protease unit (PMID:19734141). Reference-level view (QuickGO, 2026-12-22): PINC also put
  GO:0005178 on ADAMTS5 from PMID:10438522, the adjacent JBC 1999 paper, so this looks like a
  name-driven practice across the family rather than a one-off slip; of the 459 human annotations to
  GO:0005178 with its descendants included (QuickGO, all three pages read) the only ADAMTS
  entries are ADAMTS5, ADAMTS8 and ADAMTS13, each by TAS and none by an experimental code.
  The full text was not readable, and a TAS needs only an author statement, so per CLAUDE.md
  this is a query, not an accusation: **MARK_AS_OVER_ANNOTATED**, defect `SUSPECTED` /
  `requested_change: CHECK`, not REMOVE.
- **GO:0009673 low-affinity phosphate transmembrane transporter activity** (TAS PMID:10610729,
  PINC). The clearest defect in the file. The cited paper is a cDNA-cloning and
  backcross-mapping study of *mouse* Adamts8 that defines the family as zinc
  metalloendopeptidases and reports no transport measurement. ADAMTS8 is a secreted protein
  with a cleaved signal peptide and **no transmembrane segment anywhere in UniProt's feature
  table**, so a transmembrane transporter activity is not available to it. Two live-resource
  checks (QuickGO, 2026-12-22) make the row an outlier rather than a judgement call:
  PMID:10610729 has **exactly one** annotation in all of GOA, in any species, this row; and
  GO:0009673 has **two** annotations in all of GOA across all species, the same count with and
  without descendants included - this one and Arabidopsis PHT2-1 (Q38954, IDA, PMID:10559441,
  TAIR), a genuine low-affinity phosphate transporter.
  **REMOVE**, `WRONG_TERM` / `CONFIRMED` / `REPOINT` to GO:0004222 against PINC. The mechanism
  could not be identified (no symbol collision, no adjacent-PMID candidate), so `cause: UNKNOWN`.

### Biological process
- **GO:0006508 proteolysis** (IBA; IEA InterPro:IPR001590). **ACCEPT**; no more specific
  proteolysis descendant is asserted anywhere in the review, so it is kept rather than called
  too general.
- **GO:0030198 extracellular matrix organization** (IBA; IEA InterPro:IPR013273). **ACCEPT.**
  ADAMTS8 is matrix-bound and its one validated substrate, osteopontin, is a matricellular
  ECM protein. Deliberately *not* refined to GO:0022617 extracellular matrix disassembly (a
  strict descendant, confirmed in QuickGO): ADAMTS8 does not degrade bulk matrix - aggrecan,
  versican and biglycan are all negative - so the broader "organization" term is as specific
  as the evidence allows.
- **GO:0008285 negative regulation of cell population proliferation** (IEA ARBA:ARBA00027539;
  TAS PMID:10438512). The bare term is actively misleading for this gene: the inhibition is
  endothelial-selective, and in pulmonary artery smooth muscle cells ADAMTS8 *increases*
  proliferation (PMID:31556812). The TAS row's own reference states the endothelial selectivity
  explicitly, so that row is **MODIFY** to GO:0001937 negative regulation of endothelial cell
  proliferation (a descendant via GO:0050680, confirmed in OLS). The ARBA row rests on an
  association rule and so cannot carry the refinement under the maintainer ruling; it is
  **TOO_GENERAL**, entailed by the GO:0001937 claim the MODIFY asserts. The two actions differ
  deliberately and the pair is not in `action_consistency.yaml`.
- **GO:0055085 transmembrane transport** (IEA GO_REF:0000108, GOC, WITH/FROM `GO:0009673`).
  Collateral damage: the inter-ontology inference is itself valid, but its input is the false
  PINC molecular-function row. **REMOVE**; defect filed against GOC as well as PINC so each
  resource gets its own report, and the row resolves as soon as the seed row goes.

### Cellular component
- **GO:0031012 extracellular matrix** x3 (IBA `is_active_in`; IEA InterPro:IPR013277
  `located_in`; ISS `colocalizes_with`, donor UniProtKB:F1S6D3, PMID:22261194, BHF-UCL).
  All three **ACCEPT**, consistently. The claim is now backed by direct human experiment
  (PMID:34687701 heparin-release experiments) in addition to the three synthesis lines, and
  the UniProt `SUBCELLULAR LOCATION` line records the same by similarity. The three qualifiers
  are each apt for their evidence: PAINT places the activity in the matrix, InterPro's mapping
  gives residence, and `colocalizes_with` is the correct cautious relation for identification
  in an ECM fraction.
  No sub-compartment term is proposed. `GO:0005576 extracellular region` is a strict ancestor
  of GO:0031012 and would be redundant; adding it is the kind of ancestor-of-an-existing-term
  row CLAUDE.md forbids.

## Phylogeny (PANTHER PTHR13723)

`just phylo` could not be run (data.pantherdb.org is blocked), so no `ADAMTS8-phylo.yaml`
exists. The cached family artefacts were read instead:
- `PTHR13723-paint.tsv` is the real PAINT export and shows that all four IBA rows come from a
  single node, PTN000347317, a speciation node at Unikonts; its seed lists match the GOA
  WITH/FROM columns row for row.
- `PTHR13723-tree-nodes.yaml` reports that node as 656 leaves in 36 species and 46 subfamilies,
  with every seed in one branch below it (MRCA PTN004434555, one step down).
- `PTHR13723-entries.csv` (a representative-entry subset, a lead and not proof) places Q9UP79
  in subfamily PTHR13723:SF41 beside mouse Adamts8 P57110 - a protease branch, not the
  protease-less papilin branch that makes the family HETEROGENEOUS in
  `PTHR13723-review.yaml`.
- PAINT losses on the path to ADAMTS8: **none**. The one human IRD in the family,
  PTN002492519 NOT GO:0031012, is a LEAF node whose single subfamily is PTHR13723:SF157
  ADAMTS-LIKE PROTEIN 1, i.e. ADAMTSL1, not this gene.
All four IBA rows are therefore kept, and none is overruled, so no PANTHER tree citation is
owed for an overruled row.

## Reactome

GOA carries no Reactome row for ADAMTS8, so there is no Reactome-sourced annotation to judge.
UniProt's `DR Reactome` lines put the protein in R-HSA-1474228, R-HSA-5083635 and R-HSA-5173214;
of these only R-HSA-1474228 (Degradation of the extracellular matrix) and R-HSA-5173214
(O-glycosylation of TSR domain-containing proteins) are in the local cache, and neither cached
summary names ADAMTS8 (participant lists are not part of the cached text, so this is not read
as a defect). R-HSA-1474244 and R-HSA-1643685, which the Affinage record lists as ADAMTS8
pathways, have no cached entry and reactome.org is unreachable here, so nothing is quoted for
them.

## NEW rows proposed

**GO:0016525 negative regulation of angiogenesis, IDA, PMID:10438512, involved_in.** Not in
GOA for this gene under any evidence code, and no descendant either (QuickGO
`goUsage=descendants`, 2026-12-22, returns only the GO:0005178 row for Q9UP79). The entity that
does the work is ADAMTS8 itself: purified recombinant protein applied in two in vivo
vascularisation assays suppressed vessel growth. The comparator check is **positive and
decisive**: MGI annotated *human* ADAMTS1 (Q9UHI8) to GO:0016525 by **IDA from this very
paper**, and mouse Adamts1 (P97857) by ISO from it, while METH-2/ADAMTS8 - the other protein in
the same figures - received only PINC's three TAS rows. The same evidence was curated for one
protein in the paper and not the other, which is a gap, not a convention. Two further
independent lines agree: UniProt's curated FUNCTION line, and the HUVEC tube-formation and
xenograft CD31 data of PMID:35149432; in rodent, cardiomyocyte-specific Adamts8 deletion
increases RV angiogenesis (PMID:31556812). Whether the anti-angiogenic action needs the
catalytic activity is unknown and is recorded as a knowledge gap, not asserted.

## Curation gaps (not knowledge gaps)

- No experimental GO annotation exists for ADAMTS8 in any species. PMID:34687701 alone would
  justify IDA rows for GO:0004222, GO:0006508 and GO:0031012 on the human protein, with
  osteopontin as `has input`.
- Mouse Adamts8 (P57110, MGI:1353468) carries 10 annotations, all IBA/IEA, and nothing from
  PMID:31556812's knockouts. (QuickGO's annotation search rejects MGI identifiers in this
  deployment, so the MGI-side set was read through the UniProt accession.)
- GO has no term for "osteopontin binding/cleavage"; the substrate relationship belongs on the
  enzyme as `has input SPP1` in a GO-CAM, which is raised as a suggested question rather than
  asserted here.

## Open questions

1. Is the anti-angiogenic activity catalytic (does E364Q abolish it) or does it depend on the
   TSP type-1 repeats, as for thrombospondin-1?
2. What is the physiological substrate in lung and right ventricle? Osteopontin is the only
   validated one, and it needed high enzyme concentrations; the authors themselves expect
   better substrates to exist.
3. ADAMTS8 inhibits endothelial proliferation but promotes pulmonary-artery smooth-muscle
   proliferation. Is the sign reversal a direct cell-type difference, or is one of the two
   effects indirect (for example via MMP induction)?
4. Does TIMP-2 inhibition of ADAMTS8 warrant a `GO:0002020 protease binding` style annotation
   on TIMP2, and should the reciprocal be recorded?

## Assessment of the Affinage record

Useful and largely accurate as a map of the literature; its narrative gets the central biology
right (secreted zinc metalloproteinase, OPN substrate, TIMP-3/TIMP-2 inhibition, no
aggrecan/versican/biglycan activity, anti-angiogenic, tumour suppressor, PAH driver). Four
defects were recorded against it:
1. **A citation points at the wrong paper.** The 2024 row ("Recombinant ADAMTS8 can be
   expressed in HEK293T cells and purified ...", journal "Methods in molecular biology
   (Clifton, N.J.)") is keyed to PMID:38006215, which PubMed returns as Ma et al. 2024, *Acta
   Biochim Biophys Sin (Shanghai)*, on the lncRNA HSFAS in hypertrophic scars. Verified against
   the cached record. This is the one defect that could have propagated into a wrong
   `supported_by` had the paper not been fetched.
2. Its dated-findings table still lists the 2004 aggrecanase finding at "Medium" confidence
   with no indication that its own narrative, and PMID:34687701, contradict it.
3. The PMID:25510509 row presents a mouse in-situ-hybridisation expression result as
   "suggesting its role in reshaping the PNN in the brain" - an unassayed inference stated as a
   finding.
4. Its `molecular_activity` grounding stops at GO:0140096 / GO:0016787, two very broad
   hydrolase terms, where GO:0004222 is the established activity. (Two further weaknesses are
   recorded only in `review_notes`, not as separate defects: the `localization` grounding lists
   GO:0005576 **and** its descendant GO:0031012, and the pathway grounding cites
   R-HSA-1643685 Disease and R-HSA-162582 Signal Transduction, which are top-level Reactome
   categories rather than ADAMTS8 pathways.)
None of these changes the verdicts above; the record is cited for the domain-architecture and
OPN/TIMP summary, which it carries honestly.

## Independent review: findings applied (2026-12-22)

- GO:0004222 IBA row, `propagation_review` comment: the claim that the PAINT export's ten seeds
  match the row's WITH/FROM exactly was wrong. PTHR13723-paint.tsv (20260828) lists ten seeds
  including UniProtKB:Q9P2N4; the GOA row (20250412) holds the other nine plus
  PANTHER:PTN000347317. Corrected, with the dates, since the export is the newer record. The
  GO:0031012 comment's "sixteen seeds matching the row's WITH/FROM" was re-counted and is right.
- Affinage WRONG_REFERENCE defect on PMID:38006215: `cause` OTHER -> UNKNOWN, since its own
  explanation ends "The mechanism of the mis-keying is not apparent from the record", which is
  what UNKNOWN is for (docs/source_defects.md); the GO:0009673 defect in this file already uses
  UNKNOWN on the same ground.
- GOC defect on GO:0055085: added `slot: GO_ID`, so the exported report row is not left with an
  empty slot like the other six defects in the file. `resource: GOC` is right - the GOA row's
  ASSIGNED BY is literally GOC.
- Left alone on the reviewer's advice: the GO:0008285 MODIFY/TOO_GENERAL pair. `just validate`
  still emits the legacy `inconsistent_review_actions` warning for it; that is expected.
