---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-24T23:09:10.988241'
end_time: '2026-12-24T23:13:06.077439'
duration_seconds: 235.09
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: TICAM2
  gene_symbol: TICAM2
  uniprot_accession: Q86XR7
  protein_description: 'RecName: Full=TIR domain-containing adapter molecule 2; Short=TICAM-2;
    AltName: Full=Putative NF-kappa-B-activating protein 502; AltName: Full=TRIF-related
    adapter molecule; AltName: Full=Toll-like receptor adaptor protein 3; AltName:
    Full=Toll/interleukin-1 receptor domain-containing protein; Short=MyD88-4;'
  gene_info: Name=TICAM2; Synonyms=TIRAP3, TIRP, TRAM;
  organism_full: Homo sapiens (Human).
  protein_family: Not specified in UniProt
  protein_domains: TCAM1/2. (IPR046946); TIR_dom. (IPR000157); Toll_tir_struct_dom_sf.
    (IPR035897); TIR_2 (PF13676)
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
  web_search_requests: 17
  num_turns: 35
  total_cost_usd: 1.9216196849999998
  session_id: f89e2fac-b2e1-4b3b-8364-62ab95a24b55
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 2
citation_count: 27
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q86XR7
- **Protein Description:** RecName: Full=TIR domain-containing adapter molecule 2; Short=TICAM-2; AltName: Full=Putative NF-kappa-B-activating protein 502; AltName: Full=TRIF-related adapter molecule; AltName: Full=Toll-like receptor adaptor protein 3; AltName: Full=Toll/interleukin-1 receptor domain-containing protein; Short=MyD88-4;
- **Gene Information:** Name=TICAM2; Synonyms=TIRAP3, TIRP, TRAM;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Not specified in UniProt
- **Key Domains:** TCAM1/2. (IPR046946); TIR_dom. (IPR000157); Toll_tir_struct_dom_sf. (IPR035897); TIR_2 (PF13676)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "TICAM2" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'TICAM2' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **TICAM2** (gene ID: TICAM2, UniProt: Q86XR7) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

I've got most of the primary evidence for TICAM2. I'm now reading the Kagan 2008 PDF and looking for more detail on the 2026 Nature paper, then I'll write the report.

# TICAM2 (TRAM, TICAM-2; UniProt Q86XR7), *Homo sapiens*: functional research report

## 1. Identity check

The target is unambiguous. Papers using the names TICAM-2, TRAM, TIRP and TIRAP3 for a human TIR-domain adaptor match UniProt Q86XR7: 235 aa, TIR domain at residues 73–229, HGNC:21354 [1].

Three naming traps:
- **TRAM** is also used for unrelated proteins, such as the translocation-associated membrane protein.
- **TIRAP3** is a TICAM2 synonym. It is not TIRAP/Mal, which is a separate adaptor.
- **TAG** is a longer TICAM2 isoform (Q86XR7-2) that includes TMED7-derived sequence. It has a different, inhibitory function [1,12,13].

**How sources were read.** Items marked † were read in full or in substantial part. The rest were read as abstracts, database records or search extracts. PubMed Central and several publisher pages blocked retrieval.

## 2. Summary

- **Molecular function:** TICAM2 is a non-enzymatic, membrane-anchored signaling adaptor. It has no known catalytic activity or transported substrate.
- **Core role:** It physically bridges activated TLR4 to TRIF (TICAM1). This leads to IRF3 activation and production of IFN-β and CCL5/RANTES [2,3,4].
- **Site of action:** It sits at the plasma membrane and early endosomes. TRIF-dependent signaling starts from endosomes after TLR4 is internalized [5†].
- **Targeting:** N-terminal myristoylation is essential. An adjacent polybasic segment adds plasma-membrane targeting [5†,6].
- **Additional roles with narrower support:** TLR2-to-IRF7 signaling, IL-18 signaling, TRAF6 recruitment, and phagocytosis of bacteria in human macrophages [14†,15†,16,17†].
- **Major recent change:** A 2026 *Nature* study reports that TRAM also releases MyD88 from the TLR–TIRAP complex so that myddosomes can mature. This challenges the view that TRAM acts only in the MyD88-independent arm [21].

## 3. Primary function: bridging TLR4 to TRIF

**Discovery in human systems (2003)**
- Oshiumi et al. found that TICAM-2 physically bridges TLR4 and TICAM-1. TICAM-1 does not bind TLR4 directly. TICAM-2 alone only weakly activated NF-κB and the IFN-β promoter, which fits an adaptor that works by recruiting TRIF [2].
- Fitzgerald et al. showed that TRAM activates IRF3, IRF7 and NF-κB-dependent pathways. siRNA and dominant-negative experiments restricted TRAM to the TLR4 pathway, whereas TRIF serves both TLR3 and TLR4 [3].
- Bin et al. independently cloned the protein as "TIRP". They reported association with IL-1 receptors, IRAK family members and TRAF6, plus NF-κB activation on overexpression [7].

