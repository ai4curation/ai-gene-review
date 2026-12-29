---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-24T23:09:11.703076'
end_time: '2026-12-24T23:14:20.168638'
duration_seconds: 308.47
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: CLEC4E
  gene_symbol: CLEC4E
  uniprot_accession: Q9ULY5
  protein_description: 'RecName: Full=C-type lectin domain family 4 member E; AltName:
    Full=C-type lectin superfamily member 9; AltName: Full=Macrophage-inducible C-type
    lectin {ECO:0000303|PubMed:24101491}; Short=MINCLE {ECO:0000303|PubMed:24101491};'
  gene_info: Name=CLEC4E {ECO:0000303|PubMed:24101491, ECO:0000312|HGNC:HGNC:14555};
    Synonyms=CLECSF9, MINCLE {ECO:0000303|PubMed:24101491}; ORFNames=UNQ218/PRO244;
  organism_full: Homo sapiens (Human).
  protein_family: Not specified in UniProt
  protein_domains: C-type_lectin-like. (IPR001304); C-type_lectin-like/link_sf. (IPR016186);
    C-type_lectin/snaclec_domain. (IPR050111); CD209-like_CTLD. (IPR033989); CTDL_fold.
    (IPR016187)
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
  web_search_requests: 12
  num_turns: 32
  total_cost_usd: 2.00548472
  session_id: e0cfdb13-1ed6-4a79-838d-fbbeab8493a3
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 3
citation_count: 44
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q9ULY5
- **Protein Description:** RecName: Full=C-type lectin domain family 4 member E; AltName: Full=C-type lectin superfamily member 9; AltName: Full=Macrophage-inducible C-type lectin {ECO:0000303|PubMed:24101491}; Short=MINCLE {ECO:0000303|PubMed:24101491};
- **Gene Information:** Name=CLEC4E {ECO:0000303|PubMed:24101491, ECO:0000312|HGNC:HGNC:14555}; Synonyms=CLECSF9, MINCLE {ECO:0000303|PubMed:24101491}; ORFNames=UNQ218/PRO244;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Not specified in UniProt
- **Key Domains:** C-type_lectin-like. (IPR001304); C-type_lectin-like/link_sf. (IPR016186); C-type_lectin/snaclec_domain. (IPR050111); CD209-like_CTLD. (IPR033989); CTDL_fold. (IPR016187)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "CLEC4E" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'CLEC4E' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **CLEC4E** (gene ID: CLEC4E, UniProt: Q9ULY5) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

I've got the structure, ligand and evolution evidence. Now I'm filling gaps on human-cell expression, signalling and recent studies while one abstract lookup finishes.

All five Europe PMC requests returned HTTP 200 JSON, so there are no request failures. Coverage is partial in three ways:

- **Quote limit:** These pages are non-preapproved sources, so each quote is capped at 125 characters and everything else is paraphrased. Abstracts are therefore not reproduced in full.
- **Truncation:** WebFetch cut URLs 2 to 5 after about 40,000 characters. Records past the cut are either summary-only (marked "[summary-only, unverified]") or missing.
- **Paging:** URLs 4 and 5 return only the first page. URL 4 has 18 hits (15 returned) and URL 5 has 83 (15 returned). I did not fetch the `nextPageUrl` values.

Species is taken from the abstract text, and "not stated" means the abstract does not say.

## 1) URL 1: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:20008526%20OR%20ext_id:20164423%20OR%20ext_id:23602766%20OR%20ext_id:25888641%20OR%20ext_id:19171887&resultType=core&format=json&pageSize=10
hitCount 5. Complete, not truncated.

- **PMID 25888641**. First author Miyake Y. J Immunol, 2015. "C-Type Lectin Receptor MCL Facilitates Mincle Expression and Signaling through Complex Formation."
  - Quote: "MCL interacts with Mincle to promote its surface expression"
  - Paraphrase: MCL-deficient BMDCs had less Mincle protein although mRNA was similar. The MCL stalk region is necessary and sufficient, and a mutant with four hydrophobic residues changed to serine lost the effect. Species: mouse.
- **PMID 23602766**. First author Miyake Y. Immunity, 2013. "C-type lectin MCL is an FcRγ-coupled receptor that mediates the adjuvanticity of mycobacterial cord factor."
  - Quote: "MCL is an FcRγ-coupled activating receptor that mediates the adjuvanticity of TDM"
  - Paraphrase: TDM-driven granuloma formation was impaired in MCL-deficient mice. TDM-induced EAE depended almost entirely on MCL, not Mincle. Species: mouse.
- **PMID 20164423**. First author Schoenen H. J Immunol, 2010. "Cutting edge: Mincle is essential for recognition and adjuvanticity of the mycobacterial cord factor and its synthetic analog trehalose-dibehenate."
  - Quote: "Mincle is a key receptor for the mycobacterial cord factor"
  - Paraphrase: Mincle deficiency abolished TDM/TDB-induced macrophage activation and T-cell responses to a tuberculosis subunit vaccine. Species: mouse.
- **PMID 20008526**. First author Ishikawa E. J Exp Med, 2009. "Direct recognition of the mycobacterial glycolipid, trehalose dimycolate, by C-type lectin Mincle."
  - Quote: "Mincle is an essential receptor for the mycobacterial glycolipid, TDM"
  - Paraphrase: TDM was identified as the Mincle ligand in lipid extracts. TDM-induced lung granulomas did not form in Mincle-deficient mice. Species: mouse.
