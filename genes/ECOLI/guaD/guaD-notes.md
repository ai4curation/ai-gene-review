# ECOLI guaD notes

## 2026-10-02

`just fetch-gene ECOLI guaD` seeded 12 GOA annotations for reviewed UniProt
accession P76641 and fetched PMID:10913105 as full text. PMID:20023034 was
available only as an abstract in the local publication cache even though it has
a PMCID; the abstract directly reports that an E. coli guanine deaminase
deletion mutant is deficient in ammeline deaminase activity, and also frames
ammeline deamination as a promiscuous activity of widespread GuaD orthologs.

`just deep-research-falcon ECOLI guaD --fallback perplexity-lite` failed because
no deep-research providers were configured (`OPENAI_API_KEY`,
`EDISON_API_KEY`, `ASTA_API_KEY`, `PERPLEXITY_API_KEY`, and `agentapi` were
unavailable), so this review relies on the cached papers, UniProt, PANTHER
PTHR11271, and the existing PSEPK guaD review.

`just fetch-fitness ECOLI guaD` failed because no local FEBA database was
present at `/srv/home/cmungall/repos/feba/cgi_data/feba.db` and the remote bulk
source was unreachable.

Decision sketch:

- Accept the exact guanine deaminase activity and guanine catabolic process
  annotations. Maynes et al. purified recombinant E. coli GuaD and showed
  guanine-to-xanthine turnover with `Km = 15.4 +/- 1.8 uM` and
  `kcat = 3.18 +/- 0.12 s^-1`.
- Keep zinc ion binding as non-core. The zinc measurement and chelator
  inhibition in PMID:10913105 verify it as a catalytic cofactor property rather
  than the defining activity.
- Keep the cytosol IBA as non-core.
- Mark broad hydrolase parent terms as over-annotated because GO:0008892 carries
  the experimentally established substrate specificity.
- Keep ammeline aminohydrolase activity as a non-core promiscuous activity:
  PMID:20023034 reports an E. coli guaD knockout phenotype for ammeline
  deamination, and PMID:31283204 later directly showed secondary ammeline
  deaminase activity for purified EcGuaD, but the physiological purine substrate
  remains guanine.

## Completion pass

- Completion pass (2026-11-09): generic parents of the accepted guanine deaminase activity / guanine catabolic process rows are now TOO_GENERAL (true but entailed by the child), and every row carries vetted supported_by (PTHR11271 PAINT lines, UniProt curated reaction/pathway, PMID:10913105). Status set to COMPLETE.


## 2026-12-14 PANTHER 19.0 IBA phylogenetic audit

- Generated `guaD-phylo.yaml` (`PTHR11271:SF6`, leaf `PTN000138515`, 439 aa).
- Audited all 4 GOA `IBA` rows and aligned `propagation_review` with `interpro/panther/PTHR11271/PTHR11271-review.yaml` (all 4 nodes assessed `SOUND`):
  - `GO:0005829` (`cytosol`, `PTN000138454`, pre-LUCA duplication root, 6 steps, path length 2.212): `KEEP_AS_NON_CORE` (`NO_FAILURE_NON_CORE`), seeded by Murinae `Gda` orthologs (`MGI:MGI:95678`, 35.5% identity over 420 columns, and `RGD:621617`).
  - `GO:0006147` (`guanine catabolic process`, `PTN000138455`, LUCA `SF6`/`SF49` guanine-deaminase clade node excluding `SF48` HutF `PTN000138516`, 5 steps, path length 1.604): `ACCEPT` (`NO_FAILURE_CORE`), seeded by yeast `GUD1` (`SGD:S000002397`, 31.8% identity over 418 columns) and mouse `Gda` (`MGI:MGI:95678`).
  - `GO:0008270` (`zinc ion binding`, `PTN000138455`): `KEEP_AS_NON_CORE` (`NO_FAILURE_NON_CORE`), sole seed *E. coli* `GuaD` (`UniProtKB:P76641`, `SUPPORTS_TRANSFER`, `PMID:10913105`).
  - `GO:0008892` (`guanine deaminase activity`, `PTN000138455`): `ACCEPT` (`NO_FAILURE_CORE`), self-seeded by `UniProtKB:P76641` (`SUPPORTS_TRANSFER`) alongside 5 eukaryotic `GDA`/`GUD1` orthologs (nearest `SGD:S000002397`, 31.8% identity over 418 columns).
