# HNRNPU review notes

## 2026-12-05 manual review

Automated deep research was not available in this checkout: the attempted
`perplexity` provider was unavailable and only `claude_code` was exposed. I
therefore assembled the review manually from the fetched UniProt and GOA records,
the PTHR12381 PAINT/phylogenetic reports, and the cached primary papers.

HNRNPU/SAF-A is much better characterized than the two human HNRNPUL paralogs.
The core signal is nuclear RNA and chromatin binding at the nuclear matrix:
SAF-A "interacts with chromatin-associated RNAs (caRNAs) via its RGG domain to
regulate human interphase chromatin structures" [PMID:28622508], and the SAF-box
itself is an SAR-binding element because "SAF-Boxes from four different origins,
as well as a synthetic SAF-Box peptide, bind to natural and artificial SARs with
high specificity" [PMID:11003645].

The splicing rows are also supported for HNRNPU, but they are one layer more
specific than generic RNA binding. The key direct paper reports that "hnRNP U
binds virtually to all classes of regulatory noncoding RNAs, including all snRNAs
required for splicing" and links this to U2 snRNP maturation [PMID:22325991].

I kept Xist/inactive-X, telomerase, c-MYC mRNP, transcriptional regulation and
mitotic-spindle rows as non-core contexts when the row had cached-paper support,
curator-accessed full-text support, or a row-specific UniProt function statement.
PMID:25843628 did not expose the HNRNPU Xist ChIRP-MS hit list in the cache, so
those rows defer to the source curator and use UniProt's Xist/Xi statement.
PMID:28221134 supported the nucleoplasm rows directly; membrane-proteome survey
rows were marked as over-annotations, exact cytosol and a few other rows without
visible row-specific support were left `UNDECIDED`, and bare `GO:0005515`
protein-binding rows were removed under
the generic protein-binding policy.

`just paint-losses human HNRNPU` reported no IRD or IKR loss on the HNRNPU
lineage. `GO:1990841` promoter-specific chromatin binding at PTN002644654 was
retained as a non-core PAINT transfer: the Oct4-promoter seed is rodent, but
human SAF-A rescues the mouse knockdown phenotype.
