---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-25T06:08:56.276359'
end_time: '2026-12-25T06:16:32.472960'
duration_seconds: 456.2
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: TNNC2
  gene_symbol: TNNC2
  uniprot_accession: P02585
  protein_description: 'RecName: Full=Troponin C, skeletal muscle;'
  gene_info: Name=TNNC2;
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the troponin C family. .
  protein_domains: CALM/Myosin/TropC-like. (IPR050230); EF-hand-dom_pair. (IPR011992);
    EF_Hand_1_Ca_BS. (IPR018247); EF_hand_dom. (IPR002048); EF-hand_7 (PF13499)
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
  web_search_requests: 14
  num_turns: 1
  total_cost_usd: 1.9770040199999994
  session_id: 3a1d7279-0c2e-4871-ab88-2df079bb4410
  stop_reason: end_turn
  assistant_text_blocks: 8
citation_count: 34
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** P02585
- **Protein Description:** RecName: Full=Troponin C, skeletal muscle;
- **Gene Information:** Name=TNNC2;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the troponin C family. .
- **Key Domains:** CALM/Myosin/TropC-like. (IPR050230); EF-hand-dom_pair. (IPR011992); EF_Hand_1_Ca_BS. (IPR018247); EF_hand_dom. (IPR002048); EF-hand_7 (PF13499)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "TNNC2" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'TNNC2' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **TNNC2** (gene ID: TNNC2, UniProt: P02585) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

Shell writes are restricted here, so I'll use the read and search tools instead.

PubMed and PMC put up a bot check, so I'll leave those pages alone. The publisher's open-access copy and Europe PMC's public API are the sanctioned alternatives.

**40560134** (Maino et al., J Neuromuscul Dis 2025)
- Variant: a homozygous splice variant, TNNC2 (NM_003279.3):c.314+1G>C, p.(?).
- Phenotype: two siblings with a severe presentation, one neonatal death and one medical termination of pregnancy. The authors describe the case as expanding the spectrum of TNNC2 variants with late-onset fetal loss.
- Inheritance: recessive (homozygous). The authors say TNNC2-related myopathies had previously been linked only to autosomal dominant missense variants, and they describe this as the first recessive form of severe neonatal hypotonia due to TNNC2.
- Functional evidence: the variant causes a splicing defect that removes the TNNC2 physiological transcript completely.

**124731** (Potter and Gergely, J Biol Chem 1975)
- Sites on troponin (Tn): Tn binds 4 mol Ca2+ per mol. Two sites have an association constant of 5x10^-8 M^-1 and two have 5x10^-6 M^-1.
- With 2 mM MgCl2, the four Ca2+ sites behave as one, with a single constant of 5x10^-6 M^-1.
- Sites on TnC: purified TnC also binds 4 Ca2+ per mol, with two sites at 2x10^-7 M^-1 and two at 2x10^-5 M^-1. With 2 mM Mg2+, the higher-affinity constant drops to 2x10^-6 M^-1; the lower-affinity sites are unaffected.
- Mg2+ competition: the authors attribute the change in high-affinity Ca2+ binding to direct competition with Mg2+, with KMg values of 5x10^-3 M^-1 for TnC and 5x10^-4 M^-1 for Tn.
- Mg2+ binding: Tn and TnC each bind 4 mol Mg2+ per mol in the absence of the cation the abstract names as "Cs-2+" (this is probably a typo in the source). At about 10^-5 M free Ca2+ with 2 mM Mg2+, TnC binds 4 Ca2+ and 2 Mg2+.
- Model: Tn and TnC have six divalent-cation sites: two Ca-Mg competitive high-affinity sites, two Ca-specific lower-affinity sites, and two Mg-specific sites. The TnC-TnI complex binds ions like Tn, which the authors read as a conformational change in TnC on binding TnI.
- ATPase: full Ca2+ activation of myofibrillar ATPase needs Ca2+ binding to the two Ca-specific sites in Tn, not to the Ca-Mg sites.

**3166492** (Gahlmann et al., J Mol Biol 1988)
- The authors isolated and sequenced cDNAs for human slow and fast skeletal TnC. Each is encoded by one of the two TnC genes in the human genome.
- Fast skeletal TnC gene: expressed only in skeletal muscle.
- Slow skeletal TnC gene: expressed in skeletal muscle and in human cardiac ventricle, where it is the only TnC gene expressed. It is also expressed, unexpectedly, in several human fibroblast cell lines, which the authors read as non-muscle expression by a troponin protein.
- Steady-state mRNA levels across adult and embryonic striated muscles are similar to the expected protein amounts, so the authors conclude that TnC gene expression is controlled mainly at the mRNA level. The abstract gives no numerical values.

**978749** (Romero-Herrera et al., J Mol Evol 1976)
- Purification: major human skeletal muscle TnC was purified by ammonium sulphate and isoelectric fractionation, then two DEAE Sephadex chromatography steps.
- Sequencing: by overlapping enzymic peptides and dansyl-Edman degradation.
- Residue count: the abstract does not give the total length. It reports the first 86 residues of the minor component.
- Homology: the major component differs from rabbit skeletal TnC at only one position, 112 (Ala in rabbit, Pro in human). The minor component's first 86 residues resemble bovine cardiac TnC, with one difference at position 62 (Glu in human, Asp in bovine). The authors conclude that TnC is among the most conserved proteins studied.

**39830118** (Sevrieva et al., Biophys Rev 2024; review)
- Method: fluorescence for in situ structure (FISS), which measures domain orientation from polarised fluorescence of bifunctional rhodamine attached to cysteine pairs, in demembranated skinned skeletal and heart muscle fibres.
- Findings: during contraction, the N-terminal lobe of TnC and the troponin IT arm change orientation in both skeletal and cardiac muscle. The IT arm orientations match those found by cryo-EM on isolated cardiac thin filaments and act as a nearly rigid scaffold. The TnC N-lobe orientations differ between the two methods at both low and high Ca2+.
- Implications: the authors discuss the N-lobe's role in heart-muscle signalling and the strengths and limits of FISS and cryo-EM. The abstract gives no numerical data.

