# A0A3Q8IFX2 notes

- Seeded with `just fetch-gene LEIDO A0A3Q8IFX2`; GOA has 10 rows covering FBP aldolase activity, cytoplasm, glycolysis, SHP-1 binding, glycosome, flagellum, host-cell cytosol, and two host immune-response process rows.
- `just fetch-gene-pmids LEIDO A0A3Q8IFX2` found two cached references: PMID:24475071 for the enzyme/localization/vaccine study and PMID:18028878 for host SHP-1 binding. PMID:24475071 is full text; PMID:18028878 is abstract-only but directly states SHP-1 binding, in vitro SHP-1 activation, and host cytosolic fractions.
- Automated deep research was attempted with Falcon and Perplexity fallback, but Falcon failed in the sparse worktree because `templates/gene_research_go_focused.md` was absent and Perplexity was unavailable. Evidence was therefore reviewed manually in `A0A3Q8IFX2-deep-research-manual.md`.
- PANTHER PTHR11627 supports a PAINT candidate request for GO:0004332 and GO:0006096: both are asserted at root node PTN004279385, and the only checked class-I aldolase exception, Drosophila Ald2, is already blocked by an IKR. The PTHR11627 cytosol IBD should not be requested for this L. donovani enzyme because direct data localize LdAld to glycosome-like puncta and the flagellum.

## Dd8 and LdCL aldolase comparison

The authors deposited the aldolase sequence as GQ220750 and report the recombinant-enzyme result in PMID:24475071, “Similarly, the Km for FBP was calculated to be 2.06 mM for the enzyme Aldolase.” The deposited Dd8 coding sequence translates to ACT67434.1 (374 residues). The LdCL protein A0A3Q8IFX2 (sequence version 1, locus LdCL_360018300) contains 371 residues. [ENA GQ220750.1](https://www.ebi.ac.uk/ena/browser/view/GQ220750.1) · [LdCL UniProt record](A0A3Q8IFX2-uniprot.txt)

The global alignment contains 320 identical residues in 378 columns (84.66% identity, including gap columns). The other columns comprise 47 substitutions and 11 gap columns. I compared the full deposited CDS translation with the full UniProt protein using a global BLOSUM62 alignment (Biopython PairwiseAligner, gap open −10, extension −0.5). Both optimal alignments give the same counts. The 2.06 mM value therefore belongs to the assayed enzyme linked to the Dd8 deposit. Applying that value to LdCL would require a separate measurement.
