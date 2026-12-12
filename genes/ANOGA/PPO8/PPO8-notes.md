# PPO8 review notes

## Repository and database inputs

- `just fetch-gene ANOGA PPO8` succeeded on 2026-12-11, creating the
  UniProt, GOA and seeded AI-review files and caching the one cited paper,
  PMID:26732497. A follow-up `just fetch-gene-pmids ANOGA PPO8` confirmed that
  PMID:26732497 was already cached and did not re-download it.
- Automated deep research was unavailable in this checkout: provider
  `claude_code` was not a valid provider name, provider `claude-code` failed
  because Claude Code was not logged in and `agentapi` was absent from `PATH`,
  provider `codex` mapped to an unavailable `cyberian` provider, and provider
  `perplexity` was not available from the local `deep-research-client`
  installation. This manual note records the database and literature review
  instead.
- The review used the reviewed UniProt Q8MZM3 record, the QuickGO-derived GOA
  seed, the full text of PMID:26732497, and the local PANTHER PTHR11511 entries
  extract.
- `just fetch-gene` seeded five non-IBA PPO8 rows; `just phylo ANOGA PPO8`
  reported no IBA rows, and `just paint-losses ANOGA PPO8` reported no IRD or
  IKR loss on the PPO8 lineage.
- The successful PubMed E-utilities queries before NCBI throttling were
  `Anopheles gambiae PPO8`, `"PPO8" "Anopheles gambiae"`, and
  `"AGAP004976"`; both PPO8 queries returned only PMID:26732497, and the
  AGAP004976 query returned no hits.
- A broader PubMed E-utilities query for `Anopheles gambiae
  prophenoloxidase` on 2026-12-12 returned 46 family-level records, including
  PMID:26732497. A PubMed E-utilities query for `"AgPPO"` returned no records.

## Functional evidence

Hu et al. solved the 2.6 A structure of recombinant Anopheles gambiae PPO8 and
showed that the protein forms a tight homodimer. Each subunit has a type III
di-copper center with CuA ligated by His223, His227 and His252 and CuB ligated
by His379, His383 and His419. The identity of the crystallographic metals could
not be unambiguously distinguished from zinc, but the authors interpreted them
as copper and used CuCl2 in the activity assays; UniProt correspondingly
curates two copper ions per subunit from this paper.

The direct activity assays used cetylpyridinium chloride-activated recombinant
protein. AgPPO8 oxidized dopamine as an o-diphenol substrate, and Glu364 was
required: E364Q lost nearly 89% of dopamine oxidase activity relative to wild
type. The same activated enzyme hydroxylated tyramine to dopamine, and E364Q
lost 93% of that hydroxylase activity. GO:0004097 catechol oxidase activity is
therefore the directly supported molecular-function term. The GO term has exact
synonyms "diphenol oxidase activity" and "o-diphenolase activity" and GO's
GO:0004503 tyrosinase activity comment points oxidation of dopamine and other
diphenols back to GO:0004097. The tyramine hydroxylation is an
EC 1.14.18.-/RHEA:66596 activity in UniProt, but GO:0004503 specifically names
the tyrosine-to-DOPAquinone reaction, so this review records a proposed
tyramine 3-monooxygenase molecular-function term under GO:0016716 and links it
to the second core AgPPO8 reaction. QuickGO's live 2026-12-12 GO:0004503 record
defines that term as L-tyrosine plus O2 to L-DOPAquinone plus H2O and states
that GO:0004503 describes monooxygenation of the monophenol L-tyrosine, whereas
GO:0016716 is the live ancestor for EC 1.14 reactions using another compound as
one donor and incorporating one atom of oxygen.

Hu et al. is also the only PPO8-specific paper found by direct PubMed searches.
It amplified AgPPO8 cDNA from second instar larvae, expressed recombinant
full-length protein in E. coli, activated the purified enzyme with CPC, and did
not assay native secretion, PPO8 cleavage by an A. gambiae PAP, or a PPO8
knockdown/knockout phenotype. The two existing GO:0005576 extracellular-region
rows are therefore plausible transfers from other arthropod PPO biology rather
than direct native localizations for PPO8.

## PANTHER context

PPO8 is in PANTHER PTHR11511, "LARVAL STORAGE PROTEIN/PHENOLOXIDASE", and in
subfamily PTHR11511:SF24, named only GH04080P in the local PANTHER19 extract.
The family is mixed: many experimentally named insect phenoloxidases and the
Holotrichia diomphalia PPO1 source of the UniProt secreted-location transfer
sit in PTHR11511:SF4, while larval storage proteins and hexamerins sit in
PTHR11511:SF5. The local PTHR11511 directory currently contains no PAINT
annotations or family review. A future PAINT request should ask whether a
diphenol oxidase node can be added for arthropod phenoloxidase branches,
without propagating that activity to hemocyanin or storage-protein branches.

## Decisions

- GO:0004097 catechol oxidase activity (IDA, ARBA IEA): ACCEPT. Direct assays
  establish dopamine oxidation by CPC-activated AgPPO8, and GO uses this term
  for diphenol oxidase activity.
- Tyramine 3-monooxygenase activity: record as a proposed GO term and second
  core molecular function. Direct assays establish dopamine formation from
  tyramine, but GO:0004503 is not an exact fit because its definition names
  tyrosine as the substrate.
- GO:0016491 oxidoreductase activity (InterPro IPR002227 IEA): TOO_GENERAL.
  The tyrosinase copper-binding domain supports an oxidoreductase, but the
  direct GO:0004097 row is more specific.
- GO:0005576 extracellular region (SubCell IEA, Holotrichia ISS):
  KEEP_AS_NON_CORE. Secretion is plausible for an arthropod prophenoloxidase
  and transferred in UniProt from Holotrichia PPO1, but native A. gambiae PPO8
  secretion was not directly tested in PMID:26732497.
- GO:0005507 copper ion binding: NEW. The type III di-copper cofactor is part
  of the catalytic activity and is curated in UniProt from the AgPPO8 structure
  and activity paper.