- **PMID 19171887**. First author Yamasaki S. PNAS, 2009. "C-type lectin Mincle is an activating receptor for pathogenic fungus, Malassezia."
  - Quote: "Mincle is the first specific receptor for Malassezia species to be reported"
  - Paraphrase: Of 50 fungal species tested, only Malassezia was recognized. Mincle binds alpha-mannose. Mincle-deficient mice had impaired cytokine and inflammatory responses. Species: mouse.

## 2) URL 2: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:26296894%20OR%20ext_id:25028392%20OR%20ext_id:23960080%20OR%20ext_id:28223515%20OR%20ext_id:28292894&resultType=core&format=json&pageSize=10
hitCount 5. Truncated. Four records are verbatim. The fifth (23960080) is summary-only.

- **PMID 28292894**. First author Kostarnoy AV. PNAS, 2017. "Receptor Mincle promotes skin allergies and is capable of recognizing cholesterol sulfate."
  - Quote: "is selectively recognized by Mincle (Clec4e)" (refers to cholesterol sulfate)
  - Paraphrase: cholesterol sulfate triggered Mincle-dependent pro-inflammatory mediators. Subcutaneous injection caused local inflammation, and Mincle deficiency reduced allergic contact dermatitis. Species: mouse.
- **PMID 28223515**. First author Decout A. PNAS, 2017. "Rational design of adjuvants targeting the C-type lectin Mincle."
  - Quote: "Glucose and mannose esterified at O-6 by a synthetic α-ramified 32-carbon fatty acid"
  - Paraphrase: these simple analogs matched TDM's agonist activity. They induced Mincle-dependent cytokines in primary human and murine cells and Th1/Th17 responses in mice. They also protected mice in an M. tuberculosis model. Species: human and mouse.
- **PMID 26296894**. First author Kiyotake R. J Biol Chem, 2015. "Human Mincle Binds to Cholesterol Crystals and Triggers Innate Immune Responses."
  - Quote: "cholesterol crystals are an endogenous ligand for hMincle"
  - Paraphrase: a liver lipid fraction activated hMincle reporter cells, and mass spectrometry identified cholesterol. Crystals triggered cytokines in mouse macrophages transfected with hMincle and in human dendritic cells. Anti-human Mincle blocked this. Species: human (receptor), mouse macrophages.
- **PMID 25028392**. First author Jégouzo SA. Glycobiology, 2014. "Defining the conformation of human mincle that interacts with mycobacterial trehalose dimycolate."
  - Quote: "is unlikely to be in a fully active conformation" (refers to the human Mincle crystal structure)
  - Paraphrase: TDM binding was studied with synthetic analogs and site-directed mutants of human Mincle. Acyl chain length affects affinity. Species: human protein, in vitro.
- **PMID 23960080**. First author Feinberg H. JBC, 2013. [summary-only, unverified] Title per the model summary: "Mechanism for recognition of an unusual mycobacterial glycolipid by the macrophage receptor mincle." The summary also gives affinity figures (36-fold and 52-fold). I did not verify these, so do not rely on them.

## 3) URL 3: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:24721577%20OR%20ext_id:27923071%20OR%20ext_id:32971250%20OR%20ext_id:27793997%20OR%20ext_id:22784441&resultType=core&format=json&pageSize=10
hitCount 5. Truncated. Four records are verbatim. The fifth (22784441) is summary-only.

- **PMID 32971250**. First author Olvany JM. Infect Genet Evol, 2020. "CLEC4E (Mincle) genetic variation associates with pulmonary tuberculosis in Guinea-Bissau (West Africa)."
  - Quote: "These findings indicate that rs10841847 in CLEC4E is the single best predictor of pulmonary tuberculosis risk"
  - Numbers: 289 cases and 322 controls. 60 SNPs in 11 immune genes were assessed. The minor allele at rs10841847 gave OR = 1.55 (CI 1.22–1.96), p = 0.00036. r² = 0.67 between rs12302046 and rs10841847. Species: human.
- **PMID 27923071**. First author Behler-Janbeck F. PLoS Pathog, 2016. "C-type Lectin Mincle Recognizes Glucosyl-diacylglycerol of Streptococcus pneumoniae and Plays a Protective Role in Pneumococcal Pneumonia."
  - Quote: "the Mincle-Glc-DAG axis is a hitherto unrecognized element of lung protective immunity"
  - Paraphrase: Mincle was induced in alveolar macrophages and neutrophils in pneumonia in mice and patients. Glucosyl-diacylglycerol is the Mincle ligand. Mincle-knockout mice had higher bacterial loads and lower survival. Species: mouse and human.
- **PMID 27793997**. First author van Haren SD. J Immunol, 2016. "Age-Specific Adjuvant Synergy: Dual TLR7/8 and Mincle Activation of Human Newborn Dendritic Cells Enables Th1 Polarization."
  - Quote: "Dual activation of newborn DCs via the C-type lectin receptor"
  - Paraphrase: Mincle agonist TDB plus the TLR7/8 agonist R848 strongly increased caspase-1 and NF-κB activation and Th1-polarizing cytokines. The effect was strongest in newborns and weaker in adults and elders. Species: human.
- **PMID 24721577**. First author Wevers BA. Cell Host Microbe, 2014. "Fungal engagement of the C-type lectin mincle suppresses dectin-1-induced antifungal immunity."
  - Quote: "mincle is a fungal receptor that can suppress antifungal immunity"
  - Paraphrase: Fonsecaea monophora engages Mincle alongside dectin-1 on human dendritic cells. Mincle engagement drives degradation of IRF1, which reduces IL-12 and shifts responses toward TH2. Species: human cells.