**Genetic proof (mouse)**
- TRAM-deficient mice had defective cytokine production in response to the TLR4 ligand but not to other TLR ligands.
- MyD88-independent IFN-β production was lost downstream of TLR4 but not TLR3 [4].

**Conflict over IL-1.** The "TIRP" study proposed a role in IL-1 signaling, based on overexpression and a dominant-negative mutant [7]. Later authors call this controversial and note that TRAM-deficient mice showed no IL-1 signaling defect [15†]. IL-1 receptor signaling should not be treated as an established function.

## 4. Structural basis

| Feature | Evidence | Functional meaning |
|---|---|---|
| Gly2 | Myristoylated; G2A moves TRAM from membrane to cytosol and abolishes LPS signaling [1,6] | Membrane anchor |
| Residues 1–20 | Minimal localization signal; residues 1–7 alone direct TRAM to endosomes (mouse construct) [5†] | Bipartite sorting signal |
| E87/D88/D89 | Acidic motif that contacts TICAM-1, from NMR-based analysis [8] | TRIF recruitment |
| D91/E92 | Acidic motif that helps determine endosomal localization [8] | Localization |
| P116, C117 (BB loop) | P116H and C117H lose dimerization and signaling; C117H also loses TLR4 binding [1] | TIR–TIR assembly |
| Glu183 | E183A abolishes TRAF6 association [16] | TRAF6 recruitment |

**Solution structures (2013).** Enokizono et al. solved NMR structures of monomeric BB-loop mutants of the TICAM-1 and TICAM-2 TIR domains. Docking and yeast two-hybrid mutagenesis indicated that TICAM-2 homodimerization creates the surface that recruits TICAM-1 [9]. The TICAM-2 entry is PDB 2M1W [1].

**Filament structures (2025).** Manik et al. reported cryo-EM structures of TIR-domain filaments of TRIF (3.3 Å) and TRAM (5.6 Å; PDB 9DLG).
- Both are two-stranded parallel helices.
- BB-loop-mediated intrastrand contacts and interstrand contacts both matter for TLR4 signaling.
- A crystal structure of the monomeric C117H mutant showed conformational differences consistent with its inactivity [10,11].

**Inference.** These data favor higher-order, templated TIR assembly over a simple one-to-one bridge. The filaments were formed by isolated TIR domains, so the size and form of the assembly in cells remain open.

## 5. Where TICAM2 acts

**Plasma membrane and early endosomes**
- Kagan et al. found mouse GFP-TRAM at the plasma membrane and on Rab5-positive early endosomes. TIRAP was not detectable on early endosomes [5†].
- Blocking dynamin-dependent endocytosis abolished LPS-induced IRF3 phosphorylation. p38 phosphorylation and IκBα degradation proceeded normally [5†].
- A polybasic-domain mutant found only on endosomes still restored RANTES and IL-6 production in TRAM-deficient macrophages. The G2A mutant did not [5†].
- TRAM bound acidic phospholipids broadly, with no preference for one species. The polybasic mutant did not bind detectably [5†].

**Resulting model.** TLR4 first signals through TIRAP–MyD88 at the plasma membrane. It is then endocytosed and signals through TRAM–TRIF from early endosomes [5†].

**Other locations**
- **Golgi:** reported for the myristoylated protein [6].
- **Late endosomes:** TRAM and TAG localize to Rab7a-positive late endosomes after LPS [12].
- **Phagocytic cup:** TRAM co-localizes with F-actin at *E. coli* binding sites in primary human macrophages [17†].
- **Endocytic recycling compartment:** a TRAM pool here is delivered to *E. coli* phagosomes under SLAMF1 control in human macrophages [18†].
- **Cytosol:** reported mainly for G2A mutants or after phosphorylation. It is better seen as a regulated or non-functional pool than as the main site of action.

## 6. Regulation

