---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CYP4B1
affinage_run_date: 2026-06-09T22:57:19
uniprot_accession: P13584
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 25
citation_count: 25
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for CYP4B1 (human)

## Current model (mechanistic narrative)

CYP4B1 is an extrahepatic cytochrome P450 monooxygenase that ω-hydroxylates medium-chain fatty acids and bioactivates protoxins and procarcinogens in tissues such as lung, kidney, and bladder [PMID:9737862, PMID:23748241, PMID:9310344]. A defining feature of the enzyme is its autocatalytic covalent attachment to heme: the I-helix Glu310 forms an ester linkage to the heme 5-methyl group through a perferryl-initiated carbocation mechanism, with the ester oxygen originating from Glu310 itself [PMID:12693958, PMID:17880109]. This covalent immobilization of Glu310, together with a narrow active-site cavity that restricts access of secondary C–H bonds, enforces the strong terminal (ω) hydroxylation regioselectivity seen for substrates such as octane and lauric acid [PMID:28167536, PMID:11456500]. Heme incorporation and catalytic competence additionally require an intact meander-region Pro-X-Arg motif, with Pro427 (human)/Pro422 (rabbit) and Arg424 both essential [PMID:9737862, PMID:12639503]. Catalytically, CYP4B1 converts the lung toxin 4-ipomeanol and related N-alkyl-3-furancarboxamides to reactive enedial intermediates that covalently bind cellular macromolecules and cause cytotoxicity, and it mutagenically activates aromatic amine bladder carcinogens; gene knockout abolishes 4-ipomeanol bioactivation and toxicity in vivo [PMID:15892579, PMID:23748241, PMID:9310344, PMID:31799839]. Human CYP4B1 is naturally catalytically inactive owing to a P427S substitution that arose alongside several other independent ape-lineage inactivating mutations; reverting these changes, or re-engineering ~12 key residues onto the human enzyme, restores full activity [PMID:25247810, PMID:40577420]. Lung-selective transcription is governed by synergistic Sp1-dependent proximal and lung-specific distal promoter elements, and expression is inducible by hypoxia (HIF-1/AP-1/NF-κB) and by TSH signaling through PI3K/AKT/CREB [PMID:15048876, PMID:15900016, PMID:40056338].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016491 oxidoreductase activity
- **localization:** GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-1430728 Metabolism, R-HSA-9748784 Drug ADME, R-HSA-1643685 Disease
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | High | A meander region proline residue (Pro427 in human, Pro422 in rabbit CYP4B1) is critical for heme incorporation. Site-directed mutagenesis showed that Ser427→Pro reversion in human CYP4B1 conferred heme binding and lauric acid ω-hydroxylase activity, while Pro422→Ser in rabbit CYP4B1 abolished heme incorporation and activity. Both CYP4B1(Pro) variants preferentially ω-hydroxylated medium-chain fatty acids (C8–C12) but did not hydroxylate testosterone. | PMID:9737862 | Biochemistry |
| 2003 | High | Glu310 in the I-helix of rabbit CYP4B1 is the site of covalent ester linkage to the heme 5-methyl group. Mutation of E310 to G, A, or D abolished covalent heme binding; the D310 mutant accumulated a monohydroxyheme intermediate (acid-dissociable, +16 amu). H2(18)O labeling showed ~0.8:1 incorporation of 18O into monohydroxyheme from the D310 mutant. The mechanism most likely involves a carbocation porphyrin intermediate. | PMID:12693958 | Biochemistry |
| 2007 | High | The oxygen atom in the covalent ester linkage between heme 5-hydroxymethyl and Glu310 originates from Glu310 itself (not from water or O2). 18O-labeled glutamate was incorporated into CYP4B1 and traced into 5-hydroxyheme upon base hydrolysis, supporting a perferryl-initiated carbocation mechanism for autocatalytic covalent heme formation. | PMID:17880109 | Biochemistry |
| 2017 | High | Crystal structure of rabbit CYP4B1 complexed with octane revealed a narrow active-site cavity that positions the terminal carbon for ω-hydroxylation by limiting access of secondary C-H bonds. Glu310 autocatalytically forms an ester bond with heme 5-methyl, immobilizing the residue to constrain substrate orientation. E310A mutation decreased ω-hydroxylation preference; E310D and E310Q reduced overall rates. The heme 7-propionate and a conserved helix-I motif provide additional substrate-positioning restraints. | PMID:28167536 | The Journal of biological chemistry |
| 2005 | High | Rabbit CYP4B1 bioactivates 4-ipomeanol (IPO) via an enedial reactive intermediate. Coincubation with N-acetyl cysteine and N-acetyl lysine yielded a major NADPH- and CYP4B1-dependent N-substituted cysteinyl pyrrole adduct of IPO, characterized by high-resolution MS and 2D NMR. Purified native and recombinant rabbit CYP4B1 produced this adduct at 600–700 nmol/nmol P450/30 min. Several human liver P450s (CYP1A2, 2C19, 2D6, 3A4) also formed the same adduct at >100 nmol/nmol/30 min. | PMID:15892579 | Chemical research in toxicology |
| 1993 | High | In rats, pulmonary CYP4B1 is the predominant enzyme responsible for bioactivation of 4-ipomeanol (IPO) in vivo. Pretreatment with p-xylene (a CYP4B1 inhibitor) reduced lung microsomal N-hydroxylation of 2-aminofluorene, decreased IPO toxicity 8-fold, and reduced covalent binding of [14C]-IPO to lung microsomal protein. Anti-CYP4B1 antibody blocked IPO covalent binding in vitro; antibodies against CYP2B1 or CYP1A1 had no effect. | PMID:8248926 | Toxicology and applied pharmacology |
| 2013 | High | Cyp4b1 null mice generated by targeted gene disruption show that CYP4B1 is essential for IPO bioactivation and toxicity in vivo. Pulmonary and renal microsomes from Cyp4b1(−/−) mice bioactivated IPO at <10% of wild-type rates; IPO administration caused characteristic lung (and lesser kidney) lesions in wild-type mice that were completely absent in null mice. | PMID:23748241 | Toxicological sciences |
| 1997 | High | CYP4B1 is responsible for mutagenic activation of aromatic amine bladder carcinogens (2-naphthylamine, DMAB, DCB) in rodent bladder and kidney. Rat CYP4B1 had the highest activity toward DMAB and DCB among ten rat P450s tested. Lauric acid (a CYP4B1 substrate) and anti-Cyp4b1 antibody inhibited mutagenic activation in microsomes. CYP4B1 protein and mRNA were detected in rat bladder epithelium. | PMID:9310344 | Biochemical pharmacology |
| 1995 | High | Mouse CYP4B1 (cloned from kidney) is the principal enzyme for mutagenic activation of 3-methoxy-4-aminoazobenzene (3-MeO-AAB), 2-aminofluorene, and 2-aminoanthracene. Anti-mouse Cyp4b1 antibody completely inhibited 3-MeO-AAB activation in male mouse renal microsomes. The cDNA-deduced protein (511 aa) shares 84–90% identity with rat, rabbit, and human CYP4B1. | PMID:7639529 | Archives of biochemistry and biophysics |
| 2001 | Medium | The active site of rabbit CYP4B1 is considerably more restricted than that of CYP2B1. Oxidation of cumene by CYP4B1 yielded the thermodynamically disfavored ω-hydroxy product (2-phenyl-1-propanol) with (S)-selectivity. Deuterium isotope effect studies with xylene, naphthalene, and biphenyl probes showed that rapid equilibration between two methyl groups >6 Å apart is impeded in CYP4B1, whereas CYP2B1 allows equilibration for groups up to 8 Å apart. CYP4B1 did not produce heme pyrrole migration products on reaction with phenyldiazene, distinguishing it from CYP2B1 and CYP102. | PMID:11456500 | Biochemistry |
| 2003 | Medium | Rabbit CYP4B1 expressed in E. coli with modified N-terminus reaches up to 660 nmol/L and has >98.5% of its heme covalently linked to the protein backbone. Covalently heme-bound holoenzyme exhibits similar rates and regioselectivities of lauric acid hydroxylation as partially heme-processed enzyme from insect cells, demonstrating covalent heme does not impair catalysis. | PMID:12859977 | Archives of biochemistry and biophysics |
| 2001 | Medium | Human CYP4B1 expressed as a fusion protein with NADPH-P450 reductase in yeast (and in a transgenic mouse liver) catalyzes ω-hydroxylation of lauric acid and activates 2-aminofluorene to mutagenic compounds, providing the first experimental demonstration of catalytic activity of the human enzyme (when expressed in a non-human cellular context). | PMID:11396967 | Biochemical and biophysical research communications |
| 2015 | High | A proline at meander position 427 (human) / 422 (rabbit) is required for protein stability and 4-IPO bioactivation of human CYP4B1. The native human Ser427 renders the enzyme unable to bioactivate 4-IPO and causes no cytotoxicity. Systematic substitution mapping identified 18 rabbit amino acids important for high 4-IPO metabolizing activity; introduction of 12 of these (clustering in the B-C loop through F-helix regions) into p.S427P human CYP4B1 generated a mutant (P+12) as stable and active as wild-type rabbit CYP4B1. | PMID:25247810 | The Biochemical journal |
| 2003 | Medium | Mutation of Arg424 (the distal Arg of the meander Pro-X-Arg motif) in rabbit CYP4B1 to Leu, but not His, abolished lauric acid hydroxylase activity and the ability to generate a reduced-CO binding spectrum, confirming that this Arg residue is required for CYP4B1 heme binding and catalytic function. | PMID:12639503 | Toxicology and applied pharmacology |
| 2001 | Medium | CYP4B1 expression in rat bladder is androgen-regulated: expression increases with male development, mature males show higher bladder CYP4B1 than females, castration decreases CYP4B1 mRNA, and testosterone treatment partially restores it. | PMID:11311483 | Cancer letters |
| 2004 | Medium | The CYP4B1 promoter in rabbit corneal epithelial cells is induced by hypoxia via HIF-1, AP-1, and NF-κB transcription factor binding sites. EMSA demonstrated sequence-specific HIF-1 binding to the CYP4B1 promoter that was enhanced by hypoxia; AP-1 and NF-κB binding was also increased. Luciferase reporter assays with CYP4B1 promoter fragments confirmed hypoxia-induced transcription. | PMID:15048876 | Journal of cellular biochemistry |
| 2005 | Medium | CYP4B1 lung-selective expression is controlled by a proximal element (−139 to −45) with functional Sp1/Sp3 binding sites and a distal lung-specific element (−1087 to −1008) that bind lung but not hepatic nuclear proteins. Sp1-dependent synergistic regulation requires both elements in lung-derived cells. ChIP showed Sp1 binds CYP4B1 proximal element in human lung tissue but not liver. A negatively acting element (−457 to −216) suppresses expression in hepatic cells. | PMID:15900016 | Drug metabolism and disposition |
| 2003 | Medium | The mouse Cyp4b1 gene (12 exons, ~23 kb) has its transcription start site 34 bp upstream of the ATG. Androgen responsiveness was demonstrated by co-transfection with an androgen receptor expression vector in the presence of androgens activating a 1.8-kb 5′-flanking region, which contains a TATA box-like sequence and a minimal 98-bp fragment sufficient for basal transcription. | PMID:12849993 | Biochemical and biophysical research communications |
| 2019 | Medium | CYP4B1 bioactivates a series of N-alkyl-3-furancarboxamide IPO analogs via an enedial reactive intermediate (the same mechanism as IPO). A parabolic relationship between alkyl chain length (C1–C8) and cytotoxicity / reactive intermediate formation was established: C3–C6 analogs had LD50 ≈ 5 μM. Shorter chain compounds had lower affinity; longer chain compounds underwent preferential ω-hydroxylation, reducing enedial formation. N-pentyl-3-furancarboxamide showed modest time-dependent CYP4B1 inhibition abolished by nucleophile trapping, demonstrating reactive intermediate escape from the active site. | PMID:31799839 | Chemical research in toxicology |
| 2017 | Medium | Perilla ketone is the tightest spectral binder to CYP4B1 among tested furan analogs but is also the most extensively metabolized by oxidative processes to non-reactive products. Recombinant human CYP4B1 (13-amino-acid substitution variant) and rabbit CYP4B1 were expressed in E. coli; spectral binding affinities and oxidative metabolism of furan analogs were determined, and human HepG2 cell cytotoxicity assays identified new pro-toxicant substrates. | PMID:28073960 | Protein engineering, design & selection |
| 2006 | Low | CYP4B1 immunoreactivity in rat nasal respiratory mucosa appears in the lumens of Bowman's gland ducts and in secretory granules, as well as on the mucosal surface, suggesting the enzyme may be secreted rather than exclusively intracellular. | PMID:16788951 | Journal of biochemical and molecular toxicology |
| 2025 | Medium | TSH upregulates CYP4B1 expression in cardiomyocytes via the PI3K/AKT/CREB signaling pathway; CREB binds the CYP4B1 promoter to drive transcription, and CYP4B1 knockdown represses TSH-induced cardiomyocyte hypertrophy. Cardiac-specific TSHR knockout reduced ISO-induced cardiac hypertrophy in vivo. | PMID:40056338 | Journal of endocrinological investigation |
| 2025 | High | Loss of CYP4B1 catalytic activity in apes and humans occurred through at least five independent inactivating amino acid changes: p.P427S (common to all apes/humans), p.V71G (Denisovans), p.R106C, p.R244H, and a gorilla-specific exon deletion. Functional analysis showed each change negatively impacts enzyme activity, and reversion of individual mutations restored 4-ipomeanol bioactivation and lauric acid hydroxylation activity in primate CYP4B1 orthologs. | PMID:40577420 | PLoS genetics |
| 2015 | Medium | Human CYP4B1 produces two major isoforms differing by a serine 207 insertion (insSer207) due to an additional splice acceptor site in frame at the intron5-exon6 boundary, with the insSer207 isoform being dominant (76%) in humans. Experimental introduction of insSer207 into both native rabbit and human CYP4B1 did not affect 4-ipomeanol metabolizing activity or protein stability, establishing that this insertion is functionally neutral. | PMID:26355749 | PloS one |
| 2025 | Low | CYP4B1 suppresses JAK-STAT3 signaling in cardiomyocytes and lung cancer cells; its expression is regulated by a novel distal enhancer (1p-Enh) via chromatin looping. Prolonged NNK (tobacco carcinogen) exposure suppresses 1p-Enh activity and downregulates CYP4B1. CYP4B1 overexpression attenuated Ang II-induced cardiac hypertrophy and inhibited migration, invasion, and proliferation of lung cancer cells. | PMID:40924729 | PloS one |

## Citations

- PMID:11311483
- PMID:11396967
- PMID:11456500
- PMID:12639503
- PMID:12693958
- PMID:12849993
- PMID:12859977
- PMID:15048876
- PMID:15892579
- PMID:15900016
- PMID:16788951
- PMID:17880109
- PMID:23748241
- PMID:25247810
- PMID:26355749
- PMID:28073960
- PMID:28167536
- PMID:31799839
- PMID:40056338
- PMID:40577420
- PMID:40924729
- PMID:7639529
- PMID:8248926
- PMID:9310344
- PMID:9737862
