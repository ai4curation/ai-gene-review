---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-25T06:08:13.280044'
end_time: '2026-12-25T06:10:58.206663'
duration_seconds: 164.93
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: ICOSLG
  gene_symbol: ICOSLG
  uniprot_accession: O75144
  protein_description: 'RecName: Full=ICOS ligand; AltName: Full=B7 homolog 2; Short=B7-H2
    {ECO:0000303|PubMed:11023515}; AltName: Full=B7-like protein Gl50 {ECO:0000303|PubMed:10657606};
    AltName: Full=B7-related protein 1; Short=B7RP-1 {ECO:0000303|PubMed:11007762};
    AltName: CD_antigen=CD275; Flags: Precursor;'
  gene_info: Name=ICOSLG; Synonyms=B7H2, B7RP1, ICOSL {ECO:0000303|PubMed:10779774},
    KIAA0653;
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the immunoglobulin superfamily. BTN/MOG family.
  protein_domains: BTN3A2-like_Ig-C. (IPR053896); Ig-like_dom. (IPR007110); Ig-like_dom_sf.
    (IPR036179); Ig-like_fold. (IPR013783); Ig_sub. (IPR003599)
provider_config:
  timeout: 1800
  max_retries: 3
  parameters:
    allowed_domains: []
    claude_executable: claude
    skip_permissions: false
    allowed_tools:
    - WebSearch
    - WebFetch
    add_dirs: []
    timeout: 1800
    min_report_chars: 200
    extra_args: []
run_metadata:
  models_used:
  - claude-haiku-5-5
  - claude-opus-5-6
  web_search_requests: 21
  num_turns: 47
  total_cost_usd: 2.3241797
  session_id: 14674371-0011-402b-9823-277ce96f97b9
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  assistant_text_blocks: 1
citation_count: 35
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** O75144
- **Protein Description:** RecName: Full=ICOS ligand; AltName: Full=B7 homolog 2; Short=B7-H2 {ECO:0000303|PubMed:11023515}; AltName: Full=B7-like protein Gl50 {ECO:0000303|PubMed:10657606}; AltName: Full=B7-related protein 1; Short=B7RP-1 {ECO:0000303|PubMed:11007762}; AltName: CD_antigen=CD275; Flags: Precursor;
- **Gene Information:** Name=ICOSLG; Synonyms=B7H2, B7RP1, ICOSL {ECO:0000303|PubMed:10779774}, KIAA0653;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the immunoglobulin superfamily. BTN/MOG family.
- **Key Domains:** BTN3A2-like_Ig-C. (IPR053896); Ig-like_dom. (IPR007110); Ig-like_dom_sf. (IPR036179); Ig-like_fold. (IPR013783); Ig_sub. (IPR003599)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "ICOSLG" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'ICOSLG' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **ICOSLG** (gene ID: ICOSLG, UniProt: O75144) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

# ICOSLG (ICOS ligand; B7-H2, CD275; UniProt O75144): function, localization and pathways in human

## 1. Identity check and summary

