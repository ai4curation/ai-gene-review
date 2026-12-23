---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP13A2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9NQ11
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 44
citation_count: 44
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP13A2 (human)

## Current model (mechanistic narrative)

ATP13A2 is a late endo-lysosomal P5B-type ATPase that maintains lysosomal function and cellular ion/metabolite homeostasis, and whose loss drives lysosomal failure and dopaminergic neuropathology [PMID:16964263, PMID:22647602, PMID:31996848]. Biochemically it operates through a catalytic autophosphorylation cycle [PMID:28137957, PMID:29505581] and functions as a lysosomal polyamine exporter with highest affinity for spermine, with cryo-EM structures across multiple conformational intermediates capturing the near-complete transport cycle and resolving the transmembrane polyamine-binding path stabilized by an N-terminal lipid-anchored domain [PMID:31996848, PMID:34715013, PMID:34798056, PMID:37031211]; additional enzymatic work defines a K+-dependent (H+,K+-ATPase) activity required for lysosomal acidification [PMID:37080960]. Loss of ATP13A2 impairs lysosomal acidification and proteolysis, causing accumulation of autophagic substrates, lysosomal membrane permeabilization with cathepsin B release and NLRP3 inflammasome activation, and alpha-synuclein accumulation and multimerization downstream of lysosomal dysfunction [PMID:22647602, PMID:22442086, PMID:26848562, PMID:33799982]. The protein is required for autophagosome-lysosome fusion by recruiting HDAC6 to deacetylate cortactin [PMID:30538141], for multivesicular body/exosome biogenesis through interaction with the ESCRT machinery [PMID:25392495, PMID:24603074], and for transcriptional and post-translational control of SYT11 via an mTORC1-TFEB axis [PMID:27278822]. ATP13A2 buffers lysosomal zinc, manganese, and iron and protects against metal- and oxidative-stress-induced mitochondrial dysfunction, in part by exporting spermine that quenches mitochondrial ROS [PMID:24334770, PMID:24603074, PMID:31996848, PMID:33229544, PMID:24399444], and it additionally exerts an activity-independent scaffolding function dependent on N-terminal PI(3,5)P2 binding that promotes export of ubiquitinated cargo via nanovesicles under proteotoxic stress [PMID:28334751, PMID:27073711, PMID:33799982]. Disease-causing mutations either misfold and are retained in the ER and degraded by ERAD/proteasome or impair catalytic autophosphorylation and ATPase activity, and adult-onset nigral deletion in mice produces progressive dopaminergic neurodegeneration, lysosomal abnormalities, and neuroinflammation, establishing ATP13A2 loss as causative for Parkinsonism/Kufor-Rakeb syndrome [PMID:16964263, PMID:21665991, PMID:28137957, PMID:39030200].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity, GO:0016787 hydrolase activity, GO:0008289 lipid binding, GO:0140104 molecular carrier activity
- **localization:** GO:0005764 lysosome, GO:0005768 endosome, GO:0005783 endoplasmic reticulum, GO:0031410 cytoplasmic vesicle
- **pathway (Reactome):** R-HSA-9612973 Autophagy, R-HSA-5653656 Vesicle-mediated transport, R-HSA-1430728 Metabolism, R-HSA-1643685 Disease, R-HSA-168256 Immune System
- **partners:** HDAC6, SYT11
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2006 | High | ATP13A2 encodes a lysosomal type 5 P-type ATPase; wild-type protein localizes to lysosomes in transfected cells, while truncating disease-causing mutants are retained in the endoplasmic reticulum and degraded by the proteasome. | PMID:16964263 | Nature genetics |
| 2009 | High | Yeast ortholog of ATP13A2 (YPK9/PARK9) genetically interacts with alpha-synuclein: co-expression of PARK9 rescues dopaminergic neuron loss caused by alpha-synuclein overexpression in animal and neuronal models; YPK9 localizes to the vacuole and protects against manganese toxicity. | PMID:19182805 | Nature genetics |
| 2009 | Medium | Yeast YPK9 (ATP13A2 ortholog) localizes to the vacuole; deletion confers sensitivity to cadmium, manganese, nickel, and selenium, suggesting a role in sequestration of divalent heavy metal ions. | PMID:19345671 | Biochemical and biophysical research communications |
| 2011 | Medium | ATP13A2 localizes to intracellular acidic vesicular compartments in cultured neurons; silencing alters intracellular pH kinetics in response to cadmium, reduces intracellular calcium levels, and induces mitochondrial fragmentation; overexpression delays cadmium-induced mitochondrial fragmentation. | PMID:22186024 | Human molecular genetics |
| 2011 | Medium | Wild-type ATP13A2 protects against Mn2+-induced cell death and reduces intracellular manganese concentrations; disease-causing KRS mutants lack this protection and fail to prevent cytochrome c release from mitochondria. | PMID:21724849 | The Journal of biological chemistry |
| 2011 | High | Disease-causing ATP13A2 mutants (Isoform-1) are degraded by ER-associated degradation (ERAD): knockdown of erasin or dominant-negative p97/VCP slows degradation of mutant but not wild-type ATP13A2; mutant proteins are ubiquitinated; mutants increase ER-stress-induced cell death. | PMID:21665991 | Human molecular genetics |
| 2012 | High | Loss of ATP13A2 in patient-derived fibroblasts and knockdown dopaminergic cell lines causes impaired lysosomal acidification, decreased proteolytic processing of lysosomal enzymes, reduced lysosomal substrate degradation, and diminished lysosomal-mediated autophagosome clearance; restoration of ATP13A2 rescues lysosomal function. | PMID:22647602 | Proceedings of the National Academy of Sciences of the United States of America |
| 2012 | High | Loss of ATP13A2 in mouse primary neurons impairs lysosomal degradation capacity, leading to alpha-synuclein accumulation; silencing of alpha-synuclein attenuates neurotoxicity in ATP13A2-depleted neurons, placing alpha-synuclein accumulation downstream of lysosomal dysfunction. | PMID:22442086 | The Journal of neuroscience |
| 2012 | High | ATP13A2 mutations in KRS patient fibroblasts cause mitochondrial dysfunction including decreased ATP synthesis, increased mitochondrial DNA damage, increased oxygen consumption, and mitochondrial network fragmentation; overexpression of wild-type ATP13A2 rescues the respiration phenotype. | PMID:22296644 | Neurobiology of aging |
| 2012 | Medium | Homozygous missense mutations (F182L, G504R, G877R) impair ATP13A2 protein stability and cause proteasomal degradation; F182L and G504R disrupt lysosomal localization, promoting ER mislocalization; heterozygous missense mutations (T12M, G533R, A746T) impair ATPase activity of microsomal ATP13A2 without altering protein stability or localization. | PMID:22768177 | PloS one |
| 2012 | Medium | ATP13A2 interacts with 43 novel protein partners identified by split-ubiquitin membrane yeast two-hybrid screen, implicating it in ER translocation, ER-to-Golgi trafficking, and vesicular transport/fusion; a subset of these interactors modified alpha-synuclein aggregation and dopaminergic neuron degeneration in C. elegans. | PMID:22645275 | Human molecular genetics |
| 2013 | High | Loss of PARK9/ATP13A2 leads to decreased lysosomal sequestration of Zn2+ and increased sensitivity to extracellular zinc; zinc dyshomeostasis causes lysosomal dysfunction and alpha-synuclein accumulation; zinc chelation (clioquinol, TPEN) rescues these effects. | PMID:24334770 | Human molecular genetics |
| 2013 | Medium | ATP13A2-expressing cells exhibit increased ATP-dependent spermidine uptake in subcellular fractions containing lysosomes and late endosomes, suggesting ATP13A2 mediates polyamine uptake into acidic vesicles. | PMID:23205587 | The Biochemical journal |
| 2014 | High | ATP13A2 localizes to multivesicular bodies (MVBs); loss of PARK9 function decreases the number of intraluminal vesicles in MVBs and reduces exosome release; overexpression increases exosome release; PARK9 regulates exosome biogenesis through functional interaction with the ESCRT machinery; loss of PARK9 decreases secretion of alpha-synuclein, while overexpression promotes it via exosomes. | PMID:25392495 | The Journal of neuroscience |
| 2014 | High | ATP13A2 functions as a zinc pump; ATP13A2-deficient neurospheres from compound heterozygous patients are sensitive to zinc; ATP13A2 knockdown decreases vesicular zinc levels; overexpression confers zinc resistance in primary neurons; endogenous ATP13A2 localizes to multivesicular bodies (MVBs); elevated ATP13A2 increases exosomal alpha-synuclein externalization >3-fold, while knockdown decreases it. | PMID:24603074 | Human molecular genetics |
| 2015 | High | Disease-causing SPG78/KRS/NCL mutations in ATP13A2 impair catalytic autophosphorylation activity; mutant proteins show transcript or protein instability and abnormal intracellular localization, impairing lysosomal and mitochondrial function. | PMID:28137957 | Brain |
| 2016 | High | ATP13A2 depletion negatively regulates SYT11 at transcriptional and post-translational levels: decreased SYT11 transcription depends on MYCBP2-induced ubiquitination of TSC2 leading to mTORC1 activation and decreased TFEB-mediated transcription; SYT11 protein turnover is increased via ubiquitination and degradation; reduced SYT11 causes lysosomal dysfunction and impaired autophagosome degradation. | PMID:27278822 | Nature communications |
| 2016 | Medium | ATP13A2 deficiency in astrocytes increases lysosomal membrane permeabilization and cathepsin B release, which activates the NLRP3 inflammasome to produce excess IL-1β; overexpression of ATP13A2 reverses cathepsin B release and NLRP3 inflammasome activation. | PMID:26848562 | CNS neuroscience & therapeutics |
| 2016 | Medium | ATP13A2 expression is regulated by the PHD2-HIF1α signaling pathway; PHD2 inhibition increases ATP13A2 expression; knockdown of ATP13A2 abrogates PHD2-inhibition-mediated restoration of cellular iron homeostasis via lysosomal iron storage and neuronal viability. | PMID:26818499 | The Journal of neuroscience |
| 2017 | High | ATP13A2 facilitates recruitment of HDAC6 to lysosomes, which deacetylates cortactin, promoting autophagosome-lysosome fusion; ATP13A2 deficiency reduces lysosomal HDAC6 activity and increases tubulin/cortactin acetylation, impairing fusion; wild-type but not deacetylase-inactive HDAC6 restores fusion; PD-causing ATP13A2 mutants fail to rescue fusion or promote degradation of protein aggregates and damaged mitochondria. | PMID:30538141 | The Journal of cell biology |
| 2017 | Medium | ATP13A2 has an activity-independent scaffolding function mediated by PI(3,5)P2 binding at the N-terminus: under proteotoxic stress, ATP13A2 (including catalytically inactive D508N mutant) reduces intracellular ubiquitin-conjugated protein accumulation by promoting endocytic vesicle relocation and cargo export through nanovesicles; abrogation of PI(3,5)P2 binding or PIKfyve inhibition compromises this trafficking function. | PMID:28334751 | Human molecular genetics |
| 2016 | Medium | ATP13A2-mediated protection against mitochondrial stress (rotenone) and metal toxicity (Mn2+, Zn2+, Fe3+) requires lipid binding: PI(3,5)P2 binding to LBS2 and phosphatidic acid binding to LBS3 in the N-terminal domain are necessary for the protective function. | PMID:27073711 | Parkinson's disease |
| 2020 | High | ATP13A2 is a lysosomal polyamine exporter with highest affinity for spermine; polyamines stimulate purified ATP13A2 ATPase activity; disease-associated mutants show functional impairment correlating with disease severity; ATP13A2 promotes cellular polyamine uptake via endocytosis and transports them into cytosol; excess polyamines cause lysosomal rupture and cathepsin B activation when ATP13A2 is lost. | PMID:31996848 | Nature |
| 2020 | High | ATP13A2-mediated lysosomal polyamine (spermine) export protects against mitochondrial oxidative stress (MitoROS) induced by rotenone; ATP13A2 deficiency exacerbates MitoROS and triggers ATF4-CHOP stress response; spermine quenches rotenone-induced MitoROS via ATP13A2; fluorescent spermine uptake in mitochondria drops with ATP13A2 transport deficiency; conserved in C. elegans catp-6 mutants. | PMID:33229544 | Proceedings of the National Academy of Sciences of the United States of America |
| 2021 | High | Cryo-EM structures of human ATP13A2 in five distinct conformational intermediates reveal a near-complete transport cycle; an endogenous polyamine molecule bound within a narrow, elongated cavity in the transmembrane domain defines polyamine specificity; structural data show an atypical transport path in which polyamines may exit within the cytosolic leaflet of the membrane. | PMID:34715013 | Molecular cell |
| 2021 | High | Cryo-EM structures of ATP13A2 in four conditions reveal polyamine binding at the luminal tunnel via electrostatic and π-cation interactions; the unique N-terminal domain anchors to the lipid membrane to stabilize the E2P conformation, accelerating the E1P-to-E2P transition; structural coupling between polyamine binding and dephosphorylation is defined. | PMID:34798056 | Molecular cell |
| 2021 | High | Cryo-EM structures of three distinct ATP13A2 intermediates show the spermine-binding transmembrane domain and a C-terminal domain essential for protein stability with potential regulatory role; disease-associated mutants show structural and functional perturbations. | PMID:34728622 | Cell discovery |
| 2021 | Medium | Loss of ATP13A2 impairs lysosomal membrane integrity and induces alpha-synuclein multimerization at the membrane; overexpression of ATP13A2 reduces alpha-synuclein multimerization and membrane association, stimulates UPS, and promotes alpha-synuclein secretion via nanovesicles; catalytically inactive D508N mutant also affects polyubiquitination and externalization, indicating an activity-independent regulatory function. | PMID:33799982 | International journal of molecular sciences |
| 2023 | High | ATP13A2 functions as a lysosomal H+,K+-ATPase; K+-dependent ATPase activity and lysosomal K+-transport activity are inhibited by thapsigargin, vonoprazan, and SCH28080 (H+,K+-ATPase inhibitors); these inhibitors cause lysosomal alkalinization and alpha-synuclein accumulation; PD-associated mutants show abnormal expression and function. | PMID:37080960 | Nature communications |
| 2023 | High | Cryo-EM structures of human ATP13A2 in six intermediate states capture a nearly complete conformational cycle; multiple substrate-binding sites are distributed along the transmembrane regions suggesting a polyamine transport pathway; molecular dynamics simulations support the structural transport mechanism. | PMID:37031211 | Nature communications |
| 2023 | Medium | Fluorescently labeled polyamines are genuine substrates of ATP13A2; ATP13A2 promotes uptake of various SPD and SPM analogs; ATP13A2 and ATP13A3 show distinct structure-activity relationships for polyamine analogs; ATP13A3 enables faster/stronger cellular polyamine uptake than ATP13A2; the polyamine linker and fluorophore coupling position impacts transport capacity. | PMID:36830711 | Biomolecules |
| 2013 | High | In Atp13a2-null mice, loss of Atp13a2 causes late-onset sensorimotor deficits, accelerated lipofuscin deposition in cerebellum, hippocampus, and cortex, and increased insoluble alpha-synuclein in hippocampus, without loss of dopaminergic neurons in substantia nigra. | PMID:23393156 | Human molecular genetics |
| 2015 | High | Loss of ATP13A2 causes a protein trafficking defect in Atp13a2-null mice; age-related motor dysfunction is preceded by gliosis, ubiquitinated protein aggregates, lipofuscinosis, and endolysosomal abnormalities; these phenotypes are alpha-synuclein-independent as demonstrated by mouse genetic studies. | PMID:25855184 | The Journal of neuroscience |
| 2018 | Medium | ATP13A2 (P5-type ATPases ATP13A1-4) undergoes catalytic autophosphorylation; ATP13A2-5 isoforms reside in overlapping compartments of the endosomal system with approximately 10 transmembrane helices; ATP13A1 localizes to the ER; ATP13A2-5 could not complement loss of yeast P5B ATPase YPK9, indicating divergent function from yeast ortholog. | PMID:29505581 | PloS one |
| 2024 | High | Adult-onset homozygous deletion of ATP13A2 in the nigrostriatal pathway (AAV-Cre in conditional KO mice) produces progressive loss of striatal dopaminergic nerve terminals and dopaminergic neuronal degeneration in substantia nigra, lysosomal abnormalities, p62-positive inclusions, and neuroinflammation; germline KO does not show this neurodegeneration, suggesting compensatory pathways mask loss in germline KO. | PMID:39030200 | NPJ Parkinson's disease |
| 2012 | Medium | ATP13A2 expression protects mammalian cells against manganese, nickel, proteasomal, mitochondrial, and oxidative stress; disease-causing F182L and G504R mutations are misfolded and degraded via ERAD-proteasome, abolishing protection; protective effects are not due to inhibition of apoptotic/stress pathways but correspond to a dramatic reduction in accumulation of oxidized/damaged proteins. | PMID:22847264 | Journal of neuroscience research |
| 2012 | Medium | HIF-1α binds hypoxia response elements in the ATP13A2 gene promoter and upregulates ATP13A2 transcription under hypoxic conditions in HEK293 and dopaminergic MN9D cells. | PMID:22288903 | Journal of neurochemistry |
| 2013 | Medium | In Atp13a2-knockdown medaka fish and ATP13A2-knockdown mammalian cells, cathepsin D activity is decreased and lysosome-like bodies with fingerprint-like structures accumulate; disease-associated ATP13A2 variants remain in ER while normal ATP13A2 localizes to lysosomes; atp13a2 mutation in medaka causes dopaminergic neuronal death. | PMID:23499937 | FEBS letters |
| 2016 | Medium | Brain-specific Atp13a2-deficient mice accumulate subunit c of mitochondrial ATP synthase in lysosomes, characteristic of neuronal ceroid lipofuscinosis; lysosomal dysfunction secondary to Atp13a2 loss impairs degradation of this mitochondrial protein. | PMID:27770614 | The American journal of pathology |
| 2013 | Medium | ATP13A2 overexpression in CHO cells causes enlargement of lysosomes/late endosomes, reduces iron-induced lysosomal membrane permeabilization, and lowers intracellular iron content compared to cells expressing inactive mutant ATP13A2. | PMID:25912790 | Biochimica et biophysica acta |
| 2020 | Medium | Loss of catp-6 (C. elegans ATP13A2 ortholog) causes defective autophagy and lysosomal function, dysregulated iron metabolism, and impaired mitochondrial health; iron chelation or mitophagy induction rescues mitochondrial defects. | PMID:32032734 | Neurobiology of disease |
| 2024 | Medium | Lentiviral-mediated ATP13A2 silencing in substantia nigra of macaques induces nigrostriatal dopaminergic loss, alpha-synuclein pathology (including S129 phosphorylation), iron accumulation in nigral sections, and lysosomal dysfunction. | PMID:39090150 | NPJ Parkinson's disease |
| 2014 | Medium | Human ATP13A2 isoforms 1 and 2 display neuroprotective effects against manganese and hydrogen peroxide toxicity in primary cortical neurons through an ATPase-independent mechanism; familial PD mutations F182L and G504R abolish neuroprotection; ATPase-deficient ATP13A2 D513N delivered to rat substantia nigra induces dopaminergic neuronal degeneration and motor deficits (dominant-negative effect); AAV-mediated overexpression of WT ATP13A2 does not protect against alpha-synuclein-induced dopaminergic neurodegeneration in rat. | PMID:25461191 | Neurobiology of disease |
| 2014 | High | Human ATP13A2 deficiency in patient-derived olfactory neurosphere cells results in low intracellular free zinc concentration, altered zinc transporter expression, and impaired Zn2+ sequestration into autophagy-lysosomal pathway vesicles; pharmacological Zn2+ increase induces mitochondrial ROS, depolarization, fragmentation, and cell death; ATP13A2 overexpression, Zn2+ chelation, antioxidants, and promotion of mitochondrial fusion block toxicity. | PMID:24399444 | Human molecular genetics |

## Citations

- PMID:16964263
- PMID:19182805
- PMID:19345671
- PMID:21665991
- PMID:21724849
- PMID:22186024
- PMID:22288903
- PMID:22296644
- PMID:22442086
- PMID:22645275
- PMID:22647602
- PMID:22768177
- PMID:22847264
- PMID:23205587
- PMID:23393156
- PMID:23499937
- PMID:24334770
- PMID:24399444
- PMID:24603074
- PMID:25392495
- PMID:25461191
- PMID:25855184
- PMID:25912790
- PMID:26818499
- PMID:26848562
- PMID:27073711
- PMID:27278822
- PMID:27770614
- PMID:28137957
- PMID:28334751
- PMID:29505581
- PMID:30538141
- PMID:31996848
- PMID:32032734
- PMID:33229544
- PMID:33799982
- PMID:34715013
- PMID:34728622
- PMID:34798056
- PMID:36830711
- PMID:37031211
- PMID:37080960
- PMID:39030200
- PMID:39090150
