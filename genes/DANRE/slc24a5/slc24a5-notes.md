# Notes for DANRE slc24a5

## 2026-12-12 first review

### Why this gene

slc24a5 is the zebrafish golden locus, whose cloning (Lamason et al. 2005) linked the human
ortholog's A111T variant to light skin in Europeans. It is a reviewed Swiss-Prot entry
(Q49SH1, NCKX5_DANRE) with 12 GOA rows, it had no folder under `genes/DANRE/`, and no open
issue or PR mentions it (GitHub search for `slc24a5`, 2026-12-12).

### How the source files were made

`just fetch-gene` could not run in this environment (no `uv` environment installed, and
`rest.uniprot.org` was not reachable). So:

- `slc24a5-goa.tsv` was written by the repo's own `fetch_goa_data` function
  (`src/ai_gene_review/etl/gene.py`), run on its own against QuickGO for Q49SH1. Same format
  and sorting as `fetch-gene`.
- `slc24a5-uniprot.txt` is the UniProt flat file for Q49SH1 from the EBI Proteins API
  (`https://www.ebi.ac.uk/proteins/api/proteins/Q49SH1`, `Accept: text/x-flatfile`), entry
  version 110 (04-NOV-2026).

Re-run `just fetch-gene DANRE slc24a5 --force` before merging so both files come from the
standard path; then re-run `just validate DANRE slc24a5`.

Done on 2026-12-19. `slc24a5-goa.tsv` came back byte-identical, so no annotation row changed.
`slc24a5-uniprot.txt` changed in two places only: the sequence-version line is now the real
`13-SEP-2005` instead of the `12-DEC-2026` the EBI Proteins API path had put there, and a
trailing blank line is gone. No quoted text moved, and `just validate DANRE slc24a5` passes.

Done on 2026-12-12 with the repo environment (`uv sync --frozen`): publication caches for
all nine PMIDs (`fetch-gene-pmids`), `backfill-record-sections` (nothing to change) and a
history record. Not done, because this environment could not reach the hosts: `just phylo`
(needs the PANTHER 19.0 bundle from data.pantherdb.org) and the `--terms` check (needs
go.db from semanticsql.berkeleybop.io). GO ids and labels were checked against QuickGO
instead; all 13 match and none is obsolete. No deep-research provider file exists; this
notes file is not one.

Done on 2026-12-19 on a networked machine: `just fetch-panther-release` (PANTHER 19.0) and
`just phylo DANRE slc24a5`, which wrote `slc24a5-phylo.yaml`. What the extract says about the
removed GO:0005262 IBA is recorded below; the two "not generated for this draft" caveats have
been dropped from the review and `status` is now `COMPLETE`.

### Literature

- Lamason et al. 2005 [source: PMID:16357253 "golden encodes a putative cation exchanger slc24a5 (nckx5) that localizes to an intracellular membrane, likely the melanosome or its precursor."] golden mutants have fewer, smaller, less dense melanosomes; human SLC24A5 is
  "functional in zebrafish".
- Yousaf et al. 2020 [source: PMID:32274888 "Similar to morphants, homozygous slc24a5ko mutants had significantly reduced melanin content and pigmentation."] Full text (PMC7269830): wild-type
  slc24a5 mRNA rescues morphants; OCA6 variants do not.
- Tsetskhladze et al. 2012 [source: PMID:23071798 "the A111T polymorphism into slc24a5 (golden) abolished mRNA rescue of the respective mutant phenotypes"]. Open access, full text read.
- Human NCKX5: exchanger activity measured, partly trans-Golgi network [source: PMID:18166528 "Using a heterologous expression system, we confirm for the first time that NCKX5 possesses the predicted exchanger activity."]; only trans-Golgi network in MNT1 cells [source: PMID:29981211 "Our results show that NCKX5 is not a PM resident and is exclusively located in the TGN."];
  in melanosome proteomes [PMID:17081065]; reaches mature melanosomes via HPS complexes
  [PMID:23364476]; activity not detectable in mouse pigment cells [source: PMID:27093457 "we could not unambiguously detect any NCKX5 activity."].

### Curation gap