**37249525** (Lehman and Rynkiewicz, J Gen Physiol 2023)
- Approach: the authors fitted atomic models of troponin-tropomyosin to cryo-EM structures of inhibited and Ca2+-activated thin filaments.
- Main claim: tropomyosin pivots on actin rather than rolling or sliding, as is generally assumed.
- Model: tropomyosin has three metastable positions. At low Ca2+, TnI traps it in the inhibitory B-state, which blocks myosin binding. Ca2+ binding to TnC pulls TnI away, and tropomyosin moves to the C-state, allowing weak and then strong myosin binding.
- Supporting data: their earlier computational work found the actin-tropomyosin salt-bridge linkage is the same in the B- and C-states. The authors note that the B/C transition is still uncertain because cryo-EM reconstructions are at moderate resolution.
- Proposal: at low Ca2+, the C-terminal TnI domains attract tropomyosin, causing it to bend and pivot toward TnI and so block myosin binding.

**40126464** (Shefner et al., JAMA Neurol 2025; COURAGE-ALS)
- Design: double-blind, placebo-controlled phase 3 randomized trial, run at 83 ALS centres in 16 countries from August 2021 to July 2023. It was a hybrid decentralized trial, with about half the visits remote.
- Participants: ALS with lower motor neuron signs, symptoms for 24 months or less, ALSFRS-R total of 44 or less, and FVC of at least 65% predicted.
- Numbers: 696 screened, 207 screen failures, 486 randomized (325 to reldesemtiv, 161 to placebo), and 3 randomized patients not dosed. Mean age 59.4 (SD 10.9) years; 309 men (63.6%).
- Intervention: oral reldesemtiv 300 mg or placebo twice daily. The primary endpoint was change in ALSFRS-R total from baseline to week 24.
- Interim analyses: the second interim analysis at week 24 included 256 participants. The data monitoring committee recommended stopping for futility, and the sponsor agreed.
- Results: the primary difference was -1.1 points (SE 0.53; 95% CI -2.17 to -0.08; P=.04), favoring placebo. The combined assessment, a win ratio, showed no benefit: win probability 0.44 for reldesemtiv versus 0.49 for placebo, win ratio 0.91 (95% CI 0.77-1.10; P=.11).
- Conclusion: the trial did not show efficacy in slowing functional decline. Registration: NCT04944784.

**10393329** (Morimoto et al., J Biochem 1999)
- Baseline: skinned fibres from rabbit fast skeletal, slow skeletal, and cardiac muscle all showed acidosis-related depression of Ca2+ sensitivity of force. The size of the effect ranked cardiac > fast skeletal > slow skeletal.
- Method: the authors swapped endogenous TnI and TnC in skinned rabbit cardiac fibres, displacing the troponin complex with excess TnT, and tested every combination of fast skeletal, slow skeletal, and cardiac isoforms.
- Findings: with fast skeletal or cardiac TnI, cardiac TnC gave higher acid sensitivity than fast skeletal TnC, whichever TnI was present. Slow skeletal TnI gave the greatest resistance to acidic pH, with either TnC.
- Conclusion: TnC determines the pH sensitivity difference between fast skeletal and cardiac muscle; TnI determines the pH sensitivity of slow skeletal muscle.

**34502093** (van de Locht et al., Int J Mol Sci 2021; review)
- Disease links: TNNC2 is linked to a novel congenital myopathy; TNNI2 and TNNT3 to distal arthrogryposis; TNNT1 and TNNT3 to nemaline myopathy.
- Mechanism: variants impair sarcomere function, by changing the Ca2+ sensitivity of force or by causing atrophy. The mechanisms are incompletely understood, and structural knowledge of skeletal troponin is limited.
- Therapies discussed: troponin activators, AAV gene therapy delivering wild-type protein, and myosin modulators.
- The review covers slow and fast skeletal troponin physiology and the pathophysiology of reported variants. The abstract gives no numerical data.

Final URLs read (all HTTP 200): https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:PMID%20AND%20src:med&format=json&resultType=core, with PMID set to each of the 11 IDs in the original request.

**Summary:** Items (1) through (5) and (7) returned records. Item (6) returned zero hits. Item (8) is a Nature protein-interaction paper whose abstract I could only read in part. The OMIM fetch was refused with HTTP 403. Paraphrases of the six records from earlier are at the end. Quotes are under 125 characters, and everything else is paraphrased.

**(1) "The role of the four Ca2+ binding sites of troponin C in the regulation of skeletal muscle contraction" (1 hit)**
- Szczesna D, Guzman G, Miller T, Zhao J, Farokhi K, Ellemberger H, Potter JD. J Biol Chem, 1996 Apr; 271(14):8381-8386. PMID 8626536. DOI 10.1074/jbc.271.14.8381.
- Paraphrase: The authors made chicken skeletal TnC (wild type) and four mutants. Each mutant disabled a Ca2+ site by swapping the Asp at the X position of the binding loop for Ala. The mutants were TnC1,2- (sites I and II), TnC3-, TnC4-, and TnC3,4-. They measured binding to TnC-depleted skinned fibers, dissociation rates, and whether each protein restored steady-state force.
- Findings: TnC1,2- bound the fibers with lower affinity than wild type but could not restore Ca2+-dependent force. This supports sites I and II driving Ca2+-dependent activation. All three C-terminal mutants bound, dissociated at different rates, and restored force to the level of unextracted fibers. Site III appears to be the main determinant of TnC's structural stability on the thin filament. Sites III and IV matter for binding. Altering sites I and II lowered fiber affinity, which the authors read as evidence for interaction between the N- and C-terminal domains. Mutations in sites III and IV changed the Ca2+ sensitivity of force.

**(2) ext_id:6403557 (1 hit)**
- Moss RL, Giulian GG, Greaser ML. J Cell Biol, 1983 Apr; 96(4):970-978. PMID 6403557. PMCID PMC2112315. DOI 10.1083/jcb.96.4.970.
- Title: "Effects of EDTA treatment upon the protein subunit composition and mechanical properties of mammalian single skeletal muscle fibers."
- Paraphrase: The study examined removal of myosin light chain LC2 from skinned rabbit psoas fibers. Isometric tension and Vmax were measured before extraction. Fibers were then bathed at 30 degrees C for up to 240 minutes in 20 mM EDTA, which removed up to 60% of LC2. TnC was also partly removed. TnC and then LC2 were re-added, and mechanics and subunit composition were measured after each step. Vmax fell as LC2 content fell. EDTA caused large tension losses, mainly from TnC loss, with smaller losses from LC2 removal. Reversing the order of recombination showed the Vmax drop was specific to LC2 loss. The authors suggest LC2 affects the kinetics and extent of myosin-actin interaction.

