# BRCC3 (BRCC36, P46736) — curation notes

Human gene reviewed for the [NLRP3 inflammasome project](../../../projects/NLRP3_INFLAMMASOME.md)
(issue 3954), which needed the NLRP3 deubiquitinase to complete its regulator arm.

No provider deep-research file could be generated: `just deep-research human BRCC3 --provider perplexity`
failed in this environment with `Provider 'perplexity' not available. Available: claude_code`, so these
notes stand in for one. Per `CLAUDE.md` nothing here is named `-deep-research-<provider>.md`.

## What the protein is

316-residue (isoform 2, displayed) Zn(2+)-dependent isopeptidase of the JAMM/MPN+ class, MEROPS
M67.004, peptidase M67A family / BRCC36 subfamily. The MPN domain spans residues 12–179 and carries
the JAMM motif at 122–135 with the three catalytic Zn(2+) ligands His122, His124 and Asp135
[source: file:human/BRCC3/BRCC3-uniprot.txt "MOTIF 122..135"] [source: file:human/BRCC3/BRCC3-uniprot.txt "BINDING 122"]. Mutating
`HSH122-124` to `QSQ` abolishes both catalysis and biological function
[source: file:human/BRCC3/BRCC3-uniprot.txt "HSH->QSQ: Abolishes metalloprotease activity and function in DNA repair."].

PANTHER places it in PTHR10410 (the MPN/JAMM family that also contains PSMD14/Poh1, COPS5/CSN5 and
the catalytically dead eIF3H), subfamily PTHR10410:SF34 "LYS-63-SPECIFIC DEUBIQUITINASE BRCC36"
[file:human/BRCC3/BRCC3-phylo.yaml].

## Core enzymology

The activity is strictly K63-linkage-specific and mechanistically a metalloprotease, **not** a
cysteine protease — the point that matters for one of the existing annotations:

- [source: PMID:19214193 "An unusual deubiquitinating (DUB) activity exists in HeLa cell extracts that is highly specific for cleaving K63-linked but not K48-linked polyubiquitin chains. The activity is insensitive to both N-ethyl-maleimide and ubiquitin aldehyde, indicating that it lacks an active site cysteine residue"]
- [source: PMID:19214193 "None of the complexes cleave K6, K11, K29, K48 or alpha-linked polyubiquitin, but they do cleave K63 linkages within mixed-linkage chains."]
- [source: PMID:20656690 "BRCC36 is a member of the JAMM/MPN(+) family of zinc metalloproteases that specifically cleaves Lys 63-linked polyubiquitin chains in vitro."]
- [source: PMID:26344097 "BRCC36 is a Zn(2+)-dependent deubiquitinating enzyme (DUB) that hydrolyzes lysine-63-linked ubiquitin chains as part of distinct macromolecular complexes that participate in either interferon signaling or DNA-damage recognition."]

BRCC36 is **not active alone**. It needs an MPN- pseudo-DUB partner, and the active species is a
dimer of heterodimers:

- [source: PMID:26344097 "The MPN(+) domain protein BRCC36 associates with pseudo DUB MPN(-) proteins KIAA0157 or Abraxas, which are essential for BRCC36 enzymatic activity."]
- [source: PMID:26344097 "Higher-order association of BRCC36 and KIAA0157 into a dimer of heterodimers (super dimers) was required for DUB activity and interaction with targeting proteins SHMT2 and RAP80."]
- [source: PMID:20656689 "Abraxas and BRCC45 were essential for BRCC36 DUB activity within the RAP80 complex, whereas KIAA0157/Abro was the only interaction required for DUB activity within the BRISC."]

## Two complexes, two compartments, three jobs

The scaffold decides where BRCC36 is and what it cuts:

- [source: PMID:20656690 "although CCDC98 functions as an adaptor of BRCC36 and regulates BRCC36 activity in the nucleus, KIAA0157 mainly localizes in cytosol and activates BRCC36 in the cytoplasm"]
- [source: PMID:31253574 "The BRCA1-A and BRISC complexes serve in DNA double-strand break repair and immune signaling and contain the lysine-63 linkage-specific BRCC36 subunit that is functionalized by scaffold subunits ABRAXAS and ABRO1, respectively."]