A QuickGO query by reference returns no GO annotation for any gene citing PMID:16357253,
PMID:32274888 or PMID:23071798. The query shape works: PMID:9007256 (the albino/slc45a2 paper)
returns 456 rows and PMID:18166528 returns 15. Also checked the TrEMBL slc24a5 accession
A0ACM8DEX4 (4 IEA rows only), so this is not the ZFIN accession-remapping problem of issue
#4462. Comparators in the same role carry pigmentation terms by mutant evidence: ZFIN gives
slc45a2 and pmela developmental pigmentation (IMP) and pmela/tyrp1b melanosome organization;
MGI gives mouse Slc24a5 cellular pigmentation, eye pigmentation and melanosome assembly (ISO,
PMID:23364476).

### Calls

- ACCEPT: GO:0008273 (IBA, ISS), GO:0070588 (IBA), GO:0005802 (IBA, core location),
  GO:0005794 (IEA, root organelle kept), GO:0035725 and GO:0071805 (IEA).
- KEEP_AS_NON_CORE: GO:0006874 (IBA; seeds are plasma-membrane NCKX proteins, NCKX5 is
  intracellular and its effect on Ca2+ homeostasis is unmeasured); GO:0042470 melanosome
  (IEA; human proteomics and HPS-trafficking data for, targeted MNT1 localisation against).
- TOO_GENERAL: GO:0016020 membrane, GO:0055085 transmembrane transport (InterPro mappings).
- REMOVE: GO:0005262 calcium channel activity (IBA). NCKX proteins are antiporters, not
  channels. The PAINT node PTN000090975's only seed for this term is mouse Slc24a2 (MGI IDA,
  PMID:16407245, reduced Ca2+ flux in knockout neurons); the same IBA is on human and mouse
  NCKX5 and the other mouse Slc24a members. Worth a PAINT/MGI report. The phylo extract
  (2026-12-19) supports the removal rather than just failing to contradict it: PTN000090975 is
  the family root, a speciation node at LUCA with 206 leaves in 59 species and 13 subfamilies,
  so the term is asserted family-wide. `self_seed: false` and `target_in_seed_clade: false`;
  the only field leaning the other way is `seeds_on_target_branch: 1`, which is close to
  vacuous because that branch holds 192 of 206 leaves. By the tree the one seed is a paralog
  (`paralogs: 1`, `one_to_one_orthologs: 0`): slc24a5 is 15 steps below the node (3
  duplications, 1 horizontal-transfer node), the seed leaf 21 steps, meeting at a duplication
  node after Unikonts, with 36% identity over 439 aligned columns. The extract has
  `paint_slice: false`, so PAINT losses were not checked for any kept IBA row; closing that
  needs `just fetch-panther-paint PTHR10846` and a re-run of `just phylo`, which this
  environment cannot reach.
- NEW (both `acts_upstream_of_or_within`, IMP, PMID:16357253): GO:0048066 developmental
  pigmentation (also PMID:32274888) and GO:0032438 melanosome organization.
- NEW (`located_in`, ISS from human NCKX5, PMID:29981211): GO:0032588 trans-Golgi network
  membrane, also the core location.

### Independent review (2026-12-12)

A second reviewer, working without these notes, checked every call, quote and GO id. It
agreed with all actions and found every quote verbatim and every id live. Changes made from
it: the GO:0006874 propagation block now reads as a clean non-core transfer (no failure mode);
the membrane row's reason no longer claims the Golgi rows entail membrane, and the
trans-Golgi network membrane row was added; "functionally interchangeable" was corrected to
partial rescue by human cDNA [source: PMID:23071798 "partial rescue of the golden phenotype by human alleles of SLC24A5"]; PMID:9007256 is the Kelsh et al. 1996 screen, not an slc45a2 paper; the
MGI Slc24a5 pigmentation rows are ISO from human data; the HPS delivery of NCKX5 to melanosomes
is a proposal from mouse BLOC mutants; the REMOVE now quotes the Ca2+ flux result and flags
the seed as read at abstract level; substrates and the Na+ and K+ transport processes were
added to core functions. Not taken up: questioning the mouse Slc24a5 IMP row for negative
regulation of melanin biosynthesis, which is outside this gene's rows.

### Quote check

`uv run ai-gene-review validate --verbose` (without `--terms`) passed on 2026-12-12 with one
expected warning: `missing_tree_evidence` on the removed GO:0005262 IBA. That warning is
cleared as of 2026-12-19, now that `just phylo DANRE slc24a5` has run and the GO:0005262 row's
`summary` is quoted in the REMOVE's `supported_by`.