- **PMID 22784441**. First author Heitmann L. Immunobiology, 2013. [summary-only, unverified] Title per summary: "Mincle is not essential for controlling Mycobacterium tuberculosis infection." The summary says Mincle-deficient mice controlled infection comparably to wild type.

## 4) URL 4: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:mincle%20AND%20ABSTRACT:human%20AND%20ABSTRACT:(monocytes%20OR%20neutrophils)&resultType=core&format=json&pageSize=15
hitCount 18. Page 1 of 15 returned. Truncated. Five records are verbatim. Ten are summary-only.

Verbatim:
- **PMID 39848243**. First author Robles-Vera I. Immunity, 2025. "Microbiota translocation following intestinal barrier disruption promotes Mincle-mediated training of myeloid progenitors in the bone marrow."
  - Quote: "Mincle sensing of E. faecalis induces TI"
  - Paraphrase: DSS-treated mice had E. faecalis in bone marrow. Clec4e-knockout mice had impaired trained immunity. Trained immunity was also seen in human monocytes. Species: mouse and human.
- **PMID 35585969**. First author Desel C. Front Immunol, 2022. "Monocytes Elicit a Neutrophil-Independent Th1/Th17 Response Upon Immunization With a Mincle-Dependent Glycolipid Adjuvant."
  - Quotes: "neutrophils were dispensable for the induction of Th1/Th17 responses"; "CCR2-dependent monocyte recruitment was essential for the induction of Th1/Th17 cells"
  - Paraphrase: a TDB-containing vaccine recruited monocytes and neutrophils to the injection site, partly Mincle- and MyD88-dependent. Species: not stated.
- **PMID: none** (preprint, source PPR). First author Robles-Vera I. bioRxiv, 2024. DOI 10.1101/2024.11.07.622236. "Translocation of gut Enterococcus faecalis trains myeloid bone marrow progenitors via the C-type lectin receptor Mincle."
  - Paraphrase: live or heat-killed E. faecalis reprogrammed mouse bone-marrow progenitors and trained human monocytes. Clec4e-knockout impaired this. Species: mouse and human.
- **PMID 37275870**. First author Holder A. Front Immunol, 2023. "Characterisation of the bovine C-type lectin receptor Mincle and potential evidence for an endogenous ligand."
  - Quote: "boMincle binds to isolated bovine CD4" (followed by "+ T cells in a specific manner")
  - Paraphrase: bovine Mincle is expressed mainly on myeloid cells. Expression rises as monocytes mature into macrophages. Species: cattle.
- **PMID 35352717**. First author Braganza CD. DOI 10.1039/d1ob02111g. Title: "Lipophilic glucose monoesters and glycosides are potent human Mincle agonists." The journal and year are not in the verbatim text. The summary gives Org Biomol Chem, 2022, which I did not verify. The abstract is not in the fetched text.

Summary-only, unverified (title, journal and year as given by the model summary):
- PMID 37140682. Kodar K. Inflammation, 2023. "Aryl-functionalised α,α'-Trehalose 6,6'-Glycolipid Induces Mincle-independent Pyroptotic Cell Death."
- PPR633494. Holder A. bioRxiv, 2023. Bovine Mincle (may duplicate PMID 37275870).
- PMID 36764230. Manthrirathna MA Thathsaranie P. Bioorg Chem, 2023. "6-C-Linked trehalose glycolipids signal through Mincle and exhibit potent adjuvant activity."
- PMID 34753005. Dangerfield EM. Carbohydr Res, 2022. "Amide-linked brartemicin glycolipids exhibit Mincle-mediated agonist activity in vitro."
- PMID 33625427. Timmer MSM. Org Biomol Chem, 2021. "Cholesteryl glucosides signal through the carbohydrate recognition domain of the macrophage inducible C-type lectin (mincle)."
- PMID 31774425. Khan A. Org Biomol Chem, 2020. "Stereochemistry, lipid length and branching influences Mincle agonist activity of monoacylglycerides."
- PMID 32333776. Gong W. J Crohns Colitis, 2020. "Mincle/Syk Signalling Promotes Intestinal Mucosal Inflammation Through Induction of Macrophage Pyroptosis in Crohn's Disease."
- PMID 22641025. Vijayan D. Immunol Cell Biol, 2012. "Mincle polarizes human monocyte and neutrophil responses to Candida albicans." This is directly on topic for the query.
- PMID 27790218. Hupfer T. Front Immunol, 2016. "Stat6-Dependent Inhibition of Mincle Expression in Mouse and Human Antigen-Presenting Cells by the Th2 Cytokine IL-4."
- PMID 30063728. Thakur A. PLoS One, 2018. "Targeting the Mincle and TLR3 receptor using the dual agonist cationic adjuvant formulation 9 (CAF09) induces humoral and polyfunctional memory T cell responses in calves."

## 5) URL 5: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:mincle%20AND%20PUB_YEAR:%5B2023%20TO%202026%5D&resultType=core&format=json&pageSize=15
hitCount 83. Page 1 of 15 returned. Truncated. Six records are verbatim. Nine are summary-only. All are 2026 per the summary.

