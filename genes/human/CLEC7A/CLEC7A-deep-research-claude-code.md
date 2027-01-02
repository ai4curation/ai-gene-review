---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-24T23:09:11.344478'
end_time: '2026-12-24T23:12:12.882639'
duration_seconds: 181.54
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: CLEC7A
  gene_symbol: CLEC7A
  uniprot_accession: Q9BXN2
  protein_description: 'RecName: Full=C-type lectin domain family 7 member A; AltName:
    Full=Beta-glucan receptor {ECO:0000303|PubMed:11567029}; AltName: Full=C-type
    lectin superfamily member 12; AltName: Full=Dendritic cell-associated C-type lectin
    1 {ECO:0000303|PubMed:11745369}; Short=DC-associated C-type lectin 1 {ECO:0000303|PubMed:11745369};
    Short=Dectin-1 {ECO:0000303|PubMed:11745369}; AltName: CD_antigen=CD369;'
  gene_info: Name=CLEC7A {ECO:0000312|HGNC:HGNC:14558}; Synonyms=BGR, CLECSF12, DECTIN1
    {ECO:0000303|PubMed:11745369}; ORFNames=UNQ539/PRO1082;
  organism_full: Homo sapiens (Human).
  protein_family: Not specified in UniProt
  protein_domains: C-type_lectin-like. (IPR001304); C-type_lectin-like/link_sf. (IPR016186);
    CLEC7A-like. (IPR042808); CTDL_fold. (IPR016187); NKR-like_CTLD. (IPR033992)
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
  web_search_requests: 31
  num_turns: 57
  total_cost_usd: 2.202727800000001
  session_id: acee028b-16db-49fe-94bd-853c68cf8cfb
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 2
citation_count: 48
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q9BXN2
- **Protein Description:** RecName: Full=C-type lectin domain family 7 member A; AltName: Full=Beta-glucan receptor {ECO:0000303|PubMed:11567029}; AltName: Full=C-type lectin superfamily member 12; AltName: Full=Dendritic cell-associated C-type lectin 1 {ECO:0000303|PubMed:11745369}; Short=DC-associated C-type lectin 1 {ECO:0000303|PubMed:11745369}; Short=Dectin-1 {ECO:0000303|PubMed:11745369}; AltName: CD_antigen=CD369;
- **Gene Information:** Name=CLEC7A {ECO:0000312|HGNC:HGNC:14558}; Synonyms=BGR, CLECSF12, DECTIN1 {ECO:0000303|PubMed:11745369}; ORFNames=UNQ539/PRO1082;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Not specified in UniProt
- **Key Domains:** C-type_lectin-like. (IPR001304); C-type_lectin-like/link_sf. (IPR016186); CLEC7A-like. (IPR042808); CTDL_fold. (IPR016187); NKR-like_CTLD. (IPR033992)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "CLEC7A" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'CLEC7A' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **CLEC7A** (gene ID: CLEC7A, UniProt: Q9BXN2) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

I'm collecting the last primary sources for the CLEC7A/Dectin-1 report: knockout studies, newer signaling work, and full abstracts of the human-specific papers. The report comes next.

# CLEC7A (Dectin-1, CD369; UniProt Q9BXN2) in human: functional research report

**Evidence depth.** I worked mainly from abstracts, search extracts and the UniProt/GOA records, not full papers. Consensus literature search was unavailable. Species is stated wherever I could establish it, because much of the mechanism comes from mouse.

## 1. Identity check

