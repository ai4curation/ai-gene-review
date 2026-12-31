# PF41 curation notes

## Evidence summary

PF41/Q8I1Y0 is a P. falciparum blood-stage six-cysteine protein with a signal
peptide, two six-cysteine domains, and no GPI anchor (`PF41-uniprot.txt`). The
2005 raft-like-membrane screen validated Pf12, Pf38 and Pf41 as merozoite surface
antigens from its abstract
[source: PMID:16203726 "Pf12, Pf38, and Pf41, were validated as merozoite surface antigens recognized strongly by antibodies present in naturally infected individuals"].

The main full-text P12/P41 paper reports that native P12 and P41 form a stable
heterodimer on infective merozoites and are shed after invasion
[source: PMID:22848665 "native P12 and P41 form a stable heterodimer on the infective merozoite surface and are secreted following invasion"].
It also notes earlier immunolocalization of P41 to the parasitophorous-vacuole
space in segmented schizonts and to the merozoite surface, fails to detect
erythrocyte-receptor binding by the P12-P41 complex, and reports that p12 and
p41 knockout parasites grow at normal rates in vitro with no obvious phenotype.
This makes the existing `GO:0005515 protein binding` row specific enough for
`GO:0046982 protein heterodimerization activity`, but keeps the P12/P41 complex
in the "known surface complex, unknown ligand and role" bucket.

PMID:23511632 is abstract-only in the cache. Its abstract directly supports the
antiparallel Pf12-Pf41 model by cross-linking and mass spectrometry, but it does
not demonstrate a direct PF41 process.

## Annotation decisions

| Term | Decision | Notes |
| --- | --- | --- |
| `GO:0005515 protein binding` | `MODIFY` to `GO:0046982 protein heterodimerization activity` | The IPI partner is PF12/PF3D7_0612700 and the biochemistry supports a stable PF12-PF41 heterodimer. |
| `GO:0005886 plasma membrane` | `ACCEPT` | Merozoite surface display and native heterodimerization with GPI-anchored PF12 place mature PF41 at the parasite plasma membrane. |
| `GO:0009986 cell surface` | `ACCEPT` | PF41 is detected at the merozoite surface. |
| `GO:0020004 symbiont-containing vacuolar space` | `KEEP_AS_NON_CORE` | True for segmented schizonts, but the function of this PF41 pool is not known. |

## PANTHER and PAINT note

UniProt places PF41 in the six-cysteine InterPro entries `IPR010884` and
`IPR051444` and in `PTHR38796:SF1`, and `just paint-losses PLAF7 PF41` reported
no IRD or IKR losses on the PF41 lineage. The candidate PAINT request is
intentionally conservative: ask GO/PANTHER to inspect the exact P12/P41-containing
node before placing merozoite-surface localization or protein heterodimerization,
and leave host-entry or receptor-binding terms off PF41 until the direct function
of the PF12-PF41 complex is known.