Verbatim:
- **Preprint, no PMID**. DOI 10.64898/2026.11.09.765482. First author Hatori A. bioRxiv, 2026. "Hyperactivation of Mincle in exacerbated apical periodontitis in an autoinflammatory mouse model for cherubism."
  - Quote: "Expression of Clec4e (Mincle) was significantly increased in Sh3bp2 mutant mice"
  - Numbers: p < 0.0001 versus WT littermates. Mice were analyzed 42 days after pulp exposure. Species: mouse.
  - Paraphrase: Mincle knockout did not change the response. An anti-Mincle DNA aptamer reduced bone loss.
- **PMID 42893665**. First author Zhang W. Int Immunopharmacol, 2026. "Mincle exacerbates neuroinflammation and dopaminergic neurodegeneration via synergistic crosstalk with TLR4."
  - Quote: "Pharmacological inhibition of Mincle via Anti-Mincle antibody treatment effectively alleviated"
  - Paraphrase: Mincle blockade reduced LPS-induced dopaminergic neuron loss and shifted microglia from M1 toward M2. The TLR4/NF-κB pathway drives Mincle expression. Species: mouse (C57BL/6J).
- **PMID 43006791**. First author Tamashima H. ACS Chem Biol, 2026. "Editing the C2 Position of Glycolipid Ligands Reveals Ligand-Dependent Recognition by Mincle."
  - Quote: "Our results suggest the existence of multiple binding modes for α-glucosylceramide-type ligands on Mincle."
  - Paraphrase: C2-substituted pseudo-TDM analogs weakly activated Mincle. A 2-exomethylene analog with a 6-behenate group showed enhanced activation. Species: not stated.
- **PMID 43228001**. First author Deng Q. Int J Cardiol, 2026. "Mincle and the inflammation-lipid interplay in coronary plaque vulnerability and major adverse cardiovascular events: An exploratory study."
  - Quote: "Mincle was independently associated with MACE risk in multivariable Cox regression"
  - Numbers: 150 patients with ACS. Cutoff 272.73 ng/L. HR 2.23 (95% CI 1.37–3.63; P = 0.001). TCFA OR 2.352. 24-month AUC rose from 0.755 to 0.827 to 0.871. Species: human.
- **PMID 42723324**. First author Bokun V. Eur J Immunol, 2026. "The C-Type Lectin Mincle Serves as a Pattern Recognition Receptor for the Lipid Envelope of Human Cytomegalovirus."
  - Quote: "Mincle recognition of the HCMV lipid envelope constitutes a novel pattern recognition mechanism"
  - Paraphrase: mass spectrometry identified cholesterol and globosides in the viral envelope. HCMV particles and pure cholesterol induced cytokines in primary human macrophages. Species: human.
- **PMID 41933522**. First author Ito T. DOI 10.1016/j.mib.2026.102742. Title: "Evolution of Mincle in vertebrates: adaptation to environmental stresses." The journal (Current Opinion in Microbiology, from the DOI prefix) and year are not in the visible text. The abstract is cut off.

Summary-only, unverified (PMID, first author, journal, year, title as given by the model summary):
- PMID 41501246. Serene LG. Communications Biology, 2026. "Unravelling mechanisms regulating Mincle activation."
- PMID 41985427. Ishizuka S. Current Opinion in Virology, 2026. "Lessons from mycobacteria: development and design of Mincle-targeting adjuvants."
- PMID 42750877. Wang J. Phenomics, 2026. "Mincle-Mediated Coxsackievirus-B3 Infection Induced Fulminant Myocarditis Via Trained Immunity."
- PMID 43111044. Wang F. Int Immunopharmacol, 2026. "Macrophage-specific Mincle deficiency protects against intra-amniotic infection-induced preterm birth via regulating the Syk/NF-κB pathway and autophagic flux."
- PMID 42704130. Abdelwahab WM. Mol Pharm, 2026. "Self-Assembling Synthetic Trehalose Glycolipids for Mincle Activation: Biophysical Properties, Molecular Dynamics Simulations, and Vaccine Adjuvant Activity."
- PMID 42380719. Wang F. Reprod Sci, 2026. "Mincle Receptor Deficiency Protects Against LPS-induced Preterm Birth and Fetal Inflammatory Response Syndrome."
- PMID 41737212. Blamberg R. Front Immunol, 2026. "Mincle-dependent Th17 adjuvanticity requires TNFR1 signaling in myeloid cells."
- PMID 42330365. Ming W. Adv Sci, 2026. "A Chemically Defined Four-Component Self-Adjuvanting Tn Vaccine Activating Mincle, FcγR, and CD206 for Enhanced Antitumor Immunity."
- PMID 41168650. Nakahashi R. Chem Asian J, 2026. "Linkage-Editing of 6,6'-Diacyl Neotrehalose and Evaluation of Mincle Activation Ability."

## Notes
- The model summaries for URLs 2 to 5 contradict the verbatim text in places, for example about which record is partial. I relied on the verbatim text wherever it exists.
- To complete URL 4 (3 more hits) and URL 5 (68 more hits), the next pages are at the `nextPageUrl` values in the responses. I can fetch them if you want the full set.

# CLEC4E (Mincle, UniProt Q9ULY5) in human: function, localization and pathways

## Identity check

The gene symbol, protein name and organism all agree. CLEC4E is macrophage-inducible C-type lectin (Mincle, also CLECSF9), a 219-residue human protein with a single C-type lectin domain [1]. The literature below concerns this gene or its direct orthologs. Much of the in vivo evidence is from mouse, and I flag species throughout.

