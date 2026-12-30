# DAND5 (DAN domain family member 5; CERL2 / Cerberus-like 2 / COCO / GREM3, UniProt Q8N907) — review notes

## Sources used

- `DAND5-goa.tsv` (QuickGO snapshot, 2026-05-29): **35 rows, no experimental evidence code**.
  5 IBA (GO_Central, PANTHER node `PTN002691451`), 12 IEA (GO_REF:0000107 Ensembl Compara from
  mouse `UniProtKB:Q76LW6`; GO_REF:0000044 UniProt SubCell; GO_REF:0000117 ARBA ×2),
  15 ISS (BHF-UCL from mouse `UniProtKB:Q76LW6`, plus one UniProt row from *Xenopus*
  `UniProtKB:Q800X4`), 3 NAS (PMID:15466485 mouse, PMID:17507406 chick).
- `DAND5-uniprot.txt` (2026_04). 189-aa precursor; signal peptide 1–22; CTCK/DAN domain 101–186;
  four disulfides `ECO:0000250|UniProtKB:O60565` (GREM1); N-glycosylation site Asn-38; `PE 1`.
  The FUNCTION block is mostly `ECO:0000250|UniProtKB:Q76LW6` (by similarity to mouse) with a
  single human-experimental statement, `ECO:0000269|PubMed:33587337`. DISEASE: heterotaxy,
  visceral, 13, autosomal (HTX13, MIM 621079), autosomal recessive.
- `DAND5-deep-research-affinage.md` (14 citations; audited at the end of this file; never edited).
- Literature: Europe PMC REST searches on DAND5/CERL2/Coco × (Nodal, BMP, TGFβ, heterotaxy,
  hiPSC, cardiomyocyte, angiogenesis, binding/structure); QuickGO annotation queries by term id
  and by gene product for the DAN family (human CER1 O95813, GREM1 O60565, NBL1 P41271,
  GREM3-adjacent Q9H772) and for mouse Dand5 (Q76LW6); GO ids checked in OLS.
- Blocked in this environment: PANTHER (`data.pantherdb.org`), so `just phylo` could not be run
  and no `DAND5-phylo.yaml` exists; Reactome; `rest.uniprot.org`; `current.geneontology.org`.
  Marques 2004 (PMID:15466485) is **abstract-only** in the cache and its full text is not
  open-access, so the curator-visible experiments in it could not be read here.

## Core function, in one paragraph

DAND5 is a small secreted cystine-knot (DAN-family) antagonist of TGF-β-superfamily ligands.
Its molecular job is to bind NODAL (and BMPs) in the extracellular space and keep them off their
receptors, i.e. receptor-ligand inhibitor / protein-sequestering activity, not signal transduction
of its own. In the vertebrate embryo the gene is expressed around the left-right organizer and its
transcript is cleared on the left in response to leftward flow (BICC1 + CCR4-NOT), leaving DAND5
protein on the right, where it prevents NODAL from spreading to the right lateral plate mesoderm;
this is the symmetry-breaking step that sets the left-right axis and, downstream of it, heart
looping and cardiac septation. Human loss of function is now established as a recessive cause of
visceral heterotaxy with congenital heart disease. Outside laterality, human work shows two further
activities of the protein itself: a secreted anti-angiogenic activity on human endothelial cells,
and a restraint on human cardiomyocyte proliferation and electrophysiological maturation.

## Human-protein evidence vs. non-human evidence

**Shown for the human protein / in human cells**

1. **NODAL antagonism (reporter).** Human DAND5 expressed in HEK293T suppresses an
   activin-response-element luciferase reporter driven by human NODAL + CRIPTO + FOXH1; the
   DAN-domain variant p.R152H reduces that inhibition
   [source: PMID:28738792 "showed that the p.R152H DAND5 variant causes a significant reduction in the normal NODAL-inhibitory activity of DAND5"],
   and the frameshift p.Leu66ArgfsTer22 abolishes it
   [source: PMID:36316122 "Overexpression of the c.197del variant was unable to inhibit nodal and resulted in a complete loss of function when compared with the wild-type protein"].
   These are the only assays of the **human** protein's antagonist activity.
