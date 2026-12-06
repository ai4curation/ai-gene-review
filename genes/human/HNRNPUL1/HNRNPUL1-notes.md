# HNRNPUL1 review notes

## 2026-12-05 manual review

Automated deep research was not available in this checkout: the attempted
`perplexity` provider was unavailable and only `claude_code` was exposed. I
therefore assembled the review manually from the fetched UniProt and GOA records,
the PTHR12381 PAINT/phylogenetic reports, and cached HNRNPUL1 papers.

HNRNPUL1/E1B-AP5 has direct support as a nuclear RNA-binding member of the
HNRNP U-like family: the first characterization says that "The E1B-AP5 gene
encodes a novel nuclear RNA-binding protein" related to hnRNP-U/SAF-A
[PMID:9733834]. I treated nuclear RNA binding and direct MRN/BLM-linked
double-strand-break repair support as its core curated claims.

Polo et al. identified HNRNPUL1 and HNRNPUL2 as MRE11-RAD50-NBS1 binding
partners and reported that "hnRNPUL1 and -2 stimulate DNA-end resection and
promote ATR-dependent signaling and DSB repair by homologous recombination"
[PMID:22365830]. The paper places the HNRNPUL proteins downstream of MRN and
CtIP and argues that they promote BLM recruitment to DNA breaks, so I added a
new homologous-recombination repair row to both HNRNPUL reviews rather than
leaving HNRNPUL1 as RNA-only.

The first E1B-AP5 characterization also connected the protein to adenovirus mRNA
export as a viral context, so the response-to-virus row is true but non-core.
PRMT2 binding/methylation was retained as a supported secondary context: the
PRMT2 paper reports that "HRMT1L1 is responsible for specific E1B-AP5
methylation in vivo" [PMID:11513728]. The BRD7 reporter-assay paper concludes
that "complex formation between BRD7 and E1B-AP5 links chromatin events" to
transcriptional regulation [PMID:12489984], and the review captures that work
with direction-specific RNA polymerase II transcription-regulation rows.

`just paint-losses human HNRNPUL1` reported no IRD or IKR loss on the HNRNPUL1
lineage. I accepted the PTHR12381 PAINT RNA-binding and splicing rows because
the resolved splicing seed lies on the HNRNPUL1 side of the family tree; in
contrast, I removed the many bare `GO:0005515` interaction rows because protein
binding alone is an uninformative molecular-function annotation.