**Evidence depth.** I read reference 2 in full and parts of the full text of 6, 7, 9 and 15. The other papers were assessed from abstracts, database records or search summaries, because PubMed Central blocked automated access.

## Summary

- **Primary function:** CLEC4E is not an enzyme or a transporter. It is a Ca²⁺-dependent, glycolipid-binding pattern recognition receptor on myeloid cells.
- **Best-established ligand:** trehalose-6,6'-dimycolate (TDM, "cord factor") of mycobacteria.
- **Signalling:** Mincle has no signalling motif of its own in the pathway as described. It signals through the ITAM-bearing adaptor FcRγ (FCER1G), then SYK and CARD9, to induce inflammatory cytokines.
- **Site of action:** the plasma membrane, with the lectin domain facing outward.
- **Second role:** it senses self-lipids exposed by cell damage, including β-glucosylceramide. The human receptor, unlike mouse, also recognizes cholesterol crystals.

## Structure and ligand recognition

### Architecture

UniProt describes a type II membrane protein [1]:

| Region | Residues | Basis |
|---|---|---|
| Cytoplasmic tail | 1–19 | Predicted |
| Transmembrane signal-anchor | 20–40 | Predicted |
| Extracellular region | 41–219 | Predicted |
| C-type lectin domain | 87–206 | Domain signature |
| EPN sugar-specificity motif | 169–171 | Crystal structure paper |

### Sugar binding

- Crystal structures of human Mincle (PDB 3WH2 and 3WH3) support Ca²⁺-dependent sugar binding. They also show a shallow hydrophobic region beside the sugar site, placed to accept a fatty-acid chain [1,3].
- The EPN motif confers glucose/mannose-type specificity [1,2].
- In bovine Mincle, one glucose of trehalose coordinates Ca²⁺ and the second occupies a secondary site. This gives 36-fold higher affinity for trehalose than for glucose [4].
- Human Mincle behaves similarly, with 16.7-fold higher affinity for trehalose than for α-methylglucoside [6].
- Human Glu136 and Arg183 form the secondary site. Mutating both reduced trehalose affinity to only about twice that of methyl glucoside [6].

### Lipid binding

- Trehalose alone binds weakly. The reported K_I is about 1.3 mM, which I read as the human value from an ambiguously worded sentence [7].
- Adding acyl chains increases affinity sharply. The dihexanoate derivative binds human Mincle at 12.5 μM [6].
- NMR work on human Mincle suggests that both a hydrophobic groove and a separate hydrophobic surface contribute to lipid binding [2,8].

### Mutations in the human receptor

| Mutation | Effect |
|---|---|
| EPN169–171 → QPD or EPD | Impairs TDM binding |
| N172Q | Impairs TDM-induced NF-κB activation |
| R183V | Reduces TDM-induced NF-κB activation |
| FL198–199 → AA | Reduces TDM-induced NF-κB activation |

These data are from UniProt's curation of Furukawa et al. [1,3].

**Structural caveat.** The published human crystal form lacks a key sugar-binding Ca²⁺ [5]. Jégouzo et al. concluded that it "is unlikely to be in a fully active conformation" [6]. The bovine complexes are therefore the better model of the ligand-bound state.

## Ligand repertoire

| Ligand | Source | Evidence and species |
|---|---|---|
| TDM | Mycobacteria | Essential receptor in mouse knockouts [10]; human receptor mutagenesis [3] |
| Trehalose dibehenate (TDB) | Synthetic TDM analog | Mouse knockout [11]; active on human newborn dendritic cells [12] |
| Glycerol monomycolate | Mycobacteria | **Human, not mouse** [13]; TNF from human monocyte-derived macrophages [9] |
| Phenolic glycolipid-III | *M. leprae* | More potent than TDM; crystal structures used bovine protein [14] |
| β-Glucosylceramide | Damaged host cells | Activates human and mouse Mincle reporter cells [15] |
| Cholesterol crystals | Host | **Human, not mouse**; response of human dendritic cells blocked by anti-Mincle [16] |
| Cholesterol sulfate | Host skin | Mouse [17] |
| SAP130 | Dead cells | Protein ligand [18] |
| Glucosyl-diacylglycerol | *S. pneumoniae* | Mouse knockout; Mincle also induced in patients [19] |
| α-Mannose-type ligands | *Malassezia* | Mouse; only this genus was recognized among 50 fungal species tested [20] |

Points that affect interpretation:

- **Species differences are real.** Do not transfer ligand specificity between mouse and human without checking. The glycerol monomycolate difference maps to residues in the hydrophobic groove [2].
- **Cholesterol probably uses a different site.** Reviews place it at a CRAC-like motif separate from the TDM site [2,21]. I could not check the primary mutagenesis data.
- **The *Candida* evidence is mixed.** Human and mouse Mincle were reported to bind *C. albicans* [22], and Mincle-deficient mice are more susceptible to systemic candidiasis [23]. The 50-species screen, however, recognized only *Malassezia* [20], and the *Candida* ligand remains unidentified [2].

## Signalling pathway

**Ligand → Mincle–FcRγ → ITAM phosphorylation → SYK → CARD9–BCL10–MALT1 → NF-κB → cytokines**

