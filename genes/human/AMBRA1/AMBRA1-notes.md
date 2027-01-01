# AMBRA1 review notes

## Deep research provenance

- `just deep-research-falcon human AMBRA1 --fallback perplexity-lite` was attempted for this review. Falcon timed out after 600 seconds, then the configured Perplexity fallback failed with an API quota error. No provider-generated deep-research report was available, so this review uses the cached UniProt record, GOA seed, publication cache, Reactome cache, PANTHER family data, and Proteostasis PN projection files.

## Core biology

- AMBRA1 is a WD40-repeat autophagy regulator originally described as a BECN1-dependent positive regulator of autophagy. AMBRA1 deficiency caused autophagy impairment and accumulation of ubiquitinated proteins in mouse embryos [source: PMID:17589504 "positive regulator of the Becn1-dependent programme of autophagy"].
- AMBRA1 links ULK1 activation to the BECN1-PIK3C3 complex. Under basal conditions the BECN1-VPS34 complex is tethered to dynein through AMBRA1, and ULK1 phosphorylation releases AMBRA1 to support ER-associated autophagosome nucleation [source: PMID:20921139 "releasing the autophagy core complex from dynein"].
- AMBRA1 also interacts with BCL2 at mitochondria, connecting mitochondrial BCL2 pools with BECN1-dependent autophagy and apoptosis regulation [source: PMID:21358617 "binds preferentially the mitochondrial pool"].
- AMBRA1 is a mitophagy regulator. It interacts with PRKN/Parkin during mitochondrial depolarization and is important for mitochondrial clearance after Parkin recruitment [source: PMID:21753002 "critically important for subsequent mitochondrial clearance"].
- AMBRA1 can promote LC3-dependent mitophagy through its LIR motif in both PARKIN-dependent and PARKIN-independent contexts [source: PMID:25215947 "binds the autophagosome adapter LC3"].
- HUWE1 and IKKa regulate AMBRA1-mediated mitophagy, including phosphorylation near the LIR motif and MFN2 degradation [source: PMID:30217973 "regulates mitophagy through a novel pathway"].
- AMBRA1 functions as a CRL4/DDB1-CUL4 substrate receptor. CRL4AMBRA1 targets ELOC for degradation, thereby cross-regulating CRL5 assembly and activity [source: PMID:30166453 "targets Elongin C (ELOC)"].
- Multiple 2021 studies identify CRL4AMBRA1 as a cyclin D E3 ligase adaptor controlling G1/S progression through ubiquitin-dependent proteasomal degradation of D-type cyclins [source: PMID:33854239 "mediates ubiquitylation and proteasomal degradation of cyclin D"].
- AMBRA1 has non-core but supported regulatory roles through PP2A. It enhances PP2A-dependent MYC dephosphorylation/degradation [source: PMID:25438055 "enhances PP2A activity"] and PP2A/FOXO3-dependent regulatory T cell differentiation [source: PMID:30513302 "promotes the stability of the transcriptional activator FOXO3"].
- AMBRA1 has reported nuclear scaffolding roles in cancer cells, where Ambra1-bound nuclear complexes regulate transcriptional signaling [source: PMID:32616651 "scaffolds protein complexes at chromatin"].

## PN projection review

- The PN projection contains an exact existing GOA match for `GO:1990756 ubiquitin-like ligase-substrate adaptor activity` through the UPS CRL4 substrate receptor branch. This is consistent with the direct CRL4AMBRA1 literature and should be retained as a core molecular function.
- The PN projection also suggests `GO:1904716 positive regulation of chaperone-mediated autophagy` as more specific than the existing broad positive-autophagy GOA row. The AMBRA1-specific PN leaf in `autophagy_lysosome_pathway.yaml` is explicitly marked `curation_status: no_mapping`; the rationale says the label is contextual and does not support a universal GO assertion for all member genes.
- I did not find direct cached AMBRA1 evidence for LAMP2A/HSPA8-dependent CMA substrate uptake, substrate translocation, or CMA reporter assays. Therefore this review does not propose or accept `GO:1904716` for AMBRA1.

## Curation decisions

- Treat `GO:0005515 protein binding` rows as over-annotations. The papers often support biologically meaningful interactions, but generic protein binding hides the specific AMBRA1 functions: CRL4 substrate receptor/adaptor activity, ubiquitin ligase binding, protein phosphatase binding/activation, autophagy scaffolding, and mitophagy regulation.
- Treat `GO:0051020 GTPase binding` from PMID:25891078 as over-annotated for AMBRA1. The cached paper supports IRGM organization of autophagy regulators and a physical IRGM-AMBRA1 interaction, but does not establish AMBRA1 as a general GTPase-binding molecular-function effector.
- Treat `GO:0051897 positive regulation of phosphatidylinositol 3-kinase/protein kinase B signal transduction` as a term-choice problem. The Parkin/AMBRA1 paper supports local class III PI3K activation during mitophagy, not canonical PI3K/AKT signaling, so `GO:1901526 positive regulation of mitophagy` is the better replacement.

## Falcon deep research findings (2026-06-07)

