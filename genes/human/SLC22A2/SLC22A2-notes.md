# SLC22A2 (OCT2 / hOCT2) — curation notes

UniProt: O15244 (S22A2_HUMAN), 555 aa, HGNC:10966. Gene synonym OCT2.

## Summary of function

SLC22A2 encodes **organic cation transporter 2 (OCT2)**, a 12-transmembrane-domain
member of the SLC22 family within the major facilitator superfamily
[source: file:human/SLC22A2/SLC22A2-uniprot.txt "Belongs to the major facilitator (TC 2.A.1) superfamily. Organic cation transporter (TC 2.A.1.19) family."] (CC:SIMILARITY).
It is an **electrogenic, Na+-independent, membrane-potential-driven, bidirectional
(facilitated) polyspecific organic-cation uniporter** — NOT a coupled symporter
[source: file:human/SLC22A2/SLC22A2-uniprot.txt "Electrogenic voltage-dependent uniporter that mediates the transport of a variety of organic cations such as endogenous bioactive amines, cationic drugs and xenobiotics"] (CC:FUNCTION) [source: file:human/SLC22A2/SLC22A2-uniprot.txt "Functions as a Na(+)-independent, bidirectional uniporter"] [source: file:human/SLC22A2/SLC22A2-uniprot.txt "Cation cellular uptake or release is driven by the electrochemical potential, i.e. membrane potential and concentration gradient"].
Cloning/characterisation showed "cation transport by hOCT2 was pH independent,
electrogenic, and polyspecific" [PMID:9260930].

## Physiological roles

**1. Renal basolateral organic-cation uptake (primary role).** OCT2 is
predominantly expressed on the **basolateral membrane of the renal proximal
tubule**, where it carries out the **first step of tubular secretion of organic
cations** from blood into the tubular cell
[source: PMID:12395288 "The electrogenic cation transporters OCT1 and OCT2 in the basolateral membrane of renal proximal tubules mediate the first step during secretion of organic cations"] [source: file:human/SLC22A2/SLC22A2-uniprot.txt "Predominantly expressed at the basolateral membrane of hepatocytes and proximal tubules and involved in the uptake and disposition of cationic compounds by hepatic and renal clearance from the blood flow"] (CC:FUNCTION). (Separately, PMID:9260930 reports a distal-tubule role — "hOCT2 mediates the first step in cation reabsorption" — i.e. reabsorption rather than secretion; that observation is about a different nephron segment and direction and is not the basis for the proximal-tubule secretion claim above.) Endogenous
renal substrates include **creatinine** (clinically important — basis of
drug–creatinine interactions) [source: PMID:15212162 "only hOCT2 stimulated creatinine uptake when expressed in HEK293 cells"] [source: PMID:15212162 "hOCT2, but not hOCT1, is responsible for the basolateral membrane transport of creatinine in the human kidney"], N-1-methylnicotinamide
(NMN), TEA and MPP+ [source: PMID:9260930 "hOCT1 and hOCT2 mediate tracer influx of N-1-methylnicotinamide (NMN), tetraethylammonium (TEA), and 1-methyl-4-phenylpyridinium (MPP)"].
UniProt CAUTION notes that most studies place it basolateral in proximal tubule,
with some evidence for luminal/apical localisation in the distal tubule.

**2. CNS monoamine handling.** OCT2 is expressed in neurons of the cerebral
cortex, subcortical nuclei and dopaminergic substantia nigra, where it mediates
low-affinity, Na+-independent **interstitial/extraneuronal uptake of monoamine
neurotransmitters** (dopamine, noradrenaline, serotonin, histamine, adrenaline,
tyramine) [source: PMID:9687576 "electrogenic transport of norepinephrine, histamine, dopamine, serotonin, and the antiparkinsonian drugs memantine and amantadine was demonstrated"] [source: PMID:9687576 "hOCT2 plays a physiological role in the central nervous system by regulating interstitial concentrations of monoamine neurotransmitters"] [source: PMID:16581093 "OCT2 and OCT3 subtypes share a similar monoamine preference profile, with higher transport efficacies for epinephrine and histamine than for the other monoamines"]. It is NOT a presynaptic high-affinity
reuptake transporter (that is DAT/NET/SERT); OCT2 is the low-affinity
extraneuronal/"uptake-2"-type system. The dopaminergic neuromodulators
cyclo(his-pro) and salsolinol are "endogenous key substrates" linked to
dopaminergic cell integrity [source: PMID:17460754 "salsolinol were the endogenous key substrates of the sodium-independent organic cation transporter OCT2"].

