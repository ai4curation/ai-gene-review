# ARL13A notes

- ARL13A is the vertebrate paralog of ARL13B (PANTHER PTHR46090: ARL13A is SF1, ARL13B is SF3).
- **The affinage record is entirely about C. elegans ARL-13 / mammalian ARL13B**, the paralog; none of it is used.
- ARL13A-specific evidence:
  - Zebrafish Arl13a-mCherry localizes to about half of embryonic cilia and to microtubules; its expression diverges from arl13b; "arl13a and arl13b have evolved different roles" [PMID:30009987].
  - It lacks the catalytic glutamine [PMID:38606629] - but see the 2026-12-23 entry below: that loss
    is uninformative for this paralog, because ARL13B lacks the residue too.
  - The cheetah pseudogenization (premature stop codon) study lists ARL13A [PMID:39821281].
- **GOA calls:**
  - Ciliary location IBA/IEA rows → KEEP_AS_NON_CORE (supported by zebrafish).
  - Process IBAs (non-motile cilium assembly, receptor localization to non-motile cilium) → UNDECIDED (paralog transfer, untested), with propagation root cause UNRESOLVED.
  - GTP binding → ACCEPT; GTPase activity → UNDECIDED.
- WHOLLY_DARK gap.
- Review round (PR #4174):
  - Motile cilium (IBA) → MODIFY to GO:0005929 cilium (TERM_SCOPING_PROBLEM): nothing shows motility.
  - Ciliary membrane (IBA) → UNDECIDED: membrane association untested.
  - Non-motile cilium (IBA) and 9+0 cilium (IEA) → non-core, each with its own reasoning.
  - The gap boundary now says "not directly measured for ARL13A".
  - Overexpressed zebrafish Arl13a also marks spindle and midbody microtubules; noted in the description.

## 2026-12-23 - OpenScientist determinant test (kgap-arl13a-paralog-determinants)

The run refuted the premise this review's knowledge gap was built on. The missing catalytic glutamine
carries no information about ARL13A, because ARL13B lacks the residue as well, and 11 of 30 reviewed
human Arf-family and Sar1-family GTPases lack it, including SAR1A and SAR1B, which complete a normal
hydrolysis cycle using a GAP-supplied residue in trans [file:human/ARL13A/ARL13A-hypotheses/kgap-arl13a-paralog-determinants/openscientist.md
"Every demonstrated ARL13B activity was therefore measured in a protein that already lacks the glutamine."].
The substitution that is actually unique to ARL13A is the invariant switch I threonine
[file:human/ARL13A/ARL13A-hypotheses/kgap-arl13a-paralog-determinants/openscientist.md
"the invariant switch I threonine (ARF1 T48) is present in 29/30 human family members and absent only in ARL13A, which carries Cys52"],
which predicts nucleotide binding without normal effector-coupled switching while the P-loop, DxxG and
NKxD motifs stay intact.

Three determinants that carry ARL13B into and within the cilium fail together here: the C-terminal RVxP
targeting motif is absent clade-wide [file:human/ARL13A/ARL13A-hypotheses/kgap-arl13a-paralog-determinants/openscientist.md
"present in the C-terminal 90 residues of 150/180 ARL13B orthologs and 0/95 full-length ARL13A orthologs"],
the TULP3-binding N-terminal amphipathic helix is degraded, and only one of the two palmitoylation
cysteines is conserved. The run therefore recommends withdrawing the six inherited ciliary terms and
GO:0003924 while retaining GO:0005525, and proposes no new term.

Those annotation actions are NOT taken yet. Five of the six ciliary rows are IBA, and CLAUDE.md requires
reading the PANTHER tree from ARL13A-phylo.yaml, and quoting the relevant row's summary, before an IBA
row is overruled; no phylo file has been generated for this gene. The report also labels its own curation
table as leads requiring curator verification.

What the run establishes positively is that ARL13A is a functional gene whose function is unidentified
[file:human/ARL13A/ARL13A-hypotheses/kgap-arl13a-paralog-determinants/openscientist.md
"ARL13A is a functional gene with an unidentified function."]: all 21 human-ortholog dN/dS comparisons sit
under purifying selection, the duplication dates to Euteleostomi, and expression is testis-restricted and
post-meiotic in two independent datasets. The sperm-flagellum localization is a lead only - one antibody,
no reliability score returned, and ARL13B shares the compartment.