2. **Human genetics (HTX13).** Biallelic truncating variants segregate with heterotaxy and CHD in
   three independent reports: PMID:34215651 (laterality cohort), PMID:36316122 (homozygous
   c.197del), PMID:42650045 (two consanguineous families, c.396_397dup)
   [source: PMID:42650045 "The predicted protein lacks the conserved functional DAN domain"].
   The heterozygous p.R152H allele of PMID:28738792 is ~1% in ExAC and its pathogenicity is now
   regarded as uncertain; the recessive model is the supported one.
3. **Cardiomyocyte proliferation (human iPSC).** A CRISPR DAND5-knockout hiPSC line differentiated
   to cardiomyocytes proliferates more than its isogenic corrected control
   [source: PMID:36831187 "A significant difference in the TNNT2+EdU+ population was observed between the DAND5-C and DAND5-KO hiPSC lines"],
   [source: PMID:36831187 "the results revealed that DAND5 ablation promotes the generation of more proliferative iPSCs-derived cardiomyocytes"],
   with prolonged field-potential duration and reduced conduction velocity (impaired maturation).
   Mouse ESC work agrees (PMID:33928078).
4. **Anti-angiogenic activity (human endothelial cells; mouse eye in vivo).** Purified recombinant
   human COCO (R&D Systems Cat#3047-CC) applied to HUVECs and human retinal microvascular
   endothelial cells blocks sprouting, migration and proliferation
   [source: PMID:33587337 "these data show that COCO significantly inhibits sprouting angiogenesis in endothelial cells of macro‐ and microvascular origin as well as in choroidal explants"]
   — the choroidal explants in that sentence are mouse
   [source: PMID:33587337 "the choroidal tissues from C57BL/6J mice were isolated and cultured in Matrigel"] —
   and intravitreal delivery inhibits retinal vascular development in mice (P1 injection, P5 readout;
   plus oxygen-induced retinopathy and laser-induced choroidal neovascularisation)
   [source: PMID:33587337 "Delivery of exogenous COCO resulted in a significant inhibition of blood vessel development"].
   Mechanistically the readout is pathway-level
   [source: PMID:33587337 "COCO induced a significant down‐regulation of pathways involved in TGFβ and BMP signaling in HUVECs"].
   Endogenous protein is present in human retina
   [source: PMID:33587337 "Immunostaining of adult human retinas revealed the presence of COCO in inner segments of photoreceptors"],
   and exogenous protein is internalised and reaches mitochondria
   [source: PMID:33587337 "showing co‐localization with human mitochondria"] (surface-bound protein was
   acid-stripped first). Note this is **gain-of-function** evidence: no endothelial knockdown or
   `Dand5`-null vascular phenotype has been reported.
5. **Ligand-selective effects in human cells.** In human ESCs, COCO overexpression behaves as an
   Activin/Nodal and BMP inhibitor
   [source: PMID:26116664 "COCO overexpression in cells cultured in CM+FGF2 led to rapid loss of pluripotent morphology"],
   [source: PMID:26116664 "while downregulating the BMP4-responsive genes ID1 , ID2 and ID3"],
   but it *enhances* TGFβ1 signalling, upregulating LEFTY1/2 and SERPINE1, and biochemically
   [source: PMID:26116664 "We found that Coco enhances the binding of TGFβ1 to ALK5"].
6. **Secreted/extracellular.** Signal peptide in the human sequence; UniProt "Secreted"; DAND5 is
   measurable by ELISA in human serum (PMID:26908452) and detected in human retina (above).

**Shown only in mouse / *Xenopus* / chick (the basis of every ISS, IEA and IBA row)**

- Mouse `Cerl2`/`Dand5` knockout: laterality randomisation
  [source: PMID:15466485 "cerl-2 knockout mice display multiple laterality defects including randomization"],
  plus atrial/ventricular septation defects and ventricular hypertrophy (full text not readable
  here). GOA records mouse Dand5 experimental rows from this one paper for nodal binding (IPI),
  receptor-ligand inhibitor and protein sequestering activity (IDA), negative regulation of nodal
  and of BMP signalling (IDA), L/R asymmetry terms (IMP) and morphogen activity (IMP) — so the
  human ISS/IEA transfers are not free-floating, they rest on a curator who read that full text.
- Chick cCer: negative feedback on asymmetric Nodal
  [source: PMID:17507406 "negative-feedback regulator of Nodal asymmetric signaling"] (the two human NAS
  rows cite this chick paper).
- *Xenopus* Coco: maternal BMP/TGFβ/Wnt inhibitor and L/R determinant (PMID:12588853 and later
  work); `UniProtKB:Q800X4` is the donor for the UniProt ISS rows.
- Asymmetric clearance of the transcript by BICC1 + CCR4-NOT in mouse (PMID:34210974) and
  *Xenopus*/zebrafish. **This is BICC1's activity acting on `Dand5` mRNA, not a function of the
  DAND5 protein**, so it generates no GO annotation for this gene and none is proposed.

## Verdicts

| Term | Rows | Action | Why |
|---|---|---|---|
| GO:0141069 receptor ligand inhibitor activity | IEA, ISS | ACCEPT (core) | the activity actually assayed for the human protein |
| GO:0038100 nodal binding | IEA, ISS | ACCEPT (core) | mouse IPI behind the ISS; human binding untested but functionally consistent |
| GO:0140311 protein sequestering activity | IEA, ISS | ACCEPT (core) | mechanism of the above |
| GO:0016015 morphogen activity | IBA, IEA, ISS | KEEP_AS_NON_CORE ×3 | family convention (CER1 carries it by IDA) and asymmetric protein distribution make it defensible, but no gradient-dependent patterning assay exists for human or mouse DAND5, and the informative MF terms are already present |
| GO:0005576 extracellular region | IBA, IEA, NAS | ACCEPT ×3 | signal peptide, UniProt Secreted, human serum/retina detection |
| GO:0007368 determination of L/R symmetry | ISS ×2 | ACCEPT ×2 [superseded: TOO_GENERAL ×2, see Review bot fixes (PR 8534)] | core process; now also human recessive genetics |
| GO:0003140 L/R asymmetry in lateral mesoderm | IEA, ISS, NAS | ACCEPT ×3 | the specific process DAND5 regulates from the node |
| GO:0061371 determination of heart L/R asymmetry | IBA, IEA, ISS | ACCEPT ×3 | mouse KO + human CHD/heterotaxy |
| GO:0003281 / GO:0003283 septum development | IEA+ISS each | KEEP_AS_NON_CORE ×4 | real but downstream of the laterality and proliferation roles |
| GO:1900108 negative regulation of nodal signaling | IBA, IEA, ISS ×2 | ACCEPT ×4 | best-supported process claim; human reporter data |
| GO:0030514 negative regulation of BMP signaling | IEA, ISS | ACCEPT ×2 | mouse IDA plus human-cell ID1–3 downregulation and HUVEC GSEA |
| GO:0030512 negative regulation of TGF-β receptor signaling | ISS | MARK_AS_OVER_ANNOTATED | contradicted for TGFβ1 in mammalian cells (PMID:26116664); not entailed by the nodal term (GO:1900108 is not under GO:0030512) |
| GO:0038092 nodal signaling pathway | NAS | MODIFY → GO:1900108 | DAND5 does not transduce the pathway; the cited paper's own conclusion is negative feedback |
| GO:0023019 signal transduction involved in regulation of gene expression | IBA | MARK_AS_OVER_ANNOTATED | DAND5 transduces nothing; the family's experimental grounding is a Cer1 IDA from a bulk expression study |
| GO:0009948 anterior/posterior axis specification | IBA | MARK_AS_OVER_ANNOTATED | Cer1/cerberus-seeded; no A/P phenotype for any dand5 ortholog |
| GO:0009966 regulation of signal transduction | IEA (ARBA) | TOO_GENERAL | uninformative once the nodal/BMP regulation terms are asserted |
| GO:0160108 animal gross anatomical part developmental process | IEA (ARBA) | TOO_GENERAL | ditto for the heart/laterality development terms |
| **NEW** GO:1903671 negative regulation of sprouting angiogenesis | IDA, PMID:33587337 | NEW (non-core) | human protein on human endothelial cells + mouse in vivo/ex vivo; see conflict below |
| **NEW** GO:0060044 negative regulation of cardiac muscle cell proliferation | IMP, PMID:36831187 | NEW (non-core) | human isogenic KO/corrected iPSC-CM pair |

Per batch policy, human experimental evidence for terms GOA already carries under
non-experimental codes (GO:0141069, GO:1900108, GO:0030514, GO:0007368 and the laterality terms)
is cited on the existing rows via `supported_by` rather than duplicated as NEW rows.

### Why the two IBA overrules carry no tree citation

`just phylo` needs `data.pantherdb.org`, which is blocked here, so no `DAND5-phylo.yaml` exists and
the `missing_tree_evidence` warning is expected on the GO:0009948 and GO:0023019 rows. What can be
read without the tree is the `WITH/FROM` seed list and the family's experimental annotations:

- GO:0009948 seeds are `MGI:MGI:1201414` and `UniProtKB:P70041` (*Xenopus* `cer1`) — cerberus, not
  dand5. QuickGO by term id shows the experimental A/P annotations in this family belong to Cer1
  only (mouse Cer1 IDA/IGI PMID:15004567, PMID:18241853; *Xenopus* cer1 IMP PMID:8757128,
  PMID:12952900); no dand5 ortholog in any species carries A/P axis specification other than by
  IBA. Mouse and zebrafish `dand5` loss gives laterality defects, not A/P patterning defects.
- GO:0023019 seeds are `MGI:MGI:1201414` plus the node. The only experimental source in the family
  is a mouse Cer1 IDA from PMID:18462699, a paper that the same resource annotated to a dozen
  unrelated mouse genes (Mesp1/2, Tbxt, Fgf5, Fgf8, Foxa2, Hnf4a, Pax6, Pdgfra, Tbx6, Gsc) on the
  same term — a deliberate practice for an expression study, read here as a *lead* that the term
  is being used for "its loss changes gene expression", not as proof that any curator erred. Either
  way the term asserts that the gene product conveys a signal, which a secreted ligand trap does
  not do.

The GO:0005576, GO:1900108 and GO:0061371 IBA rows are kept; their seed lists include true dand5
orthologs (`UniProtKB:Q800X4`, *Xenopus* dand5; `MGI:MGI:1344365`) and agree with the human
sequence (signal peptide) and with the human phenotype.

## Conflicts and open questions

1. **TGFβ sign.** Deglincerti 2015 (PMID:26116664) reports that Coco *enhances* TGFβ1 signalling
   (binds TGFβ1, promotes its binding to ALK5, knockdown reduces SMAD4 translocation), while
   Popovic 2021 (PMID:33587337) reports GSEA down-regulation of TGFβ and BMP signatures in
   COCO-treated HUVECs. Both are mammalian; they are reconcilable only if the effect is
   ligand- and cell-type-specific. The ISS row GO:0030512 is therefore marked over-annotated
   rather than accepted, and a direct SMAD2/3 readout with defined ligands is proposed.
2. **Angiogenesis sign.** Chi 2016 (PMID:26908452) reports the opposite of Popovic: conditioned
   medium from DAND5-overexpressing MDA-MB-231 cells increased HUVEC pseudocapillary formation
   [source: PMID:26908452 "The secreted DAND5 increased the number of pseudocapillaries of HUVEC cells in terms of completed circles"],
   and shDAND5 decreased it, with more microvessels in DAND5-overexpressing xenografts. That
   experiment uses tumour-cell conditioned medium (every other secreted factor changes with it) and
   a Matrigel tube-formation endpoint; Popovic used purified recombinant protein with a
   dose-response, two human endothelial cell types, choroidal explants and three in vivo models,
   and is the statement UniProt curates with `ECO:0000269`. The NEW GO:1903671 row follows Popovic
   and records the conflict in its `reason`; the Chi finding is flagged `DISPUTED` in
   `reference_review`.
3. **Is "morphogen activity" right for a ligand trap?** GO:0016015 is "acts as a trigger for a
   pattern specification process when present at a specific concentration within a gradient".
   DAND5 blocks the trigger rather than being it, but GO uses the term across the DAN family
   (human CER1 by IDA; mouse Dand5 by IMP from the knockout phenotype), so the rows are kept as
   non-core rather than removed. Worth a GO/consortium question.
4. **No human binding data.** No co-immunoprecipitation, SPR/BLI affinity or structure exists for
   human DAND5 with NODAL, GDF1, BMP2/4 or TGFβ1; the binding claim is transferred from mouse
   (IPI in PMID:15466485) and *Xenopus*. A GDF1/NODAL heterodimer is the physiological ligand at
   the organizer, and whether DAND5 binds the heterodimer preferentially is unknown.
5. **Mitochondrial uptake.** Exogenous COCO is internalised by endothelial cells and co-stains
   with MTCO1; UniProt records it as a Note rather than a location. One antibody, one cell type,
   exogenous protein: not annotated here, and deliberately not given a mitochondrion row.
6. **Breast-cancer "Coco" literature.** PMID:22901808 (Cell 2012) is the source of the
   BMP-inhibition-drives-metastatic-reactivation model and of the claim that Coco blocks
   BMP4-induced SMAD1/5/8 phosphorylation. It carries two published errata (Cell 2012;151:1386-8
   and Cell 2026;189:2776-7), so it is used here only as context and is not cited as support for
   any row.

## Suggested experiments (expanded in the review)

- Direct binding/affinity of recombinant human DAND5 for NODAL, GDF1, the GDF1-NODAL heterodimer,
  BMP2/4 and TGFβ1 (SPR or BLI), with the HTX13 truncations and p.R152H as controls.
- SMAD1/5/8 vs SMAD2/3 phosphorylation in human endothelial and epithelial cells treated with
  defined ligands ± recombinant DAND5, to settle the TGFβ sign conflict.
- `DAND5` knockdown or knockout in human endothelial cells (rather than exogenous addition) with a
  sprouting assay, to test whether the anti-angiogenic activity is a function of endogenous DAND5.
- Whether DAND5 is retained on the cell surface or matrix by heparan sulfate proteoglycans in
  human cells, as reported for zebrafish Dand5.

## Audit of `DAND5-deep-research-affinage.md`

Mechanistically the narrative is accurate and well sourced, and the 3'-UTR / BICC1 / CCR4-NOT and
m6A story it tells is the right account of how the gene is regulated
[source: file:human/DAND5/DAND5-deep-research-affinage.md "the proximal 200 nt of the Dand5 3'-UTR is necessary and sufficient for left-sided mRNA decay"].
Problems found on audit:

1. **Overstated variant effects.** The narrative says the two variants "abolish its ability to
   repress a Nodal-dependent reporter". PMID:28738792 reports a *significant reduction* for
   p.R152H, not abolition; only the c.197del frameshift is a complete loss of function. The same
   sentence presents p.R152H as a "natural loss-of-function variant" that "causes heterotaxy",
   whereas it is a ~1%-frequency heterozygous allele whose pathogenicity later work treats as
   uncertain (PMID:42650045).
2. **Unsupported localisation grounding.** `localization: GO:0005576 extracellular region,
   GO:0031012 extracellular matrix` — the extracellular-matrix half has no evidence for human
   DAND5. Its apparent source (PMID:22901808) only speculates that Coco "might ... bind to the
   pericellular matrix". Recorded as a `WRONG_STATEMENT` source defect with `requested_change: CHECK`.
3. **Coarse activity grounding.** `molecular_activity: GO:0098772 molecular function regulator
   activity` is a true but almost contentless parent; the supported terms are GO:0141069,
   GO:0140311 and GO:0038100. None of the record's GO grounding was imported.
4. **Identifier and date slips.** The zebrafish tailbud paper (PMID:36699016) is dated 2021 in the
   dated-findings table but was published in 2022, and one row's identifier is
   `PMID:bio_10.1101_2025.08.13.670121`, a bioRxiv DOI in a PMID field (the finding itself, HSPG
   immobilisation of zebrafish Dand5, is a preprint and is treated as such here).
5. **Recall.** It misses the human-protein work that this review actually leans on: PMID:28738792
   is cited but PMID:34215651 and PMID:42650045 (the recessive genetics) are not, nor is
   PMID:26116664 (the TGFβ1 dual activity, which contradicts part of its own "direct antagonist of
   Nodal/TGFβ" framing), nor PMID:26908452 (the opposite angiogenesis result).

## Independent review fixes

An independent reviewer read this file and `DAND5-ai-review.yaml` after the first pass. Their
points and what was done. Where this section and anything above it disagree, this section wins.

1. **Species of the evidence on NEW `GO:1903671` (IDA, PMID:33587337).** The row cited
   "Delivery of exogenous COCO resulted in a significant inhibition of blood vessel development"
   and the choroidal-explant result without saying that both are mouse. They are: the in vivo
   work is newborn C57BL/6J pups injected intravitreally at P1 and read at P5, plus mouse
   oxygen-induced retinopathy and laser-induced choroidal neovascularisation in adult mice, and
   the explants are RPE-choroid-sclera from C57BL/6J mice. Only HUVEC and HRMEC are human. Fixed:
   the row's summary, reason, `supported_by` (two added quotes naming the mouse pups and the
   C57BL/6J explants), knowledge-gap boundary, the reference's findings and its `review_notes` now
   say "mouse" wherever the in vivo or ex vivo evidence is cited, and the human/mouse split is
   stated explicitly. IDA stands and is justified on the row: the protein applied in every assay
   is the human protein (R&D Systems Cat#3047-CC, which the paper's own western-blot legend calls
   recombinant human COCO), so this is a direct assay of the human gene product, not an inference
   from mouse. The three other uses of this paper in the review (HUVEC transcriptomic signature,
   human retina immunostaining) were checked and are human as described, so they were left alone.
2. **Reactome cache fix: does not apply.** `DAND5-ai-review.yaml` cites no `Reactome:` reference
   and carries no Reactome TAS row (its GOA rows are IEA, ISS, IBA, IDA, IMP and NAS). The only
   Reactome ids anywhere near this gene are three generic pathway ids in the Affinage file's own
   grounding block (R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology,
   R-HSA-8953854 Metabolism of RNA), which is not edited and which the review does not import.
   Nothing to fix.

Remaining warnings on validate: two `missing_tree_evidence` warnings (`GO:0009948`, `GO:0023019`),
unchanged and expected — PANTHER is unreachable, so no `DAND5-phylo.yaml` exists and both
overruled IBA rows argue from the biology instead.

## Review bot fixes (PR 8534)

- **GO:0007368 determination of left/right symmetry (ISS ×2): ACCEPT → TOO_GENERAL.** The old
  reason argued the term was less precise than GO:0003140 and GO:0061371 yet accepted it, which
  breaks the CLAUDE.md rule that the action must match the reason. Checked in OLS (2026-12-16):
  both GO:0003140 (determination of left/right asymmetry in lateral mesoderm) and GO:0061371
  (determination of heart left/right asymmetry) are is_a descendants of GO:0007368, and both are
  asserted on the gene and accepted in this review (three rows each; GO:0003140 is also a
  core_functions process). core_functions does not list GO:0007368. The rows' evidence (mouse
  knockout, human heterotaxy, frog coco) is sound and still quoted; TOO_GENERAL judges the term.
- **Cerberus citations on the GO:0009948 row checked.** PMID:15004567, PMID:18241853,
  PMID:8757128 and PMID:12952900 were fetched. The abstracts match the prose: 15004567 shows
  Lefty1 and Cerl set the direction of DVE migration (anterior patterning in mouse); 18241853
  removes Cer1 with Cripto and rescues A-P axis orientation; 8757128 shows cerberus mRNA induces
  ectopic heads in Xenopus; 12952900 shows endogenous Xenopus Cerberus is required, with BMP,
  Nodal and Wnt, for anterior head specification. The evidence codes the prose attributes were
  confirmed in QuickGO for GO:0009948 and descendants: mouse Cer1 (O55233) IDA and IGI
  PMID:15004567 and IGI PMID:18241853; Xenopus cer1 (P70041) IMP PMID:8757128 and PMID:12952900
  (plus an IGI from PMID:12885561, not cited). No prose correction needed.
