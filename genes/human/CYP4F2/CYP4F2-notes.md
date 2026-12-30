# CYP4F2 (P78329) — curation notes

Human cytochrome P450 4F2 (CYP4F2, HGNC:2645), NCBI taxon 9606. PE1, 520 aa, ER-membrane
(microsomal) P450 of the CYP4F subfamily. This review backs two staged RHEA->GO "NoTermFound"
term requests for the second and third steps of fatty-acid omega-oxidation.

## What CYP4F2 does

A heme-thiolate monooxygenase that oxidises the terminal (omega) carbon of long- and
very-long-chain fatty acids and fatty-acid-like side chains, with electrons from NADPH via
NADPH--cytochrome P450 reductase.

- **20-HETE synthesis.** Converts arachidonate to 20-HETE; the main 20-HETE source of human
  liver and, with CYP4A11, of kidney [source: PMID:9618440 "CYP4F2 underlies most 20-HETE formation occurring at relevant AA concentrations"], [source: PMID:10660572 "CYP4F2 and CYP4A11 underlie conversion of AA to 20-HETE ... in human kidney"]. Kidney microsomes make 20-HETE but not
  epoxides [source: PMID:10660572 "failed to catalyze AA epoxygenation and midchain hydroxylation"].
- **Eicosanoid inactivation.** Principal hepatic LTB4 omega-hydroxylase [source: PMID:9799565 "CYP4F2 is the principle LTB4 omega-hydroxylating enzyme expressed in human liver"]; also
  omega-hydroxylates lipoxin A4, HETEs, 12-hydroxystearate [PMID:10833273].
- **Vitamin K catabolism.** Vitamin K1 oxidase [source: PMID:19297519 "CYP4F2 is a vitamin K(1) oxidase"]; omega-hydroxylates MK-4 and carries it to the omega-acid [source: PMID:24138531 "CYP4F2, but not CYP4F11, catalyzed sequential metabolism of MK4 to the ω-acid without apparent release of the intermediate aldehyde"]. The V433M (rs2108622) variant lowers hepatic CYP4F2
  and raises warfarin dose — the mechanism behind the GO:0006805 "xenobiotic" annotation,
  which is really vitamin-K catabolism.
- **Vitamin E catabolism.** The only human P450 shown to omega-hydroxylate tocopherols
  [source: PMID:11997390 "tocopherol-omega-hydroxylase activity was associated only with CYP4F2"],
  gamma > alpha.
- **VLCFA omega-oxidation (the subject of the term requests).** Omega-hydroxylates C24/C26
  [source: PMID:16547005 "CYP4F2 and CYP4F3B, participate in the omega-hydroxylation of VLCFAs"], then
  carries the omega-hydroxy product on to the aldehyde and the dicarboxylic acid
  [source: PMID:18182499 "all enzymes are present for the complete conversion of VLCFAs to their corresponding very-long-chain dicarboxylic acids"] [source: PMID:18182499 "The second pathway involves the NADPH-dependent hydroxylation of omega-hydroxy-VLCFAs by CYP4F2, CYP4F3B, or CYP4F3A"]. In
  human liver microsomes the NAD+-dependent ADH/ALDH3A2 route predominates for step 2/3
  [source: PMID:18182499 "oxidation of omega-hydroxy-VLCFAs occurs predominantly via the NAD(+)-dependent route"], so the P450-mediated steps are kept as non-core NEW/core activities tied to the
  proposed terms, not as the dominant route.

## The two proposed terms (RHEA batch 8)

Fatty-acid omega-oxidation is three sequential P450 oxidations: omega-methyl -> omega-hydroxy
-> omega-oxo -> dicarboxylate. For leukotriene B4 GO has all three steps (GO:0050051,
GO:0097258, GO:0097259) on these same CYP4F enzymes; for the C22/C26 fatty-acid route only
step 1 has a term (GO:0102033 / GO:0140692). The staged SSSOM rows (lines 1509-1560 of
`projects/RHEA/rhea2go.sssom.yaml`) request the two missing steps, modelled on the LTB4 pair:

1. **omega-hydroxy fatty acid omega-oxidase activity** — step 2, exactMatch the generic
   RHEA:40123, narrowMatch RHEA:39055 (C22) and RHEA:39059 (C26). Template GO:0097258.
2. **omega-oxo fatty acid omega-monooxygenase activity** — step 3, exactMatch the generic
   RHEA:40127, narrowMatch RHEA:39043 (C22) and RHEA:39047 (C26). Template GO:0097259.

parent chosen: **GO:0004497 monooxygenase activity** (both LTB4 templates GO:0097258 and
GO:0097259 are is_a GO:0004497 in the snapshot; the SSSOM comment's "best current broader
term" is not stated for this pair, and GO:0097258/GO:0097259 sit directly under GO:0004497,
so the new siblings go there). No chain-length qualifier, matching the unqualified parent
GO:0120250 tier — C22 (docosanoate) is long-chain by GO's 13-22-carbon boundary, so a
very-long-chain term would exclude the C22 anchor. Definition written in the left-to-right
Rhea direction (UniProt PhysiologicalDirection=left-to-right for RHEA:39055/39059/39043/39047).

The staged SSSOM rows wrote exactMatch directly to the C22/C26 instance reactions. I mapped
the proposed term exactMatch to the **generic** class reactions RHEA:40123 / RHEA:40127 (the
term is substrate-general, "a fatty acid"), and the specific C22/C26 reactions UniProt carries
as narrowMatch. This is the more defensible SKOS direction (exactMatch the reaction the term
means exactly); the staged comment's intent (anchor to RHEA:39055/39059 etc.) is preserved as
the narrowMatch rows. Rhea/ChEBI name step-3's product "a dicarboxylate"; literature says
"dicarboxylic acid" — noted in the justification.

## Gap check (go-ontology master snapshot)

Snapshot `/tmp/.../go-edit.obo`, read-only copy of origin/master **1fa35227b (2026-12-08)**.
Stanza-aware search (`tools/stanza_grep.py`, plus `grep -c`):

| Query | Hits | Interpretation |
|---|---|---|
| `RHEA:39055`,`RHEA:39059`,`RHEA:39043`,`RHEA:39047` | 0 each | none of the C22/C26 reactions carried |
| `RHEA:40123` (generic step 2), `RHEA:40127` (generic step 3) | 0, 0 | neither generic reaction carried |
| `oxodocosanoate|oxohexacosanoate|docosanedioate|hexacosanedioate` | 0 | no term by product name |
| `omega-oxo` | 0 | no omega-oxo term |
| `omega.oxidase` | 1 (GO:0097258, the LTB4 template) | step-2 chemistry representable; fatty-acid substrate missing |
| POSITIVE CONTROL `RHEA:48668` | 1 (GO:0097258) | search works; LTB4 step 2 exists |
| POSITIVE CONTROL `id: GO:0004497` | 1 (monooxygenase activity) | proposed parent exists |
| POSITIVE CONTROL `id: GO:0097259` | 1 (LTB4 step 3) | template exists |
| `RHEA:40127`/`39043` adjacent: `RHEA:39039` (NAD+ route) | 1 (GO:0004029 aldehyde dehydrogenase, narrowMatch) | the NAD+ step-3 reaction IS covered; the P450 step-3 reaction is not |

Conclusion: **no GO MF term for either P450-dependent omega-oxidation step 2 or step 3**;
confirms the two `sssom:NoTermFound` exactMatch rows.

## Annotation review decisions of note (120 GOA rows)

- **GO:0102033 / GO:0140692 / GO:0050051 / GO:0052871** omega-hydroxylase activities: ACCEPT
  (core), well-grounded experimentally. GO:0120250 and GO:0004497 generic parents: TOO_GENERAL.