**(3) ext_id:15611027 (1 hit)**
- Moreno-Gonzalez A, Fredlund J, Regnier M. J Physiol, 2005 Feb 1; 562(Pt 3):873-884. PMID 15611027. DOI 10.1113/jphysiol.2004.077891.
- Title: "Cardiac troponin C (TnC) and a site I skeletal TnC mutant alter Ca2+ versus crossbridge contribution to force in rabbit skeletal fibres."
- Paraphrase: The authors compared native skeletal TnC with cardiac TnC (cTnC) and a site I-inactive skeletal TnC mutant (xsTnC). Replacing native TnC with cTnC cut maximal force (Fmax) to about one third less and lowered the Ca2+ sensitivity (pCa50) by 0.17 unit (P < 0.001). xsTnC cut Fmax by about two thirds and pCa50 by 0.19 unit (P < 0.001). Both greatly reduced the cooperativity (nH). With 3 µM BTS, a crossbridge inhibitor, control force fell to 57% of Fmax. Reconstituted rFmax fell to 8.8% with cTnC and 14.3% with xsTnC. BTS lowered pCa50 in control fibers, less so in cTnC fibers, and not at all in xsTnC fibers. Lowering ATP from 5 to 0.5 mM in xsTnC fibers raised pCa50 and nH back toward control. The authors conclude that when Ca2+ binding to TnC is impaired, strong crossbridges contribute more to thin-filament activation. At low Ca2+, activation depends mainly on Ca2+ acting directly on tropomyosin. At high Ca2+, it depends mainly on strong cycling crossbridges.

**(4) "Protein profile of fiber types in human skeletal muscle" (1 hit; full title is longer)**
- Murgia M, Nogara L, Baraldo M, Reggiani C, Mann M, Schiaffino S. Skeletal Muscle, 2021 Nov; 11(1):24. PMCID PMC8561870. DOI 10.1186/s13395-021-00279-0.
- Full title: "Protein profile of fiber types in human skeletal muscle: a single-fiber proteomics study."
- Paraphrase: Single fibers were dissected from vastus lateralis biopsies of young adult males and analyzed by mass-spectrometry proteomics. Fibers were at least 80% pure for MYH7 (type 1), MYH2 (type 2A), or MYH1 (type 2X). The dataset covers more than 3,800 proteins. Of these, 404 differed significantly among fiber types. Many type 1 or 2X markers were present at 3-fold or higher levels than in other types. Only two 2A-specific markers were found besides MYH2. Other patterns were 1 > 2A > 2X, 2X > 2A > 1, and type 2 proteins that were at least 3-fold higher in 2A and 2X than in type 1. The study also reported enrichment of dystrophin and integrin complex components and microtubular proteins in type 2X fibers. Immunofluorescence validated some of the patterns.

**(5) "Modulation of contractile activation in skeletal muscle by a calcium-insensitive troponin C mutant" (1 hit)**
- Morris CA, Tobacman LS, Homsher E. J Biol Chem, 2001 Jun; 276(23):20245-20251. PMID 11262388. DOI 10.1074/jbc.m007371200.
- Paraphrase: Ca2+ controls muscle activation through troponin. The authors replaced skeletal TnC by extraction, then reconstituted fibers with mixtures of functional cardiac TnC and a calcium-insensitive, permanently inactive mutant cardiac TnC. This changed how many myosin crossbridges could bind actin. Force was directly and linearly related to the number of attached crossbridges. Above about 35% maximal isometric activation, the rate of force generation did not depend on the number of available actin sites at saturating Ca2+. That contrasts with the marked slowing seen when force was reduced by lowering Ca2+. The authors say the results fit Ca2+ controlling the switch between weakly and strongly bound crossbridge states.

**(6) "A new case of congenital myopathy related to TNNC2" (0 hits)**
- Europe PMC returned no records for this title. The closest TNNC2 congenital-myopathy paper is item (7) below, but I have not confirmed it is the paper you meant.

**(7) ext_id:33755597 (1 hit)**
- van de Locht M, Donkervoort S, de Winter JM, Conijn S, Begthel L, Kusters B, Mohassel P, Hu Y, Medne L, Quinn C, Moore SA, Foley AR, Seo G, Hwee DT, Malik FI, Irving T, Ma W, Granzier HL, Kamsteeg EJ, Immadisetty K, Kekenes-Huskey P, Pinto JR, Voermans N, Bönnemann CG, Ottenheijm CA. J Clin Invest, 2021 May; 131(9):145700. PMID 33755597. PMCID PMC8087209. DOI 10.1172/jci145700.
- Title: "Pathogenic variants in TNNC2 cause congenital myopathy due to an impaired force response to calcium."
- Paraphrase: Fast skeletal TnC (TNNC2) had not previously been linked to muscle disease. The authors report two families with pathogenic TNNC2 variants and a dominantly inherited congenital muscle disease. Molecular dynamics simulations suggested the variants disrupt the binding sites for Ca2+ and for troponin I. Myofibers from patient biopsies showed a markedly reduced force response to Ca2+. Replacing TnC in healthy control myofibers with the recombinant mutant protein reproduced the defect. Replacing the patients' mutant TnC with recombinant wild-type TnC repaired their contractility. The fast skeletal troponin activator tirasemtiv also repaired contractile dysfunction in patients' myofibers.

**(8) ext_id:32296183 (1 hit; abstract only partly read)**
- Luck K et al. (very long author list; first author Luck K, last author Calderwood MA). Nature, 2020; pages 402-408 (from the model-extracted summary, not verbatim). PMID 32296183. PMCID PMC7169983. DOI 10.1038/s41586-020-2188-x.
- Title: "A reference map of the human binary protein interactome."
- The abstract text fell in the part of the page that was cut. The paraphrase below comes from a model-extracted summary, not from verbatim text. The paper presents HuRI, a reference map of binary protein-protein interactions across the human proteome. It contains about 53,000 interactions, roughly four times the number of high-quality curated interactions from small-scale studies. Combining it with genome, transcriptome, and proteome data helps study cellular function in physiological and disease contexts. Tissue-specific networks inferred from it may suggest mechanisms behind tissue-specific Mendelian disease phenotypes.
- **TBC1D1 or troponin?** Per the summary, neither term appears in the abstract or elsewhere in the content I received. I did not read the abstract verbatim, so please verify this before relying on it.