The target is confirmed.
- The symbol, protein name, organism and domains all agree. UniProt Q9BXN2 is a 247-residue human protein, HGNC:14558, with synonyms BGR, CLECSF12 and DECTIN1.
- The founding human paper describes a type II transmembrane β-glucan receptor with one extracellular carbohydrate-recognition domain (CRD) and a cytoplasmic activation motif ([Willment et al., 2001](https://pubmed.ncbi.nlm.nih.gov/11567029/)).
- I found no conflicting human gene using this symbol.

## 2. Summary

CLEC7A is a **cell-surface pattern-recognition receptor for β-1,3-glucans**, the polysaccharides of fungal cell walls. It is not an enzyme or a transporter. It does two jobs in one polypeptide:

1. **Recognition.** The extracellular C-type lectin-like domain binds β-1,3-glucan.
2. **Signalling.** A cytoplasmic "hemITAM" is phosphorylated and recruits the kinase SYK.

Signalling drives phagocytosis, the respiratory burst and cytokine production in myeloid cells. It also shapes Th1/Th17 responses. In humans, loss of function mainly weakens mucocutaneous antifungal defence.

## 3. Structure and ligand specificity

### 3.1 Architecture

| Region (isoform 1) | Feature | Basis |
|---|---|---|
| 1–44 | Cytoplasmic tail; ITAM-like motif at 15–18 (YTQL) | UniProt; sequence |
| 45–65 | Signal-anchor transmembrane helix | UniProt prediction |
| 66–~126 | Extracellular stalk; exon-encoded part absent from isoform 2 | UniProt |
| 127–242 | C-type lectin domain, three disulfides | UniProt/PROSITE |

### 3.2 What it binds

- **Linkage.** Microarrays detected binding exclusively to 1,3-linked glucose oligomers, with a minimum length of a 10- or 11-mer ([Palma et al., 2006](https://glycosmos.org/pubannotations/16371356)).
- **Affinity.** Murine Dectin-1 is highly specific for a pure β-(1→3) backbone. Affinities span 2.6 mM to 2.2 pM, and rise with chain length and β-(1→6) side-branching ([Adams et al., 2008](https://dc.etsu.edu/etsu-works/17452)).
- **β-1,6-glucan is less certain.** The human receptor was reported to recognise "beta-1,3- and/or beta-1,6-linked glucans as well as intact yeast" ([Willment et al., 2001](https://pubmed.ncbi.nlm.nih.gov/11567029/)). The array data argue against pure β-1,6 chains as ligands. β-1,3-glucan is the better-supported core specificity.

### 3.3 Binding site

- A 32-mutant scan of mouse Dectin-1 found that Trp221 and His223 are critical for binding ([Adachi et al., 2004](https://pmc.ncbi.nlm.nih.gov/articles/PMC427417)).
- **Numbering caution (my inference from the sequence).** The human W-I-H motif is Trp222-Ile223-His224, one residue later than in mouse. The listed variant I223S (rs16910527) therefore falls inside this motif. I found no functional data on it in this search.
- Crystal structures are of the murine domain: 1.5 Å unliganded and 2.8 Å with a trapped β-glucan ([Brown et al., 2007](https://pmc.ncbi.nlm.nih.gov/articles/PMC2206667)).
- **Calcium.** The same study found that the classical calcium-coordinating residues are absent from the long loop region. Recognition is described as calcium-independent ([2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12371729/)). UniProt's metal-binding sites are transferred by similarity, so they should not be read as evidence for calcium-dependent sugar binding.

### 3.4 Oligomerization

- The isolated murine domain forms tetramers cooperatively with laminarin, with a Hill coefficient of about 3 ([Dulal et al.](https://ouci.dntb.gov.ua/works/4LvoKvV9)).
- In cell-based imaging, Dectin-1A is mostly monomeric at rest. Highly ordered glucans drive dimers and small oligomers. Glucan structure, rather than affinity, determines agonist strength ([Anaya et al., 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10541497)).

### 3.5 Non-fungal ligands

These are reported but less settled than β-glucan. Most rest on single studies.

| Ligand | Finding | Source |
|---|---|---|
| T-lymphocyte ligand | Bound at a site distinct from the glucan site | [Willment 2001](https://pubmed.ncbi.nlm.nih.gov/11567029/) |
| Vimentin | Direct binding by BIACORE; linked to superoxide production in atherosclerosis | [Thiagarajan 2013](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3718321/) |
| Annexins A1, A5, A13 | Nanomolar binding on apoptotic cells, separate site; promotes tolerance via SYK and NADPH oxidase-2 | [Bode 2019](https://pubmed.ncbi.nlm.nih.gov/31875551/) |
| Amyloid-β42 | Reported direct binding; microglial SYK/NF-κB activation | [Zhao 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10321287) |
| CLEC-2 (counter-receptor) | Binds a sialylated core 1 O-glycan on the human stalk; mouse Dectin-1 lacks the motif | [Haji 2022](https://elifesciences.org/articles/83037) |

## 4. Signalling pathway

### 4.1 Activation

1. **Ligand form is decisive.** Soluble and particulate β-glucans both bind, but only particulate ligand activates. Clustering forms a "phagocytic synapse" that excludes the phosphatases CD45 and CD148 ([Goodridge et al., 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3084546)). This lets the cell distinguish an attached microbe from shed glucan.
2. **hemITAM phosphorylation.** The motif has a single YXXL rather than the usual two, and is phosphorylated by Src-family kinases.
3. **SYK recruitment.** The membrane-proximal tyrosine recruits SYK. Syk-deficient dendritic cells lose yeast-induced IL-2 and IL-10 but still make IL-12, so the SYK and TLR2 routes can operate separately ([Rogers et al., 2005](https://pubmed.ncbi.nlm.nih.gov/15845454/)).
4. **SHP-2.** This phosphatase also acts as a scaffold that brings SYK to Dectin-1 ([Deng et al., 2015](https://pubmed.ncbi.nlm.nih.gov/25915733/)).

### 4.2 Downstream branches

| Branch | Role | Source |
|---|---|---|
| PLCγ2 | Ca²⁺ flux; ERK, JNK, NFAT and NF-κB activation | [Xu 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2652331) |
| PKCδ → CARD9–BCL10–MALT1 | PKCδ phosphorylates CARD9, driving canonical NF-κB | [PKCδ study](https://pubmed.ncbi.nlm.nih.gov/22265677/); [Gross 2006](https://pubmed.ncbi.nlm.nih.gov/16862125/) |
| VAV1/2/3 | Engage CARD9 for NF-κB control | [Vav study, 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5177621) |
| RAF1 (SYK-independent) | Restrains RelB; supports Th1/Th17-polarizing cytokines (human DCs) | [Gringhuis 2009](https://pubmed.ncbi.nlm.nih.gov/19122653/) |
| MALT1–caspase-8–ASC | Processes pro-IL-1β without pathogen internalization | [Gringhuis 2012](https://doi.org/10.1038/ni.2222) |
| SCIMP | Sustains MAPK signalling and cytokine production (mouse DCs) | [Kralova 2016](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4974369/) |

**Unresolved points**
- One study found CARD9 dispensable for Dectin-1-induced NF-κB but required for ERK, via Ras-GRF1 and H-Ras ([JEM study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3243564)). This conflicts with the standard model.
- Output depends on cell type. Dectin-1–CARD9 signals fail to activate NF-κB in unprimed mouse bone-marrow macrophages, but GM-CSF or IFN-γ priming permits TNF-α induction ([Goodridge et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2718573)).

### 4.3 Termination and negative control

- **Proteolysis.** After ligand binding, Dectin-1a leaves a phagosomal membrane fragment that lacks the ligand-binding domain but still signals. SPPL2a and SPPL2b clear it. Dectin-1b is degraded by other routes ([Mentrup et al., 2022](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8987071/)).
- **Ubiquitination.** CBL-B directs polyubiquitination of Dectin-1, Dectin-2 and SYK ([Nature Medicine study](https://www.nature.com/articles/nm.4134)).
- **SHIP-1.** It associates with the phosphorylated hemITAM and restrains signalling ([Blanco-Menéndez et al., 2015](https://repisalud.isciii.es/bitstream/20.500.12105/9706/1/SHIP-1CouplesDectin-1-HemITIAM_2015.pdf)).
- **CD37.** This tetraspanin stabilizes surface Dectin-1 but limits its signalling. CD37-deficient mouse macrophages made about 10-fold more Dectin-1-induced IL-6, despite lower surface receptor ([Meyer-Wentrup et al., 2007](https://doi.org/10.4049/jimmunol.178.1.154)).

## 5. Biological processes

### 5.1 Phagocytosis and killing

- **Human dendritic cells.** Blocking Dectin-1 reduced binding, phagocytosis and oxidative killing of *Candida albicans*. SYK inhibition suppressed IL-12, IL-6 and TNF-α ([Skrzypek et al., 2009](https://doi.org/10.1016/j.micinf.2009.03.010)).
- **Human neutrophils: conflicting evidence.**
  - *For a role:* an anti-Dectin-1 antibody reduced *C. albicans* killing by 36.2%, and soluble β-glucan by 54.8% ([Kennedy et al., 2007](https://doi.org/10.1002/eji.200636653)).
  - *Against:* uptake of unopsonized yeast and zymosan was reported to depend entirely on CR3 (CD11b/CD18), not Dectin-1. Neutrophils from a patient lacking CD11b/CD18 supported this ([van Bruggen et al., 2009](https://www.expmedndm.ox.ac.uk/publications/66897)).
  - *My reading:* soluble β-glucan is not Dectin-1-specific, because CR3 also binds it. The antibody result is therefore the more relevant figure.

### 5.2 Phagosome maturation

- A signalling-incompetent Dectin-1 leaves β-glucan phagosomes stalled: they retain Rab5B, do not acquire LAMP-1 and fail to acidify ([maturation study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3464523)).
- Dectin-1 also recruits LC3 to phagosomes, which requires SYK, NADPH oxidase ROS and ATG5. This promotes MHC class II recruitment, but is not needed for uptake, killing or cytokine production ([LC3 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3883106)).
- A second study reports that LC3 recruitment enhances fungicidal activity ([macrophage study](https://pubmed.ncbi.nlm.nih.gov/24842831/)), so its role in killing is disputed.

### 5.3 Adaptive and trained immunity

- Dectin-1 engagement contributes to human dendritic-cell maturation and lymphocyte activation ([Skrzypek et al., 2009](https://doi.org/10.1016/j.micinf.2009.03.010)).
- β-glucan training of monocytes uses a Dectin-1–AKT–mTOR–HIF-1α pathway. Training was abolished in monocytes from Dectin-1-deficient patients ([Cheng et al., 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4226238)).

### 5.4 Epithelial roles (probably secondary)

- Human intestinal epithelial cells express Dectin-1 and secrete IL-8 and CCL2 in response to β-glucans, dependent on SYK ([Cohen-Kedar et al., 2014](https://doi.org/10.1002/eji.201444876)).
- Curdlan increased migration and proliferation of human keratinocytes in a Dectin-1-dependent way ([van den Berg et al., 2014](https://doi.org/10.1016/j.cellimm.2014.03.007)).

## 6. Localization, isoforms and expression

**Where it acts.** The site of ligand recognition is the **plasma membrane, facing outward**. Signalling continues on the **phagosomal membrane** after uptake. In human neutrophils, a further intracellular pool co-sediments with azurophilic granules ([Kennedy et al., 2007](https://doi.org/10.1002/eji.200636653)).

**Expression.** UniProt reports high expression in peripheral blood leukocytes and dendritic cells, with induction as monocytes become dendritic cells.

**Isoforms.** UniProt lists ten. Only the two major ones bind β-glucan ([Willment et al., 2001](https://pubmed.ncbi.nlm.nih.gov/11567029/)).

| Isoform | Key property |
|---|---|
| 1 / A | Full length with stalk; binds glucan; the only one of the two that binds CLEC-2 |
| 2 / B | Lacks residues 68–113 of the stalk; binds glucan |
| 5 / E | Lacks residues 36–114, including the transmembrane segment; mainly cytoplasmic; binds RanBPM ([Xie et al., 2006](https://doi.org/10.1016/j.bbrc.2006.07.021)) |

- Isoform B binds zymosan less well at low temperature. This was shown in mouse and reported to be shared by the human isoforms ([Heinsbroek et al., 2006](https://dc.etsu.edu/etsu-works/18099)).
- Both isoforms occur in blood cells, but only B is significantly expressed on mature monocyte-derived macrophages and immature dendritic cells ([2005 study](https://dc.etsu.edu/etsu-works/18411)).
- The predicted N-glycosylation site, Asn91, lies in the segment missing from isoform 2.

## 7. Genetic evidence

**Human deficiency**
- Four women in one family, with recurrent vulvovaginal candidiasis or onychomycosis, carried Tyr238X. The mutant protein was poorly expressed and did not bind β-glucan. IL-17, TNF and IL-6 responses were defective, but **fungal phagocytosis and killing were normal** ([Ferwerda et al., 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2773015)).
- This suggests that human Dectin-1's non-redundant role is cytokine-driven mucosal defence, with uptake and killing backed up by other receptors.

**Common-variant risk**
- Y238X removes the last ten residues. It has been associated with invasive aspergillosis after stem-cell transplantation, most strongly when present in both donor and recipient ([Cunha et al., 2010](https://doi.org/10.1182/blood-2010-04-279307)).
- Another cohort found the allele in 19.0% of non-transplant aspergillosis patients versus 6.9–7.7% of controls, yet concluded that heterozygosity has limited influence ([Chai et al., 2011](https://pure.eur.nl/en/publications/the-y238x-stop-codon-polymorphism-in-the-human-beta-glucan-recept/)).
- Y238X is best treated as a modest, context-dependent risk factor.

**Mouse knockouts**
- Two 2007 studies disagree on *Candida*. One found increased susceptibility ([Taylor et al.](https://orca.cardiff.ac.uk/320)). The other found none, but did find increased susceptibility to *Pneumocystis* ([Saijo et al.](https://pubmed.ncbi.nlm.nih.gov/17159982/)).

## 8. Recent developments (2022–2025)

- **Receptor biophysics:** ordered glucan structure, not affinity, sets agonist strength ([2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10541497)).
- **Signal termination:** SPPL2a/b proteolysis of the phagosomal fragment ([2022](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8987071/)).
- **Resting-state restraint:** a preprint title reports that LYN phosphorylates SHIP1 to restrict macrophage activation when no phagocytic synapse is present ([bioRxiv, 2025](https://www.biorxiv.org/content/10.1101/2025.04.16.648985.full.pdf); not peer reviewed).
- **Lung fibrosis:** Dectin-1-deficient mice were protected from bleomycin-induced fibrosis, linked to a commensal lung fungus and RAF1 signalling in alveolar macrophages ([Immunity, 2025](https://www.cell.com/immunity/abstract/S1074-7613(25)00228-6)).
- **Neurobiology:** Dectin-1 rises on disease-associated microglia, but its effect varies between neurological diseases ([2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12371729/)).
- **Applications:** all are investigational in the sources I found. They include β-glucans in wound dressings, trained-immunity induction and [tumour immunotherapy in mice](https://link.springer.com/article/10.1007/s13402-024-00950-w).

## 9. Implications for functional annotation

**Best-supported core functions**
- *Molecular function:* (1→3)-β-D-glucan binding; pattern recognition receptor activity.
- *Processes:* cell-surface pattern recognition receptor signalling; stimulatory C-type lectin receptor signalling; antifungal innate immune response; phagocytosis, recognition.
- *Location:* plasma membrane / cell surface. The phagosomal membrane is supported by the proteolysis study but has no row in the current GOA file.

**Likely non-core:** wound healing, keratinocyte proliferation and migration, and epithelial chemokine secretion.

**Rows worth checking against full text.** I saw only the abstracts, so these are queries, not claims of error.

| GOA row | Reason to check |
|---|---|
| Nitric oxide biosynthesis (IDA, PMID:19358895) | The abstract says SYK inhibition lowered superoxide "but not nitric oxide production" |
| MHC protein binding; defense response to protozoan (both NAS, PMID:11567029) | Neither is mentioned in the abstract |
| Cytoplasm | Direct evidence concerns isoform E and one keratinocyte study, not the main signalling site |
| Protein binding (IntAct, many partners) | Mostly large-scale interaction screens; little functional information |

## 10. Confidence and open questions

| Claim | Confidence |
|---|---|
| β-1,3-glucan receptor on myeloid cells | Very high |
| hemITAM–SYK–CARD9 signalling | High; detailed steps mostly from mouse |
| Particulate ligand required for activation | High |
| Non-redundant role in human mucocutaneous defence | Moderate to high; rests largely on one family |
| Major phagocytic receptor on human neutrophils | Low; contradictory data |
| Endogenous protein ligands | Low to moderate |

**Open questions**
1. What does the human CRD look like bound to an ordered β-glucan? I found only murine structures.
2. Do isoforms A and B signal differently in primary human cells?
3. Which endogenous ligands matter physiologically in humans?
4. What does the cytoplasmic isoform E do?

## Citations

1. https://pubmed.ncbi.nlm.nih.gov/11567029/
2. https://glycosmos.org/pubannotations/16371356
3. https://dc.etsu.edu/etsu-works/17452
4. https://pmc.ncbi.nlm.nih.gov/articles/PMC427417
5. https://pmc.ncbi.nlm.nih.gov/articles/PMC2206667
6. https://pmc.ncbi.nlm.nih.gov/articles/PMC12371729/
7. https://ouci.dntb.gov.ua/works/4LvoKvV9
8. https://pmc.ncbi.nlm.nih.gov/articles/PMC10541497
9. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3718321/
10. https://pubmed.ncbi.nlm.nih.gov/31875551/
11. https://pmc.ncbi.nlm.nih.gov/articles/PMC10321287
12. https://elifesciences.org/articles/83037
13. https://pmc.ncbi.nlm.nih.gov/articles/PMC3084546
14. https://pubmed.ncbi.nlm.nih.gov/15845454/
15. https://pubmed.ncbi.nlm.nih.gov/25915733/
16. https://pmc.ncbi.nlm.nih.gov/articles/PMC2652331
17. https://pubmed.ncbi.nlm.nih.gov/22265677/
18. https://pubmed.ncbi.nlm.nih.gov/16862125/
19. https://pmc.ncbi.nlm.nih.gov/articles/PMC5177621
20. https://pubmed.ncbi.nlm.nih.gov/19122653/
21. https://doi.org/10.1038/ni.2222
22. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4974369/
23. https://pmc.ncbi.nlm.nih.gov/articles/PMC3243564
24. https://pmc.ncbi.nlm.nih.gov/articles/PMC2718573
25. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8987071/
26. https://www.nature.com/articles/nm.4134
27. https://repisalud.isciii.es/bitstream/20.500.12105/9706/1/SHIP-1CouplesDectin-1-HemITIAM_2015.pdf
28. https://doi.org/10.4049/jimmunol.178.1.154
29. https://doi.org/10.1016/j.micinf.2009.03.010
30. https://doi.org/10.1002/eji.200636653
31. https://www.expmedndm.ox.ac.uk/publications/66897
32. https://pmc.ncbi.nlm.nih.gov/articles/PMC3464523
33. https://pmc.ncbi.nlm.nih.gov/articles/PMC3883106
34. https://pubmed.ncbi.nlm.nih.gov/24842831/
35. https://pmc.ncbi.nlm.nih.gov/articles/PMC4226238
36. https://doi.org/10.1002/eji.201444876
37. https://doi.org/10.1016/j.cellimm.2014.03.007
38. https://doi.org/10.1016/j.bbrc.2006.07.021
39. https://dc.etsu.edu/etsu-works/18099
40. https://dc.etsu.edu/etsu-works/18411
41. https://pmc.ncbi.nlm.nih.gov/articles/PMC2773015
42. https://doi.org/10.1182/blood-2010-04-279307
43. https://pure.eur.nl/en/publications/the-y238x-stop-codon-polymorphism-in-the-human-beta-glucan-recept/
44. https://orca.cardiff.ac.uk/320
45. https://pubmed.ncbi.nlm.nih.gov/17159982/
46. https://www.biorxiv.org/content/10.1101/2025.04.16.648985.full.pdf
47. https://www.cell.com/immunity/abstract/S1074-7613(25
48. https://link.springer.com/article/10.1007/s13402-024-00950-w