**3. Other substrates (polyspecific).** Choline (low affinity, Km ~26 mM in the
newest systematic study) [source: PMID:40972734 "SLC22A1-3 were confirmed as choline transporters, albeit with low affinity"]; thiamine/vitamin B1 [PMID:24961373]; polyamines agmatine/putrescine (bidirectional, pH-dependent) "OCT2 and MATE1 provide bidirectional agmatine transport" (PMID:21128598) [source: PMID:21128598 "Putrescine accumulation was pH- and concentration-dependent in hOCT2-HEK cells (K(m) = 11.29 ± 4.26 mM) but not hOCT1-HEK cells"]; acetylcholine at the apical membrane of airway ciliated cells (luminal ACh release) [source: PMID:15817714 "ACh is transported by OCT1 and OCT2 but not by OCT3"] [source: PMID:15817714 "OCT2 mediates electrogenic uptake and efflux of ACh"]; guanidine [PMID:12089365]; and the non-amine organic anions prostaglandin E2 / F2α (high affinity, PGE2 Km 28.9 nM) [source: PMID:11907186 "The K(m) values of PGE(2) uptake by hOAT1, hOAT2, hOAT3, hOAT4, hOCT1, and hOCT2 were 970, 713, 345, 154, 657, and 28.9 nM, respectively"].

## Pharmacology (major pharmacogene)

OCT2 mediates renal secretion of many cationic drugs: metformin, cisplatin and
oxaliplatin (OCT2-mediated proximal-tubule uptake underlies **cisplatin
nephrotoxicity** — a downstream consequence of transport, not a function OCT2
performs), amantadine, memantine, cimetidine, famotidine, ranitidine, TEA, and
nucleoside/antiviral RTI drugs (lamivudine, abacavir, AZT) [PMID:19141712]. ADMA
and L-arginine are low-affinity, high-capacity substrates (L-arginine Km >10 mM,
i.e. physiologically marginal; dedicated cationic-amino-acid transporters CAT2A/2B
do this job) [source: PMID:23864433 "ADMA and L-arginine are substrates of human CAT2A, CAT2B, OCT2 and MATE1"].

## Localisation beyond kidney

Basal membrane of Sertoli cells / blood–testis barrier (peritubular myoid and
Leydig cells) [source: PMID:35307651 "localized to PMCs and LCs with minor positive staining at the basal membrane of SCs"]; luminal side of brain microvessel
endothelium (blood–brain barrier, MPTP transport) [source: PMID:20477935 "both OCT1 and OCT2 were mainly expressed on the luminal side of brain microvessel endothelial cells"]; airway ciliated-cell apical membrane; detected in urinary exosomes by proteomics
(PMID:19056867 — expected shedding of a renal plasma-membrane protein, not a
functional location).

## Regulation

Tyrosine phosphorylation (YES1 kinase, proline-rich PESPR motif) activates
transport; inhibited by cGMP [PMID:12395288]; a candidate interactor IRIP/YciO
(PMID:16024787) inhibits OCT2 activity.

## Core-function / GO modelling decisions

- **Mechanism term problem:** the generic grouping MF **GO:0015101 "organic cation
  transmembrane transporter activity" is OBSOLETE with no replacement/consider**
  (confirmed via QuickGO 2026-11-15), as is the BP **GO:0015695 "organic cation
  transport"**. No live generic organic-cation MF term exists (GO:0070715 is the
  Na+-DEPENDENT variant, wrong for OCT2; GO:0140968 is an antiporter activity, for
  MATE not OCT). I therefore set the primary core MF via
  `proposed_molecular_function` ("organic cation transmembrane transporter
  activity", re-proposed) and use the live substrate-specific MF
  **GO:0008504 monoamine transmembrane transporter activity** for the CNS core
  function.
- **GO:0072530** ("purine-containing compound transmembrane transport") is OBSOLETE —
  REMOVE the two rows carrying it (abacavir/ARBA).
- **Participation vs necessity:** cisplatin nephrotoxicity, drug disposition/ADME,
  anticancer activity and BBB/BTB transport are downstream processes OCT2's
  transport contributes to; the process rows are KEEP_AS_NON_CORE (genuine
  context) or MARK_AS_OVER_ANNOTATED, not core.
- **Over-annotations:** amino-acid-specific MF/BP terms (L-amino acid, L-arginine
  activity/import, L-alpha-amino acid transport, amino acid import) from
  PMID:23864433 reflect low-affinity (Km >10 mM) handling of cationic amino acids by
  a polyspecific carrier while dedicated CAT2 transporters exist →
  MARK_AS_OVER_ANNOTATED. Pyrimidine-nucleoside transporter activity reflects
  transport of nucleoside-ANALOG cationic/zwitterionic drugs (lamivudine), not
  physiological pyrimidine nucleosides (the dedicated SLC28/SLC29 do that) →
  MARK_AS_OVER_ANNOTATED.
- **GO:0098793 presynapse** (IEA logical inference from serotonin-uptake) is a wrong,
  over-propagated location for an extraneuronal/non-neuronal uptake-2 transporter →
  REMOVE.
- Generic MF/BP (GO:0022857 transmembrane transporter activity, GO:0055085
  transmembrane transport, GO:0016020 membrane) are TOO_GENERAL given the specific
  substrate terms asserted elsewhere.
