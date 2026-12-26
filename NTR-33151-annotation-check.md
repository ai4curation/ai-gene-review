# Annotation check: go-ontology NTR 33151 (PANoptosis)

Scope: the 40 *Mus musculus* gene products proposed for annotation in the NTR, checked against
(a) the 10 PMIDs the NTR cites, read in full from PMC, and (b) current GOA/UniProt for each
mouse protein (QuickGO, fetched 2026-12-26). Not a verdict on whether the term should be
created — just what the evidence does and does not support per gene.

## Checks that pass

- All 40 NCBI Gene IDs resolve to the named mouse gene (esummary, taxid 10090). No ID errors.
- All 10 PMIDs resolve to real papers whose titles match their intended role, and all 10 are
  open access in PMC. No transposed or wrong identifiers.
- Reviewed UniProt accessions exist for 39/40. `Ifngr2` has **no Swiss-Prot entry** — only
  TrEMBL Q63953 — which matters if annotations are to be made on UniProt accessions.

## The big picture

**27 of the 40 already carry at least one pyroptosis, necroptosis or apoptosis annotation**, and
13 carry none of the three. More importantly, GOA has already annotated the PANoptosis papers
themselves by decomposing them into component processes. Mouse Casp6 carries
`GO:0070269` + `GO:0060545` + `GO:0043065` + `GO:0002218`, all traceable to PMID:32298652 (an
NTR-cited paper) via UniProt ISS/ISO; human CASP6 carries the same four as IDA directly on that
PMID. Mouse Zbp1 likewise carries `GO:0097527`, `GO:0140639` and `GO:0043065` from the ZBP1
PANoptosis papers. So the practical question is not "is this biology annotated" but "should the
conjunction get its own term instead of the three parts" — worth saying explicitly in the thread.

Nine mouse UniProt entries (Zbp1, Aim2, Ripk1, Pycard, Fadd, Casp1, Casp8, Ripk3, Mefv) already
carry "Component of the AIM2 PANoptosome complex" in `CC SUBUNIT`, cited to PMID:34471287.
**GO has no PANoptosome term** (`PANoptosome` and `PANoptosis` both return nothing in QuickGO and
OLS), yet complex membership — ASC co-IP, single-cell ASC-speck colocalisation — is the most
direct molecular evidence in several of these papers. A cellular-component NTR may be the more
tractable request than the process term, or at least a companion to it.

## Per-gene verdicts

### A. Supported by a cited paper, mouse genetics, death readout (23)

Zbp1, Aim2, Mefv, Nlrp3, Nlrp12, Nlrc5, Pycard, Casp1, Casp8, Ripk3, Fadd, Ripk1, Casp6, Gsdmd,
Gsdme, Mlkl, Casp3, Casp7, Irf1, Stat1, Nos2, Tlr2, Tlr4 — with three caveats:

- **Tlr2 / Tlr4** are required for heme+Pam3 death (PMC10330523 Fig 5A–B), but the mechanism is
  transcriptional priming: they induce *Nlrp12* and *Nlrc5* expression, and "NLRC5 expression
  alone is not sufficient to induce cell death" (PMC11283362). That is upstream signalling, not
  execution — the existing TLR signalling terms may serve better than a death term.
- **Casp3, Casp7** individually give no or only partial protection (PMC7674074 Fig S7A).
- **Gsdmd, Gsdme, Mlkl**: PMID:42520933 — the newest cited paper — shows no single deletion ever
  fully blocks, the triple KO still falls short of `Casp8−/−Ripk3−/−`, and deleting one does not
  reduce activation of the others. Strong support for the pathway's existence; weak support for
  annotating any one executioner as the executioner.

### B. A cited paper tested the gene and found it NOT required (6)

These are the ones I would flag first in the thread, because the NTR's own references argue
against them:

| Gene | What the cited paper shows |
|---|---|
| **Ifnar1, Ifnar2, Irf9** | PMC7674074 Fig S3A screened IRF1/2/3/5/7, IFNAR1, IFNAR2, IRF9, STAT1, TRIF, MDA5, MAVS, cGAS, STING, GBP2, PTPN6 — "cell death was **only impaired** in IRF1- and STAT1-deficient BMDMs" |
| **Nlrc4** | PMC8603942: HSV1 and *F. novicida* death is "AIM2-dependent and NLRP3- and NLRC4-**independent**" |
| **Tlr3** | PMC8603942 Extended Data Fig 2: "Innate immune sensors TLR3, MDA5, NLRP6 and NLRP12 and adaptors Trif and MAVS are **not required**". (In PMC7062518 poly(I:C) is only the stimulus used on TAK1-deficient cells.) |
| **Ninj1** | PMC12207079: "deletion of Ninj1 **did not protect** the cells from cell death in response to canonical NLRP3 stimulation"; LDH release only partially reduced |

