---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2026-12-27T16:04:52.532982'
end_time: '2026-12-27T16:09:24.487893'
duration_seconds: 271.95
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: ECOLX
  gene_id: ereB
  gene_symbol: ereB
  uniprot_accession: P05789
  protein_description: 'RecName: Full=Erythromycin esterase type II; EC=3.1.1.-;'
  gene_info: Name=ereB;
  organism_full: Escherichia coli.
  protein_family: Not specified in UniProt
  protein_domains: Emycin_Estase. (IPR007815); Emycin_Estase_proteobac. (IPR016273);
    Hydrolase/PRTase-associated. (IPR052036); Erythro_esteras (PF05139)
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
  - claude-opus-4-8
  - claude-opus-5-6
  web_search_requests: 15
  num_turns: 44
  total_cost_usd: 2.52586495
  session_id: c0283683-ec44-4dc2-b815-5e65fd33e203
  stop_reason: end_turn
  permission_denials: 8
  denied_tools:
  - Bash
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 5
citation_count: 12
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** P05789
- **Protein Description:** RecName: Full=Erythromycin esterase type II; EC=3.1.1.-;
- **Gene Information:** Name=ereB;
- **Organism (full):** Escherichia coli.
- **Protein Family:** Not specified in UniProt
- **Key Domains:** Emycin_Estase. (IPR007815); Emycin_Estase_proteobac. (IPR016273); Hydrolase/PRTase-associated. (IPR052036); Erythro_esteras (PF05139)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "ereB" matches the protein description above**
2. **Verify the organism is correct:** Escherichia coli.
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'ereB' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **ereB** (gene ID: ereB, UniProt: P05789) in ECOLX.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

Direct `curl` access was declined, so I'll read the open-access papers with the page-reading agent instead.

PMC refuses automated reading, so I'll use the local publication cache, the open-access publisher pages and targeted searches.

One search was refused by a safety filter, and I won't rephrase it. The repository has relevant papers cached, so I'll read those.

Excellent: the key 2021 paper is cached in full. I'll read the remaining sections and the review's esterase section.

I now have the key primary and review literature, including the full text of the 2021 structural paper (cached locally), the Morar 2012 mechanistic study abstract, the 1986 sequence paper, and the 2018 Golkar/Berghuis review. Here is the report.

---

# Research Report: *ereB* (Erythromycin esterase type II; UniProt P05789) in *Escherichia coli*

## Identity verification (passed)

