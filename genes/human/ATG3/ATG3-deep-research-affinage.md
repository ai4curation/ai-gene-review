---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATG3
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9NT62
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 32
citation_count: 32
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATG3 (human)

## Current model (mechanistic narrative)

ATG3 is the E2-like conjugating enzyme of the autophagy machinery, catalyzing covalent attachment of Atg8/LC3/GABARAP-family proteins to phosphatidylethanolamine (PE) on growing phagophore membranes [PMID:17227760, PMID:24747438]. Its alpha/beta catalytic core is topologically related to canonical E2 enzymes but carries two functionally distinct insertions: a long flexible region that binds the E1 enzyme ATG7, and an alpha-helical element that engages the Atg8 substrate [PMID:17227760]. ATG3 receives activated Atg8 from ATG7 in a noncanonical "in trans" reaction within an (Atg7-Atg3)2 architecture, in which Atg8 is transferred from the catalytic cysteine of one Atg7 protomer to the Atg3 bound to the opposite protomer [PMID:22055190, PMID:23142976]. Catalysis is not autonomous: the ATG12-ATG5 conjugate acts as an E3 that reorients ATG3's catalytic cysteine toward a noncanonical catalytic threonine to license PE conjugation [PMID:23503366], and the E1- and E3-binding surfaces in ATG3's flexible region overlap, forming an allosteric E123IR switch that cycles ATG3 between ATG7 and the ATG12-ATG5-ATG16L1 complex while relieving an autoinhibitory intramolecular contact on the catalytic loop [PMID:24186333, PMID:26043688, PMID:31399562, PMID:40628661]. Membrane selectivity is conferred by an N-terminal amphipathic helix of unusually low hydrophobicity that senses lipid-packing defects at the highly curved phagophore rim, communicating with the C-terminal catalytic core to position the ATG3~LC3 thioester at the membrane surface near PE [PMID:24747438, PMID:33446636, PMID:37679347, PMID:37352354]. Substrate Atg8/LC3 positioning is further governed by a noncanonical LIR/AIM motif in the flexible region that binds the LC3 backside and is required for efficient thioester transfer and lipidation [PMID:20615880, PMID:37252361, PMID:40628661]. ATG3 lipidation activity supports phagophore localization and isolation-membrane expansion [PMID:25680528, PMID:25645919] and is essential for mitochondrial homeostasis and remodeling during cell reprogramming [PMID:27575019]. Beyond conjugating Atg8 proteins, ATG3 is itself modified by ATG12 in an ATG7-dependent, autocatalytic reaction onto a single lysine, generating an ATG12-ATG3 conjugate that acts independently of starvation autophagy in mitochondrial homeostasis and, via interaction with the ESCRT regulator Alix (PDCD6IP), in late-endosome distribution, exosome biogenesis, and viral budding [PMID:20723759, PMID:25686249]. ATG3 abundance and activity are tuned post-translationally: acetylation at K19/K48 promotes membrane binding [PMID:28327644], PTK2/FAK phosphorylation at Y203 drives degradation following DNA damage [PMID:28103122], and HDAC6 deacetylates and ubiquitinates ATG3 at K272 to trigger proteasomal turnover [PMID:40739328]; caspase-8 cleavage inactivates ATG3-dependent autophagy during receptor-mediated apoptosis [PMID:22644571].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016740 transferase activity, GO:0008289 lipid binding, GO:0031386 protein tag activity
- **localization:** GO:0005829 cytosol, GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-9612973 Autophagy, R-HSA-392499 Metabolism of proteins, R-HSA-5357801 Programmed Cell Death, R-HSA-5653656 Vesicle-mediated transport
- **partners:** ATG7, ATG8, LC3, GABARAP, ATG12, ATG5, PDCD6IP, BAG3
- **complexes:** ATG7-ATG3 (E1-E2) complex, ATG12-ATG5-ATG16L1 conjugation complex, ATG12-ATG3 conjugate

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2007 | High | Crystal structure of yeast Atg3 at 2.5 Å resolution revealed an alpha/beta-fold with a core region topologically similar to canonical E2 enzymes, two unique inserted regions (one ~80-residue random coil responsible for Atg7 binding, one long alpha-helical structure responsible for Atg8 binding), and a sulfate ion near the catalytic cysteine suggesting a binding site for the phosphate moiety of PE. | PMID:17227760 | The Journal of biological chemistry |
| 2009 | High | The N-terminal region of yeast Atg3 (first 7 residues, including Leu6) is essential for Atg8-PE conjugation by mediating interaction with the substrate phosphatidylethanolamine; truncation or Leu6-to-Asp mutation severely impairs lipidation both in vivo and in vitro. | PMID:19285500 | FEBS letters |
| 2010 | High | ATG3 is identified as a substrate for ATG12 conjugation; ATG12-ATG3 complex formation requires ATG7 as E1 enzyme and ATG3 autocatalytic activity as E2, resulting in covalent linkage of ATG12 onto a single lysine on ATG3. The ATG12-ATG3 conjugate is not required for starvation-induced autophagy but is required for mitochondrial homeostasis and mitochondria-mediated cell death. | PMID:20723759 | Cell |
| 2010 | High | Atg3 directly interacts with Atg8 through a WEDL sequence (AIM motif) that resembles the Atg8-family interacting motif (AIM) found in autophagic receptors. This AIM is essential for transfer of Atg8 from the Atg8~Atg3 thioester to PE (but not for thioester intermediate formation), and is required for the Cvt pathway but not for starvation-induced autophagy. | PMID:20615880 | The Journal of biological chemistry |
| 2011 | High | Atg7's unique N-terminal domain (Atg7NTD) recruits a 'flexible region' (FR) of Atg3 via hydrophobic contacts. Structure of the Atg7NTD-Atg3FR complex shows Atg8 is transferred in trans: from the catalytic cysteine of one Atg7 protomer to Atg3 bound to the N-terminal domain of the opposite Atg7 protomer within the homodimer. | PMID:22055190 | Molecular cell |
| 2012 | High | Caspase-8 cleaves Atg3 during receptor-mediated (TNF-α and TRAIL) cell death; mutation of the caspase-8 cleavage site on Atg3 abolished cleavage in vitro and in vivo, and overexpression of non-cleavable Atg3 reestablished autophagic activity during apoptosis, demonstrating that Atg3 cleavage by caspase-8 inactivates autophagy. | PMID:22644571 | Apoptosis |
| 2012 | High | Crystallographic and mutational analyses of yeast (Atg7-Atg3)2 complex reveal noncanonical multisite E1-E2 recognition: Atg7's unique N-terminal domain recruits distinctive elements from the Atg3 'backside', and E1/E2 conformational variability allows presentation of the Atg3 active site to the catalytic cysteine of the opposite Atg7 protomer. | PMID:23142976 | Nature structural & molecular biology |
| 2013 | High | The Atg12-Atg5 conjugate functions as an E3 enzyme by rearranging Atg3's catalytic site: Atg3 uses a threonine (rather than canonical asparagine) for catalysis, and its catalytic cysteine is normally suppressed by orientation; Atg12-Atg5 induces reorientation of the cysteine toward the threonine, enhancing Atg3 conjugase activity. | PMID:23503366 | Nature structural & molecular biology |
| 2013 | Medium | The E3-binding site on human Atg3 overlaps with the E1 (Atg7)-binding site in its flexible region; E3 (Atg12~Atg5-Atg16) competes with Atg7 for binding to Atg3, implying Atg3 cycles between E1 and E3 binding during LC3 lipidation. Short peptides from this region inhibit LC3 lipidation in vitro. | PMID:24186333 | Protein science |
| 2013 | High | Crystal structure of the ATG12-ATG3 interaction reveals that 13 residues of ATG3's flexible region form a short beta-strand and alpha-helix on an exclusive surface area of ATG12; four critical ATG3 residues contact ATG12 and are required for E3 interaction and LC3 lipidation. The ATG3-binding surface on ATG12 contains a hydrophobic pocket corresponding to the LC3-LIR binding pocket. | PMID:24191030 | Proceedings of the National Academy of Sciences of the United States of America |
| 2014 | High | The E2-like enzyme Atg3 facilitates LC3/GABARAP lipidation only on membranes exhibiting local lipid-packing defects (high curvature). This requires an N-terminal amphipathic helix; tuning its hydrophobicity promotes or inhibits lipidation in vitro and in Atg3-knockout cell rescue experiments, implying Atg3 is designed to work at the highly curved rim of the growing phagophore. | PMID:24747438 | Nature cell biology |
| 2015 | High | ATG12-ATG3 conjugate interacts with the ESCRT-associated protein Alix (PDCD6IP); this interaction controls multiple Alix-dependent processes including late endosome distribution, exosome biogenesis, and viral budding. ATG12-ATG3 also promotes basal but not starvation-induced autophagic flux. | PMID:25686249 | Nature cell biology |
| 2015 | Medium | Atg3 localizes to the pre-autophagosomal structure (PAS) and isolation membrane (IM) in yeast. Mutations in the AIM motif of Atg3 impair PAS/IM localization and result in inefficient isolation membrane expansion, suggesting AIM-mediated membrane localization facilitates active Atg8-PE production on autophagic membranes. | PMID:25680528 | FEBS letters |
| 2015 | Medium | ATG3 upregulation contributes to detachment-induced autophagy in nonmalignant intestinal epithelial cells, but when overexpressed in attached cells (where other autophagy-promoting events are absent), ATG3 triggers autophagy-independent apoptosis; cell-ECM adhesion context switches ATG3 function between autophagy and apoptosis promotion. | PMID:26061804 | Autophagy |
| 2015 | Medium | In yeast, GFP-Atg3 forms a transient dot on the vacuolar membrane during autophagy that colocalizes with Atg8, and is localized to the isolation membrane by fine-localization analysis, establishing the isolation membrane as the site of Atg8 lipidation by Atg3. | PMID:25645919 | The Journal of biological chemistry |
| 2015 | Medium | NMR data precisely define the region in the flexible region of human ATG3 that interacts with ATG7 (RIA7); this region partially overlaps with the E3-interacting region, providing the mechanistic basis for mutually exclusive E1-E2 and E2-E3 binding in the human system. Mutagenesis of RIA7 residues impairs GABARAP transfer. | PMID:26043688 | Biochemical and biophysical research communications |
| 2017 | High | Acetylation of Atg3 at K19 and K48 promotes its binding to phosphatidylethanolamine-containing liposomes and to the ER membrane, thereby promoting Atg8 lipidation; demonstrated using semisynthetically produced homogeneous K19/K48-diacetylated Atg3 in vitro reconstitution experiments. | PMID:28327644 | Nature communications |
| 2017 | High | PTK2 (FAK) phosphorylates ATG3 at tyrosine 203 in response to DNA-damaging agents (etoposide, cisplatin), leading to ATG3 degradation. ATG3 has an autophagy-independent function: it promotes DNA damage-induced mitotic catastrophe by binding to BAG3 (a crucial protein in mitosis). PTK2 inhibition sustains ATG3 levels and sensitizes cancer cells to DNA-damaging agents. | PMID:28103122 | Autophagy |
| 2018 | Medium | The translation initiation factor eIF5A is required for efficient translation of ATG3; a specific amino acid motif in ATG3 confers eIF5A-dependency. Loss of eIF5A reduces ATG3 protein levels, impairs LC3B and paralog lipidation, and blocks autophagosome formation. This is evolutionarily conserved. | PMID:29712776 | EMBO reports |
| 2019 | High | An element in Atg3 termed E123IR (E1, E2, and E3-interacting region) functions as an allosteric switch: in the absence of enzymatic partners, E123IR makes intramolecular contacts that restrain Atg3's catalytic loop; E1 (Atg7) and E3 (Atg12-Atg5-Atg16) enzymes directly bind this region to conformationally activate Atg3 and promote Atg8 lipidation in vitro and in vivo. | PMID:31399562 | Nature communications |
| 2021 | Medium | NMR studies of human Atg3 in bicelles reveal structural rearrangement of the hAtg3 N-terminus upon membrane interaction, establishing that the N-terminal region adopts a different conformation when membrane-bound versus in solution. | PMID:34296398 | Biomolecular NMR assignments |
| 2021 | High | An N-terminal conserved region of human ATG3 communicates information from the N-terminal amphipathic helix (membrane curvature sensor) to the C-terminal catalytic core; mutations in this communication region abolish LC3-PE conjugation in vitro and in vivo and alter membrane-bound conformation as shown by NMR. | PMID:33446636 | Nature communications |
| 2021 | Medium | Genetic knockdown of ATG3 in mice and human hepatocytes ameliorates steatosis and improves fatty acid metabolism by reducing JNK1, thereby increasing SIRT1 and CPT1a expression and mitochondrial function; these effects are independent of canonical autophagy activity. | PMID:34555423 | Journal of hepatology |
| 2023 | High | The C-terminal catalytic regions of human ATG3 are conformationally dynamic and directly interact with membranes in collaboration with the N-terminal curvature-sensitive helix, targeting ATG3's catalytic center to the membrane surface and bringing LC3 and PE substrates into proximity for conjugation. | PMID:37679347 | Nature communications |
| 2023 | High | The ATG3 amphipathic helix (AHATG3) has low hydrophobicity and contains less bulky residues compared to canonical amphipathic helices; molecular dynamics simulations show AHATG3 regulates dynamics and accessibility of the ATG3~LC3 thioester bond to lipids, enabling covalent LC3 lipidation. Live-cell imaging confirms transient membrane association of ATG3 governed by these unique AHATG3 features. | PMID:37352354 | Science advances |
| 2023 | High | A noncanonical LIR motif in the flexible region of human ATG3 adopts an uncommon beta-sheet structure binding to the backside of LC3; this LIRATG3 is required for LC3 lipidation and ATG3~LC3 thioester formation as shown by CRISPR-enabled in cellulo studies. Disrupting LIRATG3 negatively impacts the rate of thioester transfer from ATG7 to ATG3. | PMID:37252361 | ACS central science |
| 2024 | Medium | LC3 lipidation occurs via three-step docking of the ATG12-ATG5-ATG16L1/ATG3 complex to the membrane: (i) WIPI2-mediated, (ii) ATG16L1 helix α2-mediated, and (iii) a membrane-interacting surface on ATG3. PE lipids concentrate around the ATG3-LC3 thioester bond, and two conserved histidines near the thioester may participate in catalytic transfer of LC3 to PE. | PMID:38324698 | Science advances |
| 2025 | Medium | HDAC6 interacts with ATG3, deacetylates it, and also ubiquitinates ATG3 at lysine 272 via its E3 ligase activity, leading to ATG3 proteasomal degradation. Lysine 272 is targeted by both deacetylation and ubiquitination by HDAC6, and HDAC6-mediated ATG3 degradation regulates autophagic flux. | PMID:40739328 | Cell death and differentiation |
| 2025 | High | GABARAP binds noncovalently to the backside of ATG3's catalytic E2 domain through a binding mode distinct from canonical Ub/Ubl-E2 backside interactions; the GABARAP backside-binding surface overlaps the LIR motif-binding site. NMR confirms this interaction, and mutagenesis of the interface impairs PE conjugation. Additionally, NMR reveals an intramolecular contact between a segment of ATG3's flexible region and its catalytic core that suppresses conjugation in the apo state. | PMID:40628661 | Biochemistry |
| 2011 | Medium | In Toxoplasma gondii, TgAtg3 is essential for TgAtg8 conjugation to autophagosomal membranes; conditional depletion of TgAtg3 impairs TgAtg8 lipidation, causes pronounced mitochondrial fragmentation, and produces severe growth defects, establishing ATG3-dependent autophagy as regulating mitochondrial homeostasis in T. gondii cell division. | PMID:22144900 | PLoS pathogens |
| 2016 | High | ATG3-dependent autophagy is required for mitochondrial remodeling during somatic cell reprogramming to iPSCs and for mitochondrial homeostasis in mouse ESCs; Atg3-null ESCs accumulate aberrant mitochondria with enhanced ROS and defective ATP, and these defects are rescued by wild-type but not lipidation-deficient Atg3. | PMID:27575019 | Autophagy |
| 2014 | Medium | Atg3 expression is required for IRG and Gbp proteins to dock to pathogen-containing vacuoles (PVs) of Chlamydia and Toxoplasma; a dominant-active GTP-locked IRG protein variant rescues the PV-targeting defect in Atg3-deficient cells. IFN-induced cell-autonomous resistance to C. trachomatis requires Atg3 (alongside Atg5, IRG proteins, and Gbp proteins). | PMID:24466199 | PloS one |

## Citations

- PMID:17227760
- PMID:19285500
- PMID:20615880
- PMID:20723759
- PMID:22055190
- PMID:22144900
- PMID:22644571
- PMID:23142976
- PMID:23503366
- PMID:24186333
- PMID:24191030
- PMID:24466199
- PMID:24747438
- PMID:25645919
- PMID:25680528
- PMID:25686249
- PMID:26043688
- PMID:26061804
- PMID:27575019
- PMID:28103122
- PMID:28327644
- PMID:29712776
- PMID:31399562
- PMID:33446636
- PMID:34296398
- PMID:34555423
- PMID:37252361
- PMID:37352354
- PMID:37679347
- PMID:38324698
- PMID:40628661
- PMID:40739328
