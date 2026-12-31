# LATS2 notes

## Source scope

Deep-research providers were unavailable in this checkout, so this review was synthesized manually from the cached primary literature, Reactome Hippo events, UniProt/InterPro seed evidence, and the production GO-CAM model.

LATS2 was cloned as the human KPM kinase, a Warts/LATS-family Ser/Thr kinase with an immune-complex autophosphorylation activity [source: PMID:10871863 "Immune complex kinase assay of HA-tagged kpm showed that kpm had kinase activity and phosphorylated itself in vitro"]. A separate early characterization cloned the human and mouse genes and placed human HsLats2 in the nucleus by fractionation immunoblotting [source: PMID:10673337 "Immunoblotting analysis of fractionated cell lysates showed HsLats2 to be a nuclear protein"].

The core Hippo role is LATS2 phosphorylation of YAP/TAZ downstream of MST/SAV/MOB. Zhao et al. showed that LATS2, but not a kinase-inactive mutant, directly phosphorylates human YAP2, especially S127, and that endogenous Lats2 from high-density NIH3T3 cells has elevated YAP kinase activity [source: PMID:17974916 "Lats2 directly phosphorylates YAP2 on S127 and other serine residues in the HXRXXS motifs"]. Reactome captures the same cytosolic reactions for YAP S127 and TAZ S89 phosphorylation [source: Reactome:R-HSA-2028583 "Cytosolic phospho-LATS2, complexed with MOB1, catalyzes the phosphorylation of YAP on serine residue 127"] [source: Reactome:R-HSA-2028661 "Cytosolic phospho-LATS2, complexed with MOB1, catalyzes the phosphorylation of WWTR1 (TAZ) on serine residue 89"]. Qi et al. added the WWC organizer mechanism in which WWC proteins bind LATS1/2 and SAV1 to bring MST1/2 to LATS for activation [source: PMID:35429439 "WWC proteins (WWC1/2/3) directly interact with LATS1/2 and SAV1"].

Other LATS2 functions look real but less central to the Hippo kinase module. Ectopic mouse Lats2 inhibited the G1/S transition and CDK2 activity in NIH3T3/v-ras cells, and the same abstract reports that LATS2 becomes localized to the mitotic apparatus during mitosis [source: PMID:12853976 "Cell cycle profile analysis demonstrated that ectopic expression of Lats2 inhibited the G1/S transition"]. An Ajuba paper supports centrosomal LATS2 and spindle organization through gamma-tubulin recruitment [source: PMID:16413547 "LATS2 was localized to the centrosomes throughout the cell cycle"]. The androgen receptor paper supports a non-core AR transcriptional modulation role [source: PMID:15131260 "LATS2 functions as a modulator of AR by inhibiting androgen-regulated gene expression"]. The 2024 inflammasome paper supports a non-core MTOC/NLRP3 activity [source: PMID:39173637 "where LATS1/2, pre-recruited to MTOC during priming, phosphorylates NLRP3"].

## Matrix stiffness and LATS2 kinase output

Li et al. compared human HCT116, DU145 and HSC-3 cells on soft and stiff substrates. Figure S4D measures the regulatory phosphosites on each kinase [source: PMID:34465890 "markedly increased phosphorylation at LATS1 T1079 and LATS2 T1041"]. The supplementary legend gives the comparison [PMID:34465890; not found word for word in our copy: Cells were cultured on stiff (40 kPa) or soft (1 kPa) PAAm matrix for 24 h]. The phosphosite response places LATS2 downstream of the mechanical input. These assays leave the identity of the primary force sensor open.

The paper also tests what LATS2 can do downstream. Figure S4E compares purified active and inactive LATS2 on the PRPS substrates [PMID:34465890; not found word for word in our copy: purified WT Flag-LATS2 or kinase-dead Flag-LATS2 K697A proteins]. Figure S4I repeats the assay with bacterially purified LATS2. Figure S4H tests PRPS phosphosite mutants with LATS2, whereas Figure 3B assays LATS1. The authors report activity on PRPS1 Ser285 and PRPS2 Thr285 [source: PMID:34465890 "phosphorylation of PRPS1 S285 or PRPS2 T285, which is mediated by low stiffness-activated large tumor suppressor (LATS)1/2 kinases"]. Figure 3E uses a double knockout in mouse fibroblasts, so it leaves the contribution of each paralog in intact cells unresolved.

The existing contact-inhibition annotation concerns growth at high cell density. Li et al. varied substrate rigidity and measured a metabolic kinase output. The human YAP1 and EMD reviews also propose GO:0071260 on direct measurements of the responding protein, respectively nuclear import and phosphorylation. [YAP1 review](../YAP1/YAP1-ai-review.yaml) · [EMD review](../EMD/EMD-ai-review.yaml)

## GO-CAM 65a1f4f800003542

The GO-CAM activity for LATS2 in model `65a1f4f800003542` uses `GO:0004674` protein serine/threonine kinase activity, `GO:0035329` hippo signaling, and `GO:0005737` cytoplasm.

The gene review agrees with that activity. Reactome and the YAP phosphorylation literature support the more precise `GO:0005829` cytosol for the YAP/TAZ phosphorylation reactions, so the synthesized `core_functions` entry records cytosol; this is a child of the GO-CAM cytoplasm location rather than a contradiction.

## Main curation calls

- Accepted the serine/threonine kinase, Hippo signaling and contact-inhibition rows as LATS2's core function.
- Refined generic protein kinase and hormone-mediated signaling rows to protein serine/threonine kinase activity and androgen receptor signaling pathway.
- Kept nuclear, centrosomal/spindle, G1/S, organ-growth, apoptotic, and NLRP3 rows as non-core because they are supported but are peripheral relative to the conserved YAP/TAZ phosphorylation function.
- Left the Wnt/beta-catenin rows undecided because PMID:20412773 is abstract-only in the cache and the LATS2-specific experiment is unavailable.
- Removed all bare `GO:0005515` protein binding rows under the project policy for generic protein binding.
