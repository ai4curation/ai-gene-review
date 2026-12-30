# ARL13A notes

- ARL13A is the vertebrate paralog of ARL13B (PANTHER PTHR46090: ARL13A is SF1, ARL13B is SF3).
- **The affinage record is entirely about C. elegans ARL-13 / mammalian ARL13B**, the paralog; none of it is used.
- ARL13A-specific evidence:
  - Zebrafish Arl13a-mCherry localizes to about half of embryonic cilia and to microtubules; its expression diverges from arl13b; "arl13a and arl13b have evolved different roles" [PMID:30009987].
  - It lacks the catalytic glutamine [PMID:38606629] - but see the 2026-12-23 entry below: that loss
    is uninformative for this paralog, because ARL13B lacks the residue too.
  - The cheetah pseudogenization (premature stop codon) study lists ARL13A [PMID:39821281].
- **GOA calls** (as of the earlier rounds; superseded by the 2026-12-23 tree entry below)**:**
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
hydrolysis cycle using a GAP-supplied residue in trans [source: file:human/ARL13A/ARL13A-hypotheses/kgap-arl13a-paralog-determinants/openscientist.md "Every demonstrated ARL13B activity was therefore measured in a protein that already lacks the glutamine."].
The substitution that is actually unique to ARL13A is the invariant switch I threonine
[source: file:human/ARL13A/ARL13A-hypotheses/kgap-arl13a-paralog-determinants/openscientist.md "the invariant switch I threonine (ARF1 T48) is present in 29/30 human family members and absent only in ARL13A, which carries Cys52"],
which predicts nucleotide binding without normal effector-coupled switching while the P-loop, DxxG and
NKxD motifs stay intact.

Three determinants that carry ARL13B into and within the cilium fail together here: the C-terminal RVxP
targeting motif is absent clade-wide [source: file:human/ARL13A/ARL13A-hypotheses/kgap-arl13a-paralog-determinants/openscientist.md "present in the C-terminal 90 residues of 150/180 ARL13B orthologs and 0/95 full-length ARL13A orthologs"],
the TULP3-binding N-terminal amphipathic helix is degraded, and only one of the two palmitoylation
cysteines is conserved. The run therefore recommends withdrawing the six inherited ciliary terms and
GO:0003924 while retaining GO:0005525, and proposes no new term.

Those annotation actions were not taken in the commit that wired this gap, because five of the six
ciliary rows are IBA and CLAUDE.md requires reading the PANTHER tree from ARL13A-phylo.yaml, and quoting
the relevant row's summary, before an IBA row is overruled. That reading has since been generated and the
rows judged against it; see the 2026-12-23 tree entry below. The report also labels its own curation
table as leads requiring curator verification.

What the run establishes positively is that ARL13A is a functional gene whose function is unidentified
[source: file:human/ARL13A/ARL13A-hypotheses/kgap-arl13a-paralog-determinants/openscientist.md "ARL13A is a functional gene with an unidentified function."]: all 21 human-ortholog dN/dS comparisons sit
under purifying selection, the duplication dates to Euteleostomi, and expression is testis-restricted and
post-meiotic in two independent datasets. The sperm-flagellum localization is a lead only - one antibody,
no reliability score returned, and ARL13B shares the compartment.

## 2026-12-23 - PANTHER tree reading and the resulting annotation actions

`just phylo human ARL13A` on PANTHER 19.0 produced `ARL13A-phylo.yaml` for the five IBA rows, and it did
not support the determinant run's recommendation to withdraw all six ciliary terms uniformly. For
GO:0097730, GO:0060170 and GO:1905515 the PAINT node is a speciation node at Bilateria, the seeds sit in
both branches below it so the node is their common ancestor, and ARL13A descends from it sharing its
branch with one or two seeds [source: file:human/ARL13A/ARL13A-phylo.yaml "They sit in 2 of the 2 branches below the node, so the node is their common ancestor; 2 of them share ARL13A's own branch below it (PTN000918156)."].
That configuration argues for the transfer, so those rows are MARK_AS_OVER_ANNOTATED on lineage-specific
determinant loss rather than REMOVE.

Only GO:0097500 is removed: its single C. elegans arl-13 seed does not bracket the node, sitting five
steps below it with no seed on the ARL13A branch [source: file:human/ARL13A/ARL13A-phylo.yaml "The single seed leaf PTN000196367 is 5 steps below the PAINT node. By the tree the seed is an ortholog across later duplications of ARL13A."].
GO:0031514 moved from MODIFY to over-annotated, since its proposed replacement to the general cilium term
rested on other rows' zebrafish evidence rather than its own. GO:0003924 and GO:0097731 are over-annotated;
GO:0005525 stays ACCEPT on the intact P-loop, DxxG and NKxD.

Two corrections to the earlier write-up of this run. The palmitoylation leg was overstated: human ARL13A
retains both tandem cysteines and a third (`MFRLLSSCCS`, so Cys8, Cys9 and Cys11), and the 51.4% figure is
clade-wide conservation of Cys9, not a loss in this protein. And the determinant argument predicts no
ciliary entry for any ARL13A ortholog, while the one experiment in the clade found overexpressed tagged
zebrafish Arl13a in about half of embryonic cilia; partial overlap of an overexpressed fusion is the weaker
observation, but it has not been repeated at endogenous level, so an RVxP-independent route is not excluded.

PANTHER places the ARL13A/ARL13B duplication after Theria and before Eutheria, which disagrees with the
Euteleostomi date the run took from TimeTree. Recorded, not resolved.
