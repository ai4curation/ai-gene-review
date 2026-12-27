---
title: "Antimicrobial resistance: bridging CARD/ARO to GO"
marp: true
theme: default
paginate: true
size: 16:9
style: |
  section { font-family: "Source Sans 3", "Helvetica Neue", Arial, sans-serif; font-size: 26px; color: #15201e; background: #f4f7f6; padding: 56px 64px; }
  h1, h2 { font-family: "Literata", Georgia, serif; color: #0e6b66; font-weight: 600; }
  h1 { font-size: 46px; } h2 { font-size: 34px; margin-bottom: 18px; }
  strong { color: #0e6b66; }
  code { font-family: "IBM Plex Mono", Menlo, monospace; font-size: .85em; background: #e3ece9; padding: 0 .25em; border-radius: 3px; }
  table { font-size: 19px; border-collapse: collapse; } th { background: #dcefec; } td, th { padding: 4px 10px; }
  img { border-radius: 4px; }
  section.lead { justify-content: center; }
  section.lead h1 { font-size: 54px; }
  section.bluf { background: #0e6b66; color: #f4f7f6; }
  section.bluf h2, section.bluf strong { color: #ffffff; }
  section.bluf code { background: rgba(255,255,255,.18); color: #ffffff; }
  footer, header { color: #56655f; font-size: 14px; }
  .small { font-size: 18px; color: #56655f; }
  .cols { display: grid; grid-template-columns: 1fr 1fr; gap: 28px; align-items: start; }
---

<!-- _class: lead -->

# Antimicrobial resistance

Reviewing 35 resistance determinants and bridging CARD's ontology to GO, alongside Rhea

<span class="small">AI Gene Review · projects/ANTIMICROBIAL_RESISTANCE · 2026</span>

---

<!-- _class: bluf -->

## Bottom line

- Resistance enzymes are well understood, but GO usually holds only a generic term like **transferase activity**, or nothing.
- We reviewed **35 determinants** in 26 species and built a validated **ARO→GO mapping** (46 GO rows, 20 gaps).
- Applied to **4,182** CARD-linked UniProt entries it yields **1,784 candidate GO annotations**; they are **curator leads**.
- For enzymes, **Rhea + GO's rhea2go** already reaches **81%** of those entries. The gaps are **52 Rhea reactions with no GO term** and enzymes with no Rhea reaction. aro2go stays complete: it is the only route for mechanisms, processes and entries without Rhea.

---

## Why AMR, and why CARD

- **Sparse GO, rich biochemistry**: e.g. MphA and MphB had empty GOA records.
- **CARD / ARO** already curates mechanism, drug class, gene family and PMIDs for each determinant (OBO Foundry, CC-BY 4.0).
- ARO has **no GO cross-references** (zero `GO:` xrefs in 8,602 classes), so the bridge has to be built here.
- `response to antibiotic` (`GO:0046677`) is usually present and true. The gain is the **missing enzyme chemistry**.

---

## The pipeline

![h:500](aro2go-pipeline.svg)

---

## The mapping set

![h:470](aro2go-table.jpg)

<span class="small">aro2go.html: curator view of the SSSOM mappings, gaps and UniProt impact. `just validate-mappings` checks every ARO/GO CURIE and label.</span>

---

## Where the gains are

![h:500](candidates-by-term.svg)

---

## Spot check of six candidates

| # | Entry | Candidate GO | Verdict |
|---|---|---|---|
| 1 | MCR-1 | GO:0043838 pEtN transferase | correct, high value |
| 2 | RmtE | GO:0070043 rRNA guanine-N7 MTase | correct refinement |
| 3 | ermZ/srm1 | GO:0052910 23S A-N6 diMTase | correct, more precise |
| 4 | AAC(6')-Ib8 | GO:0034069 | redundant: has child GO:0047663 |
| 5 | OXA-1090 | GO:0008800 beta-lactamase | questionable: may be a PBP |
| 6 | FosK | GO:0004364 | mapping over-generalises (FosB) |

<span class="small">Fixes that followed: subsumption filter (104 suppressed), fosfomycin mapping restricted to FosA, Erm mapped to family-safe GO:0008988.</span>

---

## Two routes into GO: Rhea for enzymes

![h:300](rhea-coverage.svg)

- UniProt curates **Rhea** reactions on 3,441 CARD entries; GO's **rhea2go** turns them into MF terms (as for MphA/B).
- Tet(X) Q06DK7 has RHEA:50004 and EC 1.14.13.231 but gets only *monooxygenase activity*: no GO term carries the xref.
- aro2go adds an MF that rhea2go/ec2go do not entail to **343** entries, and a BP to **4,176**.

---

## Rhea reactions with no GO term (52)

| Rhea | Reaction (genes) | CARD entries |
|---|---|---:|
| RHEA:63228 | spectinomycin 9-O-adenylylation (aadA, spc) | 16 |
| RHEA:42772 | 16S rRNA m7G1405 (RmtA–H, Sgm) | 11 |
| RHEA:42632 | 23S rRNA m8A2503 (Cfr) | 6 |
| RHEA:58696/58712 | rifampicin monooxygenase (Rox, Iri) | 3 |
| RHEA:61564/61456 | tetracycline destructase (Tet(50/55/56)) | 3 |
| RHEA:874xx | GTP-dependent macrolide 2'-phosphorylation (MphB/J/K) | 3 |
| RHEA:42776, 46900, 57000, 61444/50004 | m1A1408 (KamB, NpmA); lipid A PEtN (MCR-1/2); streptothricin acetylation (Sat); Tet(X) | 2 each |
| RHEA:26064, 56304, 836xx, 63236 | Hph, Rph, Knt, AadK | 1 each |

<span class="small">Each now has a drafted GO term request naming its Rhea reaction, or an xref request (GO:0050073 for the GTP Mph reactions). GO:0043838 turned out to be the EptB Kdo enzyme, so MCR/EptA get a new lipid A term. Disagreements also show up ARO placements: ugd/ArnA/PmrF under "pmr phosphoethanolamine transferase", erm(32) under Erm A2058.</span>

---

## Enzymes without a Rhea reaction

| Gene (UniProt) | UniProt has | What is missing |
|---|---|---|
| AAC(2')-Ic (P9WQG9) | EC 2.3.1.- | UniProt only: GO:0047921 already carries EC 2.3.1.59 / RHEA:24516 |
| Vat(D) (P50870) | EC 2.3.1.- | Rhea reaction, full EC, GO term (streptogramin A O-acetyltransferase) |
| VanY(B) (Q47746) | EC 3.4.17.- | EC 3.4.17.14 fits GO:0009046 (EC xref only); Rhea has no reaction for that EC |
| EptA (P30845) | EC 2.7.-.- | EC 2.7.8.43, RHEA:46896/46904; new GO term (GO:0043838 is EptB's Kdo enzyme) |
| FosB (Q81EF2) | EC 2.5.1.- | Rhea reaction, full EC, GO term (fosfomycin bacillithiol-S-transferase) |

<span class="small">Five new full reviews (December 2026). 741 CARD entries have no Rhea reaction; most are not enzymes (efflux, Qnr, ribosomal protection, regulators).</span>

---

## Gene reviews: where GO has no term

![h:430](cfr-review-table.jpg)

<span class="small">Cfr review: generic rows marked over-annotated, tRNA carryover removed, and a new term proposed. Six such full reviews (tetX, fosB, arr, ereB, lnuA, cfr) each propose a missing leaf MF.</span>

---

## Results across the first 30 reviews

| Action | Rows |
|---|---|
| NEW | 47 |
| ACCEPT | 46 |
| MODIFY | 34 |
| KEEP_AS_NON_CORE | 6 |
| MARK_AS_OVER_ANNOTATED | 5 |
| REMOVE | 2 |

<span class="small">140 existing-annotation rows. NEW dominates because many TrEMBL accessions had no GOA at all. The 20-gene focused batch is draft-level (curator leads).</span>

---

## Status and next steps

- ✅ 35 gene reviews, SSSOM mapping set, pipeline, annotation-gain report with Rhea/rhea2go coverage, spot review.
- ⬜ File the 18 GO term requests, each naming its Rhea reaction and EC, plus Rhea xrefs on GO:0050073; move ARO:3004112 off GO:0043838.
- ⬜ Ask UniProt for Rhea/full EC on reviewed enzymes that lack them (AAC(2'), Vat, VanY, EptA, FosB); ask CARD about ugd/ArnA/PmrF and erm(32) placement.
- ⬜ Next families: mph(C/E/G), erm(B/C), mef(A/E), ere(A), CTX-M / KPC.

**Read more:** `projects/ANTIMICROBIAL_RESISTANCE.md` · `projects/ANTIMICROBIAL_RESISTANCE/aro2go.sssom.yaml` · `uniprot2aro2go.py` · `rhea_coverage.py`