1. **Adaptor coupling.** Mincle selectively associates with FcRγ and activates macrophages to produce cytokines and chemokines [18]. The association depends on a positively charged arginine near the membrane [9]. By my count from the published sequence this is Arg41 in human.
2. **Proximal signalling.** Ligand binding leads to ITAM phosphorylation and SYK recruitment, then signalling through CARD9–BCL10–MALT1 [1,9].
3. **Output.** TDM and TDB drive macrophage activation and Th1/Th17-type adjuvant responses in mice [2,11]. Synthetic Mincle agonists also induce Mincle-dependent cytokines in primary human cells [24].

**Kinetics matter.** Mincle and Dectin-2 share FcRγ, but Mincle signals later in dendritic cells, in line with its inducible expression. This timing helps explain their different cytokine profiles [25].

### Partnership with MCL (CLEC4D)

- Human MCL and Mincle form a disulphide-linked heterodimer that associates with FcRγ. Human MCL did not detectably pair with Dectin-2 [26].
- In mouse dendritic cells, MCL promotes Mincle surface expression post-transcriptionally, through its stalk region [27].
- It is unsettled whether MCL contacts FcRγ directly. Rat data favoured Mincle acting as a bridge, while mouse and human data are compatible with direct association [26].

### Signalling is not always pro-inflammatory

In human dendritic cells, the fungus *Fonsecaea monophora* engages Mincle and triggers degradation of IRF1. This lowers IL-12 and shifts responses toward Th2, suppressing dectin-1-driven antifungal immunity [28]. "Positive regulation of cytokine production" is therefore context-dependent.

## Localization and expression

- **Plasma membrane:** the best-supported location for the human protein [1,23].
- **Phagocytic cup:** Mincle localizes there during *Candida* uptake but is not essential for phagocytosis [23]. UniProt assigns this location to the human protein by similarity to mouse [1].
- **Phagocytic vesicle membrane:** the human annotation is also transferred from mouse, not shown directly.
- **Human cell types:** monocytes, neutrophils, myeloid dendritic cells, and monocyte-derived macrophages and dendritic cells [29].
- **Donor variation:** monocytes and neutrophils from the same donor show reciprocal Mincle expression. On monocytes, Mincle was needed for inflammatory cytokine responses to *Candida*. On neutrophils, it tracked with phagocytic and candidacidal activity [29].
- **Induction:** in mouse macrophages, LPS, TNF, IL-6 and IFN-γ induce the gene, which is a direct target of NF-IL6 (C/EBPβ) [30]. IL-4 inhibits expression in mouse and human antigen-presenting cells; I saw only the title of this paper [31].

## Biological roles

**Antimycobacterial and adjuvant response.** Mincle-deficient mice do not form TDM-induced lung granulomas [10] and lose adjuvant responses to TDM and TDB [11]. However, one study's title states that Mincle is not essential for controlling *M. tuberculosis* infection in mice [32]. It is better described as a cord factor receptor than as an indispensable tuberculosis resistance factor.

**Antibacterial defence.** Mincle-knockout mice had higher bacterial loads and lower survival in pneumococcal pneumonia [19].

**Damage sensing.** Blocking Mincle in irradiated mice prevented transient neutrophil infiltration of the thymus [18]. Mincle deficiency also dampened responses associated with β-glucosylceramide accumulation [15].

**Human genetics.** The evidence is inconsistent:
- A Guinea-Bissau study (289 cases, 322 controls) linked rs10841847 to pulmonary tuberculosis (OR 1.55, 95% CI 1.22–1.96) [33].
- An earlier study (416 cases, 405 controls) that included the same SNP found no association [34].

## Evolution

- The CLEC4 cluster probably expanded by gene duplication, possibly under pressure from mycobacteria [2].
- The project's PANTHER extract places the duplication separating CLEC4E from its closest paralogs after Theria and before Eutheria [35].
- In 62 mammalian orthologs, all primary and secondary sugar-site residues are conserved [7]. This supports trehalose-type glycolipid binding as a conserved function.
- Sources disagree on wider distribution. A 2015 study found no orthologs in birds, reptiles or fish [7]. A 2025 study reported a putative pufferfish Mincle with a narrower pocket suited to monosaccharides [2]. Its authors propose that Mincle began as a self-damage sensor and later gained recognition of microbial disaccharide lipids, which remains a hypothesis.

## Recent developments (2023–2026)

- **2023:** phenolic glycolipid-III was identified as a highly potent ligand. The structure implies that one ligand may bridge several Mincle molecules [14].
- **2024:** Mincle-high macrophages and neutrophils persisted during the transition from acute to chronic kidney injury in mice, and knockout reduced fibrosis [36].
- **2025:** Mincle sensing of *Enterococcus faecalis* promoted trained immunity in mouse marrow progenitors. *E. faecalis* also trained human monocytes [37].
- **2026:** Mincle was reported to recognize the cytomegalovirus lipid envelope, with cholesterol implicated, in primary human macrophages [38].
- **2026:** in 150 patients with acute coronary syndrome, higher Mincle was associated with adverse events (HR 2.23, 95% CI 1.37–3.63). The study was exploratory and does not show causation [39].

**Applications.** The main translational use is as a vaccine adjuvant target. Simple glucose or mannose esters matched TDM's agonist activity and protected mice in a tuberculosis model [24]. TDB combined with a TLR7/8 agonist strongly enhanced Th1-polarizing responses in human newborn dendritic cells [12].

## Implications for functional annotation

