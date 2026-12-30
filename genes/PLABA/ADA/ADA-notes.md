# ADA curation notes

## Baseline

- Started from `origin/main` `affdd409a3` in a dedicated worktree for
  `PLABA/ADA`.
- The PlasmoDB candidate row is `A0A509ALD0`, `ADA_PLABA`, gene `ADA`,
  P. berghei ANKA adenosine deaminase / S-methyl-5'-thioadenosine deaminase.
- `just fetch-gene PLABA ADA` created `ADA-uniprot.txt`, `ADA-goa.tsv`,
  `ADA-ai-review.yaml`, and the full-text cache for PMID:19728741.

## Annotation review

- PMID:19728741 directly cloned the P. berghei ANKA ADA gene and assayed the
  recombinant enzyme with adenosine and MTA. Both molecular functions are core:
  GO:0004000 adenosine deaminase activity and GO:0090614
  5'-methylthioadenosine deaminase activity.
- The PANTHER/TreeGrafter rows for GO:0004000, GO:0006154,
  GO:0046103 and GO:0005829 are biologically compatible with a soluble
  Plasmodium ADA and agree with the existing PTHR11409 family review where that
  review covers the root PAINT calls.
- The GO:0043103 hypoxanthine salvage TreeGrafter row is biologically adjacent
  to Plasmodium ADA but must not be retained because the term is obsolete. The
  row was marked over-annotated, while GO:0009168 carries the current upstream
  purine-salvage process claim.
- GO:0009897 external side of plasma membrane and GO:0060169 negative
  regulation of adenosine receptor signaling pathway look like spillover from
  human ecto-ADA/CD26 biology. P. berghei ADA has no signal peptide or membrane
  anchor in UniProt, and Ho et al. support a soluble intracellular metabolic
  enzyme rather than a host-surface receptor regulator.
- GO:0019239 deaminase activity is true but uninformative once the exact
  adenosine and 5'-methylthioadenosine deaminase activities are both retained.
- GO:0009168 purine ribonucleoside monophosphate biosynthetic process is broad
  but sound for Plasmodium ADA. Ho et al. describe ADA and PNP routing inosine
  and MTI to hypoxanthine for downstream conversion to IMP.

## PAINT candidates

- P. berghei is grafted onto PTHR11409:SF43 in the current PANTHER/TreeGrafter
  data and receives no GO IBA export, so the QuickGO rows are IEA TreeGrafter,
  InterPro or EC rows rather than IBA rows.
- If P. berghei and P. vivax are added as ordinary PAINT leaves later, the
  mammalian-host Plasmodium ADA branch should be considered for
  GO:0090614 5'-methylthioadenosine deaminase activity. The exception is
  P. gallinaceum ADA, which Ho et al. found had no detectable MTA activity, so
  this request should be node-scoped rather than placed on all SF43 ADAs.
- The PTHR11409 PTN000150939 GO:0009897 and GO:0060169 assertions appear too
  broad for the Plasmodium ADA subtree. The exact PAINT child node to prune
  needs tree inspection because PLABA ADA's QuickGO row names the grafted
  PANTHER:PTN000892432 source rather than a native Plasmodium leaf.
