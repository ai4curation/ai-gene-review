---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP2A1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O14983
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 31
citation_count: 31
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP2A1 (human)

## Current model (mechanistic narrative)

ATP2A1 encodes SERCA1, the fast-twitch skeletal muscle sarcoplasmic/endoplasmic reticulum Ca2+-ATPase that clears cytosolic Ca2+ into the SR lumen to drive muscle relaxation, as established by loss-of-function models in which SERCA1-null mice fail diaphragm contraction and zebrafish atp2a1 mutants show slowed cytosolic Ca2+ decay and sustained muscle co-contraction [PMID:12556521, PMID:15469975]. The pump cycles between E1Ca2 and E2 conformations through large rigid-body motions of its N and A domains, with a side-by-side pair of transmembrane Ca2+-binding sites built from M4, M5 and M6 helices [PMID:9789547, PMID:14507684]; pharmacological inhibitors such as 4-aminoquinolines and clotrimazole act by stabilizing an E2 state that blocks the E2→E1·Ca2 transition [PMID:21914795]. SERCA1 activity is tuned by a network of small transmembrane regulators—sarcolipin and phospholamban lower apparent Ca2+ affinity (sarcolipin additionally raising Vmax), small ankyrin 1 (sAnk1) binds SERCA1 directly and assembles three-way complexes that relieve sarcolipin inhibition, and the muscle-enriched micropeptide MCARE activates the pump by competitively antagonizing the inhibitor myoregulin [PMID:9575189, PMID:17616528, PMID:7651372, PMID:26405035, PMID:28487373, PMID:41372236]. Its ER residence is set by an N-terminal retrieval signal in residues 1–211, and its expression is driven by Ebf factors cooperating with MyoD [PMID:12585965, PMID:24786561]. Loss-of-function or misfolding mutations in ATP2A1 cause autosomal recessive Brody disease in humans and pseudomyotonia in cattle, with misfolded-but-catalytically-active mutants such as Arg164His cleared by the ubiquitin-proteasome system and rescuable by proteasome inhibition or CFTR correctors [PMID:8841193, PMID:10914677, PMID:18786632, PMID:25288803, PMID:41206505]. Aberrant SERCA1 splicing also generates pathology: MBNL1 sequestration in myotonic dystrophy excludes exon 22, and C-terminally truncated S1T variants that retain only partial Ca2+-binding residues form ER-localized leak channels at ER–mitochondria microdomains that deplete ER Ca2+, drive mitochondrial Ca2+ overload, ER stress, and apoptosis [PMID:11402072, PMID:19061639, PMID:17728322].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005215 transporter activity, GO:0140657 ATP-dependent activity, GO:0016787 hydrolase activity
- **localization:** GO:0005783 endoplasmic reticulum, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-397014 Muscle contraction, R-HSA-1643685 Disease, R-HSA-382551 Transport of small molecules
- **partners:** SLN, PLN, SANK1, MCARE, MYOREGULIN, MBNL1, FAM134B
- **complexes:** SERCA1-sarcolipin-sAnk1 complex, SERCA1-phospholamban-sAnk1 complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | High | Sarcolipin (SLN) co-localizes with SERCA1 in the ER membrane and regulates its activity: co-expression decreases apparent Ca2+ affinity of SERCA1 but stimulates maximal Ca2+ uptake rates (Vmax). The conserved C-terminal domain of SLN is critical for its function, and SLN and phospholamban (PLN) have different mechanisms of interaction with SERCA1 (additive regulatory effects when both co-expressed). Reduced SLN protein (40% decrease) in chronically stimulated fast-twitch muscle accounts for decreased SERCA1 activity. | PMID:9575189 | The Journal of biological chemistry |
| 1996 | High | Mutations in ATP2A1 (encoding SERCA1) cause Brody disease via autosomal recessive inheritance. Three mutations identified: one at the splice donor site of intron 3 and two leading to premature stop codons that truncate SERCA1 and delete essential functional domains, resulting in reduced Ca2+ uptake and Ca2+-ATPase activity in sarcoplasmic reticulum. | PMID:8841193 | Nature genetics |
| 2000 | High | The missense mutation Pro789Leu in SERCA1 (ATP2A1) causes Brody disease by producing near-complete loss of Ca2+ transport activity due to reduced Ca2+ affinity when expressed in HEK-293 cells. By contrast, Arg819Cys mutation showed near-normal Ca2+ transport activity and was not causal. This demonstrates the importance of functional testing for SERCA1 mutants. | PMID:10914677 | Human genetics |
| 1998 | High | Alanine-scanning mutagenesis of transmembrane helices M4, M5, M6, and M8 of SERCA1 revealed mutation-sensitive patches in M4, M5, and M6 but not M8. A six-residue motif (E/D)GLPA(T/V) in M4 and M6 and its counterpart in M5 are critical for Ca2+ binding. Site-directed disulfide mapping showed M4 and M6 associate as a right-handed coiled-coil, supporting a 'side-by-side' model for two Ca2+ binding sites. | PMID:9789547 | Acta physiologica Scandinavica. Supplementum |
| 2001 | High | Two SERCA1 splice variants (S1Ts) resulting from exon 4 and/or exon 11 splicing encode C-terminally truncated proteins with only one Ca2+-binding residue that cannot pump calcium. These S1T proteins: (1) localize to the ER membrane (co-localizing with SERCA2b); (2) form homodimers; (3) reduce ER Ca2+ concentration and reverse ER Ca2+ elevation caused by full-length SERCA1 or SERCA2b by increasing ER Ca2+ leakage (consistent with cation channel formation by S1T homodimers); (4) significantly induce apoptosis when overexpressed in liver-derived cells. | PMID:11402072 | The Journal of cell biology |
| 2000 | Medium | The HBV X gene promoter cis-activates chimeric HBV X/SERCA1 transcripts with splicing of SERCA1 exon 11, producing C-terminally truncated SERCA1 proteins that form dimers, localize to the ER, cause ER Ca2+ depletion, and induce cell death. These effects are attributable to the SERCA (not viral) moiety of the chimeric proteins. | PMID:10871838 | Oncogene |
| 2008 | High | The truncated SERCA1 variant S1T localizes to ER-mitochondria microdomains, causes ER Ca2+ depletion via increased Ca2+ leak, increases the number of ER-mitochondria contact sites, inhibits mitochondria movements, and increases Ca2+ transfer to mitochondria, thereby activating the mitochondrial apoptotic pathway and amplifying ER stress through the PERK-eIF2α-ATF4-CHOP pathway. S1T knockdown prevents ER stress, mitochondrial Ca2+ overload, and apoptosis. | PMID:19061639 | Molecular cell |
| 2003 | High | Targeted disruption of ATP2A1 (SERCA1-null mice) reduces Ca2+ transport activity in diaphragm and skeletal muscle by 80% compared to wild-type. SERCA1-null mice show progressive cyanosis and respiratory failure shortly after birth due to impaired diaphragm muscle contractile function. No compensatory increases in other Ca2+ handling proteins are detected. SERCA1 expression is largely restricted to type II fibers predominating in mouse diaphragm. | PMID:12556521 | The Journal of biological chemistry |
| 2004 | High | In zebrafish, a loss-of-function mutation in atp2a1 (encoding SERCA1) causes the 'accordion' phenotype: bilateral trunk muscle co-contractions due to impaired muscle relaxation. In vivo Ca2+ imaging showed slower cytosolic Ca2+ decay in mutant muscle, confirming defective Ca2+ re-uptake into the SR as the mechanism. | PMID:15469975 | Development (Cambridge, England) |
| 2003 | Medium | Normal mode analysis of SERCA1 crystal structures (E1Ca2 and E2TG states) revealed that the N and A domains undergo the largest conformational movements during the transport cycle and behave as rigid bodies, while the P domain is highly flexible. Three low-frequency modes are sufficient to describe the E1Ca to E2TG transition, involving closure of the cytoplasmic headpiece and displacement of the L7-8 lumenal loop. | PMID:14507684 | Biophysical journal |
| 2007 | High | MBNL1 binds to 'YGCU(U/G)Y' motifs downstream of SERCA1 exon 22 (specifically the 2nd and 3rd motifs in intron 22) and positively regulates exon 22 inclusion. In DM1, sequestration of MBNL1 into expanded CUG repeat DMPK mRNA causes exclusion of SERCA1 exon 22, producing aberrant SERCA1 transcripts that affect Ca2+ regulation in the sarcoplasmic reticulum. | PMID:17728322 | Human molecular genetics |
| 2007 | High | The conserved C-terminal Tyr29 and Tyr31 residues of sarcolipin directly interact with SERCA1a at the luminal face. The peptide NAc-RSYQY representing this region binds SERCA1 and reduces Vmax for Ca2+ transport and inhibits ATP hydrolysis (IC50 ~200 µM). Native aromatic residues are essential for optimal inhibitory activity. | PMID:17616528 | The Journal of biological chemistry |
| 2003 | High | The N-terminal segment of SERCA1 (residues 1–211, containing transmembrane helices M1 and M2) contains an ER-retrieval signal. Chimeras containing the SERCA1 N-terminus localized to the ER, while those with the PMCA3 N-terminus escaped the ER. SERCA1 is maintained in the ER by a retrieval process (co-localization with ERGIC53). | PMID:12585965 | The Biochemical journal |
| 1995 | Medium | Phospholamban (PLN), when stably transfected into C2C12 fast-twitch skeletal muscle cells expressing endogenous SERCA1, inhibits SERCA1 activity by decreasing its Ca2+ affinity (apparent Km shifted from 0.27 to 0.41 µM) at low Ca2+ concentrations in the native membrane environment. | PMID:7651372 | Molecular and cellular biochemistry |
| 2008 | Medium | A missense mutation in ATP2A1 exon 6 (c.491G>A; p.Arg164His) causes congenital pseudomyotonia in Chianina cattle by reducing SERCA1 activity by ~70%. Arg164 is a functionally important and strongly conserved residue of SERCA1. | PMID:18786632 | Genomics |
| 2008 | Medium | The Arg164His SERCA1 mutant (bovine pseudomyotonia) shows selective reduction of SERCA1 protein in SR membranes despite normal mRNA levels, without significant change in Ca2+-dependency of residual ATPase activity and without compensatory upregulation of SERCA2. The protein reduction (not catalytic deficiency) accounts for the reduced activity. | PMID:19116366 | The American journal of pathology |
| 2014 | High | The Arg164His SERCA1 mutant (Chianina pseudomyotonia) is degraded by the ubiquitin-proteasome system (UPS). Treatment with proteasome inhibitor MG132 rescues expression level and membrane localization of the mutant in a heterologous cellular model. The rescued mutant retains normal Ca2+ homeostasis maintenance ability. Ex vivo skeletal muscle fibers from affected animals confirmed these findings, indicating the mutation causes misfolding rather than catalytic inactivation. | PMID:25288803 | The Journal of biological chemistry |
| 2014 | High | Transcription factors Ebf3 and Ebf1 cooperate with MyoD to directly regulate Atp2a1 (SERCA1) expression in skeletal muscle. Ebf3 binds directly to the Atp2a1 promoter and synergizes with MyoD for Atp2a1 induction. In Ebf3-null mice, SERCA1 is downregulated in the diaphragm, causing impaired Ca2+ efflux-related muscle function; transgenic SERCA1 expression rescues this phenotype. | PMID:24786561 | Nature communications |
| 2015 | High | Small ankyrin 1 (sAnk1) interacts specifically with SERCA1 via its transmembrane domain and its cytoplasmic domain. This interaction is demonstrated in native SR vesicles from rabbit skeletal muscle and in transfected COS7 cells. sAnk1 co-expression reduces the apparent Ca2+ affinity of SERCA1 but the effect is smaller than sarcolipin. Replacement of all TM amino acids with leucines reduces binding ~2-fold and abolishes the effect on SERCA1 activity. | PMID:26405035 | The Journal of biological chemistry |
| 2017 | High | sAnk1 and SLN interact directly and form a three-protein complex with SERCA1 in the SR membrane. SLN promotes the interaction between sAnk1 and SERCA1. When sAnk1 and SLN are co-expressed with SERCA1, sAnk1 ablates SLN's inhibitory effect on SERCA1 activity. The sAnk1-SLN interaction does not require endogenous SERCA2. | PMID:28487373 | The Journal of biological chemistry |
| 2015 | Medium | SERCA1a has approximately double the ATPase and Ca2+ uptake activity of SERCA1b when overexpressed in cells, despite similar affinities for ATP and Ca2+. SERCA1b is more sensitive to the inner microsomal environment. SERCA1b protein is highly expressed in DM1 muscle tissue, predominantly in fast-twitch fibers. | PMID:26170059 | Biochimica et biophysica acta |
| 2011 | High | 4-aminoquinoline derivatives (NF1442 and NF1058) and clotrimazole inhibit SERCA1 by stabilizing an E2 state that interferes with Ca2+ binding and the E2→E1·Ca2 transition required for phosphoenzyme formation by ATP, but this E2 state retains the ability to form E2-P by reacting with Pi. This is mechanistically distinct from thapsigargin, which also inhibits Pi-dependent phosphorylation. | PMID:21914795 | The Journal of biological chemistry |
| 2003 | Medium | SERCA1 (RyR1/SERCA1 cross-talk): In heavy SR vesicles, SERCA1 ATPase catalytic activity is well coordinated to RyR1 activation/inactivation states. Ryanodine-induced Ca2+ channel leak activates SERCA1 in the absence of measurable bulk Ca2+ increase, suggesting SERCA1 pumps sense Ca2+ ions exiting RyR1 cytoplasmic openings. Conversely, RyR1 activation is dependent on SERCA1 activity; at threshold luminal Ca2+ load, RyR1-induced Ca2+ release produces transient reversal of SERCA1 catalytic activity. | PMID:12733821 | Canadian journal of physiology and pharmacology |
| 2000 | Medium | The rat SERCA1 5' flanking region contains weight-bearing responsive elements. Specific CACC box at -1262 and a nearby E-box at -1248 are necessary and sufficient for transcriptional activation by muscle unloading. Both elements together are required to activate transcription; trimerized CACC sites alone are insufficient. | PMID:10811813 | The Journal of biological chemistry |
| 2018 | Medium | The ER-localized autophagy protein EPG-3/VMP1 regulates ER contacts with other organelles (phagophores, lipid droplets, mitochondria, endolysosomes) by activating SERCA (ATP2A/SERCA) calcium channel activity. Downstream, calmodulin (CALM) acts as a calcium effector controlling PIK3C3/VPS34 PI3-kinase activity to maintain ER contacts. | PMID:29494262 | Autophagy |
| 2012 | Medium | PKC signaling regulates alternative splicing of SERCA1. PMA treatment regulates SERCA1 exon splicing in HEK293 cells; prolonged PMA (48h) normalizes SERCA1 splicing while short treatment (1.5h) promotes aberrant splicing. Both effects are abolished by PKC inhibitor Ro 31-8220. RNAi knockdown of PKCβII and PKCθ mimics prolonged PMA treatment (normalized splicing). | PMID:22609207 | Biochemical and biophysical research communications |
| 2025 | High | A novel small transmembrane protein MCARE (muscle-enriched Ca2+ regulator), predominantly expressed in fast-twitch muscles, enhances SERCA1 function by competitively inhibiting myoregulin (a muscle-specific micropeptide that suppresses SERCA1 activity). MCARE-mediated SERCA1 activation facilitates Ca2+ clearance from the cytoplasm and accelerates muscle relaxation. Mcare-deficient mice show muscular dystrophy-like symptoms (progressive muscle wasting, reduced strength, increased susceptibility to exercise-induced damage, rippling muscle contractions) in fast-twitch muscles. | PMID:41372236 | Nature communications |
| 2025 | Medium | The juxtamembrane region of sAnk1 cytoplasmic domain (residues K38, H39, H41) and hydrophobic residues R64-K73 mediate binding to SERCA1. The cytoplasmic domain alone (sAnk1(29-155)) does not inhibit SERCA1 Ca2+-ATPase activity, but the WT juxtamembrane sequence is required for the inhibitory activity of full-length sAnk1. Binding affinity of sAnk1(29-155) for SERCA1 is 444 nM by blot overlay. | PMID:39863105 | The Journal of biological chemistry |
| 2025 | Medium | sAnk1 associates with phospholamban (PLN) and forms a three-way complex with PLN and SERCA1, as shown by co-IP and BiFC in COS7 cells and confirmed by AFRET. Unlike its effect on SLN inhibition, sAnk1 does not ablate PLN's inhibition of SERCA1 activity. Modeling suggests PLN binds SERCA1 first, then sAnk1 binds PLN; the interactions of PLN, SLN, and sAnk1 with SERCA1 are mechanistically distinct. | PMID:40998301 | Biochemistry |
| 2025 | Medium | FAM134B short isoform (FAM134B-S), an ER-phagy receptor induced by statins via the mevalonate pathway and SREBPs, interacts with SERCA1 and promotes its autophagic degradation (SR-phagy). This degradation mechanism contributes to statin-associated muscle symptoms and myotoxicity. FAM134B plays a role in maintaining skeletal muscle integrity under both steady-state and statin-treated conditions in human iPS-derived myocytes and mice. | PMID:bio_10.1101_2025.11.26.690680 | bioRxiv |
| 2025 | Medium | CFTR correctors, particularly C17, rescue SERCA1 missense mutants (Brody myopathy/bovine pseudomyotonia) both in vitro and in vivo by counteracting premature proteasomal degradation of misfolded-but-catalytically-active SERCA1 mutant proteins. This identifies UPS-mediated degradation of misfolded SERCA1 as the shared pathogenetic mechanism with cystic fibrosis. | PMID:41206505 | Human molecular genetics |

## Citations

- PMID:10811813
- PMID:10871838
- PMID:10914677
- PMID:11402072
- PMID:12556521
- PMID:12585965
- PMID:12733821
- PMID:14507684
- PMID:15469975
- PMID:17616528
- PMID:17728322
- PMID:18786632
- PMID:19061639
- PMID:19116366
- PMID:21914795
- PMID:22609207
- PMID:24786561
- PMID:25288803
- PMID:26170059
- PMID:26405035
- PMID:28487373
- PMID:29494262
- PMID:39863105
- PMID:40998301
- PMID:41206505
- PMID:41372236
- PMID:7651372
- PMID:8841193
- PMID:9575189
- PMID:9789547
- PMID:bio_10.1101_2025.11.26.690680