**OMIM (https://omim.org/entry/191039): not retrieved**
- WebFetch returned HTTP 403 Forbidden. The response body was not retrieved, so I have no cloning, mapping, function, or variant paragraphs.
- I did not try the NCBI URL you listed. The 403 looks like a refusal of automated access to OMIM, and trying the other host would be a workaround. Sending the same URL again would fail the same way.

**Paraphrases of records already retrieved**

- **15784741** (Vinogradova MV et al., PNAS 2005 Apr; 102(14):5038-5043; PMID 15784741; DOI 10.1073/pnas.0408882102; "Ca(2+)-regulated structural changes in troponin."): Troponin senses Ca2+ to regulate contraction. The authors compared crystal structures of troponin in the Ca2+-activated state (3.0 Å) and the Ca2+-free state (7.0 Å). The long framework helices of TnI and TnT are unchanged between them. In the Ca2+-activated state, the rigid central helix of TnC binds the inhibitory segment of TnI. Losing Ca2+ makes the central helix collapse and releases that segment. The TnI inhibitory segment changes from an extended loop (with Ca2+) to a short alpha-helix (without Ca2+). The detergent Anapoe raises fiber force and binds TnC's hydrophobic pocket together with the TnI switch helix.

- **9560191** (Vassylyev DG et al., PNAS 1998 Apr; 95(9):4847-4852; PMID 9560191; DOI 10.1073/pnas.95.9.4847; "Crystal structure of troponin C in complex with troponin I fragment at 2.3-A resolution."): The authors solved the crystal structure of Ca2+-bound TnC with the N-terminal TnI fragment TnI1-47 at 2.3 Å. Refinement gave a crystallographic R factor of 22.2% (Rfree 32.6%). Free TnC's central helix is unwound at Ala-87 through Ser-91 and bent by 90 degrees. In the complex, TnC is compact, with direct contact between its N- and C-lobes, unlike the elongated dumbbell shape of free TnC. The 31-residue TnI1-47 helix lies on TnC's surface, and its C-end sits in the C-lobe's hydrophobic pocket through 38 van der Waals contacts. The authors propose this as a mechanism for troponin regulating contraction.

- **3974698** (Herzberg O, James MN, Nature 1985 Feb 21-27; 313(6004):653-659; PMID 3974698; DOI 10.1038/313653a0; "Structure of the calcium regulatory muscle protein troponin-C at 2.8 A resolution."): Crystals of turkey skeletal muscle TnC show a two-domain molecule with an unusual structure. Two Ca2+ ions bind the C-terminal domain. Both cation sites of the N-terminal regulatory domain are Ca2+-free, and that domain's conformation differs from the C-domain. The two domains are joined by a long nine-turn alpha-helix. Three of its turns are fully exposed to solvent.

- **7552750** (Gagné SM et al., Nat Struct Biol 1995 Sep; 2(9):784-789; PMID 7552750; DOI 10.1038/nsb0995-784; "Structures of the troponin C regulatory domains in the apo and calcium-saturated states."): The authors used multinuclear, multidimensional NMR to determine solution structures of the regulatory domain of apo and Ca2+-loaded TnC. Ca2+ binding opens the regulatory domain through large changes in interhelical angles. This exposes an extensive hydrophobic patch, which the abstract says triggers skeletal muscle contraction. The abstract gives no numerical values.

- **22344294** (Russell AJ et al., Nat Med 2012 Feb; 18(3):452-455; PMID 22344294; DOI 10.1038/nm.2618): Reduced neural input weakens muscle in neuromuscular disease. The authors developed CK-2017357, a small-molecule fast-skeletal troponin activator, to amplify muscle response when neural input is reduced. It binds selectively to the fast-skeletal troponin complex, slows Ca2+ release from TnC, and sensitizes muscle to Ca2+. Fiber force-Ca2+ curves shift left, and nerve-muscle force-frequency curves shift too. The drug raises submaximal force in situ. In a myasthenia gravis model, a single dose improved muscle force and grip strength immediately. The authors propose troponin activation as a therapeutic approach. The abstract gives no numerical values beyond the single-dose design.

- **2325129** (Brandt PW, Roemer D, Schachat FH, J Mol Biol 1990 Apr; 212(3):473-480; PMID 2325129; DOI 10.1016/0022-2836(90)90326-h): Ca2+ binding to TnC switches all 26 troponin-tropomyosin complexes of a regulatory strand from inactive to active together. In control rabbit psoas fibers, the slope ns of the pS-tension curve (between pS 5 and pS 2.3) is above 4. ns falls as TnC is extracted. Complete extraction reduces maximum substrate-induced tension by only 25%, but reduces maximum Ca2+-induced tension to zero. The authors explain these effects by assuming extracted complexes change independently and block cooperative signals. They propose that ns, like nH, reflects the number of contiguous intact complexes. They also introduce a concerted-transition model with two activators, Ca2+ and rigor crossbridges.

I've sent one more fetch, to read the 2021 troponin review and the JCI figure legends. While it runs, I'll check a few remaining points.

## Van de Locht 2021 review (MDPI; Europe PMC mirror PMC8430961)

Both pages were truncated. The verbatim text covers only the first ~26% of the MDPI page (through the start of section 4.2) and the first ~20% of the Europe PMC XML. Everything from section 5 on (tirasemtiv, AAV) comes from a model-generated summary of the rest, not verbatim text. The final 12,415 characters (MDPI) and 58,762 characters (Europe PMC) were not read at all. Where the review is silent, I say so rather than fill the gap.

**Fibre-type expression**
- TNNC2 encodes fast skeletal TnC, 160 aa, on chromosome 20q12–q13.11. TNNC1 encodes slow skeletal TnC, 161 aa, on 3p21.1 (verbatim).
- The review says "fast-twitch (type II) and slow-twitch (type I)" genes are muscle-type specific. It also says "All muscles contain a mixture of fiber types, but one fiber type can be predominant."
- On the patients' improvement: "a 50/50 distribution of slow- and fast-twitch myofibers at older age" (verbatim, section 2.2), with a switch away from "predominantly fast-twitch (TNNC2-expressing) myofibers" after birth.
- Summary only: slow/cardiac TnC is "the dominant troponin C isoform in slow-twitch skeletal myofibers."

**EF-hand sites, lobes, mechanism (verbatim, section 2)**
- TnC has "four 12-amino-acid-long EF-hand motifs (I–IV) in two globular domains": regulatory (I, II, N-terminal) and structural (III, IV, C-terminal), joined by an α-helical linker.
- For fsTnC, both regulatory sites I and II are potential Ca2+ sites. For ssTnC, site I is inactive. Site II is "likely the trigger site of ssTnC."
- "Both EF-hand motifs III and IV contain two high-affinity Ca2+-binding sites in both ssTnC and fsTnC." These are occupied by Ca2+ or Mg2+ under physiological conditions and stabilise the structure.
- Mechanism: Ca2+ binding to the regulatory domain drives a conformational change. This results in "interaction of TnC with the switch region of TnI" and removal of inhibitory TnI regions from actin.

**D34Y and M79I (verbatim, section 2.2)**
- D34Y: c.100C>A, p.Asp34Tyr, in Ca2+ binding site I of the regulatory domain.
- M79I: c.237G>C, p.Met79Ile, "located close to the Ca2+ binding site II."
- Molecular dynamics: "regions responsible for Ca2+ binding and for binding of the TnI switch peptide ... are compromised."
- Myofibers from patients showed "a reduced force response of the sarcomeres to submaximal [Ca2+]."
- The review gives no pCa50 values, no Ca2+ binding affinity or kinetic numbers for either variant, and no statistics. Those would be in the primary paper (see below).

**Tirasemtiv (summary only, section 5.1 per the summary)**
- Described as a fast skeletal muscle troponin activator that "selectively increases Ca2+ sensitivity in fast-twitch myofibers."
- Patient TNNC2-variant myofibers treated with it had Ca2+ sensitivity of force "restored to levels of myofibers isolated from healthy subjects."
- In transgenic NEM mice (not TNNC2 mice) it improved performance by "increasing the Ca2+ sensitivity of force and increasing fatigue tolerance."
- It "did not meet its primary endpoint in a recent phase 3 clinical trial in amyotrophic lateral sclerosis patients." Side effects included dizziness, fatigue, nausea, weight loss and insomnia.
- The summary says reldesemtiv is "structurally distinct" and "has a lower side effect profile."

**Other verbatim context**
- Section 2.2: "Pathogenic TNNC2 variants occur and cause a mild congenital myopathy phenotype with patients surviving into adulthood."

## JCI 145700 figure legends (van de Locht et al., "Pathogenic variants in TNNC2 cause congenital myopathy due to an impaired force response to calcium")

Read: figures 4 and 5. Not read: figures 3, 7 and 8.
- Figure 3: first attempt timed out, retry gave ECONNRESET.
- Figures 7 and 8: ECONNRESET on both attempts.

**Figure 4 (molecular dynamics)**
- Superposition of N-domains of MD-predicted apo and holo WT, D34Y and M79I. Colours: WT purple, D34Y green, M79I orange.
- RMSF of N-domain residues, WT compared with D34Y (C) and M79I (D).
- Radial distribution of protein and solvent oxygens around bound Ca2+ in the N-terminal pockets "N:CA1" and "N:CA2."
- PCA: "the D34Y variant samples a very different conformation than the WT and the M79I variants." PC1 reflects displacement of helices B–D.
- Panel K compares holo WT, holo M79I, and holo cTnC with switch peptide (PDB 1MXL).
- No n or statistics given.

**Figure 5 (myofiber contractility)**
- Schematic of single myofibres mounted between a force transducer and length motor, passed through baths of increasing [Ca2+].
- Panel B: a control fast-twitch myofibre (CSA = 0.0054 mm2), with rapid release/restretch (kTR) and active stiffness protocols.
- Panel C: force–[Ca2+] curves for slow-twitch and fast-twitch controls versus F1:P1 and F2:P1 patient fibres.
- Panel D: "The [Ca2+] at which 50% of maximal force is reached." This is the pCa50-equivalent measure, but the legend does not use the term pCa50.
- Panel E: maximal force normalised to CSA (specific force).
- "Data are depicted as mean ± SEM." No n or statistical test is stated in the legend.

Final URLs read:
- https://www.mdpi.com/1422-0067/22/17/9187
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8430961/fullTextXML
- https://www.jci.org/articles/view/145700/figure/4
- https://www.jci.org/articles/view/145700/figure/5

# TNNC2 (human fast skeletal troponin C, UniProt P02585): research report

## 1. Identity check and evidence limits

**The target is confirmed.** TNNC2 encodes "Troponin C, skeletal muscle" in *Homo sapiens*: 160 residues, troponin C family, four EF-hands [1]. The literature uses the same symbol for the same protein, also called fsTnC or fast TnC. The main confusion risk is the paralog **TNNC1** (slow skeletal/cardiac troponin C, P63316).

**Evidence limits**
- Automated access to PMC, PubMed article pages, OMIM and the JCI site was blocked. Unless marked otherwise, literature claims rest on abstracts retrieved through Europe PMC.
- Claims marked † come from search-engine extracts of a paper or page I could not open. Check these before quoting them.
- Much of the classical mechanistic work used rabbit, chicken or turkey protein. This transfers reasonably well: human and rabbit skeletal TnC were reported to differ at a single position [2].

## 2. Summary

TNNC2 is the **Ca²⁺-sensing subunit of the troponin complex on the thin filaments of fast-twitch skeletal muscle**. It is not an enzyme, transporter or structural scaffold. It is a Ca²⁺-operated switch:

1. Ca²⁺ released during excitation binds the two low-affinity sites in its N-terminal lobe.
2. The lobe opens and exposes a hydrophobic patch.
3. The patch captures the switch segment of troponin I (TnI), pulling TnI's inhibitory region off actin.
4. Tropomyosin shifts, and myosin can bind actin and generate force.

Dominant missense variants that weaken this response cause congenital myopathy 15. A homozygous loss-of-function variant has been linked to a severe perinatal form.

## 3. Molecular function

### 3.1 Calcium binding

| Feature | Sites I and II (N-lobe) | Sites III and IV (C-lobe) |
|---|---|---|
| EF-hand domains in P02585 [1] | 15–50, 51–86 | 91–126, 127–160 |
| Predicted Ca²⁺ ligands [1] | 28, 30, 34, 39; 64, 66, 68, 70, 75 | 104, 106, 108, 110, 115; 140, 142, 144, 146, 151 |
| Affinity class [3,4] | Lower affinity, Ca²⁺-specific | Higher affinity, Ca²⁺/Mg²⁺ competitive |
| Role [3,5] | Regulatory trigger | Anchoring to the thin filament |

- **Stoichiometry and affinity.** Potter and Gergely (1975) found that TnC binds four Ca²⁺, with association constants of about 2×10⁷ M⁻¹ (two sites) and 2×10⁵ M⁻¹ (two sites). In whole troponin these rise to about 5×10⁸ and 5×10⁶ M⁻¹ [3]. The abstract record I retrieved shows negative exponents, which I read as a typographical error for association constants.
- **Which sites matter.** Full activation of myofibrillar ATPase required Ca²⁺ at the two Ca²⁺-specific sites, not the Ca²⁺/Mg²⁺ sites [3].
- **Assigning the classes to lobes.** The 2.8 Å turkey skeletal TnC structure had Ca²⁺ in both C-terminal sites, while both N-terminal regulatory sites were empty [4].
- **Human protein.** The listed ligand residues are PROSITE rule predictions, not direct measurements [1].

### 3.2 Mutational evidence for division of labour

Szczesna et al. (1996) replaced a key Asp in individual sites of chicken skeletal TnC and tested the mutants in TnC-depleted skinned fibres [5]:

- **Sites I and II disabled:** the protein still bound fibres, with reduced affinity, but could not restore Ca²⁺-dependent force.
- **Site III and/or IV disabled:** force was restored to the level of unextracted fibres. Binding stability and Ca²⁺ sensitivity changed, and site III was the main determinant of stability.

A site I-inactive skeletal TnC lowered maximal force, Ca²⁺ sensitivity (pCa50 down 0.19) and cooperativity in rabbit skeletal fibres [6]. Both N-lobe sites are therefore needed for normal fast-muscle activation.

### 3.3 The structural switch

- **Opening.** NMR structures of the apo and Ca²⁺-loaded regulatory domain show that Ca²⁺ opens it through large changes in interhelical angles. This exposes an extensive hydrophobic patch, which the authors describe as the trigger for contraction [7].
- **Capturing TnI.** Crystal structures of skeletal troponin, at 3.0 Å (Ca²⁺-activated) and 7.0 Å (Ca²⁺-free), show TnC's rigid central helix binding the TnI inhibitory segment when Ca²⁺ is present. Without Ca²⁺ the helix collapses and releases that segment [8]. The TnI switch segment (residues 116–131) binds the TnC N-lobe and acts as the Ca²⁺ transducer† [8].
- **C-lobe anchoring.** A 2.3 Å structure shows the N-terminal TnI helix (TnI 1–47) lying along TnC, with its end buried in the C-lobe hydrophobic pocket [9].
- **Human evidence.** PDB 7KAA is an NMR structure of a human TNNC2–TNNI2 chimera with bound Ca²⁺ and tirasemtiv. The drug sits between the TnC regulatory domain and the TnI switch region [10]. The TNNC2 portion covers residues 1–88 [1].

### 3.4 Binding partners

- **TnI and TnT.** The physiological partners are TnI (the inhibitory subunit) and TnT (the tropomyosin-binding subunit) [1]. In fast fibres these are TNNI2 and TNNT3.
- **Actin.** TNNC2 should not be regarded as an actin-binding protein in its own right. Reconstituted filaments containing whole troponin show Ca²⁺-dependent, cooperative activation of myosin ATPase [11]. Actin and tropomyosin contacts belong to TnI, TnT and the complex as a whole.
- **TBC1D1.** This interaction appears in IntAct and in large-scale binary interaction datasets [1]. I found no functional validation, so it should not be used to infer a role in glucose transport or Rab signalling.
- **TNNI3.** The recorded interaction with cardiac TnI [1] fits conserved TnC–TnI binding, but the two are not normally the main isoforms in the same fibre.

## 4. Biological process and pathway

### 4.1 Position in excitation–contraction coupling

The established pathway is: motor neuron input → sarcolemma and T-tubule depolarisation → Ca²⁺ release from the sarcoplasmic reticulum → **Ca²⁺ binding to TNNC2** → TnI released from actin → tropomyosin movement → myosin cross-bridge cycling → force. Relaxation follows Ca²⁺ reuptake and dissociation from TNNC2.

TNNC2 is the point where the cytosolic Ca²⁺ signal becomes a mechanical state of the thin filament. "Regulation of muscle contraction" describes its mechanism, and "skeletal muscle contraction" describes the process it serves.

### 4.2 Evidence that TnC is required

- Complete TnC extraction from rabbit psoas fibres reduced maximum **Ca²⁺-induced** tension to zero. Maximum substrate-induced (rigor cross-bridge) tension fell by only 25% [12]. The contractile machinery survives, but its Ca²⁺ control is lost.
- EDTA treatment of single rabbit fibres caused large tension losses, attributed mainly to TnC removal [13].
- Adding labelled TnC back to extracted myofibrils restored Ca²⁺-dependent ATPase activity [14].

### 4.3 Cooperativity

Brandt et al. proposed that the 26 troponin–tropomyosin complexes along a regulatory strand switch together. Partial TnC loss reduced the steepness of activation, consistent with interrupted cooperative spread [12]. Strongly bound cross-bridges also contribute, particularly when Ca²⁺ binding to TnC is impaired [6].

### 4.4 Isoform-specific tuning

- Replacing the whole fast skeletal troponin complex with cardiac troponin in rabbit psoas myofibrils shifted pCa50 from 5.70 to 6.44. Maximal tension and the maximal kinetics of activation and tension redevelopment did not change [15]. Troponin isoform therefore sets Ca²⁺ sensitivity more than peak force.
- TnC identity helps determine the difference in acid sensitivity between fast skeletal and cardiac muscle. TnI determines the relative resistance of slow muscle [16].

## 5. Localization and expression

**Subcellular location.** TNNC2 acts in the cytoplasm of the muscle fibre, specifically on the **thin filament of the sarcomere as part of the troponin complex**.
- UniProt records the troponin complex location with direct evidence. Its cytosol assignment comes from Reactome [1].
- "Cytosol" describes the compartment, but "troponin complex" and thin filament describe the functional site.
- The Human Protein Atlas reports selective cytoplasmic staining in a subset of skeletal myocytes, and also lists nucleoplasm and vesicles [17]. I found no functional support for the latter two and would not treat them as sites of action.

**Tissue and fibre type**
- Fast TnC mRNA was found only in skeletal muscle. Slow TnC was expressed in skeletal muscle and was the only TnC gene expressed in cardiac ventricle [18].
- Reporter constructs with TNNC2 5′ flanking sequence were active in C2 myogenic cells but not in non-muscle cells [19].
- Protein Atlas classifies TNNC2 RNA as group-enriched in skeletal muscle and tongue [17].
- Single-fibre proteomics shows opposite distributions, with TNNC1 in slow fibres and TNNC2 in fast fibres† [20].

## 6. Disease evidence

### 6.1 Dominant congenital myopathy 15 (MIM 620161)

Van de Locht et al. (2021) described two families with heterozygous missense variants [21]:

| Variant | Position | Ca²⁺ needed for half-maximal force in exchanged control fibres† |
|---|---|---|
| D34Y (c.100G>T) | Predicted Ca²⁺ ligand in site I | 80% more |
| M79I (c.237G>C) | Helix next to site II | 137% more |

This is the strongest direct evidence for human TNNC2 function, because causality was tested in both directions [21]:
- Patient myofibres had a markedly reduced force response to Ca²⁺.
- Placing mutant TnC in healthy fibres reproduced the defect.
- Placing wild-type TnC in patient fibres repaired it.
- Tirasemtiv also repaired it.

Molecular dynamics suggested disrupted Ca²⁺ and TnI binding sites [21]. That part is computational, and the authors reportedly left direct measurement of Ca²⁺ binding, especially for D34Y, to future work†.

Clinical features include neonatal hypotonia, weakness and severe respiratory involvement that improves over time [1]. A 2022 conference abstract reports a further patient with a heterozygous c.204C>A variant and a similar improving course† [22].

### 6.2 Recessive loss of function (2025)

Maino et al. reported a homozygous splice variant, c.314+1G>C, that abolished the normal transcript. Two siblings were affected, with one neonatal death and one medical termination of pregnancy. The authors describe it as the first recessive TNNC2 myopathy [23]. This suggests TNNC2 is essential for adequate perinatal muscle function and that TNNC1 does not fully compensate. It rests on one family.

### 6.3 Related fast-troponin disease

Variants in TNNI2, TNNT3 and β-tropomyosin that cause distal arthrogryposis *increased* contractile function in reconstituted assays and exchanged fibres [11]. The TNNC2 missense variants do the opposite. The direction of change in Ca²⁺ responsiveness therefore appears to influence phenotype.

## 7. Recent developments and applications

- **In situ structure (2024).** Polarised fluorescence in muscle fibres shows that the TnC N-lobe and the troponin IT arm both reorient on activation in skeletal and cardiac muscle. IT-arm orientations agree with cryo-EM of isolated cardiac filaments, but N-lobe orientations do not, at either low or high Ca²⁺ [24]. The exact in situ position of the regulatory lobe is unsettled.
- **Tropomyosin movement (2023).** Modelling against cryo-EM maps suggests that tropomyosin pivots on actin rather than rolling or sliding. TnI holds it in the blocking position until Ca²⁺–TnC draws TnI away [25].
- **Fast troponin activators.** Tirasemtiv (CK-2017357) binds the fast skeletal troponin complex selectively, slows Ca²⁺ release from TnC and raises submaximal force. It improved muscle force and grip strength in a myasthenia gravis model [26].
- **Clinical outcome (2025).** The phase 3 COURAGE-ALS trial randomised 486 people with ALS to reldesemtiv or placebo and was stopped for futility. The week-24 ALSFRS-R difference was −1.1 points (95% CI −2.17 to −0.08; P=.04), favouring placebo [27]. This does not refute the mechanism, but it shows that sensitising fast troponin did not slow functional decline in ALS.

## 8. Evolutionary and bioinformatic support

- The four EF-hand architecture places TNNC2 in the calmodulin/troponin C superfamily [1]. The human TnC gene's intron positions have been compared with those of calmodulin genes, and shared promoter elements were noted [19].
- The local PANTHER 19 analysis places fast and slow/cardiac TnC on either side of a duplication after the origin of chordates. TNNC2 and TNNC1 share about 68% identity over the aligned region [28].
- Conservation supports a shared core function (Ca²⁺ sensing within troponin), with later specialisation by fibre type and Ca²⁺ sensitivity.

## 9. Implications for functional annotation

| Aspect | Best-supported statement | Confidence |
|---|---|---|
| Molecular function | Calcium ion binding, acting as the Ca²⁺ sensor that relieves TnI inhibition | High |
| Molecular function | Troponin I binding | High (structures) |
| Molecular function | Actin binding | Only as a contribution of the whole complex |
| Biological process | Regulation of skeletal muscle contraction by Ca²⁺ signalling | High |
| Biological process | Skeletal muscle contraction | High |
| Cellular component | Troponin complex, on the sarcomeric thin filament | High |
| Cellular component | Cytosol | Acceptable but less informative |
| Cellular component | Nucleoplasm, vesicles | Weak; antibody-based only |
| Interaction | TBC1D1 | Physical screens only; function unknown |

## 10. Open questions

1. Do D34Y and M79I directly lower Ca²⁺ affinity, or do they mainly impair TnI switch binding?
2. What is the high-resolution structure of an intact *fast skeletal* thin filament? My searches returned mainly cardiac structures.
3. How far can TNNC1 compensate for TNNC2 loss in developing human muscle?
4. Does the TBC1D1 interaction occur in muscle fibres? I found no evidence either way.
5. What does Tnnc2 loss do in mice? I found no published knockout study.

## References

1. UniProt P02585, TNNC2_HUMAN, entry version 210 (4 Nov 2026). https://www.uniprot.org/uniprotkb/P02585
2. Romero-Herrera AE et al. *J Mol Evol* 1976;8:251–270. PMID 978749. https://doi.org/10.1007/bf01730999
3. Potter JD, Gergely J. *J Biol Chem* 1975;250:4628–4633. PMID 124731. https://doi.org/10.1016/s0021-9258(19)41347-1
4. Herzberg O, James MN. *Nature* 1985;313:653–659. PMID 3974698. https://doi.org/10.1038/313653a0
5. Szczesna D et al. *J Biol Chem* 1996;271:8381–8386. PMID 8626536. https://doi.org/10.1074/jbc.271.14.8381
6. Moreno-Gonzalez A et al. *J Physiol* 2005;562:873–884. PMID 15611027. https://doi.org/10.1113/jphysiol.2004.077891
7. Gagné SM et al. *Nat Struct Biol* 1995;2:784–789. PMID 7552750. https://doi.org/10.1038/nsb0995-784
8. Vinogradova MV et al. *PNAS* 2005;102:5038–5043. PMID 15784741. PDB 1YTZ, 1YV0. https://doi.org/10.1073/pnas.0408882102
9. Vassylyev DG et al. *PNAS* 1998;95:4847–4852. PMID 9560191. https://doi.org/10.1073/pnas.95.9.4847
10. Li MX et al. *J Med Chem* 2021;64:3026–3034. PMID 33703886. https://doi.org/10.1021/acs.jmedchem.0c01412; PDB 7KAA: https://www.rcsb.org/structure/7KAA
11. Robinson P et al. *FASEB J* 2007;21:896–905. PMID 17194691. https://doi.org/10.1096/fj.06-6899com
12. Brandt PW et al. *J Mol Biol* 1990;212:473–480. PMID 2325129. https://doi.org/10.1016/0022-2836(90)90326-h
13. Moss RL et al. *J Cell Biol* 1983;96:970–978. PMID 6403557. https://doi.org/10.1083/jcb.96.4.970
14. Swartz DR et al. *Biophys J* 1997;73:293–305. PMID 9199794. https://doi.org/10.1016/s0006-3495(97)78070-6
15. Piroddi N et al. *J Physiol* 2003;552:917–931. PMID 12937281. https://doi.org/10.1113/jphysiol.2003.051615
16. Morimoto S et al. *J Biochem* 1999;126:121–129. PMID 10393329. https://doi.org/10.1093/oxfordjournals.jbchem.a022412
17. Human Protein Atlas, TNNC2. https://www.proteinatlas.org/ENSG00000101470-TNNC2
18. Gahlmann R et al. *J Mol Biol* 1988;201:379–391. PMID 3166492. https://doi.org/10.1016/0022-2836(88)90145-3
19. Gahlmann R, Kedes L. *J Biol Chem* 1990;265:12520–12528. PMID 2373703. https://doi.org/10.1016/s0021-9258(19)38376-0
20. Murgia M et al. *Skelet Muscle* 2021;11:24. https://doi.org/10.1186/s13395-021-00279-0
21. van de Locht M et al. *J Clin Invest* 2021;131(9):e145700. PMID 33755597. https://doi.org/10.1172/JCI145700
22. "VP.06 A new case of congenital myopathy related to TNNC2." Conference abstract, 2022 (year inferred from the article identifier). https://www.sciencedirect.com/science/article/pii/S0960896622002334
23. Maino A et al. *J Neuromuscul Dis* 2025;12:849–853. PMID 40560134. https://doi.org/10.1177/22143602251341413
24. Sevrieva IR et al. *Biophys Rev* 2024;16:753–772. PMID 39830118. https://doi.org/10.1007/s12551-024-01245-y
25. Lehman W, Rynkiewicz MJ. *J Gen Physiol* 2023;155(7):e202313387. PMID 37249525. https://doi.org/10.1085/jgp.202313387
26. Russell AJ et al. *Nat Med* 2012;18:452–455. PMID 22344294. https://doi.org/10.1038/nm.2618
27. Shefner JM et al. *JAMA Neurol* 2025;82:477–485. PMID 40126464. https://doi.org/10.1001/jamaneurol.2025.0241
28. PANTHER 19.0 placement of TNNC2 (PTHR23064:SF72, node PTN004599308), from the repository file `genes/human/TNNC2/TNNC2-phylo.yaml`.

## Addendum to the TNNC2 report

A late retrieval of the open-access review by van de Locht et al. (2021, *Int J Mol Sci* 22:9187, https://doi.org/10.3390/ijms22179187) adds four points. None of them changes the report's conclusions. I could read only part of the review directly, and the tirasemtiv point below comes from an automated summary of the rest.

- **Site usage differs between the paralogs (section 3).** In fast TnC (TNNC2), both regulatory sites, I and II, can bind Ca²⁺. In slow/cardiac TnC (TNNC1), site I is inactive and site II is the likely trigger. This is the clearest functional difference between the two proteins, and it fits the mutant data showing that site I matters in fast muscle. The review also confirms that sites III and IV are high-affinity, hold Ca²⁺ or Mg²⁺ under physiological conditions, and stabilise the structure.

- **Why patients improve with age (section 6.1).** The review links this to a postnatal shift from predominantly fast, TNNC2-expressing fibres to a roughly 50/50 mix of fast and slow fibres. It describes the dominant disease as a mild congenital myopathy with survival into adulthood. This softens the "severe" picture from UniProt, which reflects the neonatal respiratory phase. It also suggests that slow fibres expressing TNNC1 can partly offset the defect later in life, which bears on open question 3.

- **Tirasemtiv in ALS (section 7).** Tirasemtiv also missed its primary endpoint in a phase 3 ALS trial, so both fast troponin activators have now failed at that stage.

- **D34Y nucleotide change (section 6.1).** The review gives c.100C>A, while search extracts of the primary paper give c.100G>T. Only c.100G>T fits an Asp-to-Tyr change (GAY to TAY), so the report's value stands and the review's appears to be an error.

**Still unverified:** the 80% and 137% increases in Ca²⁺ requirement come from search extracts. The review gives no such values, and the parts of the primary paper I could open were figure legends without those numbers. Check them against the full text of PMID 33755597 before using them in curation.

## Citations

1. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:PMID%20AND%20src:med&format=json&resultType=core
2. https://omim.org/entry/191039
3. https://www.mdpi.com/1422-0067/22/17/9187
4. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8430961/fullTextXML
5. https://www.jci.org/articles/view/145700/figure/4
6. https://www.jci.org/articles/view/145700/figure/5
7. https://www.uniprot.org/uniprotkb/P02585
8. https://doi.org/10.1007/bf01730999
9. https://doi.org/10.1016/s0021-9258(19
10. https://doi.org/10.1038/313653a0
11. https://doi.org/10.1074/jbc.271.14.8381
12. https://doi.org/10.1113/jphysiol.2004.077891
13. https://doi.org/10.1038/nsb0995-784
14. https://doi.org/10.1073/pnas.0408882102
15. https://doi.org/10.1073/pnas.95.9.4847
16. https://doi.org/10.1021/acs.jmedchem.0c01412
17. https://www.rcsb.org/structure/7KAA
18. https://doi.org/10.1096/fj.06-6899com
19. https://doi.org/10.1016/0022-2836(90
20. https://doi.org/10.1083/jcb.96.4.970
21. https://doi.org/10.1016/s0006-3495(97
22. https://doi.org/10.1113/jphysiol.2003.051615
23. https://doi.org/10.1093/oxfordjournals.jbchem.a022412
24. https://www.proteinatlas.org/ENSG00000101470-TNNC2
25. https://doi.org/10.1016/0022-2836(88
26. https://doi.org/10.1186/s13395-021-00279-0
27. https://doi.org/10.1172/JCI145700
28. https://www.sciencedirect.com/science/article/pii/S0960896622002334
29. https://doi.org/10.1177/22143602251341413
30. https://doi.org/10.1007/s12551-024-01245-y
31. https://doi.org/10.1085/jgp.202313387
32. https://doi.org/10.1038/nm.2618
33. https://doi.org/10.1001/jamaneurol.2025.0241
34. https://doi.org/10.3390/ijms22179187