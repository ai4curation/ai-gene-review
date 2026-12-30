# Human CSNK1A1 (P48729) review notes

Reviewed 2026-12-23 as part of the inflammasome/pyroptosis GO-CAM batch (CSNK1A1 phosphorylates NLRP3 in model
`635b1e3e00002327`). No provider deep-research file was present, so this file is the research record. PANTHER data
are unreachable in this environment: `just phylo` was not run, no `CSNK1A1-phylo.yaml` exists, and no PAINT node
placement is asserted. No IBA row is overruled.

## What the gene does

CK1alpha is a constitutively active, monomeric Ser/Thr kinase with no regulatory subunit. Its unifying activity is a
**priming phosphorylation on acidic or already-phosphorylated motifs (pS/pT-X(1-2)-S/T)** that creates
phosphodegrons:

- **beta-catenin.** The Axin-associated kinase whose phosphorylation of beta-catenin "precedes and is required for
  subsequent GSK-3 phosphorylation" [PMID:11955436, "This \"priming\" kinase is casein kinase Ialpha (CKIalpha)"];
  depletion gives excessive Wnt signalling, and gut ablation gives massive Wnt activation with a p53-dependent
  DNA-damage/senescence response [PMID:21331045].
- **DEPTOR.** With mTOR, generates the BTRC degron; destroying DEPTOR amplifies mTORC1
  [PMID:22017877; quoted from the paper, not in our copy: SCF\u03b2TrCP mediates the mTOR- and CK1\u03b1-dependent degradation of DEPTOR], [PMID:22017875].
- **dMyc, MDM2, MDMX.** The same chemistry [PMID:19364825].

Scaffold-directed pools do the rest: the SACK1/FAM83 DUF1669 domain anchors CK1 isoforms [PMID:29789297], giving the
keratin pool via FAM83H/SACK1H [PMID:23902688], the spindle pool via FAM83D/SACK1D [PMID:31338967], the nuclear-speckle
pool on the poly(A) polymerase TUT1/Star-PAP [PMID:18305108], LRRK2 Ser-910/Ser-935 at trans-Golgi vesicles
[PMID:25500533], and (Reactome) SMO and GLI3 in the cilium.

## Inflammasome row (GO:1900226), the one genuinely hard call

Both rows are sequence-similarity transfers of the mouse work [PMID:34615873], which identifies
"the ubiquitous CSNK1A1 kinase as critical for NLRP3 phosphorylation at S803" (S806 in human) in the LRR domain, on
the NEK7 interaction surface, and confirms it by in vitro and in cellulo kinase assays. The phosphomimetic S803D
cannot recruit NEK7, cannot then be deubiquitinated by BRCC3, and assembles no inflammasome - hence the
**inhibitory** direction in UniProt and in the GO-CAM model. But the same paper reports that **Csnk1a1 knockdown
suppressed pyroptosis** and reduced IL-1beta/IL-18, and that phospho-null S803A is equally inactive: the site is
phosphorylated on priming and must be dephosphorylated on activation. ACCEPTed as the curated claim about the
phosphorylation event, with the tension recorded in the row's `reason` and raised as a `suggested_questions` entry
(is a directional regulation term right for a reversible checkpoint?).

## Action pattern and why

- **ACCEPT** kinase activity (GO:0004674, GO:0106310), ATP binding, cytosol, nuclear speck, protein phosphorylation,
  beta-catenin destruction complex, Wnt pathway and its negative regulation, TORC1/nutrient rows, positive regulation
  of proteasomal catabolism, NLRP3.
- **MODIFY** GO:0004672 protein kinase activity -> GO:0004674 on all three rows (the InterPro signature IPR008271 is
  the Ser/Thr active site; the ISS donor is mouse Csnk1a1), and GO:0043161 -> GO:0032436 (the kinase primes
  substrates for degradation, it does no proteolysis).
- **TOO_GENERAL** cytoplasm (x3; cytosol, centrosome, spindle and basal body are asserted - the EXP row's own
  immunofluorescence resolves vesicles and the centrosome rather than a diffuse pool, and the IBA/keyword rows are
  propagations, so none is a MODIFY) and signal transduction (x2).
- **KEEP_AS_NON_CORE** nucleus, nucleoplasm, centrosome, spindle, basal body, cilium, CPSF complex, keratin filament,
  intermediate filament organisation, Golgi organisation, cell-surface receptor signalling.
- **MARK_AS_OVER_ANNOTATED** GO:0016020 membrane (one NK-cell membrane-fraction proteome, soluble kinase, no membrane
  line in UniProt) and GO:0019082 viral protein processing (Reactome maps a *phosphorylation* of the SARS-CoV-2
  nucleoprotein to a proteolytic-processing term; filed as a SUSPECTED `WRONG_TERM` CHECK against REACTOME).
- **REMOVE** all 39 bare GO:0005515 rows, each naming its partner (SACK1B-H, CARD11, MALT1, RIPK1, MDM2, MDM4,
  HSP90AB1, CRBN, TUT1).

## LRRK2, ARHGEF7 and the trans-Golgi network

- CK1α directly phosphorylated LRRK2 in vitro. [PMID:25500533, Fig. 3a, “Recombinant CK1α could phosphorylate LRRK2, without any additional components, not only at S910 and S935, but also at S955 and S973 (Fig. 3a).”]
- Figure 5 measured LRRK2-associated GTP binding. The result establishes a requirement for ARHGEF7 in this assay and leaves Rho-family activation unmeasured. [PMID:25500533, Fig. 5c–d, “The effects of LRRK2-IN1 and IC261 on GTP binding of either WT or kinase dead LRRK2 were abolished by siRNA against ARHGEF7 (Fig. 5c,d).”]
- The same study supplies the retained Golgi organization phenotype. [PMID:25500533, Fig. 6b, “Furthermore, knockdown of ARHGEF7 also prevented clustering of TGN but knockdown of CK1α increased the proportion of cells where LRRK2 and Rab7L1 were recruited to the TGN (Fig. 6b).”]

## Source observations

- **PMID:9601641** (NAS for the destruction complex and for proteasomal catabolism) is the 1998 Axin paper; its cached
  abstract names Axin, beta-catenin, GSK3beta and APC but not casein kinase I, which only became a known component in
  2002 (PMID:11955436). Recorded as `UNVERIFIED` in `reference_review` and as a query in the rows' reasons - not a
  source defect, since the full text was not read.
- 24 of the 127 rows are Reactome cytosol TAS rows and 27 references are Reactome events. `reactome/` is not
  materialised in this sparse checkout, so **no Reactome text is quoted**; 24 of the 27 titles were filled from the
  cached entries at HEAD (`git show HEAD:reactome/<id>.md`, `display_name`), and three (R-HSA-195721, R-HSA-9729318,
  R-HSA-9943736) are not in that cache and keep the pipeline's `TODO: Fetch title`.

## Validation

`just validate human CSNK1A1` passes; `quote_check` reports 382 quotes verified, 0 not found.
