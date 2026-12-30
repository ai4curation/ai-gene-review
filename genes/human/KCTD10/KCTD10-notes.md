# KCTD10 (Q9H3F6) — curation notes

KCTD10 (potassium channel tetramerization domain-containing 10; also **BACURD3**)
is, despite the "potassium channel tetramerization domain" name, **not an ion
channel**. It is the **substrate-recognition subunit of a Cullin-3–RBX1 (CRL3 /
BCR) RING E3 ubiquitin ligase**. Family: BACURD (BTB/POZ adapters for CUL3).

## Core molecular function

- Substrate-specific adapter of a **BCR(BTB-CUL3-RBX1)** E3 ubiquitin ligase
  complex; mediates ubiquitination of multiple substrates for proteasomal or
  lysosomal degradation, or non-degradative (signaling) ubiquitination
  [UniProtKB:Q9H3F6 FUNCTION].
- Binds CUL3 directly via its N-terminal **BTB/POZ** domain and oligomerizes —
  forms a two-fold symmetric BTB tetramer in isolation and a **5:5 heterodecamer with CUL3** [PMID:28963344].
- GO MF: **ubiquitin-like ligase-substrate adaptor activity** (GO:1990756, IDA
  [PMID:30404837]); complex: **Cul3-RING ubiquitin ligase complex** (GO:0031463).

## Substrate-specific outcomes (pleiotropic; non-core)

- **RHOB** — K63-linked polyubiquitination → lysosomal degradation, preserving
  endothelial barrier function. [source: PMID:29358211 "RhoB is primarily K63 polyubiquitinated and subsequently degraded in lysosomes."] [source: PMID:29358211 "Cullin-3–Rbx1– KCTD10–mediated RhoB ubiquitination and degradation preserves endothelial barrier function"]
- **CEP97** — proteasomal degradation upon serum starvation, removing the
  CEP97–CP110 complex from the mother centriole to license **primary cilium
  formation**. "Cullin-3-KCTD10-mediated CEP97 degradation promotes primary cilium formation." (PMID:30404837)
- **SLC7A11 (xCT)** — destabilization by polyubiquitination → reduced cystine
  uptake and GSH synthesis → **positive regulation of ferroptosis**. The
  CRL3^KCTD10 E3 is opposed by the deubiquitinase USP18. [source: PMID:38959043 "KCTD10 destabilizes SLC7A11 by promoting its polyubiquitylation for subsequent proteasome degradation, leading to shortened protein half-life."]
- **TICAM1/TRIF** — K27-linked polyubiquitination at Lys-523, promoting
  TLR3/4-mediated innate immune signaling [UniProtKB FUNCTION, PMID:31511519].
- **KCTD13** — degradative ubiquitination controlling neuronal progenitor
  proliferation (by similarity); **TCEA2** — ubiquitination to resolve
  transcription–replication conflicts [UniProtKB FUNCTION, PMID:41062692].

## Localization, structure, isoforms

- Cytoplasmic KCTD10 staining is visible in the SLC7A11 study (PMID:38959043,
  supplementary figure S2C). The original cytoplasm IDA cites PMID:30404837 and
  awaits a full-text check. Its abstract directly supports the mother centriole.
  Nuclear localization is supported by PMID:19125419 and HPA reports nucleoplasm.
- Homo-oligomer (BTB-mediated); interacts with CUL3, KCTD13, TNFAIP1, PCNA,
  POLD2. Three splice isoforms (Q9H3F6-1/-2/-3).

## UniProt reference checks

- **Cilium assembly (GO:0045724).** The full text of PMID:29358211 examines RHOB
  turnover and endothelial barrier function. Repoint this IDA to PMID:30404837,
  which reports impaired ciliogenesis after depletion of the CEP97 ligase.
- **Ferroptosis (GO:0160020).** The cited PMID:30404837 abstract concerns CEP97.
  Check the full text before changing the reference. PMID:38959043 is a candidate
  because its experiments link KCTD10-mediated SLC7A11 turnover to ferroptosis.

## Summary

KCTD10's single core molecular function — **CRL3 substrate-recognition adapter** —
is deployed against several unrelated substrates (RHOB, CEP97, SLC7A11, TICAM1,
KCTD13, TCEA2), so its many biological-process annotations (Rho signaling,
ciliogenesis, ferroptosis, endothelial barrier, innate immunity) are
substrate-specific consequences of one ubiquitin-ligase-adapter activity rather
than independent core functions.

## Human Protein Atlas localization

The Human Protein Atlas lists Nucleoplasm as the main subcellular location of KCTD10 (ENSG00000110906). The entry was checked on 2026-12-14. [HPA subcellular record](https://www.proteinatlas.org/ENSG00000110906-KCTD10/subcellular)