### 1. Nuclear BRCA1-A complex — DSB chromatin ubiquitin turnover

RAP80/UIMC1 reads K63-Ub at breaks and brings BRCA1-BARD1 plus BRCC36:

- [source: PMID:17525341 "RAP80 targets a complex containing the BRCA1-BARD1 (BRCA1-associated ring domain protein 1) E3 ligase and the deubiquitinating enzyme (DUB) BRCC36 to MDC1-gammaH2AX-dependent lysine(6)- and lysine(63)-linked ubiquitin polymers at DSBs."]
- [source: PMID:19202061 "concomitant and opposing RNF8-Ubc13 ubiquitin ligase and Rap80-BRCC36 ubiquitin hydrolysis activities are responsible for determining steady-state ubiquitin levels at DNA DSBs"]
- [source: PMID:20656690 "BRCC36 regulates the abundance of Lys(63)-linked ubiquitin chains at chromatin and that one of its substrates is diubiquitinated histone H2A"]
- Depletion gives IR sensitivity and a G2/M checkpoint defect [source: PMID:14636569 "depletion of BRCC36 and BRCC45 by the small interfering RNAs (siRNAs) resulted in increased sensitivity to ionizing radiation and defects in G2/M checkpoint"], and blocks BRCA1 focus formation [source: PMID:16707425 "BRCC36 depletion prevents the formation of BRCA1 nuclear foci in response to DNA damage in breast cancer cells"].
- The checkpoint role is a partial, complex-level contribution [source: PMID:22369660 "knocking down any components of the A complex such as Rap80, Abraxas, NBA1, BRE, BRCC36 or the C complex component CtIP, the phenotype of G2-M checkpoint deficiency is much milder compared to cells depleted of BRCA1"].

Rabl 2019 reframes what the BRCA1-A complex does with BRCA1 — it sequesters rather than delivers it:

- [source: PMID:31253574 "in the BRCA1-A complex structure, ABRAXAS integrates the DNA repair protein RAP80 and provides a high-affinity binding site that sequesters the tumor suppressor BRCA1 away from the break site"]

### 2. Cytoplasmic BRISC — type-I interferon receptor and the NLRP3 inflammasome

- IFNAR1: [source: PMID:24075985 "BRISC-SHMT2 complexes localize to and deubiquitinate actively engaged IFNAR1, thus limiting its K63-Ub-mediated internalization and lysosomal degradation."]
- NLRP3 (the reason this gene was curated): [source: PMID:23246432 "We further identify the deubiquitinating enzyme, BRCC3, as a critical regulator of NLRP3 activity by promoting its deubiquitination and characterizing NLRP3 as a substrate for the cytosolic BRCC3-containing BRISC complex."]
- GOA's IDA for `GO:1900227` is keyed not to Py 2013 but to Song 2017, whose abstract reports the priming phosphorylation upstream of that deubiquitination [source: PMID:28943315 "JNK1-mediated NLRP3 S194 phosphorylation is critical for NLRP3 deubiquitination and facilitates its self-association and the subsequent inflammasome assembly."]. The cached record is abstract-only; the BRCC3 experiments the UniProt curator cited are in the full text, so the row is accepted and Py 2013 is cited alongside it.
- SHMT2 is an inhibitory, PLP-sensing subunit, which is where the odd `response to vitamin B6` annotation comes from: [source: PMID:31142841 "Structure-guided mutations or increasing intracellular PLP levels reduced BRISC-SHMT2 interaction and inflammatory signalling, revealing a direct link between vitamin B6 metabolism and control of immune responses."] and [source: PMID:31253574 "In the BRISC structure, ABRO1 binds SHMT2α, a metabolic enzyme enabling cancer growth in hypoxic environments, which we find prevents BRCC36 from binding and cleaving ubiquitin chains."]

### 3. Cytoplasmic BRISC — mitotic spindle assembly via NuMA

This arm is experimentally solid for BRCC36 itself but has no biological-process annotation in GOA:

