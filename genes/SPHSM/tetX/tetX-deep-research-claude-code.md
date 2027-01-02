---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2026-12-27T15:56:14.201550'
end_time: '2026-12-27T16:01:42.601067'
duration_seconds: 328.4
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: SPHSM
  gene_id: tetX
  gene_symbol: tet(X)
  uniprot_accession: Q06DK7
  protein_description: 'RecName: Full=Flavin-dependent monooxygenase {ECO:0000255|HAMAP-Rule:MF_00845};
    AltName: Full=TetX monooxygenase {ECO:0000255|HAMAP-Rule:MF_00845}; Short=TetX
    {ECO:0000255|HAMAP-Rule:MF_00845}; EC=1.14.13.231 {ECO:0000255|HAMAP-Rule:MF_00845,
    ECO:0000305|PubMed:26038239}; AltName: Full=Tetracycline resistance protein {ECO:0000303|PubMed:19187139};'
  gene_info: Name=tet(X) {ECO:0000303|PubMed:19187139};
  organism_full: Sphingobacterium sp. (strain PM2-P1-29).
  protein_family: Belongs to the aromatic-ring hydroxylase family. TetX
  protein_domains: FAD-bd. (IPR002938); FAD/NAD-bd_sf. (IPR036188); TetX_monooxygenase.
    (IPR043683); FAD_binding_3 (PF01494)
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
  web_search_requests: 14
  num_turns: 39
  total_cost_usd: 2.0091246299999996
  session_id: 595cedbf-ec3a-4a20-bde0-5d90a1422ed6
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 3
citation_count: 13
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q06DK7
- **Protein Description:** RecName: Full=Flavin-dependent monooxygenase {ECO:0000255|HAMAP-Rule:MF_00845}; AltName: Full=TetX monooxygenase {ECO:0000255|HAMAP-Rule:MF_00845}; Short=TetX {ECO:0000255|HAMAP-Rule:MF_00845}; EC=1.14.13.231 {ECO:0000255|HAMAP-Rule:MF_00845, ECO:0000305|PubMed:26038239}; AltName: Full=Tetracycline resistance protein {ECO:0000303|PubMed:19187139};
- **Gene Information:** Name=tet(X) {ECO:0000303|PubMed:19187139};
- **Organism (full):** Sphingobacterium sp. (strain PM2-P1-29).
- **Protein Family:** Belongs to the aromatic-ring hydroxylase family. TetX
- **Key Domains:** FAD-bd. (IPR002938); FAD/NAD-bd_sf. (IPR036188); TetX_monooxygenase. (IPR043683); FAD_binding_3 (PF01494)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "tet(X)" matches the protein description above**
2. **Verify the organism is correct:** Sphingobacterium sp. (strain PM2-P1-29).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'tet(X)' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **tet(X)** (gene ID: tetX, UniProt: Q06DK7) in SPHSM.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

Publisher and PMC pages have mostly been blocked, so I'm trying the JBC kinetics paper and a few open copies before I write the report.

Those PDFs opened, so I'm reading the two key ones directly.

I have enough primary and review material to write the report. Here it is.

# Research Report: tet(X) / TetX flavin-dependent monooxygenase (UniProt Q06DK7, *Sphingobacterium* sp. PM2-P1-29)

## Identity verification

The target is correctly identified and the literature is directly relevant. UniProt **Q06DK7** (TETX_SPHSM) is the *tet(X)* gene product of *Sphingobacterium* sp. strain PM2-P1-29, a 388-residue **flavin-dependent monooxygenase** (EC 1.14.13.231), FAD-binding/aromatic-ring-hydroxylase family, TetX subfamily — exactly as stated in the task header. This is the prototypical **TetX tetracycline-inactivating enzyme ("tetracycline destructase")**, not the unrelated tetanus-toxin "TeTx" fragment or the DNA-demethylase "TET" proteins that share letter strings. The two primary papers on this exact strain/protein (Ghosh et al. 2009, PMID 19187139; Ghosh et al. 2015, PMID 26038239) are cached in this repository, and the mechanistic/structural literature on TetX and its close orthologs (TetX2 from *Bacteroides*, and the clinical Tet(X3)/Tet(X4) variants) applies directly because these are orthologs of the same enzyme.