- **PKCε phosphorylation of Ser16.** LPS induces transient Ser16 phosphorylation. S16A is inactive and poorly restores signaling in TRAM-deficient cells, and IRF3 activation and RANTES induction are reduced in PKCε-deficient cells [19]. The phosphomimetic S16E is depleted from the membrane [1]. Phosphorylation is therefore both required for signaling and linked to membrane release.
- **Tyrosine phosphorylation.** TLR4 activation induces TRAM tyrosine phosphorylation, which IRF3 activation requires. The phosphatase PTPN4 reverses it, disturbing the TRAM–TRIF interaction and reducing IFN-β [20]. Tyr167 is the mapped site [1].
- **TAG (isoform 2).** This isoform joins a GOLD domain to the TRAM TIR domain. It displaces TRIF from TRAM and inhibits LPS-induced IRF3 activation. TAG knockdown in human PBMCs increased CCL5 but not IL-8 [12].
- **TMED7.** One study found TMED7 essential for TAG-mediated disruption of TRAM–TRIF and for TLR4 degradation [13]. A later study reached a different conclusion, that TMED7 depletion reduced MyD88-dependent but not TRIF/TRAM-dependent TLR4 signaling [22]. The role of TMED7 is unresolved.
- **SLAMF1.** In human macrophages, SLAMF1 is required for TLR4-mediated IFN-β induction and controls TRAM trafficking. The binding site maps to TRAM residues 68–95. The interaction was seen with human but not mouse proteins, so mouse models may miss this regulation [18†].

## 7. Roles beyond the TLR4–TRIF axis

**TLR2 to type I interferon**
- TRAM was needed for TLR2-stimulated IRF7 activation but not for NF-κB activation. It interacted with both TLR2 and MyD88, and it was required for ligand-induced movement of MyD88 to endosomes [14†].
- TRAM-deficient macrophages failed to induce IFN-β mRNA in response to Pam3CSK4. TRIF-deficient cells were not impaired [14†].
- A separate study found that TLR2-induced *Ccl5* was impaired in both TRAM- and TRIF-deficient macrophages [23]. The need for TRIF may therefore depend on the readout.

**IL-18 signaling**
- The TRAM and MyD88 TIR domains interact directly *in vitro*.
- TRAM knockdown reduced IL-18-driven NF-κB reporter activity in HEK293 cells. TRAM-deficient mouse Th1 cells produced less IFN-γ in response to IL-18 [15†].
- This rests largely on one study and should be considered secondary.

**TRAF6 recruitment**
- TRAM associates with TRAF6 through a motif containing Glu183.
- TRAM-deficient macrophages reconstituted with E183A made less TNF-α, IL-6 and RANTES than those given wild-type TRAM [16].
- This suggests TRAM contributes to inflammatory signaling as well as recruiting TRIF.

**Phagocytosis**
- In primary human macrophages, TRAM silencing cut *E. coli* uptake by more than 60%. MyD88 silencing had no significant effect [17†].
- Endogenous TRAM forms a complex with Rab11-FIP2, Rab11 and TRIF that increases after *E. coli* stimulation. The FIP2-binding region lies within TRAM residues 80–100 [17†].
- UniProt summarizes the complex as promoting RAC1 and CDC42 activation [1].
- Effects on *S. aureus* were weaker and varied by cell type and assay [17†].

## 8. Recent developments (2023–2026)

**Myddosome maturation (2026).** Fisch et al. ran a genetic screen in macrophages for regulators of myddosome assembly and recovered TRAM.
- In their model, TIRAP seeds proto-myddosomes at the plasma membrane. TRAM then dissociates MyD88 from the TLR–TIRAP complex, allowing maturation.
- Without TRAM, MyD88 stays bound to the receptor complex and interacts abnormally with downstream enzymes.
- TRAM-dependent, long-lasting myddosomes sustain NF-κB activity and secondary-response gene expression for hours [21].

I read only the abstract and search extracts. The available information points to mouse macrophages, and I found no confirmed human-cell validation. The result may help explain older observations that TRAM loss reduces some MyD88-associated outputs. It is too new to treat as settled.

**Peptide inhibition (2023).** P7, a SLAMF1-derived peptide, reduced TLR4-induced IFN-β, TNF, IL-1β and IL-6 and protected mice from LPS shock. It interferes with TRAM–SLAMF1, TRAM–Rab11FIP2 and TIRAP–MyD88 interactions, so its effects cannot be assigned to TRAM alone [24].

**Sepsis and immune exhaustion**
- **2020:** TICAM2-deficient mice were protected from systemic inflammation and showed less neutrophil exhaustion [25].
- **2023:** TRAM-deficient mice were protected in a cecal-slurry sepsis model and retained CD86-expressing monocytes. The proposed mechanism involves TAX1BP1 and SARM1 induction [26†].
- **2025:** *Ticam2*-/- monocytes largely resembled healthy controls after one week of recovery, whereas wild-type monocytes remained exhausted [27].

These studies come from one research group and are mainly in mice. They describe downstream consequences, not a separate molecular function.

