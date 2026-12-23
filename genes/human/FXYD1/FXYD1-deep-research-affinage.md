---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/FXYD1
affinage_run_date: 2026-06-14T21:07:21+00:00
uniprot_accession: O00168
self_evaluation_pairwise: win
faith_pct: 
n_discoveries: 23
citation_count: 23
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for FXYD1 (human)

## Current model (mechanistic narrative)

FXYD1 (phospholemman, PLM) is a single-span sarcolemmal protein that serves as the central regulatory hub coupling intracellular signaling to Na+ and Ca2+ homeostasis in cardiac, skeletal, and vascular tissue by tuning the activity of the Na/K-ATPase (NKA) and the Na+/Ca2+ exchanger NCX1 [PMID:16100047, PMID:17095720, PMID:17446450]. PLM physically associates with NKA alpha1, alpha2, and alpha3 isoforms through its transmembrane domain, forming 1:1 complexes, and in its unphosphorylated state tonically inhibits the pump; its cytoplasmic C-terminal tail carries the regulatory phosphosites Ser-63 and Ser-68, where PKC phosphorylates both and PKA phosphorylates only Ser-68 [PMID:7999001, PMID:12657675, PMID:19638348]. Phosphorylation at either Ser-63 or Ser-68 is necessary and sufficient to relieve PLM-mediated inhibition: PKA-driven Ser-68 phosphorylation raises the apparent Na+ affinity of both alpha1 and alpha2 isozymes, while PKC additionally increases Vmax selectively for alpha2, and these phosphorylation events reduce the physical NKA–PLM interaction [PMID:16943195, PMID:17991751, PMID:20861470]. The same C-terminal tail allows Ser-68-phosphorylated PLM to inhibit NCX1, establishing PLM as a coordinator of pump and exchanger activity [PMID:17446450]. PLM exists as both NKA-associated monomers and a separate pool of oligomers (≥3 monomers) that do not regulate the pump, with transmembrane residue L30 governing tetramerization [PMID:23532852, PMID:27718550], and its surface trafficking requires co-expression with NKA [PMID:22535957]. Beyond phosphorylation, PLM is regulated by palmitoylation, which inhibits NKA and is reversed by a glutathione-dependent peroxiredoxin 6 thioesterase reaction [PMID:38236777], and nitric oxide activates NKA through a PKCε–PLM phosphorylation cascade [PMID:23612119]. Genetic abolition of PLM phosphorylation causes Na+ overload, impaired NCX, exacerbated cardiac hypertrophy after pressure overload, enhanced vascular constriction, and hypertension, and a human R70C coding variant that blocks Ser-68 phosphorylation associates with elevated blood pressure [PMID:25103111, PMID:33334125].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098772 molecular function regulator activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-162582 Signal Transduction
- **partners:** ATP1A1, ATP1A2, ATP1A3, SLC8A1, PRDX6, PRKCE, DMPK
- **complexes:** Na/K-ATPase regulatory complex (FXYD1–NKA)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1994 | High | Protein kinase C phosphorylates phospholemman at both Ser-63 and Ser-68 in its cytoplasmic C-terminal domain, while cAMP-dependent protein kinase (PKA) phosphorylates only Ser-68. Insulin stimulation results in labeling of phosphopeptides containing both Ser-63 and Ser-68, whereas adrenaline results in labeling of the peptide containing Ser-68. | PMID:7999001 | The Biochemical journal |
| 1995 | Medium | Phospholemman (PLM) induces hyperpolarization-activated chloride currents when expressed in Xenopus oocytes, establishing it as a Cl- channel or Cl- channel regulator. | PMID:7836447 | The Journal of biological chemistry |
| 1998 | High | PLM topology places the extracellular N-terminal segment (residues 1–17) in a protease-resistant configuration, while the intracellular C-terminal domain (residues 38–72) is protease-sensitive. The cytoplasmic tail is required for voltage-dependent channel inactivation: trypsin treatment yielding a limit peptide (residues 1–43) or recombinant PLM 1–43 retains ion-channel activity in lipid bilayers but shows dramatically reduced voltage-dependent inactivation. | PMID:9486665 | Circulation research |
| 1999 | Medium | PKA co-expression increases PLM-induced oocyte current amplitude and membrane PLM level largely through phosphorylation of Ser-68; a phosphorylation-null PLM mutant (SSST→AAAA) is unresponsive to PKA co-expression. The cytoplasmic domain is not essential for inducing currents. | PMID:10556585 | Biochimica et biophysica acta |
| 2000 | Medium | Phospholemman is a substrate for myotonic dystrophy protein kinase (DMPK) in vitro. Co-expression of DMPK with PLM in Xenopus oocytes reduces PLM-induced Cl- current amplitude and reduces membrane PLM expression; this effect is absent with a phosphorylation-null PLM mutant (all Ser→Ala), indicating it is phosphorylation-dependent. | PMID:10811636 | The Journal of biological chemistry |
| 2001 | Medium | Reduction of PLM expression by antisense oligonucleotides in cerebellar astrocytes decreases osmosensitive taurine efflux by 62–67%, demonstrating that PLM plays a role in regulatory volume decrease (RVD) via taurine flux. PKA activation increases this taurine efflux, while PKC appears largely dispensable for the taurine component. | PMID:11336802 | Biochimica et biophysica acta |
| 2003 | High | Phospholemman physically associates with Na,K-ATPase (all three alpha isoforms, alpha1–alpha3) in cerebellum and choroid plexus, demonstrated by co-purification and reciprocal co-immunoprecipitation. Antibodies against the C-terminal domain of PLM reduce Na,K-ATPase activity in vitro without altering Na+ affinity. | PMID:12657675 | The Journal of neuroscience |
| 2005 | Medium | PLM co-immunoprecipitates with Na,K-ATPase alpha1 and alpha2 isoforms in cardiac myocytes; PLM expression is reduced in heart failure and a higher fraction of PLM is phosphorylated at Ser-68 in HF, consistent with phosphorylation relieving PLM-mediated inhibition of NKA. | PMID:16100047 | Circulation research |
| 2005 | Medium | PLM co-immunoprecipitates with both alpha1 and alpha2 isoforms of Na,K-ATPase in skeletal muscle, and anti-PLM antibody reduces NKA activity, indicating PLM is required for full NKA activity in skeletal muscle. | PMID:15961612 | Journal of applied physiology |
| 2006 | High | PLM and Na,K-ATPase are in sufficient proximity for FRET when expressed as CFP/YFP fusion proteins in HEK293 cells. PKA activation (Ser-68 phosphorylation) and PKC activation (Ser-63 and Ser-68 phosphorylation) progressively and reversibly decrease NKA–PLM FRET, indicating phosphorylation reduces their physical interaction. PLM–PLM FRET is stronger than NKA–PLM FRET and is enhanced by phosphorylation, consistent with PLM multimerization upon phosphorylation. No FRET was detected between PLM and Na/Ca exchanger despite membrane co-localization. | PMID:16943195 | The Journal of biological chemistry |
| 2006 | High | PLM mediates the PKC-dependent activation of Na/K-ATPase (NKA) function in cardiac myocytes: PKC activation (PDBu) increases NKA Vmax in wild-type myocytes but has no effect on NKA Vmax or Na+ affinity in PLM-knockout myocytes. PKA (isoproterenol) and PKC effects are additive, acting through different parameters (Na+ affinity and Vmax, respectively). | PMID:17095720 | Circulation research |
| 2007 | High | PKA phosphorylation of PLM at Ser-68 increases the apparent Na+ affinity (decreases K0.5 for Na+) of both NKA-alpha1/beta1 and alpha2/beta1 isozymes without altering maximal transport activity. PKC phosphorylation of PLM increases maximal pump current (turnover number) of alpha2/beta1 but not alpha1/beta1, without affecting K+ affinity of either isozyme. | PMID:17991751 | The Journal of biological chemistry |
| 2007 | High | PLM associates with cardiac Na+/Ca2+ exchanger 1 (NCX1) in the sarcolemma and transverse tubules (demonstrated by co-localization and co-immunoprecipitation). PLM inhibits NCX1 independently of its effects on Na,K-ATPase; the cytoplasmic domain of PLM is required for NCX1 regulation. Phosphorylation of PLM at Ser-68 is the active form that inhibits NCX1 (in contrast, unphosphorylated PLM inhibits Na,K-ATPase). | PMID:17446450 | Annals of the New York Academy of Sciences |
| 2009 | High | PLM forms 1:1 stoichiometric complexes with both NKA-alpha1 and NKA-alpha2 (FRET-based). PLM phosphorylation (PKA and PKC) drastically reduces FRET with both isoforms. PLM–PLM FRET indicates oligomers of ≥3 monomers. Isoproterenol (via PKA) increases Na+ affinity of both NKA-alpha1 and alpha2; PKC activation increases Vmax only for NKA-alpha2 but reduces K(1/2) for both. Ouabain abolishes NKA–PLM FRET but only partially reduces co-immunoprecipitation. | PMID:19638348 | The Journal of biological chemistry |
| 2010 | High | PLM phosphorylation at either Ser-63 or Ser-68 alone is necessary and sufficient to completely relieve PLM-induced inhibition of NKA Na+ affinity. The double-mutant AA PLM (Ser63Ala/Ser68Ala) cannot be relieved by PKA or PKC activation; single-site mutants S63A or S68A retain responsiveness. | PMID:20861470 | American journal of physiology. Cell physiology |
| 2012 | Medium | Surface expression of PLM in Xenopus oocytes requires co-expression with Na,K-ATPase (alpha1/beta1); the Na+/Ca2+ exchanger cannot drive PLM to the cell surface. A phosphorylation-mimicking mutation at Thr-69 or truncation of three C-terminal arginine residues facilitates NKA-dependent surface expression of PLM. | PMID:22535957 | The Journal of biological chemistry |
| 2013 | High | Two pools of PLM exist in adult rat ventricular myocytes: one pool associated with the sodium pump (phosphorylated at Ser-68 or unphosphorylated) and a separate pool of PLM oligomers not associated with the pump (phosphorylated at Ser-63). PLM multimers co-immunoprecipitate unphosphorylatable PLM from heterozygous transgenic hearts, confirming PLM–PLM multimerization. The non-pump-associated PLM pool has no effect on sodium pump activity upon dephosphorylation. | PMID:23532852 | The Journal of biological chemistry |
| 2013 | High | Nitric oxide (NO) activates Na,K-ATPase via a PKCε–PLM phosphorylation pathway: field stimulation increases endogenous NO, PKCε activation, and PLM phosphorylation (Ser-63 and Ser-68), all of which are abolished by Ca2+ chelation or NOS inhibition. Exogenous NO stimulates NKA in PLM-WT but not PLM-KO or PLM-3SA myocytes, identifying PLM phosphorylation as required for NO-dependent NKA activation. | PMID:23612119 | Journal of molecular and cellular cardiology |
| 2013 | Low | The transmembrane domain of PLM interacts with TM9 of the NKA alpha-subunit; the cytoplasmic tail of PLM interacts with two small regions (residues 248–252 and 300–304) of the proximal intracellular loop of NCX1. | PMID:23224879 | Advances in experimental medicine and biology |
| 2014 | High | Prevention of PLM phosphorylation in PLM-3SA knock-in mice (Ser63/68/69→Ala) increases [Na+]i, reduces forward-mode NCX, exacerbates cardiac hypertrophy and NKA inhibition after aortic constriction compared to WT. In WT mice, aortic constriction causes PLM hypophosphorylation, progressive NKA current decline, and elevated [Na+]i. These data establish that PLM phosphorylation is causally required to maintain NKA activity and limit Na+ overload and adverse remodeling. | PMID:25103111 | Cardiovascular research |
| 2016 | Medium | Scanning mutagenesis of PLM transmembrane domain identifies residue L30 as critical for PLM–PLM tetramerization (L30A decreases PLM–PLM FRET) and for functional inhibition of NKA. L30A PLM shows increased NKA–PLM FRET and superinhibition of NKA, increasing Ca2+ transient amplitude in cardiomyocytes. These superinhibitory effects are reversible with isoproterenol (PKA activation). Molecular dynamics simulations show L30A distorts the TM helix and destabilizes the tetramer. | PMID:27718550 | Biochemistry |
| 2020 | High | PLM phosphorylation at Ser-63 and Ser-68 limits vascular constriction in response to phenylephrine via Na/K-ATPase (effect blocked by ouabain). PLM-3SA mice (unphosphorylatable PLM) show profoundly enhanced vascular responses to phenylephrine in vitro and in vivo and develop aging-induced hypertension. A human coding variant R70C (SNP rs61753924) prevents PLM phosphorylation at Ser-68 in HEK293 cells and is associated with elevated blood pressure in middle-aged men. | PMID:33334125 | Circulation |
| 2024 | High | Peroxiredoxin 6 (Prdx6) interacts with PLM and depalmitoylates it in a glutathione-dependent manner. Glutathione loading reduces PLM palmitoylation; glutathione depletion increases PLM palmitoylation. Prdx6 silencing abolishes these effects. In vitro, recombinant Prdx6 (but not other Prdx isoforms) removes palmitic acid from palmitoylated recombinant PLM. PLM palmitoylation inhibits Na,K-ATPase activity, and this is reversed by Prdx6-mediated depalmitoylation. The broad-spectrum depalmitoylase inhibitor palmostatin B blocks Prdx6-dependent PLM depalmitoylation in cells and in vitro, suggesting Prdx6 acts as a thioesterase via nucleophilic attack through its reactive thiol. | PMID:38236777 | Cell reports |

## Citations

- PMID:10556585
- PMID:10811636
- PMID:11336802
- PMID:12657675
- PMID:15961612
- PMID:16100047
- PMID:16943195
- PMID:17095720
- PMID:17446450
- PMID:17991751
- PMID:19638348
- PMID:20861470
- PMID:22535957
- PMID:23224879
- PMID:23532852
- PMID:23612119
- PMID:25103111
- PMID:27718550
- PMID:33334125
- PMID:38236777
- PMID:7836447
- PMID:7999001
- PMID:9486665
