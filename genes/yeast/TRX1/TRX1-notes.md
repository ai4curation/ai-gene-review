# TRX1 (P22217, YLR043C) notes

## Identity and activity
- Cytoplasmic thioredoxin; paralog TRX2; mitochondrial TRX3 separate [source: file:yeast/TRX1/TRX1-uniprot.txt "Yeast has two cytoplasmic thioredoxins, TRX1 and TRX2, and one mitochondrial, TRX3."]
- TRX1/TRX2 78% identical, CGPC active site [source: PMID:1988444 "Thioredoxins I and II show 78% amino acid sequence identity"]
- Reduced thioredoxin is the cosubstrate of PAPS reductase [source: PMID:3060034 "Reduced thioredoxin is required as cosubstrate"]
- trx1 trx2 double mutant: methionine auxotroph, long S phase [source: PMID:2026619 "Surprisingly, the loss of both thioredoxins also leads to methionine auxotrophy"]
- One of TRX1/TRX2/GRX1/GRX2 required for viability; glutaredoxin backup for PAPS reductase under low ROS [source: PMID:10844700 "we present evidence for the existence of a novel yeast hydrogen donor for PAPS reductase"]
- GSSG reduction by Trx1 (structure/kinetics) [source: PMID:19362171 "These findings gave us the structural insights into GSSG reduction catalyzed by the Trx system"]
- Deglutathionylase [source: PMID:20074363 "thioredoxins, but not glutaredoxins, catalyse deglutathionylation of model glutathionylated substrates"]
- Overlapping redox homeostasis role with TRX2 [source: PMID:22561702 "demonstrating that the Trxs have overlapping roles in redox homeostasis"]

## LMA1 (redox-independent)
- Most Trx is in LMA1 [source: PMID:8603912 "Most of the thioredoxin of yeast is in this complex rather than the well-studied monomer"]
- LMA1 = thioredoxin + I(B)2/Pbi2; no redox chemistry needed [source: PMID:9015301 "the thioredoxin subunit is not acting through redox chemistry"]
- LMA1 binds vacuoles via Sec18, transfers to Vam3 complex [source: PMID:9657146 "Upon Sec18p ATP hydrolysis, LMA1 transfers to (and stabilizes) a Vam3p complex"]
- In vitro ER-Golgi and retrograde transport reconstitution uses purified LMA1 [source: PMID:9813082 "including Sec18p, the Lma1p complex, Uso1p, coatomer, and Arf1p"]

## Localization
- Cytosol/nucleus (GFP) [PMID:14562095]; IMS minor pool [source: PMID:22984289 "some proteins are likely dually localized between cytosol and mitochondrial IMS, including the cytoplasmic thioredoxin Trx1"]
- UniProt Golgi membrane EXP cites PMID:22984289, but that full text has no Golgi data -> UNDECIDED.

## Decisions
- Core: GO:0015035 in cytosol/nucleus; BP cell redox homeostasis, protein deglutathionylation; sulfate assimilation (added NEW: GOA has it for TRX2 only).
- Protein binding (Trx1-Trx2, HT) removed. ER/Golgi transport kept non-core (in vitro LMA1).
- YeastCyc: no gene on thioredoxin reactions in THIOREDOX-PWY or SO4ASSIM-PWY; no YeastPathways RCA rows for TRX1.


## 2026-10-26 complete fungal-member reassessment

Reassessed all 39 existing rows, core functions, biological summary and references under the current review and annotation-reviewer guidance. Original term, evidence, reference, qualifier and supporting-entity payloads are preserved; no annotation row was added in this session. Correct claims are assessed holistically across evidence codes. Generic protein-binding removals implement the uninformative-binding policy and do not deny the measured association or transfer a partner's activity.

Thioredoxin performs reducing-equivalent transfer to protein substrates, glutathione disulfide, and the PAPS-reductase system; the broad disulfide-reductase term therefore retains non-protein substrate scope (PMID:19362171). PMID:2026619 establishes conditional double-mutant methionine auxotrophy and cell-cycle effects. PMID:10844700 explicitly reports sulfate assimilation without both cytoplasmic thioredoxins when reactive oxygen species are minimized. The alternative donor remains unidentified; enhancement after additional glutaredoxin deletions does not prove direct glutaredoxin substitution. The pre-existing NEW sulfate-assimilation row is retained: the thioredoxin supplies reducing equivalents to the performed reaction, not merely a passive requirement. Trx2 and S. pombe Trx1 are role-matched comparators, with the native fission-yeast GO-CAM further supporting that role. No additional process row is manufactured. LMA1-mediated vacuole and ER/Golgi transport roles were reviewed separately (PMID:9015301, PMID:9657146, PMID:9813082); redox-inactive rescue in PMID:9015301 specifically used Trx1. PMID:22984289 full text supports mitochondrial intermembrane-space localization, refining the broad mitochondrial row, but does not resolve the Golgi attribution. Golgi rows remain UNDECIDED rather than falsely removed. Nuclear/glutathione and stress contexts remain distinct from sulfate assimilation.

Research provenance: the existing real research reports and curated primary/publication caches were read. The requested normal Falcon run with perplexity-lite fallback was attempted in parallel with publication caching; Falcon returned HTTP 403 and the fallback returned HTTP 401 insufficient quota. No provider report was fabricated. `just fetch-gene-pmids yeast TRX1` completed successfully. Manual primary-source assessment and source-access limits are documented above and in the review; abstract-only evidence was not used to overturn experimental assertions as wrong-gene errors. Run logs are under `.cache/module-audit-logs/fungal-yeast-TRX1-*.log`.

## 2026-10-26 root-organelle policy follow-up

Retain the supported secondary mitochondrial organelle assertion as KEEP_AS_NON_CORE under the explicit root-organelle exception. Its separately supported intermembrane-space location remains unchanged; no new activity or annotation row is introduced. Source support is the target-specific import/localization result in PMID:22984289.

## 2026-11-03 Golgi membrane rows (APS sulfate-reduction module completion, PR #5934)

TRX1 and TRX2 Golgi membrane rows got different actions (TRX1 MARK_AS_OVER_ANNOTATED; TRX2
KEEP_AS_NON_CORE). That difference is about where each citation comes from, not about the biology.
UniProt attributes TRX2's peripheral Golgi localization to the genome-wide GFP survey (PMID:14562095),
which is a direct observation. TRX1's Golgi statement cites the mitochondrial IMS proteome
(PMID:22984289), whose full text has no Golgi data; that is recorded as a WRONG_REFERENCE source defect.
The two paralogs are not claimed to differ in localization.