- **GO:0052869** (obsolete arachidonate omega-hydroxylase) and **GO:0008392** (arachidonate
  epoxygenase, annotated from omega-hydroxylation papers), **GO:0018685** (alkane 1-monooxygenase,
  rubredoxin-dependent, wrong mechanism), **GO:0019373** (epoxygenase pathway): MODIFY to the
  correct omega-hydroxylase terms (GO:0102033 / GO:0120250 / GO:0097267). GO:0008392/GO:0019373
  are an unverified-lead over-reach (the papers show omega-hydroxylation, not epoxidation;
  kidney microsomes did not epoxygenate AA) — put in `reason`, not a source_defect, because the
  misannotation is a GO-term choice by a curator, not a mechanical InterPro2GO/EC mapping.
- **GO:0016709** (NAD(P)H-donor class): MODIFY to GO:0016712 (flavoprotein-donor, EC 1.14.14) —
  microsomal P450s take electrons from NADPH via P450 reductase, EC 1.14.14, not NAD(P)H directly.
- **GO:0016712** rows split by paper: the three EXP rows whose papers identify a specific
  reaction (AA, tocopherol, LTB4) MODIFY to their descendants; the EXP(PMID:24138531, vitamin K)
  and IEA(RHEA:17149) rows ACCEPT, because vitamin K omega-hydroxylase has no GO term and
  GO:0016712 is the most specific available. Reasons note the intra-term difference (validator
  warns; justified).
- **GO:0006805 xenobiotic / GO:0007596 blood coagulation / GO:0032304-5 regulation of icosanoid
  secretion / GO:0003091-0003095-0055078 renal homeostasis**: MARK_AS_OVER_ANNOTATED — all
  indirect/downstream of the 20-HETE and vitamin-K activities, or genetic-association inferences;
  CYP4F2 does the enzymology, not the regulated process. GO:0008217 regulation of blood pressure
  KEEP_AS_NON_CORE (20-HETE is directly vasoactive; physiological but downstream).
- **GO:0005515 protein binding** (IPI, interaction screens): REMOVE under the protein-binding policy.
- **GO:0097258 / GO:0097259** (Reactome LTB4 steps 2/3): KEEP_AS_NON_CORE — Reactome service was
  down during review so the entries could not be re-fetched, but UniProt + PMID:18182499/24138531
  make the step-2/3 chemistry plausible for CYP4F2; these are the in-family templates for the two
  proposed fatty-acid terms.
- Locations: GO:0005789 ER membrane ACCEPT; GO:0005737 cytoplasm, GO:0043231 organelle TOO_GENERAL;
  GO:0016324 apical plasma membrane KEEP_AS_NON_CORE (curator read full text; unusual for ER P450
  but reported for renal CYP4).

## Consistency with related P450 reviews

Checked genes/human/CYP4V2, CYP2U1, CYP46A1. CYP2U1 and CYP4V2 both MODIFY the obsolete
GO:0052869 and generic monooxygenase rows to GO:0102033 / GO:0120319 and keep GO:0005506 /
GO:0020037 — same actions used here. No existing repo review proposes the two omega-oxidation
step terms (grep of genes/ and modules/ for RHEA:39043/39047/39055/39059 and the proposed names
returned nothing outside this review and the SSSOM/project files).

## Provenance / caveats

- `just deep-research human CYP4F2 --provider perplexity` failed (provider unavailable; log
  `dr-pplx.log` "All providers failed"). `--provider asta` produced `CYP4F2-deep-research-asta.md`
  but its corpus retrieval returned papers unrelated to CYP4F2 (IgAN subtyping, saffron, avian
  immunome, etc.), so no annotation cites it — hence the "no annotations reference deep research"
  validation warning, which is expected here. All evidence is from the UniProt record and the
  cached primary literature (abstracts for most; PMID:24138531 full text available).