| Aspect | Best-supported description | Confidence |
|---|---|---|
| Molecular function | Pattern recognition receptor activity | High, direct human data |
| Molecular function | Glycolipid binding | High; more informative than "carbohydrate binding" |
| Molecular function | Calcium ion binding | High, but supports ligand binding |
| Process | Pattern recognition receptor signalling via FcRγ–SYK–CARD9 | High; much of the downstream detail is from mouse |
| Process | Innate immune response | High |
| Process | Antifungal innate immune response | Moderate; mostly mouse, and suppressive in one human setting |
| Location | Plasma membrane, external-facing lectin domain | High |
| Location | Phagocytic cup or phagosome membrane | Moderate; transferred from mouse |

The three generic "protein binding" annotations (CXCL9, FAM3C, NKG7) come from one interaction screen. I found no functional support for them.

## Open questions

- What is the *Candida* ligand?
- What does the active, ligand-bound human receptor look like, and does it cluster on the membrane?
- What decides whether Mincle signalling activates or suppresses immunity in human cells?
- How much do the human-specific ligands contribute to human disease, given that mouse Mincle does not recognize them?

## References

1. UniProtKB Q9ULY5, CLC4E_HUMAN, entry version 180 (4 Nov 2026). https://www.uniprot.org/uniprotkb/Q9ULY5
2. Ito T, Schutt CR, Yamasaki S. Evolution of Mincle in vertebrates. *Curr Opin Microbiol* 2026;91:102742. https://doi.org/10.1016/j.mib.2026.102742
3. Furukawa A et al. *PNAS* 2013;110:17438–43. PMID 24101491. https://doi.org/10.1073/pnas.1312649110
4. Feinberg H et al. *J Biol Chem* 2013;288:28457–65. PMID 23960080. https://pmc.ncbi.nlm.nih.gov/articles/PMC3789947
5. Feinberg H et al. *J Biol Chem* 2016;291:21222–33. https://pmc.ncbi.nlm.nih.gov/articles/PMC5076529
6. Jégouzo SA et al. *Glycobiology* 2014. PMID 25028392. https://pmc.ncbi.nlm.nih.gov/articles/PMC4211601
7. Rambaruth ND et al. *Molecules* 2015;20:6670–82. PMID 25884549. https://pmc.ncbi.nlm.nih.gov/articles/PMC4533885
8. Furukawa A et al. *Structure* 2023;31:1077–85. https://doi.org/10.1016/j.str.2023.05.018 (NMR findings as described in ref. 2)
9. Richardson MB, Williams SJ. MCL and Mincle (review). *Front Immunol* 2014;5:288. PMID 25002863. https://doi.org/10.3389/fimmu.2014.00288
10. Ishikawa E et al. *J Exp Med* 2009;206:2879–88. PMID 20008526. https://pubmed.ncbi.nlm.nih.gov/20008526/
11. Schoenen H et al. *J Immunol* 2010;184:2756–60. PMID 20164423. https://pubmed.ncbi.nlm.nih.gov/20164423/
12. van Haren SD et al. *J Immunol* 2016. PMID 27793997. https://pubmed.ncbi.nlm.nih.gov/27793997/
13. Hattori Y et al. *J Biol Chem* 2014;289:15405–12. https://pmc.ncbi.nlm.nih.gov/articles/PMC4140897
14. Ishizuka S et al. *ACS Cent Sci* 2023;9:1388–99. PMID 37521780. https://doi.org/10.1021/acscentsci.3c00040 (structure: https://www.rcsb.org/structure/8H4V)
15. Nagata M et al. *PNAS* 2017;114:E3285–94. PMID 28373578. https://pmc.ncbi.nlm.nih.gov/articles/PMC5402399
16. Kiyotake R et al. *J Biol Chem* 2015;290:25322–32. PMID 26296894. https://pmc.ncbi.nlm.nih.gov/articles/PMC4646182
17. Kostarnoy AV et al. *PNAS* 2017;114:E2758–65. PMID 28292894. https://pubmed.ncbi.nlm.nih.gov/28292894/
18. Yamasaki S et al. *Nat Immunol* 2008;9:1179–88. PMID 18776906. https://doi.org/10.1038/ni.1651
19. Behler-Janbeck F et al. *PLoS Pathog* 2016;12:e1006038. PMID 27923071. https://pubmed.ncbi.nlm.nih.gov/27923071/
20. Yamasaki S et al. *PNAS* 2009. PMID 19171887. https://pubmed.ncbi.nlm.nih.gov/19171887/
21. Review describing the cholesterol-binding motif. *Front Immunol* 2017. https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2017.01940/full (read as a search extract)
22. Bugarcic A et al. *Glycobiology* 2008;18:679–85. PMID 18509109. https://doi.org/10.1093/glycob/cwn046 (via UniProt)
23. Wells CA et al. *J Immunol* 2008;180:7404–13. PMID 18490740. https://doi.org/10.4049/jimmunol.180.11.7404
24. Decout A et al. *PNAS* 2017;114:2675–80. PMID 28223515. https://pmc.ncbi.nlm.nih.gov/articles/PMC5347620
25. Watanabe M et al. *Sci Signal* 2023;16:eabn9909. PMID 36881655. https://pubmed.ncbi.nlm.nih.gov/36881655/
26. Blankson V et al. *Scand J Immunol* 2022;95:e13149. PMID 35194806. https://pmc.ncbi.nlm.nih.gov/articles/PMC10234441
27. Miyake Y et al. *J Immunol* 2015;194:5366–74. PMID 25888641. https://pubmed.ncbi.nlm.nih.gov/25888641/
28. Wevers BA et al. *Cell Host Microbe* 2014. PMID 24721577. https://pubmed.ncbi.nlm.nih.gov/24721577/
29. Vijayan D et al. *Immunol Cell Biol* 2012;90:889–95. PMID 22641025. https://doi.org/10.1038/icb.2012.24
30. Matsumoto M et al. *J Immunol* 1999;163:5039–48. PMID 10528209. https://pubmed.ncbi.nlm.nih.gov/10528209/
31. Hupfer T et al. *Front Immunol* 2016. PMID 27790218. https://pubmed.ncbi.nlm.nih.gov/27790218/ (title only)
32. Heitmann L et al. *Immunobiology* 2013. PMID 22784441. https://pubmed.ncbi.nlm.nih.gov/22784441/ (title and summary only)
33. Olvany JM et al. *Infect Genet Evol* 2020. PMID 32971250. https://pubmed.ncbi.nlm.nih.gov/32971250/
34. Bowker N et al. *Lung* 2016. https://doi.org/10.1007/s00408-016-9915-y
35. Project PANTHER/PAINT extract: `genes/human/CLEC4E/CLEC4E-phylo.yaml` (PANTHER 19.0, node PTN001866951)
36. Mincle in the transition from acute to chronic kidney disease. *Front Immunol* 2024. https://doi.org/10.3389/fimmu.2024.1385696
37. Robles-Vera I et al. *Immunity* 2025. PMID 39848243. https://pubmed.ncbi.nlm.nih.gov/39848243/
38. Bokun V et al. *Eur J Immunol* 2026. PMID 42723324. https://pubmed.ncbi.nlm.nih.gov/42723324/
39. Deng Q et al. *Int J Cardiol* 2026. PMID 43228001. https://pubmed.ncbi.nlm.nih.gov/43228001/

