# ARHGDIB (Rho GDP-dissociation inhibitor 2; Ly-GDI; D4-GDI; RhoGDI2) — review notes

**Deep research status:** automated falcon (Edison) deep research failed with an
authentication error on 2026-10-24, and no other provider key was available. No
`-deep-research-*.md` file exists for this gene. The notes below come from the cached
publications in `publications/`, the UniProt record (P52566), cached Reactome entries,
and targeted web searches used only to locate PMIDs (all cited papers were then cached
and read from `publications/`).

## Why this gene was reviewed

Flagged by rule FRR:0010 (projects/FUNCTION_REQUIREMENT_RULES.md): an IMP annotation
to GO:0003924 GTPase activity (assigned by CACAO, PMID:24554735). GO defines GTPase
activity as "Catalysis of the reaction: GTP + H2O = GDP + H+ + phosphate." ARHGDIB has
no P-loop GTPase domain; it is a Rho GDI family member (Pfam PF02115 Rho_GDI;
InterPro IPR000406; PANTHER PTHR10980:SF15).

## Identity and family

- UniProt P52566, 201 aa (initiator Met removed, N-acetylthreonine at 2).
- "Belongs to the Rho GDI family" (UniProt SIMILARITY). Paralogs: ARHGDIA (RhoGDI1,
  ubiquitous) and ARHGDIG (RhoGDI3, Q99819). [source: PMID:9113980 "We propose that RhoGDI be renamed RhoGDIα and GDID4 be renamed RhoGDIβ."]
- Hematopoietic expression: [source: PMID:8356058 "Ly-GDI is expressed only in hematopoietic tissues and predominantly in B- and T-lymphocyte cell lines"]; [source: PMID:7512369 "confirm its preferential expression in hematopoietic tissues"].

## Molecular function: Rho GDP-dissociation inhibitor

- [source: PMID:8356058 "The full-length Ly-GDI cDNA encodes a 27-kDa protein which binds to RhoA and inhibits GDP dissociation from RhoA."]
- [source: PMID:7512369 "D4 has GDI activity against the CDC42Hs and rac I proteins, but binds to these proteins with a significantly weaker affinity than does the rho-subtype GDI."]
- Structure with Rac2 (PDB 1DS6): [source: PMID:10655614 "We have solved the crystal structure of a complex between the RhoGDI homolog LyGDI and GDP-bound Rac2"]; mechanism
  [source: PMID:10655614 "suggests a mechanism for the inhibition of guanine nucleotide dissociation that is based on the stabilization of the magnesium (Mg2+) ion in the nucleotide binding pocket."]; RhoGDIs [source: PMID:10655614 "decrease the rate of nucleotide dissociation and release Rho proteins such as RhoA, Rac and Cdc42 from membranes, forming tight complexes that shuttle between cytosol and membrane compartments."]
- Reactome lists ARHGDIB as a GDI for RHOA, RAC1, CDC42 and RHOG, and as binding RHOH
  (Reactome:R-HSA-9012835, R-HSA-9013147, R-HSA-9013158, R-HSA-9014456, R-HSA-9018754).

## Cellular effects / processes

- Overexpression disrupts stress fibres and focal contacts [source: PMID:8262133 "overexpression of both GDI proteins leads to rounding up of the cells and loss of stress fibers and focal contact sites"], consistent with inactivation of Rho proteins.
- Trophoblast migration [source: PMID:24554735 "Overexpression of RhoGDI2 in HTR-8/SVneo cells was associated with reduced RAC1-guanosine triphosphate (GTP) levels and inhibited cell migration."] [source: PMID:24554735 "small interfering RNA-mediated downregulation of RhoGDI2 resulted in significantly increased RAC1-GTP levels"]. These are read-outs of reduced Rac1
  activation, not GTP hydrolysis by RhoGDI2.
- Cancer: [source: PMID:12438227 "These results indicate that RhoGDI2 is a metastasis suppressor gene, a marker of aggressive human cancer"].
- Knockout mice largely normal: [source: PMID:9307064 "These mice showed no striking abnormalities of lymphoid development or thymocyte selection."]; [source: PMID:9307064 "Ly-GDI deficiency decreased IL-2 withdrawal apoptosis of lymph node cells"].
  Partial redundancy with RhoGDI1 is likely.
