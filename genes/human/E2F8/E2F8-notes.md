# E2F8 curation notes

E2F8 is the E2F7 paralog in the atypical E2F branch. The E2F8 characterization paper shows
that purified recombinant E2F8 binds an E2F consensus DNA site without a DP cofactor,
inhibits E2F-driven promoters, and reduces E2F target-gene expression when ectopically
expressed in diploid fibroblasts [PMID:16179649].

The core review therefore keeps E2F8 as a nuclear, sequence-specific RNA polymerase II
transcription repressor. The PAINT root node for GO:0000978 and GO:0000981 is broad but
is directly seeded by human E2F8 for the current PTHR12081 tree, so these IBAs are retained.
The inherited RNA polymerase II regulation row is correct but too general beside the
accepted negative and positive directional rows.

The E2F7/E2F8 heteromer is supported by PMID:18202719, which places both proteins in a
DNA-binding complex at E2F-responsive promoters after DNA damage; because E2F7's UniProt
SUBUNIT line states that E2F7 forms heterodimers with E2F8, the E2F8->E2F7 IPI row was
modified from bare GO:0005515 to protein heterodimerization activity. The UniProt E2F8
SUBUNIT line correctly records E2F8 homodimers but appears to carry over the E2F7 partner
sentence verbatim, making the heterodimer partner self-referential. High-throughput Y2H and
binary-interactome GO:0005515 rows from PMID:25416956, PMID:32296183 and PMID:32814053 were
removed under the bare-protein-binding policy.

The VEGFA/angiogenesis branch is kept as a non-core positive transcriptional output because
PMID:22903062 shows direct E2F7/E2F8 binding and HIF1-cooperative stimulation of the VEGFA
promoter. Mouse-derived placenta, trophoblast, endoreduplication and cytokinesis-bypass rows
are also kept as specialized outputs of atypical E2F transcriptional control. Hepatocyte
differentiation was marked over-annotated because the UniProt-summarized liver phenotype is
polyploidization rather than direct hepatocyte differentiation.
