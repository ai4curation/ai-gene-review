---
title: "Plant-encoded biosensors"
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

# Plant-encoded biosensors

Borrowing plant immune receptors to sense microbes (curation status)

<span class="small">AI Gene Review · projects/BIOSENSORS · 2026</span>

---

<!-- _class: bluf -->

## Bottom line

- ORNL's **SEED SFA** builds plant biosensors that sense microbes through **immune receptors** and report or respond.
- Flagship: a **chitin sensor** that splits GFP across **LYK5** and kinase-dead **CERK1**; chitin pairing rebuilds fluorescence.
- **Arabidopsis cohort done:** all 20 listed genes are reviewed — **828** annotation rows adjudicated, **21** new terms proposed. 6 reviews are `COMPLETE`, 14 still `DRAFT`.
- **Populus side blocked:** PtLecRLK1 has no UniProtKB accession to review against.

---

## The engineered chitin sensor

![h:490](chitin-split-gfp.svg)

---

## Why curate the parts

- A sensor inherits the **specificity of its receptors** and the **wiring of the pathway** it taps.
- Receptor classes of interest: LRR-RLKs (FLS2, EFR, BAK1), LysM-RLKs (CERK1, LYK5, LYK4), lectin RLKs (Populus PtLecRLK1).
- Downstream responses the page tracks: ROS burst (RBOHD), MAPK activation, SA/SAR genes (NPR1, PR genes); defense promoters can drive reporters.
- Other SEED designs noted: split-intein dimerization sensor, Plant RNA Vision RNA biosensor.

---

## How far the parts have been reviewed

![h:490](sense-response-coverage.svg)

---

## Status and next steps

- ✅ Map genes to UniProt/TAIR IDs — all twenty, in the page's Curation Status table.
- ✅ Review the receptors the sensor borrows: **LYK5, LYK4**, PEPR1/2 and CERK1 all have reviews.
- ✅ Cross-reference Arabidopsis defense pathway annotations — EFR and BIK1 are off `INITIALIZED`.
- ⬜ Sign off the 14 reviews still `DRAFT`, CERK1 among them.
- ⬜ Identify orthologs in *Populus trichocarpa* — blocked: `Potri.T022200` (PtLecRLK1) resolves to no UniProtKB accession. Its one reported interactor, the PP2C-domain PKG **A0A2K1WXY2**, is reviewable today.

**Read more:** `projects/BIOSENSORS.md` · `genes/ARATH/CERK1/`