A Falcon (Edison Scientific) deep-research report was generated and reviewed. Most content CONFIRMS the existing review (AMBRA1 as CRL4/DDB1-CUL4 DCAF3 substrate receptor controlling D-type cyclins; autophagy-initiation scaffold linking ULK1 to BECN1-PIK3C3; LC3-LIR mitophagy receptor; PP2A and nuclear/transcriptional roles). Key items relative to the existing review:

- NEW (primary, citable): Cryo-EM structure of the DDB1-AMBRA1 complex at 3.08 Å (PDB 8WQR) shows AMBRA1 N- and C-terminal regions fold together into a "split" WD40 domain that engages DDB1; DDB1-binding interface residues V10/L13 are essential, and DDB1-binding-defective AMBRA1 mutants block Cyclin D1 ubiquitination and increase cell-cycle progression [source: PMID:37993427 "DDB1 binding-defective AMBRA1 mutants prevent ubiquitination of the substrate Cyclin D1 in vitro and increase cell cycle progression"]. This adds structure-level mechanism (split WD40, induced folding upon DDB1 binding, DCAF activity) not previously cited and reinforces the existing CRL4 substrate-adaptor core function.
- NEW (primary, citable): AMBRA1 serves as the CRL4 (CRL4-AMBRA1/DCAF3) substrate receptor for Smad4, mediating NONPROTEOLYTIC polyubiquitylation of Smad4 (functionally important site K436) that ENHANCES Smad4 transcriptional output and potentiates TGFβ-driven EMT, migration, invasion, and breast-cancer metastasis [source: PMID:34362797 "CRL4-AMBRA1 ubiquitin ligase mediates nonproteolytic polyubiquitylation of Smad4 to enhance its transcriptional functions"]. This is a distinct CRL4-AMBRA1 substrate axis (nonproteolytic, activity-enhancing) separate from the degradative cyclin-D/ELOC branch already in the review.
- NEW (mechanistic detail, from reviews): An AMBRA1-ERLIN1 axis recruits AMBRA1 to ER-mitochondria contact sites (MAMs)/raft-like microdomains during starvation-induced autophagosome formation; LC3-LIR is mapped to aa 1043-1052 with IKKα/CHUK phosphorylation at S1043 promoting AMBRA1-LC3 interaction [Di Rienzo 2024 Autophagy, doi:10.1080/15548627.2024.2389474]. Partly consistent with existing HUWE1/IKKα mitophagy notes; ERLIN1/MAM specifics are new context (review-level, provisional for annotation).
- NEW (disease/biomarker, peripheral - NOT used to change annotations): Low AMBRA1 associates with MAPK-inhibitor resistance in melanoma via an ERK-independent FAK1-activation program (MAPKi+FAK-inhibitor proposed) [Di Leo 2024 PNAS, doi:10.1073/pnas.2400566121]; AMBRA1 loss reshapes the tumor immune microenvironment and can increase sensitivity to anti-PD-1 [Frias 2023 JITC, doi:10.1136/jitc-2022-006389]; AMBRA1 in gastric cancer plasticity [Ye 2024 Front Immunol, doi:10.3389/fimmu.2024.1494364]. These are downstream/pleiotropic cancer phenotypes, not core molecular function.
- PROVISIONAL (low-confidence/review-summarized, NOT used for annotation): PP2A-binding PXP motifs mapped to aa 275-281 and 1206-1212; partner binding-region map (DDB1-CUL4 aa 1-41; BECN1 ~533-780; ULK1 1-532 and 781-1298) from a low-citation 2024 mini-review (wang2024, doi:10.33696/cancerimmunol.6.083). Useful for structure-function hypotheses only.

Net effect on annotations: no existing action changed. Two genuinely-new primary references added (PMID:37993427 structure; PMID:34362797 Smad4/TGFβ). The Smad4 axis broadens AMBRA1 CRL4 substrate scope beyond cyclin-D/ELOC but is captured by the already-present `GO:1990756 ubiquitin-like ligase-substrate adaptor activity` / `GO:0080008` annotations, so no new GO rows are warranted. Disease/biomarker findings remain notes-only.

## 2026-11-04 ORGANELLES ER batch 1 (endoplasmic reticulum rows)

- Rows: GO:0005783 IEA (GO_REF:0000044, SL-0095) and EXP (PMID:20921139), both located_in, both kept ACCEPT (the ER is where AMBRA1 acts in autophagosome nucleation; core_functions already lists it).
- Check: UniProt "Endoplasmic reticulum {ECO:0000269|PubMed:20921139}" and "Upon autophagy induction, AMBRA1 relocalizes to the endoplasmic reticulum to enable autophagosome nucleation (PubMed:20921139)" [file:human/AMBRA1/AMBRA1-uniprot.txt]. Full text of PMID:20921139 (human 2FTGH/HEK293 cells): "AMBRA1 translocation from the dynein complex to the ER was confirmed by a subcellular fractionation assay"; "The calnexin-positive fractions enriched in AMBRA1–BECLIN 1 upon starvation are indicated in red."; calreticulin immunogold is listed in methods. So ER markers back the claim.
- AMBRA1 is a soluble WD40 scaffold (no signal peptide, no TM) recruited from dynein to the ER surface: a recruited cytosolic-face pool, so root only, no NEW ER membrane row (cf. TRAF3 on mitochondria).
- Replaced the earlier supported_by quotes (generic notes lines that did not mention the ER) with the paper and UniProt quotes on both rows.
