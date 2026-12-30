---
title: "cGAS-STING: a reviewed pathway project"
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

# cGAS-STING cytosolic DNA sensing

Ten candidate genes, all reviewed, plus a four-step signaling module

<span class="small">AI Gene Review · projects/CGAS_STING_PATHWAY · 2026</span>

---

<!-- _class: bluf -->

## Bottom line

- **cGAS** senses cytosolic DNA and makes **2'3'-cGAMP**; **STING1** then recruits **TBK1** to activate **IRF3** and type I interferon.
- **10 of 10** candidates reviewed: **1,352** existing GO annotations plus 3 NEW rows — 816 ACCEPT, 249 non-core, 97 REMOVE (93 of them generic <code>protein binding</code>), 96 MODIFY, 45 over-annotated, 26 UNDECIDED, 23 TOO_GENERAL.
- A four-step **cGAS-STING signaling module** spans sensor → STING → TBK1-family kinase → transcriptional output, with Drosophila variants where the fly has no counterpart.

---

## The pathway and what is covered

![h:500](cgas-sting-pathway.svg)

---

## Why this pathway

- Links innate immunity to **type 1 interferonopathies** (AGS, SAVI), **lupus**, **cancer immunotherapy** (STING agonists) and **senescence**.
- Many regulators were described **after 2020** (STING trafficking and degradation, intercellular cGAMP transfer), so GO annotation may lag the literature.
- A bounded set of about ten genes with a clear sensor → messenger → adaptor → kinase → transcription factor order.

---

## The largest review: STING1

![h:430](sting1-review-table.jpg)

<span class="small">STING1, 250 existing rows plus 1 NEW: 163 ACCEPT, 33 MODIFY, 25 REMOVE (all generic <code>protein binding</code>), 15 over-annotated, 13 non-core, 1 UNDECIDED. The NEW row is GO:0005546 phosphatidylinositol-4,5-bisphosphate binding (IDA). The screenshot is an earlier snapshot of the same review; the caption counts are current.</span>

---

## What the reviews changed

- **TREX1** gained a DNase-independent role: its C-terminus binds the oligosaccharyltransferase complex via DDOST and RPN1 and restrains lipid-linked oligosaccharide hydrolysis.
- **SAMHD1** is split into three core functions — the dNTP triphosphohydrolase, a catalysis-independent nuclease activator at stressed forks (GO:0170053), and LINE-1 ORF2p restriction (NEW: GO:0010526, GO:0005525).
- **TREX1** proposes a new GO term, `mitotic micronucleus`.

---

## Status and next steps

| Gene | State |
|---|---|
| All ten candidates | Reviewed |
| cGAS-STING signaling module | Built, 4 steps, `DRAFT` |

- ⬜ Model the negative-regulator arm (TREX1, SAMHD1, ENPP1) and the IRF7/IFNB1 amplification loop, or decide they belong elsewhere.
- ⬜ Obtain full text for the 21 **ENPP1** UNDECIDED rows.
- ⬜ Submit `mitotic micronucleus` to GO.

**Read more:** `projects/CGAS_STING_PATHWAY.md`