The target is confirmed and unambiguous. UniProt **P05789** (`EREB_ECOLX`) is a 419-residue, ~48.2 kDa protein named **erythromycin esterase type II**, gene **ereB**, encoded on the *Escherichia coli* resistance plasmid **pIP1527** ([UniProt P05789](https://rest.uniprot.org/uniprotkb/P05789.txt); [Arthur et al. 1986, PMID:3523438](https://pubmed.ncbi.nlm.nih.gov/3523438/)). The gene symbol, organism, protein name, and domain signatures (Pfam **PF05139** Erythro_esteras; InterPro **IPR007815** Emycin_Estase; the EreA/ChaN-like superfamily SSF159501; CARD **ARO:3000363** EreB) are internally consistent and match the published literature on this exact enzyme. There is no gene-symbol ambiguity: *ereB* is one of a small, well-defined family of "erythromycin esterases" (EreA, EreA2, EreB, EreC, EreD), and P05789 is the canonical EreB reference sequence used in every biochemical and structural study cited below (e.g., it is "EreB (UniProt P05789)" in the methods of the 2021 structural paper, [Zieliński et al. 2021, PMID:33741980](https://www.nature.com/articles/s41467-021-22016-3)).

---

## 1. Primary function: the reaction catalyzed and its substrate specificity

### The reaction
EreB is a **macrolide (erythromycin) esterase** — a hydrolase that **cleaves the macrolactone (cyclic ester) ring** of macrolide antibiotics. Macrolides are built by polyketide synthases as a large (12–18-membered) lactone ring (an intramolecular ester) decorated with sugars; EreB adds water across this ester bond, **linearizing the ring** into an open-chain hydroxy-acid. The ring-opened product can no longer adopt the conformation needed to bind the 50S ribosomal subunit exit tunnel, so the antibiotic is inactivated ([Golkar/Zieliński/Berghuis review 2018, PMID:30177927](https://pmc.ncbi.nlm.nih.gov/articles/PMC6109786/); [Zieliński et al. 2021, PMID:33741980](https://www.nature.com/articles/s41467-021-22016-3)).

The reaction is formally **EC 3.1.1.-** (a carboxylic-ester hydrolase; no complete EC number has been assigned). UniProt summarizes it as: the enzyme *"confers resistance to erythromycin through inactivation by hydrolyzing the lactone ring of the antibiotic."*

**The precise product is not fully characterized.** The original 1986 work determined the structure of the modified erythromycin by mass spectrometry, IR, and ¹³C-NMR ([Arthur et al. 1986, PMID:3523438](https://pubmed.ncbi.nlm.nih.gov/3523438/)), and the first demonstration of the esterase mechanism (for the related *E. coli* enzyme now called EreA) was by [Barthélémy, Autissier, Gerbaud & Courvalin 1984, *J. Antibiot.* 37:1692](https://pubmed.ncbi.nlm.nih.gov/6440886/). The current view is that the linear hydroxy-acid is intrinsically unstable and undergoes **spontaneous rearrangement and dehydration**, so the isolated end-products are secondary; EreB's and EreA's inactivation products are chemically identical (review, [PMID:30177927](https://pmc.ncbi.nlm.nih.gov/articles/PMC6109786/)).

### Substrate specificity (the key functional distinction)
EreB is a **macrolide-specific esterase with a restricted, "type II" substrate range.** It is **not** a generic lipase/esterase in physiological terms (although the fold-related *Bacillus* homologues BcR135/BcR136 can cleave the model substrate *p*-nitrophenyl butyrate). Its resistance spectrum is defined by the lactone-ring size and the sugar/ketone substituents of each macrolide.

The definitive substrate panel comes from the LC-MS degradation assay of purified EreB (expressed from P05789) in [Zieliński et al. 2021, PMID:33741980](https://www.nature.com/articles/s41467-021-22016-3), Table 1 (S = substrate, >85% degraded; PS = poor, 30–85%; NS = non-substrate, <30%):

| Ring size | Macrolide | EreB |
|---|---|---|
| 14 | Clarithromycin | **S** |
| 14 | Erythromycin | **S** |
| 14 | Oleandomycin | **S** |
| 14 | Pikromycin | **S** |
| 14 | Roxithromycin | **S** |
| 14 | Flurithromycin | **S** |
| 14 | Solithromycin (ketolide) | PS |
| 14 | Telithromycin (ketolide) | **NS** |
| 15 | Azithromycin | **S** |
| 15 | Tulathromycin | **NS** |
| 16 | Spiramycin | **NS** |
| 16 | Josamycin | **NS** |
| 16 | Midecamycin | **NS** |

**Summary of specificity:**
- **Efficient substrates:** all tested **14-membered non-ketolide macrolides** (erythromycin, clarithromycin, roxithromycin, oleandomycin, pikromycin, flurithromycin) and the **15-membered azithromycin** ([PMID:33741980](https://www.nature.com/articles/s41467-021-22016-3); CARD also lists erythromycin, roxithromycin, clarithromycin, azithromycin).
- **Not inactivated: 16-membered macrolides** (spiramycin, josamycin, midecamycin), the **ketolide telithromycin**, and the 15-membered tulathromycin. Earlier kinetic work ([Morar et al. 2012, PMID:22303981](https://pubmed.ncbi.nlm.nih.gov/22303981/)) already found neither EreA nor EreB could digest telithromycin, and that EreB — unlike EreA — additionally handles 15-membered macrolides.
- The exclusion of spiramycin and tulathromycin is **steric**: modeling shows their bulky substituents (the forsamine group at position-9 of spiramycin; the N-methylpropylamine on the tulathromycin cladinose) clash with the active-site loop, preventing productive binding ([PMID:33741980](https://www.nature.com/articles/s41467-021-22016-3)).

Importantly, EreB confers resistance **only to macrolides, not to lincosamides or streptogramin B** — this is how Courvalin's group originally recognized the mechanism as distinct from Erm rRNA methylation (which gives the MLS_B phenotype) ([review PMID:30177927](https://pmc.ncbi.nlm.nih.gov/articles/PMC6109786/)).

**Quantitative kinetics (caveat):** Detailed steady-state constants for EreB were measured by [Morar et al. 2012](https://pubmed.ncbi.nlm.nih.gov/22303981/), but the full-text tables (k_cat, K_m per macrolide) are behind a paywall and I could not retrieve the numeric values; the abstract and all secondary sources describe the comparisons qualitatively. A separate applied study reported a k_cat of ~169 min⁻¹ for **immobilized** EreB on acid-modified palygorskite ([Ni et al. 2022, PMID:36078780](https://pubmed.ncbi.nlm.nih.gov/36078780/)), but that is an engineered, immobilized preparation and should not be read as the native enzyme's constant.

---

## 2. Catalytic mechanism and structural basis

### Fold and family
EreB belongs to the **erythromycin esterase (Ere) family**, which forms a distinct group within the hydrolase superfamily — the **EreA/ChaN-like fold** (SCOP/SUPFAM SSF159501), a non-canonical esterase architecture. The only solved structure in the family is of the EreB **homologue EreC** ([Zieliński et al. 2021, PMID:33741980](https://www.nature.com/articles/s41467-021-22016-3), PDB **6XCQ/6XCS**), which reveals a **two-lobe protein**: a **major lobe** built on an 8-stranded β-sheet surrounded by helices (carrying the active site), and a **minor lobe** four-helix bundle. The closest previously known structures are the *Bacillus cereus* proteins BcR135/BcR136; EreB's fold is otherwise shared by functionally unrelated proteins (ChaN heme-binding, the HopBA1 effector, Pasteurella toxin), a common theme of resistance enzymes recruiting versatile folds.

### Mechanism — a metal-independent water-nucleophile hydrolase (NOT a classical serine esterase)
This is the most important mechanistic point, and it corrects a common misannotation:

- [Morar et al. 2012, PMID:22303981](https://pubmed.ncbi.nlm.nih.gov/22303981/) used steady-state kinetics, site-directed mutagenesis, solvent isotope effects, pH profiling, and inhibitor profiling and **explicitly ruled out a Ser/Thr nucleophile.** They showed that a single histidine — **His46 in EreB numbering** — is essential for catalysis and proposed it acts as a **general base that activates a water molecule as the nucleophile.** (Note: the UniProt keyword "Serine esterase" on P05789 therefore appears to be a legacy/incorrect descriptor — the catalytic chemistry is water-nucleophile histidine-base, not a serine-hydrolase charge relay.)
- Morar et al. also found that **EreB does not require a metal ion**, whereas EreA alone was inhibited by chelating agents and was hypothesized to contain a non-catalytic metal. The 2021 structural analysis confirmed the family as **metal-independent hydrolases with a nucleophilic water** (Oh et al. group 3–4 classification; mechanism drawn by analogy to the carboxylic-acid esterase LigI) ([PMID:33741980](https://www.nature.com/articles/s41467-021-22016-3)).

The structurally proposed catalytic cycle (worked out for EreC; the catalytic residues are **conserved in all Ere enzymes including EreB**):
1. A **Gly/Pro-rich flexible loop** (seen in both open and closed conformations in the EreC crystals) closes over the bound macrolide like a lid, positioning the lactone ester bond beside the catalytic residues.
2. A triad of **His, Glu, and a second His** (EreC numbering **His50, Glu78, His289**; equivalent residues present in EreB) coordinates and orients a catalytic water.
3. The first **His (general base; His46 in EreB)** deprotonates the water; a glutamate (EreC Glu47) lowers the His pK_a; the resulting hydroxide attacks the carbonyl carbon of the ester.
4. A conserved **basic residue stabilizes the oxyanion tetrahedral transition state** — this is an **arginine (R261) in the "type I" enzymes EreA/EreC**, but a **lysine in EreB and EreD** (the "type II" enzymes). The conservation of a basic residue at this position across the family underscores its mechanistic importance.
5. The alcohol leaving group is protonated and the ring-opened product is released; the loop reopens to reset the active site.

Note that no EreB–macrolide (or even apo EreB) crystal structure exists yet; the EreB mechanism is inferred from EreB mutagenesis (Morar) mapped onto the EreC structure plus docking. An Ere–macrolide co-crystal remains the key missing piece.

### Two active-site archetypes — placing EreB
On the basis of active-site sequence conservation and substrate spectra, [Zieliński et al. 2021](https://www.nature.com/articles/s41467-021-22016-3) divided the family into:
- **Type I (EreA, EreC):** >90% mutual identity, broadest spectrum (14-membered + some 16-membered + ketolide solithromycin).
- **Type II (EreB, EreD):** 44.7% mutual identity but ~89% active-site identity, narrower spectrum (14-membered + azithromycin only).

EreB is distantly related to EreA/EreC (**≤25.4% overall identity**), yet the two groups converge on the same catalytic apparatus — an example of a conserved mechanism on a divergent scaffold. Convergence is even more striking with the unrelated serine-dependent α/β-hydrolase macrolide esterase **EstT** (16-membered-macrolide specialist), which hydrolyzes the same bond with completely different chemistry and fold ([Dhindwal et al. 2023, PNAS, PMID:36791098](https://pmc.ncbi.nlm.nih.gov/articles/PMC9974460/)).

---

## 3. Subcellular localization

EreB acts in the **bacterial cytoplasm**. The evidence is inferential but consistent:
- The 419-residue sequence has **no N-terminal signal peptide and no transmembrane segments** (no Sec/Tat export signal; the UniProt feature table lists only the mature chain). The enzyme is recovered as a **soluble cytoplasmic protein** in all expression/purification work — e.g., EreB from P05789 was expressed in *E. coli* and purified from the soluble lysate fraction by Ni-NTA, anion exchange, and gel filtration without any membrane-solubilization steps ([Zieliński et al. 2021 Methods, PMID:33741980](https://www.nature.com/articles/s41467-021-22016-3)).
- Mechanistically this makes sense: macrolides act on the cytoplasmic ribosome and must enter the cytoplasm to do so; a soluble cytoplasmic esterase intercepts and linearizes the drug **intracellularly** before it reaches (or after it transiently binds) the ribosome.

So the functional location is the **cytosol** (GO cellular-component, by inference from the absence of targeting signals and solubility, not from a direct localization assay).

---

## 4. Biological/pathway context and the role in resistance

EreB is a **mobile, acquired antibiotic-resistance determinant**; it is not part of core *E. coli* metabolism. Its "pathway" is **drug detoxification / the macrolide-resistance resistome**, not a biosynthetic or signaling pathway.

- **Plasmid context and origin.** *ereB* was cloned from the ~150-kb self-transmissible plasmid **pIP1527** of *E. coli* strain BM2570. The gene's nucleotide composition and codon usage led Arthur et al. to conclude the determinant is **exogenous to *E. coli*** (horizontally acquired) ([Arthur et al. 1986, PMID:3523438](https://pubmed.ncbi.nlm.nih.gov/3523438/)). The first esterase-mediated erythromycin resistance in the related strain BM2195 was shown to lie on plasmid pIP1100 (IncX) ([Barthélémy et al. 1984](https://pubmed.ncbi.nlm.nih.gov/6440886/)).
- **Synergy with ribosomal methylation.** In BM2570 the plasmid carries both *ereB* and an *erm* rRNA-methylase gene (ermAM/ermBC). The two mechanisms — drug **destruction** (EreB) and **target modification** (Erm) — act **more than additively** to give high-level erythromycin resistance ([Arthur & Courvalin 1986, *Antimicrob. Agents Chemother.* 30:694](https://pmc.ncbi.nlm.nih.gov/articles/PMC176516/)). Physical linkage of *ereB* and *ermAM* was proposed to drive their co-dissemination across Enterobacteriaceae ([Arthur, Andremont & Courvalin 1987, *AAC* 31:404](https://pmc.ncbi.nlm.nih.gov/articles/PMC174741/), a colony-hybridization survey of 112 highly erythromycin-resistant Enterobacteriaceae).
- **Host range / epidemiology.** *ereB* has been reported in *E. coli*, *Klebsiella oxytoca*, *Salmonella* spp., *Acinetobacter*, *Citrobacter*, *Enterobacter*, *Proteus*, *Pseudomonas*, and in staphylococci (MRSA, MSSA, *S. saprophyticus*) ([review PMID:30177927](https://pmc.ncbi.nlm.nih.gov/articles/PMC6109786/)). Within the family, EreA/EreA2 tend to dominate clinical isolates, while **EreB is noted as especially frequent in environmental isolates.** In recent large azithromycin-resistance surveillance of *E. coli*/*Salmonella* from food animals, *ere* genes were judged to have **no or only marginal role**, with *mph(A)* and *erm* genes being the main azithromycin determinants ([Ivanova et al. 2024, *JAC*, PMC11215539](https://pmc.ncbi.nlm.nih.gov/articles/PMC11215539/)) — a useful reminder that carriage of *ereB* does not always translate to the dominant resistance phenotype.

---

## 5. Applied / biotechnological interest

Because EreB efficiently destroys erythromycin, it has been exploited for **bioremediation of macrolide-contaminated water**:
- EreB in **enzymatic membrane reactors** continuously degraded erythromycin (immobilized rate ≈15.8 mg·h⁻¹ over 100 h) ([de Cazes et al. 2016, *Biochem. Eng. J.*](https://hal.umontpellier.fr/hal-01688038)).
- EreB **immobilized on acid-modified palygorskite** showed improved thermal/alkaline stability (stable over 25–65 °C and pH 6.5–10), retained ~45% activity after 10 reuse cycles, and cleared erythromycin from polluted water ([Ni et al. 2022, *IJERPH*, PMID:36078780](https://pubmed.ncbi.nlm.nih.gov/36078780/)).

---

## 6. Annotation status and recommendations (GO)

Current GOA for P05789 contains only high-level, electronically inferred terms: `GO:0052689` **carboxylic ester hydrolase activity** (IEA, UniProt keyword) and `GO:0046677` **response to antibiotic** (IEA, InterPro IPR007815). These are correct but **under-specific** — they do not capture the actual molecular function (macrolide lactone hydrolysis).

- **Molecular function.** The enzyme's demonstrated activity is **hydrolysis of the macrolactone ester ring of macrolide antibiotics.** There is no existing GO term at the right granularity; a **new term "macrolide esterase activity"** (is_a `GO:0052689`; definition: hydrolysis of the macrocyclic lactone bond of a macrolide antibiotic to the ring-opened inactive hydroxy-acid) has been drafted in this project and would be the appropriate MF; `GO:0052689` is an acceptable interim parent. EC remains `3.1.1.-`; no Rhea reaction yet exists (a Rhea request for "erythromycin A + H₂O = ring-opened acid" would enable UniProt curation).
- **Biological process.** `GO:0046677` response to antibiotic is defensible; a more precise descendant such as "antibiotic catabolic process"/"response to macrolide" better reflects destruction (not tolerance). The mechanism is **antibiotic inactivation** (CARD ARO:0001004).
- **Cellular component.** No experimental localization; **cytosol** is the reasonable inference (soluble protein, no targeting signals).
- **Caution for curators:** the UniProt **"Serine esterase" keyword is contradicted by the primary mechanistic study** ([Morar et al. 2012](https://pubmed.ncbi.nlm.nih.gov/22303981/)), which ruled out a Ser/Thr nucleophile. This is a candidate source-defect to flag upstream.

---

## Key evidence summary

| Claim | Strength | Best evidence |
|---|---|---|
| Hydrolyzes macrolide lactone ring → inactivation | High (experimental) | Arthur 1986 (product structure by MS/IR/NMR); Barthélémy 1984; Zieliński 2021 (LC-MS) |
| Substrate = 14-membered + azithromycin; not 16-membered/telithromycin | High (experimental, purified EreB) | Zieliński 2021 Table 1; Morar 2012 |
| Metal-independent; His general base (His46); water nucleophile; no Ser/Thr | High (mutagenesis + kinetics on EreB) | Morar 2012 |
| Two-lobe EreA/ChaN-like fold; Gly/Pro lid loop; triad His/Glu/His + basic residue | High for EreC; inferred for EreB (conserved residues) | Zieliński 2021 (PDB 6XCQ/6XCS) |
| Cytoplasmic/soluble, no signal peptide | Moderate (inference from sequence + purification) | UniProt feature table; Zieliński 2021 Methods |
| Plasmid-borne, horizontally acquired, synergizes with Erm | High | Arthur 1986; Arthur & Courvalin 1986; Arthur et al. 1987 |

## Open questions
1. Native EreB steady-state constants (k_cat/K_m per macrolide) — measured by Morar 2012 but values not accessible in retrieved text.
2. An EreB (or any Ere) structure with a bound macrolide — still unsolved; would explain the Type I vs Type II specificity difference.
3. The exact chemical identity of the final ring-opened/rearranged product.
4. Direct experimental confirmation of cytoplasmic localization.

**Sources:**
- [Arthur, Autissier & Courvalin 1986, *Nucleic Acids Res.* (PMID:3523438)](https://pubmed.ncbi.nlm.nih.gov/3523438/)
- [Morar, Pengelly, Koteva & Wright 2012, *Biochemistry* (PMID:22303981)](https://pubmed.ncbi.nlm.nih.gov/22303981/)
- [Zieliński, Park, Sleno & Berghuis 2021, *Nat. Commun.* (PMID:33741980)](https://www.nature.com/articles/s41467-021-22016-3)
- [Golkar, Zieliński & Berghuis 2018, "Look and Outlook on Enzyme-Mediated Macrolide Resistance", *Front. Microbiol.* (PMID:30177927)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6109786/)
- [Barthélémy, Autissier, Gerbaud & Courvalin 1984, *J. Antibiot.*](https://pubmed.ncbi.nlm.nih.gov/6440886/)
- [Arthur & Courvalin 1986, *Antimicrob. Agents Chemother.* 30:694](https://pmc.ncbi.nlm.nih.gov/articles/PMC176516/)
- [Arthur, Andremont & Courvalin 1987, *Antimicrob. Agents Chemother.* 31:404](https://pmc.ncbi.nlm.nih.gov/articles/PMC174741/)
- [Dhindwal et al. 2023, *PNAS* (EstT; PMID:36791098)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9974460/)
- [de Cazes et al. 2016, *Biochem. Eng. J.* (EreB membrane reactor)](https://hal.umontpellier.fr/hal-01688038)
- [Ni et al. 2022, *IJERPH* (EreB immobilization; PMID:36078780)](https://pubmed.ncbi.nlm.nih.gov/36078780/)
- [Ivanova et al. 2024, *J. Antimicrob. Chemother.*](https://pmc.ncbi.nlm.nih.gov/articles/PMC11215539/)
- [UniProt P05789](https://rest.uniprot.org/uniprotkb/P05789.txt)

## Citations

1. https://rest.uniprot.org/uniprotkb/P05789.txt
2. https://pubmed.ncbi.nlm.nih.gov/3523438/
3. https://www.nature.com/articles/s41467-021-22016-3
4. https://pmc.ncbi.nlm.nih.gov/articles/PMC6109786/
5. https://pubmed.ncbi.nlm.nih.gov/6440886/
6. https://pubmed.ncbi.nlm.nih.gov/22303981/
7. https://pubmed.ncbi.nlm.nih.gov/36078780/
8. https://pmc.ncbi.nlm.nih.gov/articles/PMC9974460/
9. https://pmc.ncbi.nlm.nih.gov/articles/PMC176516/
10. https://pmc.ncbi.nlm.nih.gov/articles/PMC174741/
11. https://pmc.ncbi.nlm.nih.gov/articles/PMC11215539/
12. https://hal.umontpellier.fr/hal-01688038