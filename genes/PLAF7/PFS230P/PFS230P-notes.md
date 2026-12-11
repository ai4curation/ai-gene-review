# PFS230P curation notes

## Scope

This review covers P. falciparum 3D7 `PFS230P` / `PF3D7_0208900`, the male
gametocyte surface protein P230p. `just fetch-gene PLAF7 PFS230P` seeded five
current GOA rows, all cellular-component annotations:

| Term | Evidence | Original reference | Decision |
| --- | --- | --- | --- |
| `GO:0005886` plasma membrane | EXP | PMID:12106866 | `ACCEPT` |
| `GO:0005886` plasma membrane | EXP | PMID:30297725 | `ACCEPT` |
| `GO:0005886` plasma membrane | IEA | GO_REF:0000120 | `ACCEPT` |
| `GO:0009986` cell surface | IDA | PMID:12106866 | `ACCEPT` |
| `GO:0009986` cell surface | IEA | GO_REF:0000044 | `ACCEPT` |

I tried to generate `PFS230P-deep-research-perplexity.md`, but the provider was
not available in this checkout (`Available: claude_code`). No provider-labeled
manual replacement was created; the synthesis below uses the seeded UniProt/GOA
files and the cached primary papers.

## Evidence synthesis

The 2002 Eksi and Williamson paper is abstract-only in
`publications/PMID_12106866.md`. The abstract directly shows that antibodies
against PfB0400w/PFS230P reacted only with stage V male gametocytes and not with
gametes or asexual parasites, and that the transcript peaked in stage III/IV
gametocytes before declining in gametes. The full cell-surface assay that
GeneDB and UniProt curated is not exposed in the cache, so the review accepts
the two PMID:12106866 location rows by deferring to those curated rows and by
corroborating them with the 2018 full text and UniProt's manually curated
`CC:SUBCELLULAR LOCATION` line.

The 2018 Marin-Mogollon et al. paper is full-text cached and supplies the main
P. falciparum functional evidence. CRISPR insertion disrupted `p230p` without
altering the neighbouring `p230` locus; p230p transcripts were absent from the
mutants, while `p230` and `p48/45` transcripts remained detectable. The same
paper reported that the wild-type mature gametocyte staining pattern suggested
surface-localized P230p and that anti-P230p staining was absent from mutant
gametocytes.

Loss of P230p did not stop gametocyte production or male gamete formation:
more than 90% of stage V mutant males still exflagellated. The primary in vitro
defect was loss of uninfected-red-cell attachment and exflagellation-centre
formation: wild-type parasites formed centres with more than 90% of activated
male gametocytes, whereas fewer than 5% of activated mutant males did. The
mosquito phenotype was severe, with more than 98% loss of oocyst development
and no salivary-gland sporozoites in mutant-fed mosquitoes. The authors could
not tell whether the RBC-binding defect fully explained the ookinete defect or
whether P230p has an additional fertilization-stage role, so I added
`GO:0044650` for the directly assayed male-gamete adhesion to uninfected host
red cells but did not add process terms for fertilization or mosquito
transmission.

QuickGO comparator checks on 2026-12-03 returned no `GO:0044650` row on
P. falciparum P230/PFS230 (`UniProtKB:P68874`), PFS230P (`UniProtKB:O96175`),
P48/45 (`UniProtKB:Q8I6T1`), or P47 (`UniProtKB:Q8IDN0`). The query did return
P47 process annotations and `GO:0044650` on the blood-stage adhesin RH2b
(`UniProtKB:C0H5F4`), so QuickGO was able to return positive Plasmodium process
and `GO:0044650` hits.

I considered a `GO:0009897` external side of plasma membrane row but left
PFS230P at `GO:0009986` cell surface and `GO:0005886` plasma membrane. The best
surface-localization sentence in the 2018 paper is a fixed-gametocyte staining
result phrased as "suggests", and P230p was only weakly detected either in or
on activated male gametes; intact-cell surface exposure in the functional male
gamete remains unresolved.

The P. falciparum phenotype is lineage-specific. The 2018 paper generated a
P. berghei `p230`/`p230p` double deletion and found wild-type-like
exflagellation-centre formation, matching prior single-deletion work in rodent
malaria parasites. This argues against a broad PAINT node that would propagate
the P. falciparum P230p RBC-attachment role across all Plasmodium P230p
orthologs.

## Candidate PAINT request

UniProt places PFS230P in the six-cysteine InterPro entries `IPR010884` and
`IPR051444` and in `PTHR38796:SF1`. Current QuickGO has no IBA row for the PLAF7
entry, consistent with the PLAF7 export gap identified in
`projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md`.

The candidate PAINT request is to inspect PANTHER family `PTHR38796`, split the
coarse six-cysteine clade enough to distinguish P. falciparum P230/P230p from
P36/P36p and P12/P41-like merozoite proteins, and decide whether the
experimentally supported P. falciparum P230p/P230 branch warrants inherited male
gametocyte or male gamete surface localization. The RBC-attachment and
exflagellation-centre phenotype should not be placed above the human-malaria
P230/P230p branch unless the tree separates rodent P230p descendants where the
same activity was experimentally absent.
