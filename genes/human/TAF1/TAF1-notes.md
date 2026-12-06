# TAF1 manual review notes

Deep research through the automated providers was attempted for the TAF family, but the Falcon provider was unavailable and the Perplexity fallback was also unavailable. The review below is therefore a manual synthesis from cached GOA references, the UniProt record, local Reactome caches, and row-specific PANTHER phylogenetic context.

## Core activity

TAF1 is the largest TFIID subunit and a scaffold for TBP and the other TAFs. UniProt summarizes it as the largest component and core scaffold of TFIID involved in complex assembly, and the direct TAF1-TAF7 structural paper reported that the human TAF1 winged-helix domain binds promoter DNA and is needed for TFIID promoter binding and ts13 rescue. These sources support the Pol II promoter-recognition/PIC-assembly core function and the accepted PANTHER IBA rows.

## Catalytic and chromatin activities

PMID:8980232 showed that human TAFII250 has histone acetyltransferase activity in vitro; the UniProt catalytic-activity block maps that reaction to protein lysine acetylation. PMID:8625415 showed that purified recombinant TAFII250 is an intrinsic serine kinase that phosphorylates RAP74/GTF2F1 and can autophosphorylate. Those activities are kept as core enzymatic activities in TFIID.

The bromodomain-family screen in PMID:22464331 and UniProt SUBUNIT text support a broad acetylated-histone reader role for TAF1. The H3K27me3 row rests on the conserved TAF1-TAF7 surface pocket in PMID:24927529 and is kept as non-core. The exact H4K16ac row from PMID:17996705 is left UNDECIDED because the cached abstract supports p53 acetyl-lysine binding, not that histone modification specifically.

## Non-core regulatory branches

TAF1 also has several experimentally supported but context-specific branches. PMID:12498690 tied a nucleolar TAF1 pool to UBF and Pol I transcription. PMID:15053879 and PMID:24289924 tied TAF1 kinase activity to p53 Thr55 phosphorylation and late attenuation of p53-dependent transcription after DNA damage. PMID:17237821 tied TAF1 to Mdm2 stabilization and p53 turnover, while PMID:18548200 showed that CK2 associated with TAFII250 is the principal Mdm2 kinase in that immunoprecipitation context. PMID:20181722 showed direct androgen-receptor binding and AR polyubiquitination; those rows are kept as non-core or marked as over-annotated where they overshoot the accessible evidence.

The zebrafish optic-tectum phenotype in PMID:26637982 was useful disease/development evidence, but it reports a developmental consequence of disrupting a core transcription factor rather than a direct midbrain-development activity of human TAF1.