- [source: PMID:26195665 "BRISC is a microtubule (MT)-associated protein complex that predominantly localizes to the minus ends of K-fibers and spindle poles and directly binds to MTs; importantly, BRISC promotes the assembly of functional bipolar spindle by deubiquitinating the essential spindle assembly factor nuclear mitotic apparatus (NuMA)."]
- Catalysis is required, shown by rescue with wild type but not the catalytic mutant: [source: PMID:26195665 "these mitotic defects raised by BRCC36 depletion were partially rescued by the coexpression of CFP-BRCC36res WT, but not that of the DUB-inactive CFP-BRCC36res QSQ"]
- Kinetochore attachment: [source: PMID:26195665 "The number of MTs that attached to kinetochores was reduced, and some lateral contacts (instead of typical end-on attachments) between MTs and kinetochores were observed in BRCC36-silenced cells"]
- UniProt summarises both outcomes [source: file:human/BRCC3/BRCC3-uniprot.txt "The BRISC complex is required for normal mitotic spindle assembly and microtubule attachment to kinetochores via its role in deubiquitinating NUMA1"].

**Comparator check before proposing the two spindle BP terms** (QuickGO, `aspect=biological_process`,
2026-12-02). Same-role BRISC/BRCA1-A scaffold subunits carry them and the catalytic subunit does not:

| accession | gene | GO:0090307 mitotic spindle assembly | GO:0008608 attachment of spindle MTs to kinetochore |
|---|---|---|---|
| Q15018 | ABRAXAS2 (ABRO1, BRISC scaffold) | IMP, IBA | IMP, IBA |
| Q6UWZ7 | ABRAXAS1 (BRCA1-A scaffold) | IBA | IBA |
| Q9NWV8 | BABAM1 (MERIT40, both complexes) | — | — |
| P46736 | **BRCC3** | — | — |

The query returns positives (`GO:0090307` has 212 human annotations), so the absence on BRCC3 is a
real gap rather than a malformed query. BRCC36 is the subunit that performs the NuMA deubiquitination
on which the step depends, and the DUB-dead QSQ mutant fails to rescue, so it does the work of the
process rather than merely being required for it. Both terms are therefore proposed as `NEW` (IMP,
PMID:26195665).

## Annotation problem found: a wrong InterPro2GO mapping

`GO:0004843 cysteine-type deubiquitinase activity` is annotated by IEA from `InterPro:IPR033860`
(MPN_BRCC36), a BRCC36-specific signature. The mapping is mechanistically wrong: BRCC36 is a JAMM/MPN+
zinc metalloprotease with no active-site cysteine, as its own characterising paper states
([PMID:19214193], above), and UniProt's own name for the family is "peptidase M67A". The same InterPro
entry also supplies `GO:0070531`, `GO:0070552` and `GO:0006281`, which are fine. Recorded as a
`WRONG_TERM` source defect against INTERPRO with `requested_change: REPOINT` to `GO:0140492`
metal-dependent deubiquitinase activity (already annotated by other routes), and the row is `REMOVE`d.

## Not pursued / open questions

- `GO:0030234 enzyme regulator activity` (IDA, MGI, PMID:14636569) rests on the 2003 reconstitution
  [source: PMID:14636569 "Reconstitution of a recombinant four-subunit complex containing BRCA1/BARD1/BRCC45/BRCC36 revealed an enhanced E3 ligase activity compared to that of BRCA1/BARD1 heterodimer."].
  That is a property of the reconstituted complex, has not been followed up in twenty years, and the
  2019 structures assign BRCA1 handling to ABRAXAS rather than to BRCC36. Marked
  `MARK_AS_OVER_ANNOTATED` rather than `REMOVE`: the observation itself is not disputed.
- HDAC1 and PWWP2B are listed as substrates in UniProt only "By similarity" (from mouse P46737), so
  no term is proposed for them here.
- Isoform 4 (P46736-4) lacks residues 1–114, i.e. most of the MPN domain including the JAMM motif, so
  it cannot be catalytic. No isoform-resolved functional data exists; left as a question.
- A curation gap, not a knowledge gap: the mouse ortholog's NLRP3 work and the BRISC spindle arm are
  published but thinly annotated across the complex. Noted here rather than as `knowledge_gaps`.