Ninj1 does have real support elsewhere — PMID:38409108, not in the NTR's list — so the fix is to
cite that paper, not to drop the gene.

### C. No supporting evidence in any cited paper (9)

| Gene | Status in the cited set | Real evidence elsewhere? |
|---|---|---|
| **Ifngr1, Ifngr2** | **zero mentions** across all 10 papers + the review Dr Gaudet linked | none found |
| **Tnfaip3** (A20) | **zero mentions** | PMID:41773863 — porcine cells, and A20 *restricts* PANoptosis |
| **Sharpin** | **zero mentions** | only general LUBAC/TNFR1-death literature; a restraint |
| **Jak1, Jak2** | narrative only; "JAK2 is known to signal upstream of IRF1 through STAT1" cited to a 2004 review. No Jak KO, no JAK inhibitor experiment | none found |
| **Casp9** | not in any body text | PMID:43038175 (Nov 2026, CRISPR Casp9-deficient iBMDMs, doxorubicin) — genuine, uncited |
| **Pstpip2** | appears only as a *disease-model citation* (`Pstpip2cmo` redundancy, PMC12207079) | PMID:38073114 — mouse kidney knock-in, but PSTPIP2 *protects* |
| **Adar** | review narrative only (PMC10842719) | PMID:34686350 — good mouse genetics, but ADAR1 *restricts* PANoptosis |
| **Tnfrsf1a** | one background mention of the TNFR1 signalling cascade; no KO | TNFR1 death literature generally |

### D. Sign problem: restraints, not participants (5)

`Map3k7`, `Tnfaip3`, `Sharpin`, `Adar`, `Pstpip2` are all on the list, but in every case the death
happens **in their absence**:

- Map3k7/TAK1: the whole of PMC7062518 is death *in TAK1-deficient* macrophages
- Adar: "ADAR1 **suppresses** this PANoptosis by interacting with the Zα2 domain of ZBP1"
- Tnfaip3/A20: "A20 **restricted** the PANoptosome assembly and downstream death signalling"
- Pstpip2: "HDAC-mediated **silencing** of PSTPIP2 … contributes to … PANoptosis"
- Sharpin: skin inflammation in `cpdm` mice is TNFR1-driven death *released* by loss of SHARPIN

Annotating these `involved_in PANoptosis` would invert the sign. They belong under negative
regulation, and Map3k7 already carries `GO:0060546` and `GO:1902443` for exactly this. This is
the single most consequential issue in the gene list — it affects 5 of the 40, and the NTR
proposes no regulation children at all ("Children terms: None proposed at this stage").

## Term-structure notes

1. **Parent.** `is_a GO:0012501 programmed cell death` sits oddly with a definition that says
   "lytic". `GO:0097300 programmed necrotic cell death` (syn. "regulated necrosis") is the
   existing home for lytic regulated death and would make `GO:0141201 pyroptotic cell death` a
   sibling rather than an unrelated branch.
2. **Participation vs necessity.** Most of the evidence is knockout-protects-from-death. For the
   upstream sensors and signalling proteins (TLRs, TNFR1, JAK/STAT/IRF, NOS2) that establishes
   necessity for the stimulus, not that the product does any of the work of dying. A signalling
   pathway child, or use of the existing signalling terms, would separate the two cleanly.
3. **The NTR's own caution cuts against several rows.** It says PANoptosis "should not be
   inferred solely from the presence or expression of molecular markers", and PMID:42520933
   confirms the executioners are individually uninformative — yet the list includes genes whose
   only tie is marker activation.
4. **Taxon.** All rows are proposed for mouse, but much of this biology already propagates to
   human by ISS/ISO; whether the term is to be annotated in human too is worth settling up front.

## Suggested reply to the thread

Pare the 40 to the ~23 with mouse genetic, death-readout evidence in the cited papers; move the
five restraints to a negative-regulation child; drop or re-cite the nine with no support in the
cited set (Ninj1, Casp9, Adar and Pstpip2 each have a specific uncited paper to point at); and
note that IFNAR1/2, IRF9, NLRC4 and TLR3 were tested in the cited papers and found dispensable.
Separately, ask whether a `PANoptosome` complex term is wanted alongside — UniProt already uses
the name on nine mouse entries and GO has no equivalent.

---

Evidence files (full texts, GOA dumps, per-gene tallies):
`/tmp/claude-0/s/699429275895/scratchpad/pan/` — not durable, regenerate with the scripts there.
