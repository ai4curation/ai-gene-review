# key (kenny / DmIKKgamma, Q9GYV5) — research notes

## Research method

Literature was collected by hand (PubMed/eutils and Europe PMC queries for
`kenny`, `key Drosophila IKKgamma`, `DmIKK complex Relish`, `Kenny ubiquitination`,
`Kenny autophagy`), and every paper cited below is cached under `publications/`
via `just fetch-pmid`. `rest.uniprot.org`, Reactome, PANTHER and the Alliance are
unreachable from this environment, so the UniProt text used is the local
`key-uniprot.txt` snapshot and term checks were made against the QuickGO REST API.
**No PANTHER tree extract was available** (`just phylo` could not run), so IBA rows
below were assessed from the ortholog set in their `with/from` field and from the
domain content of the protein, not from a tree reading.

## The protein

`key` (CG16910, FBgn0041205) encodes the 387-residue NF-kappa-B essential modulator
orthologue, also called DmIKKgamma or Kenny. It is the non-catalytic, regulatory
subunit of the *Drosophila* IkappaB kinase complex; the catalytic subunit is `ird5`
(DmIKKbeta, UniProtKB:Q9VEZ5) [source: PMID:11018014 "Here we report the identification of a Drosophila IkappaB kinase complex containing DmIKKbeta and DmIKKgamma, homologs of the human IKKbeta and IKKgamma proteins."]. The local UniProt snapshot gives a long coiled
coil (60-331), a leucine zipper (302-332) and a CCHC NOA-type zinc finger (355-385),
with InterPro signatures IPR032419 (CC2-LZ) and IPR034735 (NEMO zinc finger) — the
same two modules that in human NEMO form the UBAN/ZF ubiquitin-sensing unit. An
independent source confirms the architecture, annotating "CC: coiled coil; UBAN:
ubiquitin binding in ABIN and NEMO domain; ZnF: Zinc finger motif" for Q9GYV5
[source: PMID:29097655 "xLIR: relaxed LIR motif; WxxL: conventional LIR motif; CC: coiled coil; UBAN: ubiquitin binding in ABIN and NEMO domain; ZnF: Zinc finger motif"].

## Core role: the IKK complex of the Imd/PGRP pathway

DAP-type peptidoglycan from Gram-negative bacteria is sensed by PGRP-LC upstream of
`imd` [source: PMID:11912488 "By genetic epistasis, we demonstrate that PGRP-LC acts upstream of the imd gene."]. Dredd-mediated cleavage of Imd exposes an IAP-binding motif, DIAP2 is
recruited and builds K63-linked chains [source: PMID:20122400 "Through its association with DIAP2, IMD is rapidly conjugated with K63-linked polyubiquitin chains."], and the
Ubc13/Uev1a pair is required for activation of dTAK1 and of the IKK complex
[source: PMID:16081424 "the Drosophila homologs of Ubc13 and UEV1a are similarly required for the activation of dTAK1 and the DmIKK complex"].

The Kenny/Ird5 complex is then needed for Relish activation
[source: PMID:11018014 "We show that this complex is required for the signal-dependent cleavage of Relish, a member of the Rel family of transcriptional activator proteins, and for the activation of antibacterial immune response genes."]. The two mechanisms it contributes
are separable: direct phosphorylation of Relish on S528/S529, which is needed for RNA
polymerase II recruitment, and a **non-catalytic** contribution to Dredd-dependent
cleavage [source: PMID:19497884 "whereas IKK functions noncatalytically to support Dredd-mediated cleavage of Relish"]. Independent reviews of the pathway describe Kenny
in exactly these terms [source: PMID:22427641 "the IΚΚ complex consisting of the catalytic subunit IKΚβ, encoded by ird5, and the regulatory subunit IKΚγ, encoded by Kenny (key)"], and place the complex downstream of Imd ubiquitination
[source: PMID:19046341 "IMD is thought to initiate assembly of a complex containing the IKKbeta homologue IRD5 and the IKKgamma homologue Kenny, encoded by the key gene"].

Loss-of-function `key` mutants lose Relish-dependent antibacterial peptide induction and
resistance to Gram-negative infection, while antifungal Toll signalling is untouched
[source: PMID:11017107 "Our data show that Drosophila IKK gamma is required for the Relish-dependent immune induction of the genes encoding antibacterial peptides and for resistance to infections by Escherichia coli."] [source: PMID:11017107 "However, it is not required for the Toll-DIF-dependent antifungal host defense."]. The founding paper makes
the same negative point [source: PMID:11018014 "Remarkably, this Drosophila IkappaB kinase complex is not required for the activation of the Rel proteins Dif and Dorsal through the Toll signaling pathway, which is essential for antifungal immunity and dorsoventral patterning during early development."]. `key1` mutants are also susceptible in the gut
[source: PMID:16858400 "enhanced levels of KNU5377-induced mortality were observed only in the IMD/NF-kappaB pathway mutant flies"] and tolerant of oral *Vibrio cholerae*
[source: PMID:23781070 "We showed that a mtdGOF mutant and key1 and dreddB118 IMD pathway null mutants were better able than control flies to resist oral V. cholerae infection"].

## Ubiquitin: Kenny is a substrate as well as a sensor