**Identity is confirmed.** ICOSLG is the approved human symbol (HGNC:17087, chromosome 21). GL50, B7-H2, B7RP-1, B7h, LICOS and KIAA0653 are names for the same gene or its mouse ortholog. The literature matches the UniProt description: a B7-like type I membrane protein with IgV and IgC domains ([UniProt O75144](https://www.uniprot.org/uniprotkb/O75144)).

**Primary function.** ICOSLG is a cell-surface ligand, not an enzyme or transporter.
- It is displayed on antigen-presenting cells (APCs), especially B cells, and on endothelium and some other non-immune cells.
- It engages the receptor ICOS (CD278) on activated T cells.
- Together with T-cell receptor (TCR) stimulation, this drives T-cell proliferation, cytokine production and follicular helper T (Tfh) cell responses. These support germinal centres and class-switched antibody.

| Claim | Confidence | Basis |
|---|---|---|
| Ligand for ICOS | Very high | Binding, mutagenesis, crystal structure, genetics |
| T-cell costimulation at the plasma membrane | Very high | Human cell assays, patient cells with rescue |
| Supports Tfh, germinal centre and antibody responses | High | Mouse genetics and imaging, human deficiency |
| Costimulation through CD28 (human-specific) | Moderate | Mainly one detailed study |
| Support of leukocyte crossing of endothelium | Moderate | Human cell-line reconstitution |
| Reverse signalling into the ICOSLG-bearing cell | Moderate | Several systems, mostly in vitro |
| Osteopontin and αvβ3 integrin binding | Emerging | One main primary study each |

*Reading depth: I read some papers in full or in part and others only as abstracts or search summaries. Items marked † rest on abstracts or search summaries.*

## 2. Protein architecture and isoforms

The 302-residue precursor is organised as follows ([UniProt](https://www.uniprot.org/uniprotkb/O75144)):

| Region | Residues |
|---|---|
| Signal peptide | 1–18 |
| Extracellular region | 19–256 |
| IgV-type domain | 19–129 |
| IgC-type domain | 141–227 |
| Transmembrane helix | 257–277 |
| Cytoplasmic tail | 278–302 |

- **Glycosylation:** N-linked glycans at N70 and N186 were found experimentally in plasma proteomics.
- **Isoform 2 (hGL50):** differs only at the extreme C-terminus (GHV replaced by ESWNLLLLLS). Its transcript is restricted to lymph node, leukocytes and spleen, whereas isoform 1 is widely expressed.
- **Isoform 3:** lacks residues 18–134, which is essentially the whole IgV domain. Because that domain binds ICOS, isoform 3 should not be able to bind it. This is my inference and I found no direct test.
- **Splicing as regulation:** Ling et al. proposed that alternative splicing of the cytoplasmic exons regulates the pathway. In mouse, the alternative tail did not impair ICOS binding ([Ling et al., 2001](https://doi.org/10.4049/jimmunol.166.12.7300))†.

## 3. Molecular function: ligand for ICOS

### Discovery and specificity

- **B7-H2:** B7-H2-Ig bound activated but not resting T cells. ICOS-Ig blocked the binding and CTLA4-Ig did not. With suboptimal CD3 crosslinking it costimulated proliferation, correlating with IL-2 secretion ([Wang et al., 2000](https://doi.org/10.1182/blood.v96.8.2808))†.
- **B7RP-1:** Human B7RP-1 bound ICOS with a K_D of about 33 nM and a dissociation half-time above 10 minutes. It costimulated T-cell proliferation and induced IFN-γ and IL-10 ([Yoshinaga et al., 2000](https://doi.org/10.1093/intimm/12.10.1439))†.
- **Distinct from CD80/CD86:** ICOS-Ig did not bind cells expressing CD80 or CD86. It reduced T-cell proliferation in dendritic cell co-cultures and in tetanus recall assays ([Aicher et al., 2000](https://doi.org/10.4049/jimmunol.164.9.4689))†.
- **Exclusive pairing in mouse:** Mouse genetics indicated that B7h is the only ligand for ICOS and ICOS its only receptor ([Nurieva et al., 2003](https://pmc.ncbi.nlm.nih.gov/articles/PMC164288))†. Section 4 explains why this may not hold in humans.

### Structural basis

The 3.3 Å human complex shows 1:1 binding ([Rujas et al., 2020](https://doi.org/10.1038/s41467-020-18828-4)):

- **ICOS side:** the core is the FDPPPFK motif (residues 114–120) in the FG loop. ICOS residues 66–71 add specificity.
- **ICOSLG side:** contacts lie on the IgV domain and include Y51, Y53, Q55, K60, V62, I67, Q69, N75, L114, L116, Q118, G121 and F122.
- **Glycan effect:** removing the ICOS N110 glycan improved affinity 4.3-fold, so the glycan appears to restrain binding.
- **Avidity:** monomeric ICOSLG bound weakly and briefly (K_D 722 nM). Dimeric ICOS bound immobilised ICOSLG with an apparent K_D of 10 nM.

The avidity result probably explains much of the spread in reported affinities. The authors suggest that weak contacts suit T-cell scanning, while multivalent contacts support stable costimulation.

Earlier mapping agrees. The IgV domain alone mediates receptor binding, the IgC domain maintains structural integrity, and ICOSLG oligomerises on the cell surface, more like B7-1 than B7-2 ([Chattopadhyay et al., 2006](https://doi.org/10.4049/jimmunol.177.6.3920))†.

## 4. CD28 and CTLA-4: a probable human-specific extension

A screen of more than 2,000 human transmembrane proteins found that human ICOSLG also binds CD28 and CTLA-4 ([Yao et al., 2011](https://doi.org/10.1016/j.immuni.2011.03.014)):

- Binding was weaker than for B7-1 and B7-2, and mouse ICOSLG did not bind mouse CD28 or CTLA-4.
- An antibody blocking CD28/CTLA-4 binding but not ICOS binding suppressed about 50% of ICOSLG-driven T-cell proliferation.
- In tetanus recall assays the same antibody cut proliferation by only about 20%, but cut IFN-γ by more than 80%.
- Human ICOSLG costimulated ICOS-deficient mouse T cells through CD28.

**Conflicting evidence:**
- Early fusion-protein studies did not detect these interactions. Wang et al. found that CTLA4-Ig did not block B7-H2 binding, and Ling et al. detected only ICOS binding, although to the mouse protein ([Ling et al., 2000](https://doi.org/10.4049/jimmunol.164.4.1653))†. Low affinity is a plausible explanation.
- Yao et al. reported that the L116A and F122A mutants largely kept ICOS binding. Rujas et al. place both residues in the ICOS interface and cite earlier mutants there as losing binding.

**Assessment:** ICOS is the primary receptor. CD28 engagement is a credible secondary activity in humans, and mouse knockouts cannot test it.

## 5. Where ICOSLG acts

**Main site: the plasma membrane, facing outward.**
- Cell-surface expression is shown by flow cytometry and microscopy.
- Surface delivery is essential. The patient variant N219K is made but retained in the ER/Golgi, and costimulation is lost ([Roussel et al., 2018](https://doi.org/10.1084/jem.20180668)).

**Cell types:**

| Cell type | Evidence |
|---|---|
| B cells, monocytes, dendritic cells | Protein detected. TNF raises it on B cells and monocytes but lowers it on dendritic cells ([Yoshinaga et al., 2000](https://doi.org/10.1093/intimm/12.10.1439))† |
| Plasmacytoid dendritic cells | Strongly upregulated on maturation, unlike myeloid dendritic cells ([Ito et al., 2007](https://doi.org/10.1084/jem.20061660)) |
| Endothelium | Constitutive in vivo; increased by TNF-α and IL-1β ([Khayyamian et al., 2002](https://doi.org/10.1073/pnas.092576699))† |
| Podocytes | Induced by inflammatory stimuli ([Koh et al., 2019](https://doi.org/10.1172/JCI123386))† |

**Soluble and shed forms:**
- ADAM10 is the main physiological sheddase in mice and humans, and ADAM17 has a secondary role.
- ICOS engagement triggers ADAM10-dependent shedding. If shedding is blocked, ICOS is excessively internalised on T cells and Tfh responses fail ([Lownik et al., 2017](https://doi.org/10.4049/jimmunol.1700833)).
- Shedding therefore maintains the pathway's responsiveness as well as ending signals.

**Exosomes:** the annotation rests on high-throughput proteomics. I found no evidence that exosomes are a principal site of action.

## 6. Pathway role

### Signalling downstream in the T cell

1. **ICOSLG on the APC binds ICOS.** ICOS is induced on T cells by TCR and CD28 signals.
2. **PI3K is activated.** The ICOS YMFM motif binds PI3K regulatory subunits. ICOSLG triggering recruits p50α to the synapse, and ICOS gives stronger PI3K activity than CD28 ([Fos et al., 2008](https://doi.org/10.4049/jimmunol.181.3.1969))†.
3. **Lck is required.** The ICOS transmembrane domain associates with Lck, which is needed for p85 recruitment, and it supports calcium costimulation independently of the cytoplasmic tail ([Wan et al., 2020](https://doi.org/10.1038/s41423-018-0183-z)).
4. **TBK1 acts later.** A TRAF-like ICOS motif recruits TBK1. It is needed for germinal-centre Tfh commitment but not early Tfh differentiation ([Pedros et al., 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4915981))†.

ICOSLG initiates this cascade from outside the T cell. It augments TCR signalling but is not a component of the TCR machinery.

### Tfh cells, germinal centres and antibody

- **Knockout:** *Icosl*−/− and *Icos*−/− mice have similar phenotypes. ICOSL costimulation is essential for primary but not secondary helper T-cell responses ([Mak et al., 2003](https://doi.org/10.1038/ni947))†.
- **Recruitment:** ICOSL on bystander B cells drives T-cell pseudopod formation and persistent movement into follicles. This is separate from classical costimulation ([Xu et al., 2013](https://www.nature.com/articles/nature12058.pdf))†.
- **Selection:** ICOSL on germinal-centre B cells promotes "entangled" contacts with Tfh cells and acquisition of CD40 signals. CD40 signals raise ICOSL in turn, a positive feedback that favours high-affinity plasma cells ([Liu et al., 2015](https://doi.org/10.1038/nature13803))†.

These three studies are in mice. Human deficiency (Section 7) supports the overall conclusion.

### Effector and regulatory T cells

- **Memory CD4+ T cells:** blocking endothelial ICOSLG reduced Th1 and Th2 cytokine secretion by about 50–80% ([Khayyamian et al., 2002](https://doi.org/10.1073/pnas.092576699))†.
- **Regulatory T cells:** high ICOSLG on plasmacytoid dendritic cells drives naive CD4+ T cells to become IL-10-producing regulatory cells ([Ito et al., 2007](https://doi.org/10.1084/jem.20061660)).

ICOSLG is therefore best described as a costimulator whose outcome depends on context, not as a purely activating or Th2-specific signal.

## 7. Human genetic evidence

**ICOSLG deficiency (immunodeficiency 119, MIM 620825).** Roussel et al. described a patient homozygous for c.657C>G (p.N219K) ([Roussel et al., 2018](https://doi.org/10.1084/jem.20180668)):

- **Clinical picture:** recurrent respiratory infections, persistent papillomavirus and herpes simplex disease, low immunoglobulin, panlymphopenia and neutropenia.
- **B cells:** switched memory B cells were 0.16%, against a reference range of 23–60%.
- **Costimulation:** patient B-cell lines induced less IL-2, IL-4 and IL-21 in T cells. Wild-type ICOSLG restored this.
- **Endothelium:** cells carrying the mutant supported less T-cell and neutrophil migration and had less surface E-selectin and ICAM-1. Neutrophils lacked ICOS, so this effect may not require ICOS on the migrating cell.

**Limits.** The mechanistic data come from one patient, and UniProt lists the variant as of uncertain significance. A later letter reports late-onset combined immunodeficiency with refractory CMV disease due to ICOSL deficiency ([Loo et al., 2022](https://doi.org/10.1007/s10875-021-01162-9)). I could see only its title, so I cannot say whether it describes a new patient.

**Crohn's disease.** Dendritic cells from carriers of the rs7282490 GG risk genotype had lower ICOSLG expression and weaker pattern-recognition receptor responses. The allele was associated with ileal disease ([Hedl et al., 2014](https://doi.org/10.1016/j.immuni.2014.04.011)).

## 8. Non-canonical activities

**Reverse signalling.**
- In human dendritic cells, ICOS–ICOSLG interaction amplifies NOD2-initiated cytokine secretion. This needs arginines in the ICOSLG tail, which recruit RACK1, PKC and JNK ([Hedl et al., 2014](https://doi.org/10.1016/j.immuni.2014.04.011)).
- A 2025 review describes cell-type-specific effects, most notably on migration, and argues that ICOSLG acts as a receptor as well as a ligand ([Stoppa et al., 2025](https://doi.org/10.1186/s12964-025-02559-4)). That group also produced much of the primary evidence.

**Osteopontin.** Osteopontin binds ICOSLG at a site distinct from the ICOS site. It induces tumour-cell migration and, in a mouse breast cancer model, increases angiogenesis and metastasis ([Raineri et al., 2020](https://doi.org/10.1038/s42003-020-01333-1)). The authors declare related patents and a spin-off company.

**αvβ3 integrin.**
- ICOSLG carries an RGD motif that selectively binds active αvβ3 on podocytes. *Icosl*-deficient mice were more prone to proteinuria, and recombinant ICOSL rescued this ([Koh et al., 2019](https://doi.org/10.1172/JCI123386))†. The authors declare a related patent.
- In the human sequence the motif is at residues 93–95, in the IgV domain. In mouse it lies in the IgC domain ([Stoppa et al., 2025](https://doi.org/10.1186/s12964-025-02559-4)). This difference calls for caution when extrapolating from mice.

## 9. Recent developments and applications

**Recent research (2023–2025):**
- **Neuroinflammation:** in mice, loss of A20 in brain endothelium induces ICOSL, which acts as an adhesion molecule for lymphocytes ([Johann et al., 2023](https://doi.org/10.1172/JCI168314)).
- **Cervical cancer:** ICOSL was detected in 89% of precancerous HPV lesions but only 17% of cervical squamous cancers ([Nuovo et al., 2025](https://doi.org/10.1073/pnas.2509425122)). This is correlative.
- **Pan-cancer:** high ICOSL occurred in a minority of tumours. It was not associated with survival in patients not receiving checkpoint inhibitors ([Nikanjam et al., 2025](https://doi.org/10.1177/17588359251330514))†.

**Therapeutic targeting:**

| Agent | Mechanism | Outcome |
|---|---|---|
| Prezalumab (AMG 557) | Anti-ICOSLG antibody | Phase I in lupus: selectively reduced the anti-KLH IgG response, with no clear change in clinical measures ([report](https://lupus.bmj.com/content/3/1/e000146.abstract))† |
| Rozibafusp alfa (AMG 570) | ICOSLG and BAFF bispecific | Phase 2b in lupus: week-52 SRI-4 response 56.9–72.9% vs 60.5% on placebo; no substantial difference, and the study ended early ([abstract](https://www.jrheum.org/content/52/Suppl_1/73), [registry](https://clinicaltrials.gov/study/NCT04058028))† |
| Acazicolcept (ALPN-101) | Engineered ICOSLG domain blocking CD28 and ICOS | Phase 2 in lupus completed ([NCT04835441](https://clinicaltrials.gov/study/NCT04835441)); I found no peer-reviewed full results† |
| Feladilimab | ICOS agonist antibody | INDUCE-3 stopped accrual after interim review, with no superiority when added to pembrolizumab ([analysis](https://air.unimi.it/handle/2434/1220819), [GSK statement](https://www.gsk.com/en-gb/media/press-releases/gsk-provides-update-on-feladilimab-an-investigational-inducible-t-cell-co-stimulatory-icos-agonist/))† |

The reduced antibody response to a new antigen under prezalumab is useful human evidence for the core function. The efficacy results show that blocking or stimulating the pathway has not yet given clear clinical benefit.

## 10. Implications for functional annotation

**Well supported as core:**
- **Molecular function:** receptor ligand activity, with ICOS as the receptor.
- **Cellular component:** plasma membrane, specifically its external side.
- **Biological process:** T-cell costimulation, positive regulation of activated T-cell proliferation, regulation of T-cell cytokine production, and support of Tfh differentiation.

**Supported but secondary or context-dependent:**
- CD28 binding.
- Support of leukocyte transendothelial migration.
- Amplification of pattern-recognition receptor signalling in dendritic cells.
- Integrin and osteopontin binding.

**Treat with caution:**
- **"Hyperosmotic response" (GO:0006972)** cites [Akbari et al., 2002](https://doi.org/10.1038/nm745)†. That abstract concerns allergen-induced airway *hyperreactivity* and does not mention osmotic stress. The term looks like a mis-mapping, though I did not read the full paper.
- **"T cell receptor signaling pathway"** is imprecise, because ICOSLG acts through a parallel costimulatory receptor.
- **"Protein binding"** adds nothing beyond the specific ICOS interaction.

## 11. Open questions

1. How much does ICOSLG–CD28 signalling contribute in human tissues, where CD80 and CD86 bind more strongly?
2. Which receptor or tail-dependent mechanism explains the endothelial effect on neutrophils, which lack ICOS?
3. Do the two C-terminal isoforms differ in trafficking, shedding or reverse signalling?
4. Do the osteopontin and αvβ3 interactions occur at physiological ICOSLG levels in humans, and can other laboratories reproduce them?
5. Will further ICOSLG-deficient families confirm that neutropenia is part of the syndrome?

## Citations

1. https://www.uniprot.org/uniprotkb/O75144
2. https://doi.org/10.4049/jimmunol.166.12.7300
3. https://doi.org/10.1182/blood.v96.8.2808
4. https://doi.org/10.1093/intimm/12.10.1439
5. https://doi.org/10.4049/jimmunol.164.9.4689
6. https://pmc.ncbi.nlm.nih.gov/articles/PMC164288
7. https://doi.org/10.1038/s41467-020-18828-4
8. https://doi.org/10.4049/jimmunol.177.6.3920
9. https://doi.org/10.1016/j.immuni.2011.03.014
10. https://doi.org/10.4049/jimmunol.164.4.1653
11. https://doi.org/10.1084/jem.20180668
12. https://doi.org/10.1084/jem.20061660
13. https://doi.org/10.1073/pnas.092576699
14. https://doi.org/10.1172/JCI123386
15. https://doi.org/10.4049/jimmunol.1700833
16. https://doi.org/10.4049/jimmunol.181.3.1969
17. https://doi.org/10.1038/s41423-018-0183-z
18. https://pmc.ncbi.nlm.nih.gov/articles/PMC4915981
19. https://doi.org/10.1038/ni947
20. https://www.nature.com/articles/nature12058.pdf
21. https://doi.org/10.1038/nature13803
22. https://doi.org/10.1007/s10875-021-01162-9
23. https://doi.org/10.1016/j.immuni.2014.04.011
24. https://doi.org/10.1186/s12964-025-02559-4
25. https://doi.org/10.1038/s42003-020-01333-1
26. https://doi.org/10.1172/JCI168314
27. https://doi.org/10.1073/pnas.2509425122
28. https://doi.org/10.1177/17588359251330514
29. https://lupus.bmj.com/content/3/1/e000146.abstract
30. https://www.jrheum.org/content/52/Suppl_1/73
31. https://clinicaltrials.gov/study/NCT04058028
32. https://clinicaltrials.gov/study/NCT04835441
33. https://air.unimi.it/handle/2434/1220819
34. https://www.gsk.com/en-gb/media/press-releases/gsk-provides-update-on-feladilimab-an-investigational-inducible-t-cell-co-stimulatory-icos-agonist/
35. https://doi.org/10.1038/nm745