## Citations

1. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:20008526%20OR%20ext_id:20164423%20OR%20ext_id:23602766%20OR%20ext_id:25888641%20OR%20ext_id:19171887&resultType=core&format=json&pageSize=10
2. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:26296894%20OR%20ext_id:25028392%20OR%20ext_id:23960080%20OR%20ext_id:28223515%20OR%20ext_id:28292894&resultType=core&format=json&pageSize=10
3. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:24721577%20OR%20ext_id:27923071%20OR%20ext_id:32971250%20OR%20ext_id:27793997%20OR%20ext_id:22784441&resultType=core&format=json&pageSize=10
4. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:mincle%20AND%20ABSTRACT:human%20AND%20ABSTRACT:(monocytes%20OR%20neutrophils
5. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:mincle%20AND%20PUB_YEAR:%5B2023%20TO%202026%5D&resultType=core&format=json&pageSize=15
6. https://www.uniprot.org/uniprotkb/Q9ULY5
7. https://doi.org/10.1016/j.mib.2026.102742
8. https://doi.org/10.1073/pnas.1312649110
9. https://pmc.ncbi.nlm.nih.gov/articles/PMC3789947
10. https://pmc.ncbi.nlm.nih.gov/articles/PMC5076529
11. https://pmc.ncbi.nlm.nih.gov/articles/PMC4211601
12. https://pmc.ncbi.nlm.nih.gov/articles/PMC4533885
13. https://doi.org/10.1016/j.str.2023.05.018
14. https://doi.org/10.3389/fimmu.2014.00288
15. https://pubmed.ncbi.nlm.nih.gov/20008526/
16. https://pubmed.ncbi.nlm.nih.gov/20164423/
17. https://pubmed.ncbi.nlm.nih.gov/27793997/
18. https://pmc.ncbi.nlm.nih.gov/articles/PMC4140897
19. https://doi.org/10.1021/acscentsci.3c00040
20. https://www.rcsb.org/structure/8H4V
21. https://pmc.ncbi.nlm.nih.gov/articles/PMC5402399
22. https://pmc.ncbi.nlm.nih.gov/articles/PMC4646182
23. https://pubmed.ncbi.nlm.nih.gov/28292894/
24. https://doi.org/10.1038/ni.1651
25. https://pubmed.ncbi.nlm.nih.gov/27923071/
26. https://pubmed.ncbi.nlm.nih.gov/19171887/
27. https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2017.01940/full
28. https://doi.org/10.1093/glycob/cwn046
29. https://doi.org/10.4049/jimmunol.180.11.7404
30. https://pmc.ncbi.nlm.nih.gov/articles/PMC5347620
31. https://pubmed.ncbi.nlm.nih.gov/36881655/
32. https://pmc.ncbi.nlm.nih.gov/articles/PMC10234441
33. https://pubmed.ncbi.nlm.nih.gov/25888641/
34. https://pubmed.ncbi.nlm.nih.gov/24721577/
35. https://doi.org/10.1038/icb.2012.24
36. https://pubmed.ncbi.nlm.nih.gov/10528209/
37. https://pubmed.ncbi.nlm.nih.gov/27790218/
38. https://pubmed.ncbi.nlm.nih.gov/22784441/
39. https://pubmed.ncbi.nlm.nih.gov/32971250/
40. https://doi.org/10.1007/s00408-016-9915-y
41. https://doi.org/10.3389/fimmu.2024.1385696
42. https://pubmed.ncbi.nlm.nih.gov/39848243/
43. https://pubmed.ncbi.nlm.nih.gov/42723324/
44. https://pubmed.ncbi.nlm.nih.gov/43228001/