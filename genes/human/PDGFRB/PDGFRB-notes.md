# PDGFRB review notes

## Search scope

No provider deep-research file exists for this gene, so the literature work was done directly:

- Read the UniProt record (P09619) FUNCTION, SUBCELLULAR LOCATION and FT lines, and the PANTHER/PAINT tree extract (`PDGFRB-phylo.yaml`).
- Read the cached abstracts (and full text where cached) of every PMID in the GOA file, fetching missing ones with `just fetch-pmid` (PMID:7687537, 8555205, 2157284 among them).
- Extra source read: PMID:11788434 (rat paper behind the nucleus/cytoplasm ISS rows).
- QuickGO: checked GO:0004992 (platelet activating factor receptor activity, a GPCR function), GO:0043547 (not obsolete), GO:0160185 and GO:0030165.
- InterPro API: IPR027288 is the PDGFR-beta-specific family, which lets the InterPro-derived GO:0048008 row be refined to the beta pathway.

## Key findings

- PDGFRB is the beta PDGF receptor: binds PDGF-BB, less PDGF-AB, not PDGF-AA [source: PMID:2850496 "bound PDGF-BB and, to a lesser extent, PDGF-AB, but not PDGF-AA"]. All seven GO:0005019 rows match the subunit, and all PDGF-binding claims name PDGF-B, consistent with the beta receptor. The PDGF-B protein-binding row from PMID:17981115 (anti-PlGF tumour therapy) was removed rather than refined, because the abstract describes no binding assay.
- GO:0004992 platelet activating factor receptor activity (TAS, PINC, PMID:2536956) is a term chosen by label: PAF receptor is a GPCR for a lipid. Source defect recorded (CONFIRMED, DELETE_ROW); the GOC-inferred GO:0007186 GPCR signalling row derives from it and is removed too.
- GO:0005096 GTPase activator activity (IMP, UniProt, PMID:1653029): the paper shows the receptor tyrosine-phosphorylates RasGAP [source: PMID:1653029 "Tyrosine phosphorylation of GAP and PLC gamma 1 was reduced markedly by the F857 mutation"]; the GAP activity belongs to RASA1. Source defect recorded (PROBABLE; abstract-level reading).
- The C terminus is a PDZ-binding motif: NHERF1/2 and many PDZ proteins bind it [source: PMID:16456542 "NHERFs were shown to interact directly with platelet-derived growth factor receptor (PDGFR)"] (PMID:36115835 PDZome holdup). Those protein-binding rows are refined to PDZ domain binding (GO:0030165).
- 114 protein-binding rows: 90 removed (SH2 effectors, phosphatases, screen hits), refined where the row's own evidence supports a specific term (PDGF binding, PDZ domain binding).
- The angiogenesis IBA (single mouse seed, one-to-one ortholog) is kept as non-core: PDGFRB acts in mural cells during vessel maturation.

## Follow-up (review round 1)

- PMID:2536956 (Matsui et al. 1989) cloned the second PDGF receptor gene, now the alpha receptor [source: PMID:2536956 "The new PDGF receptor gene was localized to chromosome 4q11-4q12."]; PDGFRB is the "known PDGF receptor" it was compared with [source: PMID:2536956 "Tyrosine phosphorylation of the receptor in response to the PDGF isoforms was also different from the known receptor."]. The three rows on PDGFRB from this paper (GO:0005019 IDA, GO:0048008 IDA, GO:0048407 IPI) had quoted the new-gene binding sentence as though it described the beta receptor. They now say the paper is a comparator paper for PDGFRB, that the beta receptor's own data are in the uncached full text, and rest the beta-specific claim on PMID:2850496 [source: PMID:2850496 "bound PDGF-BB and, to a lesser extent, PDGF-AB, but not PDGF-AA"]. Actions unchanged (ACCEPT, MODIFY to GO:0035791, ACCEPT), deferring to the curator who read the full text.

## Follow-up (review round 2)

- GO:0055003 cardiac myofibril assembly (IEA GO_REF:0000107 and ISS GO_REF:0000024, both from mouse Pdgfrb P05622). QuickGO (`annotation/search?geneProductId=P05622,P26618&goId=GO:0055003`) shows the mouse source is a UniProt IGI on Pdgfrb with Pdgfra from PMID:11239463, dated 2011-04-06, with the reciprocal IGI on Pdgfra from the same paper on the same day. This is the same experiment behind the PDGFRA GO:0055003 rows, which were marked over-annotated in round 1. The beta-direction swap did give a phenotype, but it was vascular disease [source: PMID:11239463 "substitution of the PDGFbetaR signaling domains with those of the PDGFalphaR resulted in varying degrees of vascular disease"], and the abstract does not mention the heart. Both rows are now MARK_AS_OVER_ANNOTATED, matching PDGFRA. Full text not cached.
- The chromosome-mapping quote from PMID:2536956 was removed from the GO:0005019 and GO:0048008 rows: it identifies which receptor the paper cloned, which is argued in `reason`, but is not evidence for either term.

## Follow-up (after PR 8186 merged)

- GO:0061298 retina vasculature development (IEA and ISS from mouse Pdgfrb P05622). QuickGO on P05622 shows two experimental sources: the PMID:11239463 domain-swap IGI (2011-04-06), whose abstract names no retinal phenotype, and an independent UniProt IMP from PMID:14624252 (2011-10-10). That paper, cached with full text, shows hypomorphic Pdgfrb signalling-site alleles lose retinal pericytes [source: PMID:14624252 "demonstrates that retinal pericytes are also dependent on the PDGFRβ signaling pathways that we have disrupted"]. The rows now quote it and name both sources. Action unchanged (KEEP_AS_NON_CORE).
- GO:0072277 metanephric glomerular capillary formation (IEA and ISS from mouse Pdgfrb). The only mouse experimental row is the PMID:11239463 IGI, whose abstract does not describe glomeruli. The claim stands on the curated UniProt function statement about mesangial cell recruitment; the reason now says so. Action unchanged.
- GO:0014805 smooth muscle adaptation (NAS, PMID:16477012). This is a human aortic smooth muscle cell study, not a mouse transfer; the reason was the shared boilerplate and now describes the paper. Action unchanged.

## Follow-up 3 (suggestions from the PR 8232 review)

- GO:0061298 ISS row: it was made on 2011-04-08 (GOA date), when the only mouse experimental row was the PMID:11239463 IGI (2011-04-06). The PMID:14624252 IMP came later (2011-10-10), so the reason now cites it as support for the claim, not as the transfer source. The IEA row is recomputed by Ensembl and so rests on both.
- Retina rows: "lost retinal pericytes" corrected to "reduced numbers of" [source: PMID:14624252 "F5/F5 and F7/F7 eyes exhibit reduced numbers of pericytes"].
- GO:0072277 rows: the reason now says why PMID:14624252 is not cited there [source: PMID:14624252 "V/p cell populations with no overt phenotype in the F5 and F7 mice include the kidney mesangial cells and pericytes in the skin and skeletal muscle (data not shown)."] [source: PMID:14624252 "We have observed a modest decrease in the number of nuclei present in F5/F5 and F5/− kidney glomeruli"].
- PMID:11239463 reference note: Tallquist et al. credit Klinghoffer 2001 with the eye phenotype [source: PMID:14624252 "as previously described for PDGFRβ and PDGFB signaling mutants (Klinghoffer et al."], so that abstract under-reports the paper. The GO:0055003 verdict stands: the related heart finding is about coronary vascular coating [source: PMID:14624252 "the F5 and F7 mutant alleles display abnormalities in the vascular coating of their coronary arteries and veins"].