**Applications.** I found no approved drug or clinical-stage agent directed specifically at TICAM2. Current use is preclinical.

## 9. Pathway position

1. LPS engages TLR4 at the cell surface, and TIRAP–MyD88 signaling begins.
2. TLR4 is internalized by a dynamin-dependent route. TRAM can reach endosomes independently of TLR4 endocytosis [5†].
3. TRAM's TIR domain engages TLR4 and self-associates, creating a TRIF-binding surface [8,9].
4. TRIF signals to IRF3, inducing IFN-β and CCL5.
5. TAG and PTPN4 limit this branch, while PKCε and SLAMF1 support it.
6. Proposed parallel role: TRAM releases MyD88 from TLR–TIRAP to form mature cytosolic myddosomes [21].

## 10. Confidence and implications for annotation

| Claim | Confidence | Basis |
|---|---|---|
| Signaling adaptor bridging TLR4 and TRIF | Very high | Human interaction data, mouse knockout, structures |
| TRIF-dependent TLR4 signaling; positive regulation of type I IFN production | Very high | Several independent groups |
| Active at early endosome membrane | High | Localization mutants with functional rescue (mouse) |
| Plasma membrane localization | High | Imaging, myristoylation and lipid-binding data |
| TRAF6 recruitment | Moderate | Binding mutant with macrophage reconstitution |
| Phagocytosis, phagocytic cup | Moderate | Primary human macrophages; largely one group |
| TLR2–IRF7 signaling | Moderate | Knockout and knockdown; TRIF role disputed |
| IL-18 signaling | Low to moderate | Essentially one study |
| Myddosome maturation | Emerging | One 2026 study, apparently in mouse cells |
| IL-1 receptor signaling | Low | Overexpression; not supported by knockout |
| ER as a functional site | Low | Listed in UniProt; no functional evidence found |

**Curation points**
- "Signaling adaptor activity" describes the molecular function better than generic "protein binding".
- The core location is the early endosome membrane, with the plasma membrane as a second well-supported site.
- Isoform 2 (TAG) has the opposite effect on the pathway, so its annotations should be kept isoform-specific.
- PMID:28630139 (Funami et al. 2017) is indexed as a review [8]. Experimental claims citing it may be better traced to the primary papers.

## 11. Open questions

- Does TRAM drive myddosome maturation in human cells, and does this need TRIF, myristoylation or the TRAF6 motif?
- Do TRAM TIR filaments form on endosomes at endogenous protein levels?
- How do Ser16 and Tyr167 phosphorylation, both linked to leaving the membrane, fit with a need for endosomal residence?
- How much does human-specific SLAMF1 control limit conclusions drawn from mice?

## References

