# LytB curation notes

## Evidence summary

LytB/Q8I295, also named IspH, is the P. falciparum apicoplast homolog of the
IspH HMBPP reductase that catalyzes the terminal MEP-pathway step. The UniProt
record curates EC 1.17.7.4, two ferredoxin-dependent Rhea reactions that
produce IPP or DMAPP, the `[4Fe-4S]` cofactor, an apicoplast location, and
membership in `PTHR30426:SF0`.

All three local publication caches are abstract-only, so the review quotes only
their abstracts plus UniProt's curated Swiss-Prot comments. The 2005 FEBS
Letters paper directly supports LytB's core role: its abstract states that LytB
catalyzes the last DOXP/MEP reaction, that P. falciparum LytB was catalytically
active with ferredoxin and FNR, and that LytB and ferredoxin formed a stable
complex [PMID:16289098]. The abstract therefore supports the HMBPP reductase
activity, the direct MEP-pathway row, and the existence of the ferredoxin
interaction; it does not support a distinct regulation-of-MEP-pathway role for
LytB. The 2013 structure abstract independently supports P. falciparum LytB as
an Fe/S-containing HMBPP reductase [PMID:24188825].

The GOA-cited apicoplast paper is also abstract-only. Its abstract explains
that P. falciparum apicoplast precursors have bipartite signal-peptide and
transit-peptide leaders and describes PATS as a sequence-feature prediction
system [PMID:11738814], but it does not name LytB or a direct LytB localization
assay. The seeded experimental apicoplast row is biologically right, and
UniProt separately curates the location, so the review keeps the row while
recording a suspected GeneDB evidence-code defect.

## Annotation decisions

| Term | Decision | Notes |
| --- | --- | --- |
| `GO:0005515 protein binding` | `REMOVE` | The Fd interaction is true, but bare protein binding adds no information beyond the Fd-dependent HMBPP reductase reaction. |
| `GO:0005737 cytoplasm` | `TOO_GENERAL` | ARBA stops at generic cytoplasm; the apicoplast rows capture the informative organelle location. |
| `GO:0010322 regulation of isopentenyl diphosphate biosynthetic process, methylerythritol phosphate pathway` | `MODIFY` to `GO:0019288` | PMID:16289098 supports LytB as the terminal MEP enzyme, not as a distinct regulator of the pathway. |
| `GO:0019288 isopentenyl diphosphate biosynthetic process, methylerythritol phosphate pathway` | `ACCEPT` | LytB directly produces IPP from HMBPP in the terminal MEP-pathway reaction. |
| `GO:0020011 apicoplast` | `ACCEPT` | LytB is curated and seeded as an apicoplast-targeted enzyme. |
| `GO:0046872 metal ion binding` | `MODIFY` to `GO:0051539` | The generic metal-binding mapping is correct but less specific than LytB's [4Fe-4S] cluster binding activity. |
| `GO:0050992 dimethylallyl diphosphate biosynthetic process` | `ACCEPT` | LytB produces DMAPP from HMBPP. |
| `GO:0051745 4-hydroxy-3-methylbut-2-enyl diphosphate reductase activity` | `ACCEPT` | Exact activity for the LytB/IspH reaction. |

## PANTHER and PAINT note

The PANTHER PTHR30426 review already records the PAINT gap that matters for
LytB: `PTN000764789` carries `GO:0051745`, `GO:0019288` and `GO:0005829`, but
that node covers Eubacteria and excludes Plasmodium. The family review assesses
HMBPP reductase activity as family-wide, so the candidate PAINT request is to
place `GO:0051745` and `GO:0019288` on a node that covers the Plasmodium LytB
branch while keeping bacterial cytosol off the apicoplast enzymes.