A note on nomenclature: the "original" TetX studied biochemically and structurally (Yang 2004; Volkers 2011/2013) was cloned from *Bacteroides* transposons and is a very close ortholog of Q06DK7 (the *Sphingobacterium* and *Bacteroides* genes are ~99% identical at the protein level in the "TetX/TetX2" group). I therefore draw on that work for mechanism and structure while flagging where the enzyme studied is an ortholog rather than Q06DK7 itself.

---

## 1. Primary molecular function: what reaction is catalyzed

**TetX is a monomeric, FAD-dependent monooxygenase (a class A flavoprotein monooxygenase) that regioselectively hydroxylates tetracycline antibiotics at carbon 11a, using NADPH and molecular O₂, thereby inactivating the drug.**

The core reaction (UniProt/Rhea RHEA:50004; EC 1.14.13.231):

> tetracycline + NADPH + O₂ + H⁺ → 11a-hydroxytetracycline + NADP⁺ + H₂O

Key evidence:

- **Enzyme identity and cofactor.** Recombinant TetX was purified as a stoichiometric 1:1 complex with **FAD**, and activity requires **O₂ and NADPH**, establishing it as a flavin-dependent monooxygenase (Yang, Moore, Koteva, Bareich, Hughes & Wright, *J Biol Chem* 2004, 279:52346–52352; PMID 15452119). The UniProt record for Q06DK7 records the FAD cofactor, NADPH binding (residue 54), FAD-binding residues (61, 117, 311), monomeric state, and a two-domain architecture (N-terminal FAD-binding Rossmann fold + C-terminal substrate-binding domain) (UniProt Q06DK7, HAMAP-Rule MF_00845).
- **Site of modification.** Mass-spectral and NMR analysis of the products showed **initial monohydroxylation at position 11a**, followed by non-enzymatic intramolecular rearrangement/decomposition (Yang 2004, PMID 15452119). This C11a position is the center of the tetracycline chromophore that **chelates Mg²⁺**; hydroxylation there is the chemical basis of inactivation (see §3).
- **Historical foundation.** The *Bacteroides* tetX gene was first described as conferring tetracycline resistance only in **aerobically grown** *E. coli*, and was predicted to encode an **NADP-requiring oxidoreductase** — the first clue to its oxygen-dependent, enzymatic (rather than efflux/ribosomal) mechanism (Speer, Bedzyk & Salyers, *J Bacteriol* 1991, 173:176–183). The oxygen requirement explains why *tet(X)* is cryptic/non-functional in its anaerobic *Bacteroides* hosts and only "comes alive" in aerobes such as *Sphingobacterium* or recombinant *E. coli*.

**Mechanistic detail (catalytic cycle).** As a class A FMO, the catalytic cycle is: NADPH reduces the FAD (hydride to N5); reduced flavin reacts with O₂ to form a **C4a-(hydro)peroxyflavin** intermediate; this electrophilic oxygenating species transfers an oxygen atom to C11a of the ring-D/ring-C junction of the bound tetracycline; the resulting C4a-hydroxyflavin eliminates water to regenerate oxidized FAD (Yang 2004; reviewed in Xue, Li, Gillespie, Yang, Tang, Tolia, Wencewicz & Dantas, "Evolution, Mechanisms, and Therapeutic Implications of Mobile Tetracycline Destructases," *BioEssays* 2026, 48:e70183, doi:10.1002/bies.70183; PMID 42753111). The in vitro reconstitution confirming that TetX requires molecular oxygen and NADPH to oxidize Tets is summarized there: *"In vitro reconstitution studies confirmed that Tet(X) requires molecular oxygen and NADPH to oxidize Tets, confirming its function as a flavin monooxygenase (FMO) enzyme."*