1. UniProtKB Q86XR7, TCAM2_HUMAN, entry version 197 (4 Nov 2026).† https://www.uniprot.org/uniprotkb/Q86XR7
2. Oshiumi H et al. *J Biol Chem* 2003;278:49751–49762. PMID:14519765. https://pubmed.ncbi.nlm.nih.gov/14519765/
3. Fitzgerald KA et al. *J Exp Med* 2003;198:1043–1055. PMID:14517278. https://pmc.ncbi.nlm.nih.gov/articles/PMC2194210
4. Yamamoto M et al. *Nat Immunol* 2003;4:1144–1150. https://www.nature.com/articles/ni986
5. Kagan JC et al. *Nat Immunol* 2008;9:361–368 (online 24 Feb 2008).† https://www.nature.com/articles/ni1569
6. Rowe DC et al. *PNAS* 2006;103:6299–6304. PMID:16603631. https://pmc.ncbi.nlm.nih.gov/articles/PMC1458872
7. Bin LH, Xu LG, Shu HB. *J Biol Chem* 2003;278:24526–24532. PMID:12721283. https://doi.org/10.1074/jbc.M303451200
8. Funami K et al. *Biochem Soc Trans* 2017;45:929–935 (review). PMID:28630139. https://doi.org/10.1042/BST20160259
9. Enokizono Y et al. *PNAS* 2013;110:19908–19913. PMID:24255114. https://pmc.ncbi.nlm.nih.gov/articles/PMC3856793
10. Manik MK et al. *PNAS* 2025;122:e2418988122. PMID:39786929. https://doi.org/10.1073/pnas.2418988122
11. RCSB PDB 9DLG, human TRAM TIR domain, cryo-EM (released 22 Jan 2025). https://www.rcsb.org/structure/9dlg
12. Palsson-McDermott EM et al. *Nat Immunol* 2009;10:579–586. PMID:19412184. https://www.nature.com/articles/ni.1727
13. TMED7 and TAG-mediated inhibition of TLR4 signaling. *Nat Commun* 2012. PMID:22426228. https://www.nature.com/articles/ncomms1706
14. Stack J et al. *J Immunol* 2014;193:6090–6102. PMID:25385819.† https://pmc.ncbi.nlm.nih.gov/articles/PMC4258402
15. Ohnishi H et al. *PLoS One* 2012;7:e38423. PMID:22685567.† https://doi.org/10.1371/journal.pone.0038423
16. Verstak B et al. *J Leukoc Biol* 2014;96:427–436. PMID:24812060. https://pmc.ncbi.nlm.nih.gov/articles/PMC4632169
17. Skjesol A et al. *PLoS Pathog* 2019;15:e1007684 (18 Mar 2019). PMID:30883606.† https://doi.org/10.1371/journal.ppat.1007684
18. Yurchenko M et al. *J Cell Biol* 2018;217:1411–1429.† https://doi.org/10.1083/jcb.201707027
19. McGettrick AF et al. *PNAS* 2006;103:9196–9201. PMID:16757566. https://pmc.ncbi.nlm.nih.gov/articles/PMC1482589
20. Huai W et al. *J Immunol* 2015;194:4458–4465. PMID:25825441. https://doi.org/10.4049/jimmunol.1402183
21. Fisch D, Ohri V, Anastasakou E et al. (senior author Kagan JC). *Nature* 2026;659:782–793 (online 23 Sep 2026). https://www.nature.com/articles/s41586-026-11052-y
22. Later TMED7 study (*Science Signaling*), known to me only through a search extract; I did not confirm its full citation. The extract most likely corresponds to https://pmc.ncbi.nlm.nih.gov/articles/PMC4186342
23. "A role for the adaptor proteins TRAM and TRIF in Toll-like receptor 2 signaling." *J Biol Chem* 2015. PMID:25505250. https://pubmed.ncbi.nlm.nih.gov/25505250/
24. "Peptide derived from SLAMF1 prevents TLR4-mediated inflammation in vitro and in vivo." *Life Sci Alliance* 2023. PMID:37788908. https://pubmed.ncbi.nlm.nih.gov/37788908/
25. "TICAM2-related pathway mediates neutrophil exhaustion." *Sci Rep* 2020. https://link.springer.com/article/10.1038/s41598-020-71379-y
26. Wang J et al. *Front Immunol* 2023.† https://www.frontiersin.org/articles/10.3389/fimmu.2023.1297329
27. "Ticam2 ablation facilitates monocyte exhaustion recovery after sepsis." *Sci Rep*, Jan 2025. https://vtechworks.lib.vt.edu/items/f9c03438-45cd-4dbf-99cc-436943ffbe67

## Citations

1. https://www.uniprot.org/uniprotkb/Q86XR7
2. https://pubmed.ncbi.nlm.nih.gov/14519765/
3. https://pmc.ncbi.nlm.nih.gov/articles/PMC2194210
4. https://www.nature.com/articles/ni986
5. https://www.nature.com/articles/ni1569
6. https://pmc.ncbi.nlm.nih.gov/articles/PMC1458872
7. https://doi.org/10.1074/jbc.M303451200
8. https://doi.org/10.1042/BST20160259
9. https://pmc.ncbi.nlm.nih.gov/articles/PMC3856793
10. https://doi.org/10.1073/pnas.2418988122
11. https://www.rcsb.org/structure/9dlg
12. https://www.nature.com/articles/ni.1727
13. https://www.nature.com/articles/ncomms1706
14. https://pmc.ncbi.nlm.nih.gov/articles/PMC4258402
15. https://doi.org/10.1371/journal.pone.0038423
16. https://pmc.ncbi.nlm.nih.gov/articles/PMC4632169
17. https://doi.org/10.1371/journal.ppat.1007684
18. https://doi.org/10.1083/jcb.201707027
19. https://pmc.ncbi.nlm.nih.gov/articles/PMC1482589
20. https://doi.org/10.4049/jimmunol.1402183
21. https://www.nature.com/articles/s41586-026-11052-y
22. https://pmc.ncbi.nlm.nih.gov/articles/PMC4186342
23. https://pubmed.ncbi.nlm.nih.gov/25505250/
24. https://pubmed.ncbi.nlm.nih.gov/37788908/
25. https://link.springer.com/article/10.1038/s41598-020-71379-y
26. https://www.frontiersin.org/articles/10.3389/fimmu.2023.1297329
27. https://vtechworks.lib.vt.edu/items/f9c03438-45cd-4dbf-99cc-436943ffbe67