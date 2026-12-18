---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATR
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P20848
self_evaluation_pairwise: 
faith_pct: 100.0
n_discoveries: 49
citation_count: 49
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATR (human)

## Current model (mechanistic narrative)

ATR is the apical serine/threonine kinase of the replication-stress and DNA-damage checkpoint, sensing single-stranded DNA at stalled forks and lesions to coordinate origin firing, fork stability, and cell-cycle transitions [PMID:24267891, PMID:11484057]. It functions as an obligate heterodimer with ATRIP (yeast Pie1/Ddc2), a mutually dependent partner required for checkpoint signaling, with cryo-EM revealing a two-monomer 'heart'-shaped complex whose catalytic pockets are held in a low-basal-activity conformation released by a single conserved activating substitution [PMID:11721054, PMID:29271416, PMID:33169019, PMID:11154263]. ATR is recruited to RPA-coated ssDNA and activated through two parallel routes: TopBP1 (yeast Dpb11), which stimulates kinase activity via a conserved ATR-activation domain amplified by liquid-liquid phase-separated condensates, and ETAA1, which engages ATR through dual RPA-binding motifs and a structurally analogous coiled-coil AAD that is TopBP1-independent [PMID:16530042, PMID:27723717, PMID:33503405, PMID:30940728, PMID:18922789, PMID:19028869]. The 9-1-1 clamp loaded at primer-template junctions independently and synergistically stimulates ATR/Mec1 [PMID:17189191]. Phosphoproteomic separation of the two activators established TopBP1 as the dominant activator of the replication-stress response and ETAA1 as the activator of mitotic ATR signaling required for Aurora B activity and the spindle assembly checkpoint [PMID:30755469]. Once active, ATR phosphorylates Chk1—relieving its C-terminal autoinhibition—to suppress global origin firing and prevent RPA exhaustion and 'replication catastrophe,' while also directly stabilizing forks by restraining MRE11/EXO1/CtIP-mediated nucleolytic degradation of nascent and template DNA [PMID:24267891, PMID:14767054, PMID:37454295, PMID:9783589]. ATR drives homologous recombination by phosphorylating PALB2 (S59) to promote BRCA1-PALB2 binding and RAD51 loading, and sustains the Fanconi anemia pathway by phosphorylating FANCI to stabilize FANCI-FANCD2 mono-ubiquitination against USP1:UAF1 [PMID:28089683, PMID:32117957, PMID:27113759]. Beyond the canonical checkpoint, ATR enforces an intrinsic S/G2 checkpoint by blocking CDK1-FOXM1 activation [PMID:30139873], phosphorylates Lamin A/C (S395) to promote S-phase micronucleus rupture and cGAS-dependent clearance [PMID:37788673], protects against R-loop/transcription-replication conflicts through a MUS81-dependent feedback loop [PMID:31708417], and is essential in meiosis for synapsis and RAD51/DMC1 loading at recombination sites [PMID:29976923, PMID:29977027]. Substrates of the conserved Mec1/Rad53 axis include RPA, the 9-1-1 clamp, and effector adaptors, with checkpoint output shaped by adaptor proteins (Mrc1, Rad9) and reversed by PP4 phosphatase [PMID:17189191, PMID:19457865, PMID:21946560, PMID:14642562, PMID:25533186].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016740 transferase activity, GO:0140657 ATP-dependent activity, GO:0140110 transcription regulator activity
- **localization:** GO:0005634 nucleus, GO:0005654 nucleoplasm, GO:0000228 nuclear chromosome
- **pathway (Reactome):** R-HSA-73894 DNA Repair, R-HSA-69306 DNA Replication, R-HSA-1640170 Cell Cycle, R-HSA-8953897 Cellular responses to stimuli, R-HSA-1474165 Reproduction
- **partners:** ATRIP, TOPBP1, ETAA1, RPA, CHK1, PALB2, FANCI, MRC1
- **complexes:** ATR-ATRIP, Mec1-Ddc2, 9-1-1 clamp (Rad17/Mec3/Ddc1)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2001 | High | ATR interacts directly with ATRIP (ATR-interacting protein); ATRIP is phosphorylated by ATR, regulates ATR expression, and is an essential component of the DNA damage checkpoint pathway. Both ATR and ATRIP localize to intranuclear foci after DNA damage or inhibition of replication. Loss of either ATR or ATRIP abolishes checkpoint responses and causes cell death, establishing that they are mutually dependent partners. | PMID:11721054 | Science |
| 1999 | High | Caffeine inhibits the catalytic kinase activity of both ATM and ATR at concentrations that induce radiosensitization, and also inhibits UV- and gamma-radiation-induced phosphorylation of p53 Ser15, a modification directly mediated by ATM/ATR. DNA-PKcs was resistant to caffeine inhibition. | PMID:10485486 | Cancer research |
| 2006 | High | TopBP1 (vertebrate homolog of yeast Cut5/Dpb11) directly activates ATR-ATRIP kinase activity through a conserved ATR-activating domain distinct from its BRCT repeats. The isolated ATR-activating domain induces ectopic ATR signaling in Xenopus egg extracts and human cells; a point mutation in this domain abolishes checkpoint regulation. | PMID:16530042 | Cell |
| 2013 | High | ATR, activated by replication stress, suppresses global origin firing to prevent exhaustion of nuclear RPA. In ATR-deficient cells, unscheduled origin firing generates excess ssDNA that depletes the RPA pool, causing stalled forks to undergo nucleus-wide breakage ('replication catastrophe'). Partial RPA reduction accelerates fork breakage; forced RPA elevation delays catastrophe even without ATR activity. | PMID:24267891 | Cell |
| 2016 | High | ETAA1, via dual RPA-binding motifs, accumulates at DNA damage sites and stimulates ATR kinase activity through a conserved ATR-activation domain that functions independently of TopBP1. Simultaneous loss of ETAA1 and TopBP1 causes synthetic lethality with massive genome instability and abrogation of ATR-dependent signaling. | PMID:27723717 | Nature cell biology |
| 2017 | High | Cryo-EM structure of the human ATR-ATRIP complex resolved at 4.7 Å (overall) and 3.9 Å (ATR catalytic core). The complex forms a hollow 'heart' shape with two ATR monomers in distinct conformations. ATRIP contains 14 HEAT repeats in an extended 'S' shape and locks the N-termini of the two ATR monomers. Catalytic pockets face outward and are not restricted by inhibitory elements. | PMID:29271416 | Cell research |
| 2018 | High | During normal DNA replication, ATR is activated by ETAA1 to block the CDK1-directed FOXM1 phosphorylation switch that drives S/G2 transition. ATR inhibition prematurely activates FOXM1, deregulating the S/G2 transition and leading to early mitosis, underreplicated DNA, and DNA damage, establishing an intrinsic S/G2 checkpoint enforced by ATR. | PMID:30139873 | Science |
| 2017 | High | ATR promotes homologous recombination (HR) post-resection by stimulating the BRCA1-PALB2 interaction. ATR phosphorylates PALB2 at S59, and inhibition of CDK (which phosphorylates PALB2 S64) by ATR-mediated checkpoint facilitates BRCA1-PALB2 binding. PALB2-S59A/S64E mutant is defective for HR; S59E/S64A partially bypasses ATR requirement, establishing a CDK-to-ATR switch that couples checkpoint to HR. | PMID:28089683 | Molecular cell |
| 2003 | Medium | ATR kinase activity is required for the irradiation-induced relocalization of ATR and RPA from PML nuclear bodies to nuclear foci. A kinase-inactive ATR mutant fails to relocalize after damage and blocks RPA translocation in a cell-cycle-dependent manner. | PMID:12814551 | Current biology |
| 2021 | High | TopBP1 self-assembles into micrometer-sized nuclear condensates via liquid-liquid phase separation; this condensation amplifies ATR activity to phosphorylate Chk1 and slow replication forks. Single amino acid substitutions in the intrinsically disordered ATR activation domain disrupt TopBP1 condensation and ATR/Chk1 signaling. In vitro, purified TopBP1 undergoes phase separation at physiological conditions. | PMID:33503405 | Molecular cell |
| 2019 | High | ATR promotes the rupture of micronuclei (MN) during S phase by phosphorylating Lamin A/C at Ser395, which primes Ser392 for CDK1 phosphorylation and destabilizes the MN envelope. ATR or CDK1 inhibition reduces MN rupture, reduces cGAS activation, and compromises autophagic clearance of micronuclear DNA and NK cell-mediated killing of MN-bearing cells. | PMID:37788673 | Molecular cell |
| 2019 | High | ATR activates the MUS81 endonuclease-triggered feedback loop to protect the genome against R loops: R loop-induced reversed replication forks activate ATR-Chk1 in a MUS81-dependent manner (unlike activation by replication inhibitors). ATR then prevents excessive MUS81 cleavage of reversed forks, suppresses transcription-replication collisions, and promotes fork recovery and G2/M arrest. | PMID:31708417 | Molecular cell |
| 2003 | High | In Xenopus egg extracts, an ATR-dependent (but not ATM-dependent) DNA damage checkpoint blocks initiation of DNA replication by inhibiting Cdc7/Dbf4 kinase activity and preventing Cdc45 binding to chromatin. The checkpoint requires RPA loading on chromatin but not pre-RC assembly. | PMID:12535533 | Molecular cell |
| 2019 | High | ATR directly phosphorylates FANCI at serine residues 556, 559, and 565, stabilizing FANCI association with DNA and FANCD2. This phosphorylation stimulates mono-ubiquitination of both FANCI and FANCD2 while also inhibiting deubiquitination by USP1:UAF1, maintaining the active FA pathway. Phosphomimetic S559E/S565E mutants resist USP1:UAF1 deubiquitination. | PMID:32117957 | Frontiers in cell and developmental biology |
| 2016 | High | ATM and ATR kinases directly phosphorylate PALB2 at three N-terminal S/Q sites in response to genotoxic stress. A phospho-deficient PALB2 mutant fails to support RAD51 foci formation and is deficient in HDR, while a phosphomimetic version supports both, establishing PALB2 phosphorylation as a regulatory step in homology-directed repair downstream of ATR. | PMID:27113759 | EMBO reports |
| 2004 | Medium | ATR-mediated phosphorylation of Chk1 C-terminal residues relieves autoinhibition by disrupting an intramolecular interaction between the C-terminal autoinhibitory region (AIR) and the kinase domain, constituting the mechanism of Chk1 activation at the DNA replication checkpoint. | PMID:14767054 | Molecular biology of the cell |
| 2017 | Medium | DNA damage induces rapid accumulation of phosphoinositides (PPIs) at damage sites; nuclear PIP3 in complex with SF1, phosphorylated by IPMK, promotes nuclear actin assembly required for ATR recruitment. Sequestration of PPIs with nuclear-targeted PH domains, or depletion of IPMK or SF1, inhibits ATR recruitment and Chk1 activation after DNA damage, while ATM and DNA-PKcs are unaffected. | PMID:29242514 | Nature communications |
| 2016 | Medium | Centromeric repetitive DNA suppresses ATR checkpoint activation by preventing RPA hyper-loading on chromatin, as shown in Xenopus egg extract reconstitution of centromeric replication. Electron microscopy revealed topoisomerase I-dependent DNA loops embedded in an SMC2-4 protein matrix that prevent RPA accumulation and thus ATR signaling. | PMID:27111843 | Nature cell biology |
| 2013 | Medium | In Xenopus egg extracts, juxtaposition of a double-stranded DNA end with a short ssDNA gap triggers robust endogenous ATR and Chk1 activation in a manner dependent on both DNA-PKcs and ATR. DNA-PKcs primes ATR/Chk1 activation through phosphorylation of RPA32 and TopBP1 on this gapped-duplex structure. | PMID:23897887 | The Journal of cell biology |
| 2019 | Medium | ETAA1 and TOPBP1 share common structural motifs required for ATR activation: both AADs contain a predicted coiled-coil motif that is required for ATR activation in vitro and in cells, and for binding of the AADs to ATR. A conserved tryptophan in both AADs is also required for activation. | PMID:30940728 | The Journal of biological chemistry |
| 2019 | High | Quantitative phosphoproteomics in ETAA1- vs TOPBP1-deficient cells established that TOPBP1 is the primary ATR activator for replication stress responses, while ETAA1 specifically regulates mitotic ATR signaling. ETAA1-dependent ATR activation during mitosis is required for proper Aurora B kinase activity, chromosome alignment, and spindle assembly checkpoint function. | PMID:30755469 | The Journal of cell biology |
| 2020 | Medium | ATR inhibition in ETAA1-depleted cells (partial CDC7 inhibition model) unleashes CDK- and CDC7-dependent origin firing, driving cells into premature and defective mitosis. This establishes that ATR, activated mainly by ETAA1 under partial CDC7 inhibition, mediates an origin-firing checkpoint. | PMID:32877678 | Cell reports |
| 2023 | High | ATR protects ongoing and newly assembled replication forks through mechanistically distinct pathways: at ongoing forks, ATR inhibition increases MRE11- and EXO1-mediated nascent DNA degradation from PrimPol-generated ssDNA gaps and increases gap-dependent fork uncoupling; at new forks, ATR inhibition triggers MRE11- and CtIP-initiated template DNA degradation by EXO1. Electron microscopy showed ATR inhibition reduces reversed forks by increasing gap-dependent nascent DNA degradation. | PMID:37454295 | Cell reports |
| 2009 | Medium | Estrogen receptor alpha (ERα) inhibits ATR activity by activating PI3K/AKT signaling; AKT phosphorylates TopBP1 at Ser1159, preventing enhanced ATR-TopBP1 association after DNA damage. Estrogen also inhibits Claspin-Chk1 association via AKT phosphorylation of Chk1, blocking checkpoint signaling. | PMID:19477925 | Molecular biology of the cell |
| 2017 | Medium | In vaccinia virus-infected cells, ATR is activated in the cytoplasm early during infection at viral DNA factories. Canonical ATR pathway components (RPA, INTS7, Chk1, TOPBP1) are recruited to cytoplasmic viral factories. Pharmacological and RNAi inhibition of ATR or TOPBP1 suppresses viral genome replication; RPA and PCNA interact with the viral polymerase E9. | PMID:28467896 | Cell reports |
| 2023 | Medium | ADAR1 promotes ATR activation by interacting with TOPBP1 and facilitating its loading on perturbed replication forks by enhancing TOPBP1 association with RAD9 of the 9-1-1 complex. During replication inhibition, DNA-RNA hybrids compete with TOPBP1 for ADAR1 binding, translocating ADAR1 to R-loop regions where it recruits RNA helicases DHX9 and DDX21 to resolve R-loops, allowing TOPBP1 to stimulate ATR more efficiently. | PMID:37831098 | Nucleic acids research |
| 1999 | Medium | In mouse meiosis, ATR protein associates with chromosome cores and synaptonemal complexes, forming dense aggregates on the last chromosomes to complete pairing at the zygotene-pachytene transition. ATM-deficient spermatocytes accumulate large amounts of ATR. ATR does not co-localize with RAD51/DMC1 recombination foci, distinguishing its meiotic role from recombinase function. | PMID:10382071 | Chromosoma |
| 2018 | High | Germline-specific ATR deletion in male mice causes chromosome axis fragmentation and germ cell elimination at mid-pachynema. ATR is required for synapsis (independently of DSB formation), loading of RAD51 and DMC1 recombinases to DSBs, and regulation of recombination focus dynamics on synapsed and asynapsed chromosomes. | PMID:29976923 | Nature communications |
| 2018 | High | ATR, through its effector kinase CHK1, promotes efficient RAD51 and DMC1 assembly at RPA-coated resected DSB sites during meiosis. Hypomorphic ATR mutation and pharmacological ATR inhibition in cultured spermatocytes impair interhomolog connections and synapsis, and ATR promotes local accumulation of recombination markers on unsynapsed axes to favor homologous chromosome synapsis. | PMID:29977027 | Nature communications |
| 2020 | High | Cryo-EM structures of constitutively active Mec1(F2244L)-Ddc2 at 2.8 Å and wild-type Mec1-Ddc2 at 3.8 Å reveal the molecular basis for low basal activity (auto-inhibition) and the conformational changes required for Mec1/ATR activation. A single conserved mutation (F2244L in Mec1, corresponding to a conserved ATR residue) results in constitutive kinase activity. | PMID:33169019 | Nature structural & molecular biology |
| 2006 | High | The yeast 9-1-1 checkpoint clamp (Rad17/Mec3/Ddc1) loaded onto partial duplex DNA greatly activates Mec1 (ATR) kinase activity. Activated Mec1 phosphorylates Ddc1 and Mec3 subunits of the clamp, the Rad24 loader subunit, RPA subunits Rpa1 and Rpa2, and the effector kinase Rad53. The Ddc1 subunit mediates functional interactions with Mec1. | PMID:17189191 | Molecular cell |
| 2008 | High | Dpb11 (yeast TopBP1 ortholog) directly activates Mec1 (ATR) kinase in phosphorylating downstream effectors including Rad53 and RPA. DNA is not required for Dpb11-mediated activation. Dpb11 and yeast 9-1-1 independently activate Mec1 but show substantial synergism when combined. Mec1 phosphorylates Dpb11 in a positive feedback loop. | PMID:18922789 | The Journal of biological chemistry |
| 2008 | High | A C-terminal domain of Dpb11 (yeast TopBP1) associates with Mec1-Ddc2 and strongly stimulates Mec1 kinase activity in a Ddc2-dependent manner. Mec1 phosphorylates Dpb11, amplifying Dpb11's stimulatory effect on Mec1-Ddc2 kinase activity. Dpb11 is a functional ortholog of TopBP1, establishing conservation of the Mec1/ATR activation mechanism. | PMID:19028869 | Proceedings of the National Academy of Sciences |
| 2009 | High | Mrc1, a replication fork-associated adaptor protein, cooperates with Mec1 to activate Rad53 by facilitating a stronger enzyme-substrate interaction between Mec1 and Rad53, achieving >70-fold increase in Rad53 activation. Mrc1 does not increase Mec1 catalytic activity per se but promotes efficient Rad53 phosphorylation. The conserved C-terminal domain of Mrc1 is required for this function. | PMID:19457865 | The Journal of biological chemistry |
| 2011 | High | A ternary complex of Dpb11, Mec1, and Rad9 (adaptor/mediator) is required for efficient Rad9 phosphorylation by Mec1 in vitro and for checkpoint activation in vivo. CDK-mediated phosphorylation of Rad9 at two residues generates a binding site for Dpb11 BRCT repeats, enabling Rad9 recruitment into the ternary complex and restricting checkpoint signaling to S/G2 phases when CDK is active. | PMID:21946560 | The EMBO journal |
| 2015 | High | Mec1/ATR is highly active during normal (unperturbed) DNA replication, at levels comparable to or higher than replication stress conditions. This 'replication-correlated' Mec1 activity requires the 9-1-1 clamp and the Dna2 lagging-strand factor and is distinguishable from Mec1's checkpoint role in activating Rad53. | PMID:25752575 | Molecular cell |
| 2003 | Medium | Mec1 (ATR) stabilizes DNA polymerases alpha and epsilon at stalled replication forks (during HU treatment), a function requiring Sgs1 helicase but not Rad53 activation. Sgs1 is proposed to resolve aberrantly paired structures to maintain ssDNA for RPA and Mec1, promoting DNA polymerase association. | PMID:12912929 | The EMBO journal |
| 2001 | High | Mec1 and Rad53 checkpoint kinases are required to prevent irreversible collapse of replication forks in the presence of MMS (DNA alkylation). In checkpoint mutants, replication forks collapse at high rates while wild-type cells complete replication. The accelerated S-phase in checkpoint mutants is primarily due to inappropriate origin firing, not faster fork progression. | PMID:11484057 | Nature |
| 1998 | High | Mec1 and Rad53 checkpoint genes are required for inhibition of late-firing replication origins during S-phase stress (hydroxyurea treatment). In mec1 and rad53 mutants, late origins fire despite ongoing fork stalling from early origins, establishing these kinases as regulators of the intra-S-phase checkpoint controlling origin firing. | PMID:9783589 | Nature |
| 1999 | Medium | Mec1-dependent phosphorylation of Sir3 triggers its redistribution from telomeres to DNA double-strand breaks during S phase, enabling Sir3-mediated DSB repair. This relocalization requires both MEC1 and RAD9 and is S-phase specific. | PMID:10367890 | Cell |
| 2004 | Medium | The Mre11 complex and Exo1 function together to activate the Mec1 signaling pathway by generating long ssDNA tails at DSB ends, promoting Mec1 association with DSBs. The Ddc1-Mec3-Rad17 clamp associates with damage sites independently of Mre11/Exo1 function, establishing a two-step mechanism for Mec1 recruitment. | PMID:15509802 | Molecular and cellular biology |
| 2001 | Medium | Pie1 (yeast ATRIP ortholog) interacts physically with Mec1 in vivo; Pie1 is essential for cell growth and deletion causes checkpoint defects identical to mec1Δ, including loss of Rad53 hyperphosphorylation. Mec1 kinase activity is not affected by pie1Δ, indicating Pie1 regulates a function other than Mec1 kinase activity itself. | PMID:11154263 | Molecular and cellular biology |
| 2003 | Medium | Mec1 directly phosphorylates RPA1 (major site Ser178) and RPA2 in vitro. Mec1 and RPA are physically associated during unperturbed growth and after DNA damage. The phospho-deficient rfa1-S178A mutation reduces Mec1-RPA1 physical interaction and affects kinetics of RPA1 and Rad53 phosphorylation in vivo. | PMID:14642562 | DNA repair |
| 2005 | Medium | The Mec1/Rad53 checkpoint pathway regulates mitochondrial DNA (mtDNA) copy number in yeast by altering dNTP pools through ribonucleotide reductase (RNR) activity. Deletion of SML1 is epistatic to rad53Δ and rrm3Δ for mtDNA copy number regulation, placing these genes in the same pathway. | PMID:15829566 | Molecular biology of the cell |
| 2006 | Medium | Mec1-dependent phosphorylation promotes the association of the DNA polymerase zeta-Rev1 translesion synthesis complex with double-strand breaks. Rev1 plays a noncatalytic role in this association. This requires neither the Rad24 checkpoint-clamp loader nor Rad6-Rad18-mediated PCNA ubiquitination. | PMID:16546083 | Current biology |
| 2013 | Medium | Mec1 regulates resection of DSB ends: loss of Mec1 accelerates resection and reduces Rad9 loading at DSBs. A Mec1-ad mutant that increases Rad9 recruitment inhibits DSB resection by both Rad53-dependent and Rad53-independent mechanisms. Mec1 thereby coordinates its own activation with Tel1/ATM signaling by controlling ssDNA generation at DSBs. | PMID:24357557 | The EMBO journal |
| 2013 | Medium | ATR/Mec1 prevents lethal meiotic recombination initiation on partially replicated chromosomes through three mechanisms: inhibiting Mer2 phosphorylation by Cdc7 kinase, precluding chromosomal loading of Rec114 and Mre11, and lowering Spo11 abundance. Without this checkpoint, DSBs form on unreplicated DNA and frequently fail to repair, causing rapid loss of cell viability. | PMID:24137535 | eLife |
| 2014 | Medium | PP4 phosphatase (Pph3/Psy2 subunits) physically interacts with Mec1-Ddc2 in a manner mediated by Psy2 and Ddc2. PP4 dephosphorylates 94% of the substrates compromised by the mec1-100 mutation, including a phosphoacceptor site within Mec1 itself. Mutation of this Mec1 auto-phosphorylation site confers DNA damage sensitivity. | PMID:25533186 | Molecular cell |
| 2005 | Medium | Mec1/Ddc2 immune complexes can directly activate Rad53 through a phosphorylation-dependent mechanism at low Rad53 concentrations. Rad53 then autoactivates via an intermolecular autophosphorylation mechanism, achieving >9-fold increase in activity. DNA damage induces Rad53 oligomerization in vivo, supporting the trans-autophosphorylation model. | PMID:16365046 | The Journal of biological chemistry |

## Citations

- PMID:10367890
- PMID:10382071
- PMID:10485486
- PMID:11154263
- PMID:11484057
- PMID:11721054
- PMID:12535533
- PMID:12814551
- PMID:12912929
- PMID:14642562
- PMID:14767054
- PMID:15509802
- PMID:15829566
- PMID:16365046
- PMID:16530042
- PMID:16546083
- PMID:17189191
- PMID:18922789
- PMID:19028869
- PMID:19457865
- PMID:19477925
- PMID:21946560
- PMID:23897887
- PMID:24137535
- PMID:24267891
- PMID:24357557
- PMID:25533186
- PMID:25752575
- PMID:27111843
- PMID:27113759
- PMID:27723717
- PMID:28089683
- PMID:28467896
- PMID:29242514
- PMID:29271416
- PMID:29976923
- PMID:29977027
- PMID:30139873
- PMID:30755469
- PMID:30940728
- PMID:31708417
- PMID:32117957
- PMID:32877678
- PMID:33169019
- PMID:33503405
- PMID:37454295
- PMID:37788673
- PMID:37831098
- PMID:9783589
