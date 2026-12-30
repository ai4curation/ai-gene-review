# PF12 curation notes

## Evidence summary

PF12/C6KSX0 is a P. falciparum blood-stage six-cysteine protein with a signal
peptide, two six-cysteine domains, and a predicted C-terminal GPI anchor
(`PF12-uniprot.txt`). The 2005 raft-like-membrane screen validated Pf12, Pf38
and Pf41 as merozoite surface antigens from its abstract
[PMID:16203726]. The 2006 GPI-anchored-proteome paper is also abstract-only in
the local cache and reports radioactive-glucosamine proteomics that identified
Pf12 among 11 validated GPI-anchored schizont/merozoite proteins
[PMID:16603573].

The main full-text paper shows that native P12 and P41 form a stable
heterodimer on infective merozoites and are shed after invasion
[PMID:22848665]. It also localizes native P12 to the parasitophorous-vacuole
space in schizonts and to the released merozoite surface, fails to detect
erythrocyte-receptor binding by the P12-P41 complex, and reports that p12 and
p41 knockout parasites grow at normal rates in vitro with no obvious phenotype.
This makes the existing `GO:0005515 protein binding` row specific enough for
`GO:0046982 protein heterodimerization activity`, but keeps the P12/P41 complex
in the "known surface complex, unknown ligand and role" bucket.

PMID:23511632 is abstract-only in the cache. Its abstract directly supports
punctate apical staining in late schizonts and the antiparallel Pf12-Pf41
heterodimeric model by cross-linking and mass spectrometry, but it only states
that the localization is consistent with a potential role in host-cell
attachment or invasion. I therefore did not accept the existing
`GO:0044409 symbiont entry into host` row as a demonstrated PF12 process.

## Annotation decisions

| Term | Decision | Notes |
| --- | --- | --- |
| `GO:0005515 protein binding` | `MODIFY` to `GO:0046982 protein heterodimerization activity` | The IPI partner is P41/PF3D7_0404900 and the biochemistry supports a stable PF12-P41 heterodimer. |
| `GO:0005886 plasma membrane` | `ACCEPT` | Merozoite surface display plus GPI anchoring place mature PF12 at the parasite plasma membrane. |
| `GO:0009986 cell surface` | `ACCEPT` | Native P12 is detected at the merozoite surface. |
| `GO:0009897 external side of plasma membrane` | `NEW` | Adds the sidedness of the exposed GPI-tethered complex without reintroducing an obsolete GPI-anchored component term. |
| `GO:0020004 symbiont-containing vacuolar space` | `KEEP_AS_NON_CORE` | True for schizonts, but the function of this PF12 pool is not known. |
| `GO:0044409 symbiont entry into host` | `MARK_AS_OVER_ANNOTATED` | The structural paper supports apical localization rather than invasion activity, and the functional assays found no direct receptor-binding or deletion phenotype. |
| `GO:0045177 apical part of cell` | `KEEP_AS_NON_CORE` | The cached 2013 abstract directly reports apical staining in late schizonts. |

## PANTHER and PAINT note

UniProt places PF12 in the six-cysteine InterPro entries `IPR010884` and
`IPR051444` and in `PTHR38796:SF1`, but the PANTHER family is currently unnamed
and the current GOA seed has no IBA row. The candidate PAINT request from this
review is intentionally conservative: ask GO/PANTHER to inspect the exact
P12/P41-containing node before placing merozoite-surface localization or
protein heterodimerization, and leave host-entry or receptor-binding terms off
PF12 until the direct function of the PF12-P41 complex is known.