In the fly, the best-documented relation between Kenny and ubiquitin chains is that Kenny
is **modified** by them. DIAP2 attaches K63 chains to Imd, Dredd and Kenny
[source: PMID:34262145 "stimulating Diap2-mediated K63-linked ubiquitination (K63-Ub) of Imd, Dredd and the IKKgamma Kenny"], and LUBEL adds M1-linked chains on top
[source: PMID:30026495 "Upon activation of the Imd pathway, LUBEL modifies Kenny with M1-Ub chains."] [source: PMID:30026495 "the LUBEL-mediated M1-Ub chains seem to be targeted both directly to Kenny and to K63-linked ubiquitin chains conjugated to Kenny by DIAP2"].
A direct binding assay for fly Kenny with K63 or M1 chains has not been published; the
same work uses the *human* NEMO UBAN as the M1-chain affinity reagent
[source: PMID:30026495 "we used a recombinant (GST)-tagged UBD of IKKgamma or NF-kappaB essential modulator (NEMO) (GST-NEMO-UBAN), which is a high-affinity M1-Ub chain binder"]. So the
K63-polyubiquitin-binding annotations rest on the conserved domain and on orthology, not
on a fly binding experiment — kept, but not promoted to a core function.

## A second, fly-specific function: selective autophagy receptor

Kenny carries a functional LIR motif and acts as the receptor that delivers the IKK
complex to autophagy [source: PMID:29097655 "here we show that Kenny, the Drosophila homolog of IKKgamma/NEMO, is an Atg8a-interacting protein, and is required for the selective autophagic degradation of the IkappaB kinase (IKK) complex to prevent the constitutive activation of the IMD pathway by commensal bacteria"]. The interaction is LIR-dependent
[source: PMID:29097655 "This interaction was abolished by alanine substitutions of the aromatic and hydrophobic residues (F7A and L10A) of the LIR motif of Kenny (Fig. 2a)."], Kenny is
itself turned over this way [source: PMID:29097655 "Western blot analysis of whole body fly lysates showed a robust accumulation of Kenny in Atg8a and Atg7 mutants compared to wild-type flies"], and the consequence is a brake on the pathway
[source: PMID:29097655 "Together these results indicate that selective autophagic degradation of IKK complex prevents constitutive activation of the IMD pathway in response to commensal microbiota."]. This arm is not conserved: "mammalian IKKgamma/NEMO lacks a functional LIR
motif" [source: PMID:29097655 "We additionally show that mammalian IKKgamma/NEMO lacks a functional LIR motif."], which is why the human IKBKG review has no counterpart row.
Diap2 levels, and hence signalling, are separately restrained by the effector caspase
Drice [source: PMID:34262145 "loss of Drice activity leads to accumulation of Diap2 and to chronic intestinal inflammation"].

## Downstream and context roles

* Antiviral: Imd-pathway mutants including `kenny` support more replication of Sindbis
  replicon RNA [source: PMID:19763182 "flies heterozygous for SIN replicon and relish (rele20), imd (imd ey08573), dfadd (BG4EY10870), dredd (dreddEY08404), tab2 (tab2 201y), ird5 (ird5EY02434) and kenny (keyc02831) mutations"] and of Cricket Paralysis virus
  [source: PMID:19829691 "Imd pathway mutants are sensitive to CrPV infection."].
* Transcription: the transcriptional output is executed by Relish with the nuclear
  cofactor Akirin [source: PMID:25180232 "the conserved nuclear protein Akirin is a NF-kappaB co-factor required for the activation of a subset of Relish-dependent genes"]; Kenny's
  contribution is upstream and indirect.
* Intestinal stem cells: Imd-pathway mutants keep dividing during infection
  [source: PMID:23781070 "IMD pathway and Mustard mutants, which are resistant to V. cholerae, maintain higher levels of ISC division during V. cholerae infection"].
* Sustained signalling needs Iap2 [source: PMID:17343912 "Iap2 is required to sustain antimicrobial peptide gene expression in S2 cells."]; dFADD acts downstream of Imd
  [source: PMID:12433364 "dFADD acts downstream of IMD in the pathway that controls inducibility of the antibacterial peptide genes"].

## Annotation problems found

1. **`GO:0030163` protein catabolic process (IDA, PMID:11018014, assigned by UniProt).**
   What that paper shows is signal-dependent *endoproteolytic cleavage* of Relish, an
   activating processing step, not catabolism; the row is best read as positive regulation
   of protein processing.
2. **UniProt FUNCTION text.** The local snapshot says the protein transmits the LPS signal
   "leading to cact degradation", cited to PubMed:11018014 — but that paper states the
   DmIKK complex is *not* required for Dif/Dorsal activation through Toll, the
   cactus-dependent branch. The statement should point at Relish cleavage. Recorded as a
   source defect.
3. **`nucleus`/`cytoplasm` IDA rows (PMID:11018014, UniProt).** The same UniProt entry
   gives both locations as `ECO:0000250` (by similarity), which does not sit easily with an
   experimental IDA code on the GOA rows, and no localisation experiment is described in
   the cached abstract. Flagged for a curator check, not removed.
4. **Generic `protein binding` rows** (PMID:11018014, PMID:38944040) both report the same
   partner, Ird5/Q9VEZ5. The informative statement is complex membership, so the rows are
   removed and `GO:0008385` is proposed instead.
5. **`cytoplasm`** is entailed by the cytosol rows and by the core-function location.
6. **Unverifiable row-level evidence.** PMID:11823479 and PMID:14684822 are Toll-pathway /
   Gram-positive papers, and PMID:12431377 and PMID:19520911 are genome-wide studies; none
   of their cached text mentions `key`, so the Gram-negative-defence and PGRP-pathway rows
   taken from them could not be verified at row level. Curator calls were left standing
   with full-text requests.
7. **Missing annotations.** `key` has no CC row for the IKK complex, no molecular function
   beyond generic binding, and nothing for the autophagy-receptor role. Four NEW rows are
   proposed: `GO:0008385`, `GO:0035591`, `GO:0160247` and `GO:0016236`.