---

## 2. Substrate specificity

**TetX is a broad-spectrum tetracycline destructase.** It modifies first-, second-, and third-generation tetracyclines, and is notable for inactivating drugs that defeat the other resistance mechanisms (efflux, ribosomal protection).

- Yang et al. (2004) showed TetX degrades a **broad range of tetracycline analogues** — natural products (tetracycline, oxytetracycline, chlortetracycline, demeclocycline) and semisynthetics (minocycline, doxycycline) — with only modest (~5-fold) discrimination between substrates, i.e. a relatively promiscuous, shallow substrate preference (PMID 15452119). Representative steady-state constants from that study (ortholog TetX2; values are approximate, from the paper's kinetics table): chlortetracycline *K*ₘ ≈ 110 µM, *k*cat ≈ 0.3 s⁻¹; doxycycline *K*ₘ ≈ 84 µM, *k*cat ≈ 0.6 s⁻¹; minocycline *K*ₘ ≈ 28 µM, *k*cat ≈ 0.12 s⁻¹ — i.e. catalytic efficiencies on the order of 10³–10⁴ M⁻¹s⁻¹. These are modest turnover numbers, consistent with an enzyme whose biological job is detoxification rather than high-flux metabolism.
- **Tigecycline** (a last-resort third-generation glycylcycline) is also a TetX substrate: TetX hydroxylates it to **11a-hydroxytigecycline**, which inhibits translation far more weakly, because the modification sits in the Mg²⁺-coordinating region and weakens Mg²⁺ binding (Moore, Hughes & Wright, *Biochemistry* 2005, 44:11829–11835; PMID 16128584). This paper was an early warning that an environmental resistance gene could erode a drug not yet in wide clinical use.
- The UniProt FUNCTION statement for Q06DK7 captures the ortholog-based breadth: *"An FAD-requiring monooxygenase active on some tetracycline antibiotic derivatives, which leads to their inactivation. Hydroxylates carbon 11a of tetracycline and some analogs."*
- The clinically emergent variants **Tet(X3) and Tet(X4)** extend the spectrum to high-level inactivation of tigecycline, eravacycline and omadacycline; Ghosh's 2015 heterologous-host study already noted TetX "has been reported to inactivate all tested tetracyclines" (PMID 26038239). The structural basis is a **constitutively open, tunnel-shaped active site** that accommodates the bulky C9/D-ring substituents of third-generation drugs (Volkers et al. 2013; Cheng et al. 2021, see §4).

---

## 3. Biological role and pathway: how C11a hydroxylation inactivates the drug

TetX does not act within a biosynthetic or signaling pathway; it is a **single-step antibiotic-detoxification enzyme** whose "pathway" is the catabolic inactivation of the tetracycline the cell is exposed to.

The mechanistic logic connecting chemistry to resistance:

- Tetracyclines act by binding the **30S ribosomal A-site**, blocking aminoacyl-tRNA delivery; this binding depends critically on a **Mg²⁺ ion chelated by the C11–C12 β-diketone/C1–C3 region** of the drug, which bridges the antibiotic to the 16S rRNA phosphate backbone (UniProt Q06DK7 MISCELLANEOUS note, by similarity to Q93L51).
- By hydroxylating **C11a**, TetX disrupts this Mg²⁺-chelating keto-enol system. The product **11a-hydroxytetracycline (and 11a-hydroxytigecycline)** binds Mg²⁺ more weakly and therefore binds the ribosome more weakly — translational inhibition is relieved (Moore 2005, PMID 16128584). The *BioEssays* 2026 review states the principle generally: C11a hydroxylation is *"proposed to hinder chelation of the tetracycline core to Mg²⁺ ions, thereby blocking binding to ribosomes and abolishing antibiotic activity"* (Xue et al. 2026).
- The 11a-hydroxy product is chemically unstable: it undergoes **spontaneous, non-enzymatic intramolecular cyclization and decomposition** into further breakdown products, and TetX transformation transiently generates **redox-active metabolite(s)** (Yang 2004; Ghosh et al. 2015, PMID 26038239). Thus the single enzymatic step commits the antibiotic to irreversible degradation. In the native *Sphingobacterium* strain and in TetX-expressing *E. coli*, intact tetracycline disappears from the medium within ~2 h, while degradation intermediates persist for ≥20 h (PMID 26038239; UniProt Q06DK7 FUNCTION).

**This "destructase" mechanism is mechanistically distinct from the two dominant clinical resistance mechanisms** — efflux pumps (Tet(A)/Tet(B)) and ribosomal-protection proteins (Tet(M)/Tet(O)) — and is the only one that **irreversibly destroys the drug** rather than merely reducing its local concentration or shielding the target. That is why it confers cross-resistance to tetracyclines (tigecycline, eravacycline, omadacycline) that were specifically engineered to evade efflux and ribosomal protection (Xue et al. 2026; Beech et al., *Chem Sci* 2025, doi:10.1039/d5sc00964b).

---

## 4. Localization and structure

**Subcellular location: cytoplasm.** UniProt annotates Q06DK7 as cytoplasmic (GO:0005737; keyword "Cytoplasm"; by HAMAP-Rule), consistent with a soluble NADPH-dependent flavoenzyme. Early work on the *Bacteroides* ortholog characterized TetX2 as a **monomeric ~44 kDa cytoplasmic protein** containing FAD. The enzyme carries out its reaction in the cytosol on the free antibiotic, before/independent of the ribosome.

**Protein architecture and active site.** Crystal structures of the *Bacteroides thetaiotaomicron* ortholog TetX2, alone and in complex with tetracyclines, revealed the canonical **class A FMO fold: an N-terminal FAD-binding (Rossmann) domain and a C-terminal substrate-binding domain** (Volkers, Palm, Weiss, Wright & Hinrichs, *FEBS Lett* 2011, 585:1061–1066; PMID 21402075, PDB 2XYO; and Volkers et al., *Acta Crystallogr D* 2013, 69:1758, PMID 23999299; PDB 4A6N). In these structures:

- Tetracyclines (tetracycline, minocycline, tigecycline) bind in a **large tunnel-shaped active site in close contact with the isoalloxazine of FAD, pre-oriented for regioselective hydroxylation at C11a** (Volkers 2013). The active site is unusually open/versatile, explaining the broad substrate range.
- **Xenon-pressurized structures** identified cavities adjacent to the active site interpreted as **putative dioxygen-binding sites**, and molecular dynamics modeled O₂ diffusion to the reduced flavin — structural support for the C4a-(hydro)peroxyflavin oxygenation chemistry (Volkers 2013).
- A structure of the clinical variant **Tet(X4) in complex with tigecycline** (Cheng, Cheung, Liu, Xiao, Sun, Zhou, Chan, Zhang & Chen, *BMC Biology* 2021, 19:262, doi:10.1186/s12915-021-01199-7, PDB 7EPW) showed the **FAD held in the "IN" conformation** and the tigecycline hydroxylation site positioned against the isoalloxazine ring; the active-site residues contacting substrate and FAD are essentially identical between Tet(X2) and the high-activity Tet(X4), with the activity differences attributed to second-shell changes affecting substrate-domain flexibility. The *Chem Sci* 2025 inhibitor study mapped the tigecycline-binding pocket of Tet(X4) (PDB 7EPW), naming active-site contacts including Arg213, Met215, Phe224, His234, Ser238, Gln192, Asn371, Met375, Phe319, Gln367 and Thr59, with the drug's C9 substituent projecting toward bulk solvent (Beech et al., *Chem Sci* 2025).

(Note on residue numbering: literature on Tet(X2)/Tet(X4) uses slightly different numbering than Q06DK7; e.g., FAD-region residues reported as E43/R114/D308 or E46/R117/D311 correspond to the FAD-binding positions annotated on Q06DK7 at 61/117/311. Exact per-residue mapping to Q06DK7 should be confirmed against an alignment.)

---

## 5. Genomic and evolutionary context (relevant to function)

- **Native host and activity.** *Sphingobacterium* sp. PM2-P1-29 (phylum Bacteroidota), isolated from **soil near a pig pen** of a small farm, carries **two chromosomal copies of *tet(X)*, both on a putative mobile element**, and is — to the authors' knowledge — **the only bacterium naturally harboring *tet(X)* for which tetracycline degradation in the native host has been demonstrated** (Ghosh, LaPara & Sadowsky, *Genome Announc* 2014, 2(5):e00963-14, doi:10.1128/genomeA.00963-14; Ghosh et al. 2009, PMID 19187139). In most other environmental and commensal *Bacteroides* hosts, *tet(X)* is present but **non-functional** because those hosts are anaerobic and the enzyme is strictly O₂-dependent.
- **Mobile genetic context.** In PM2-P1-29, *tet(X)* sits within a **mobilizable transposon-like element, Tn6031**, which shares organization with the *Bacteroides* conjugative transposon CTnDOT; a circular transposition intermediate was detected, though conjugal transfer could not be demonstrated under the conditions tested (Ghosh et al. 2009, PMID 19187139). The authors proposed PM2-P1-29 or a relative as a possible **ancestral source** of *tet(X)*.
- **Phylogeny and clinical relevance.** TetX-family enzymes are classified into **type 1 TDases** (the highly conserved Tet(X)/Tet(X1)…Tet(X33) clade, ~92% mean amino-acid identity, soil/gut-associated, including the prototypical Tet(X)) and the more divergent **type 2 TDases** (Tet(47)–Tet(58), ~69% identity, soil metagenome-derived) (Xue et al., *BioEssays* 2026). The prototypical Tet(X) was discovered on *Bacteroides fragilis* transposons Tn4351/Tn4400 in 1988; mobilized variants **Tet(X3)/Tet(X4)** emerged around 2019 on conjugative plasmids in *Enterobacteriaceae*, *Acinetobacter* and others, conferring **high-level, plasmid-transferable tigecycline resistance** (He et al., *Nat Microbiol* 2019, 4:1450–1456; Sun et al., *Nat Microbiol* 2019, 4:1457–1464). *Riemerella anatipestifer* and Flavobacteriaceae/Bacteroidaceae have been proposed as ancestral reservoirs. The *Sphingobacterium* enzyme Q06DK7 is thus a soil-dwelling, physiologically active member of the clade that gave rise to a now globally significant mobile resistance determinant.

---

## 6. Therapeutic significance (brief)

Because TetX-type destructases irreversibly inactivate all tetracycline generations, they are a prime target for **inhibitor development** to rescue tetracycline efficacy. Reported inhibitors include **anhydrotetracycline (aTC)**, a competitive, substrate-like inhibitor that acts as a sacrificial substrate and, for type 1 enzymes such as Tet(X6), binds the active site in a substrate-like orientation; for type 2 enzymes it locks FAD in a non-productive "OUT" conformation. Recent work has produced **non-tetracycline-scaffold inhibitors** and a fluorescence-polarization binding assay enabling high-throughput discovery against Tet(X4) (Beech et al., *Chem Sci* 2025, doi:10.1039/d5sc00964b; Xue et al., *BioEssays* 2026). These efforts underscore that the C11a-hydroxylation/Mg²⁺-chelation-disruption mechanism elucidated for the prototypical TetX is the actionable mechanistic target.

---

## Summary of evidence quality

- **Direct experimental on Q06DK7 / strain PM2-P1-29:** Ghosh 2009 (PMID 19187139, function + Tn6031 context), Ghosh 2015 (PMID 26038239, degradation + metabolites), Ghosh 2014 genome announcement (two copies, aerobic degradation). UniProt lists Q06DK7 as "Evidence at protein level."
- **Mechanism/kinetics/structure on close orthologs (TetX/TetX2, >~99% and ~92% identity within the type 1 clade):** Yang 2004 (PMID 15452119, FMO identity, C11a, kinetics), Moore 2005 (PMID 16128584, tigecycline/Mg²⁺), Volkers 2011/2013 (PMID 21402075/23999299, structures), Cheng 2021 (PDB 7EPW, Tet(X4)).
- **Reviews/evolution:** Xue et al. *BioEssays* 2026 (PMID 42753111); Beech et al. *Chem Sci* 2025 (inhibitors).
- **Caveats:** Exact *k*cat/*K*ₘ values and residue numbers should be read against Q06DK7's own sequence where precision matters, since most biochemistry was done on the *Bacteroides* ortholog "TetX2." The cytoplasmic localization is a by-similarity (HAMAP) annotation consistent with a soluble flavoenzyme, not a direct fractionation result on this strain.

**Sources:**
- [Ghosh et al. 2009, J Appl Microbiol 106:1336 (PMID 19187139)](https://pubmed.ncbi.nlm.nih.gov/19187139/)
- [Ghosh et al. 2015, FEMS Microbiol Ecol 91:fiv059 (PMID 26038239)](https://pubmed.ncbi.nlm.nih.gov/26038239/)
- [Ghosh et al. 2014, Genome Announc 2:e00963-14](https://pmc.ncbi.nlm.nih.gov/articles/PMC4192378/)
- [Yang et al. 2004, J Biol Chem 279:52346 (PMID 15452119)](https://pubmed.ncbi.nlm.nih.gov/15452119/)
- [Moore et al. 2005, Biochemistry 44:11829 (PMID 16128584)](https://pubmed.ncbi.nlm.nih.gov/16128584/)
- [Speer, Bedzyk & Salyers 1991, J Bacteriol 173:176](https://pmc.ncbi.nlm.nih.gov/articles/PMC207172)
- [Volkers et al. 2011, FEBS Lett 585:1061 (PMID 21402075)](https://www.pubmed.gov/21402075/)
- [Volkers et al. 2013, Acta Cryst D 69:1758 (PMID 23999299); PDB 2XYO/4A6N](https://www.rcsb.org/structure/4A6N)
- [Cheng et al. 2021, BMC Biology 19:262 (PDB 7EPW)](https://bmcbiol.biomedcentral.com/articles/10.1186/s12915-021-01199-7)
- [He et al. 2019, Nat Microbiol 4:1450](https://dx.doi.org/10.1038/s41564-019-0445-2)
- [Xue et al. 2026, BioEssays 48:e70183 (PMID 42753111)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13584691/)
- [Beech et al. 2025, Chem Sci, doi:10.1039/d5sc00964b](https://pubs.rsc.org/en/content/articlepdf/2025/sc/d5sc00964b)
- [UniProt Q06DK7](https://www.uniprot.org/uniprotkb/Q06DK7)

## Citations

1. https://pubmed.ncbi.nlm.nih.gov/19187139/
2. https://pubmed.ncbi.nlm.nih.gov/26038239/
3. https://pmc.ncbi.nlm.nih.gov/articles/PMC4192378/
4. https://pubmed.ncbi.nlm.nih.gov/15452119/
5. https://pubmed.ncbi.nlm.nih.gov/16128584/
6. https://pmc.ncbi.nlm.nih.gov/articles/PMC207172
7. https://www.pubmed.gov/21402075/
8. https://www.rcsb.org/structure/4A6N
9. https://bmcbiol.biomedcentral.com/articles/10.1186/s12915-021-01199-7
10. https://dx.doi.org/10.1038/s41564-019-0445-2
11. https://pmc.ncbi.nlm.nih.gov/articles/PMC13584691/
12. https://pubs.rsc.org/en/content/articlepdf/2025/sc/d5sc00964b
13. https://www.uniprot.org/uniprotkb/Q06DK7