- Caspase-3 substrate in apoptosis: [source: PMID:11989976 "D4-GDI was cleaved to a 23 kDa fragment by daunorubicin treatment in HL-60 cells with kinetics that parallel the onset of apoptosis."]

## Localization

- Cytosol: UniProt "Cytoplasm, cytosol {ECO:0000269|PubMed:10802295}"; bovine
  neutrophil cytosol [source: PMID:10802295 "D4-GDI was the predominant GDI species in bovine neutrophil cytosol"].
- GFP-D4 is diffuse cytoplasmic, unlike RhoGDIγ: [source: PMID:9113980 "A similar construction with GFP tagged to the amino terminus of GDI/D4 or RhoGDI showed only a diffuse distribution in the cytoplasm without any of the perinuclear aggregates seen with RhoGDIγ"]. The cytoplasmic vesicle localisation in that paper is for RhoGDIγ
  (ARHGDIG), so the PINC TAS row "cytoplasmic vesicle" for ARHGDIB from PMID:9113980 is
  attached to the wrong paralog.
- PMID:16130169 (HUVEC 2-DE proteome) is a protein inventory; it does not establish
  cytoskeletal localisation.

## Decision on the flagged GO:0003924 row

The abstract of PMID:24554735 measures RAC1-GTP levels after RhoGDI2 over-expression or
knockdown; that is inhibition of Rac1 activation, the expected consequence of GDI
activity. Nothing reported is GTP hydrolysis catalysed by RhoGDI2, and the protein has
no GTPase fold. Action: MODIFY to GO:0005094 Rho GDP-dissociation inhibitor activity,
with a `source_defects` WRONG_TERM entry for CACAO (confidence PROBABLE because only the
abstract is cached).

## Open questions

- Physiological target selectivity of RhoGDI2 among RAC2/RAC1/RHOA/CDC42 in leukocytes.
- Role of Src-mediated tyrosine phosphorylation and caspase cleavage in GDI function.

## 2026-12-05 small-GTPase BP rework

The generic Rho BP rows were deliberately not remapped to `GO:0035024`. The
`GO:0007266` IBA/IEA rows duplicate the switch-cycle claim already captured by
Rho GDP-dissociation inhibitor activity, PMID:7512369 supports GDI activity
against CDC42 and Rac1 rather than a concrete downstream process, and
PMID:8262133 reports a broad over-expression morphology rather than a normal
ARHGDIB output. The direct PMID:7512369 and PMID:8262133 `GO:0035023` rows are
retained as non-core switch-regulation statements because no outside-branch
replacement fits; the excess-GDI keratinocyte row is not refined to `GO:0051497`
negative regulation of stress fiber assembly. The Rho/Rac-regulatory BP claim
from PAINT and InterPro is dropped with no replacement. The only concrete BP
retained from the same switch biology is the PMID:24554735 trophoblast
cell-migration row.

## 2026-12-17 follow-up on the two experimental Rho regulation rows

Adra et al. measured GDI activity of human D4 against CDC42 and RAC1. The accepted activity row and its core substrates capture the result. The family-level BP inference is over-annotated under option C. The cellular process served by either switch in this experiment remains open. [Adra et al.](https://pubmed.ncbi.nlm.nih.gov/7512369/)

The December 5 decision ruled out negative regulation of stress fiber assembly and also dismissed any common downstream process. Phalloidin staining provides the missing distinction. Stress fibers and adhesion belts are both actin structures, and both were disrupted in keratinocytes overexpressing a GDI. This justifies regulation of actin cytoskeleton organization (GO:0032956). Endpoint images leave assembly and disassembly unresolved, and overexpression does not establish the sign of an endogenous loss-of-function effect. The authors’ interpretation of Rho inhibition is retained on the GDI activity TAS. [Leffers et al.](https://pubmed.ncbi.nlm.nih.gov/8262133/)

The substrate list records direct assays of GDI activity. The evidence for GDP-bound RAC2 is a crystal structure, and LyGDI was recovered in a two-hybrid screen for RHOG partners. [Scherle et al.](https://pubmed.ncbi.nlm.nih.gov/8356058/) · [Scheffzek et al.](https://pubmed.ncbi.nlm.nih.gov/10655614/) · [Vignal et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC99969/)
