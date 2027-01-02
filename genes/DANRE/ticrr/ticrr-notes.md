# ticrr notes (DANRE, Q6DRL4)

## 2026-12-27 session log

- Source files were prepared before this session: `ticrr-uniprot.txt` (EBI dbfetch; rest.uniprot.org is
  blocked here), `ticrr-goa.tsv` (QuickGO via the repo's fetch code, 24 rows), the stub review, the cached
  `publications/PMID_20080954.md` (abstract only), and `interpro/panther/PTHR21556/` metadata and
  entries.csv (4 reviewed members: human, mouse, zebrafish, Xenopus laevis).
- Newly cached this session: 20116089, 21646402, 21700459 (abs), 22380713, 23696651, 23704573 (abs),
  25126958 (abs), 25557548, 25737283, 26405041, 28439015, 28623197 (abs; a retraction notice),
  28739856, 28785014, 29483155, 30037903, 30695077, 31964753, 32966791, 34534348, 34699733, 35091422,
  35231445, 36049481, 40624716, 41331242, 42156745, 43166740 (abs), and the plant DDR reviews
  30471728 and 32004947 (both abs).
- Full text of the zebrafish paper (PMID:20080954, PMC2807353) could not be obtained: the Europe PMC
  fullTextXML endpoint returns 500 for it, the PMC article page returns a bot check, and the NCBI
  efetch XML says the publisher does not allow download. So every verdict on the experimental rows rests
  on the abstract plus what later papers say about that work.
- `just phylo` / `just phylo-family` could not be run and `data.pantherdb.org` is blocked, so there is no
  PAINT slice and no tree listing for PTHR21556. Statements about node PTN001470787 come only from the
  QuickGO rows that cite it (see "Seed and node").
- zfin.org is blocked, so the two ZFIN genotypes in the WITH/FROM of the ZFIN rows
  (ZDB-GENO-100428-1 and -2) could not be looked up; they are presumably the two insertional alleles
  used in the paper.
- GO ids authored here were checked live on QuickGO (all current, none obsolete): GO:1902977, GO:1902975,
  GO:0003682, GO:0005634, GO:0006260, GO:0030174, GO:0033314, GO:0007095.
- `ai-gene-review validate` ends with 0 errors. One warning remains: the GO:0006260 rows carry MODIFY (IMP) beside
  ACCEPT (IBA, IEA). That is deliberate and follows the pattern in `genes/DANRE/fgf3` — the IMP row's own
  evidence resolves the step (pre-IC assembly), while the propagated and signature-based rows cannot and
  keep the general term.

## Identity

- 1824 aa, Swiss-Prot reviewed, PE 2 (transcript level); PANTHER PTHR21556:SF2, InterPro IPR026153
  (Treslin) with Treslin_N, Treslin_M and Treslin_STD Pfam domains
  [source: file:DANRE/ticrr/ticrr-uniprot.txt "Belongs to the treslin family."].
- UniProt's curated FUNCTION for this entry is tied to the zebrafish paper
  [source: file:DANRE/ticrr/ticrr-uniprot.txt "Required to prevent mitotic entry after treatment with ionizing radiation. {ECO:0000269|PubMed:20080954}."]; the TopBP1 interaction and replisome membership are
  "By similarity" from human Q7Z2Z1.
- The gene was found twice over: as *ticrr* in a zebrafish insertional-mutant screen for G2/M checkpoint
  regulators [source: PMID:20080954 "Through a screen for G2/M checkpoint regulators in zebrafish, we identified ticrr"], and as Treslin, a TopBP1 partner in Xenopus egg extracts
  [source: PMID:20116089 "We have identified a protein called Treslin that associates with TopBP1 in Xenopus egg extracts."].
- Orthology to yeast Sld3 was an open question in 2010 [source: PMID:20080954 "It remains to be determined whether Ticrr represents the vertebrate ortholog of the yeast pre-IC component Sld3, or a hitherto unknown metazoan replication and checkpoint regulator."] and was settled the next year
  [source: PMID:21700459 "Our results indicate that Treslin/ticrr is a genuine ortholog of Sld3 and that the Sld3-Dpb11 interaction has remained a critical nexus of S phase regulation through eukaryotic evolution."]. Homology is not interchangeability: neither Treslin nor DUE-B nor GEMC1 complements a
  fission yeast *sld3* mutant [source: PMID:22380713 "Our result showed that none of these metazoan proteins could rescue growth defect of the sld3 mutants."].

## Replication function

- The step: [source: PMID:20080954 "Most importantly, we find that ticrr deficiency disrupts chromatin binding of pre-IC, but not prereplication complex, components."] and [source: PMID:20080954 "Taken together, our data show that TICRR acts in association with TopBP1 and plays an essential role in pre-IC formation."]
- Same step in frog and human [source: PMID:20116089 "However, loading of the initiator protein Cdc45 onto chromatin cannot take place in the absence of Treslin."]; chromatin binding is upstream of TopBP1
  [source: PMID:20116089 "Binding of Treslin to chromatin in egg extracts occurs independently of TopBP1."]
- CDK control [source: PMID:21646402 "Treslin was phosphorylated within a conserved Cdk consensus target sequence (on S976 in X. laevis and S1000 in humans)."]; phospho-Treslin is rate-limiting for S phase
  [source: PMID:25737283 "We show here that phosphorylated TICRR is limiting for S-phase progression."]
- Chk1 brakes the same factor [source: PMID:25557548 "We found that the checkpoint-regulatory kinase Chk1 associates specifically with a C-terminal domain of Treslin (designated TRCT)"].
- Chromatin: [source: PMID:43166740 "We have found that the Treslin subunit contains a nucleosome-binding domain (NBD) spanning residues 950-1150."] and genome-wide binding in G1 that does not need licensed origins
  [source: PMID:40624716 "We show that TRESLIN and MTBP binding during G1 does not require origins licensed with loaded MCMs."]
- This is why the IMP DNA replication row was MODIFYed to GO:1902977 / GO:1902975: the paper resolves the
  step. Comparators carry those terms — human CDC45 has GO:1902977 (IBA) and yeast SLD3 has GO:1902975
  (IBA), checked on QuickGO.

## Checkpoint roles: how direct?

- The fish phenotypes: [source: PMID:20080954 "Specifically, the loss of ticrr impairs DNA replication and disrupts the S/M checkpoint, leading to premature mitotic entry and mitotic catastrophe."] and failure to arrest
  after irradiation (quote above).
- The objection, from the group that later tested it: [source: PMID:23696651 "did not eliminate the possibility that the observed effect was a secondary consequence of the replication function of Ticrr"]. Their
  positive result is biochemical, with a purified fragment (893-1257) and with LacR-tethered TopBP1:
  [source: PMID:23696651 "In this study, we show that Treslin stimulates ATR phosphorylation of Chk1 both in vitro and in vivo in a TopBP1-dependent manner."] They did not test a damage-induced arrest, and they say so:
  [source: PMID:23696651 "Although our data clearly demonstrate a role for Treslin in the activation of ATR, the physiological role of Treslin in the ATR-mediated checkpoints remains to be further investigated."]
- A second, ATR-independent mechanism for the S/M link: [source: PMID:36049481 "we show here that the TRESLIN-MTBP complex prevents a premature entry into G2 from early S-phase independently of ATR/CHK1 kinases"], with
  the dose argument [source: PMID:36049481 "In contrast, a partial depletion of TRESLIN already affects the checkpoint without a measurable effect on DNA replication."] — which is the strongest evidence that the
  checkpoint phenotype is not merely a shadow of reduced DNA synthesis. Note the species difference:
  [source: PMID:36049481 "In contrast to zebrafish embryos (Sansam et al., 2010), S-phase human cells depleted of TRESLIN were not in a mitotic state"].
- Kumagai's frog/human work saw damage accumulate without detectable Chk1 activation and left the
  direction open [source: PMID:20116089 "These observations suggest that Treslin might be necessary directly or indirectly for the activation of Chk1 (see Discussion)."].
- Verdicts: GO:0033314 ACCEPT (two species, two candidate mechanisms, one of them dose-separated from
  replication); GO:0007095 KEEP_AS_NON_CORE (true for fish, mechanism untested anywhere); GO:0010212 and
  GO:0000086 KEEP_AS_NON_CORE as readouts of the same experiment.
- GO:0006281 DNA repair: UNDECIDED. The abstract reports no repair assay, and failing to arrest after
  irradiation is not failing to repair. The row cannot be removed from the abstract alone (the curator read
  the full text), and a `full_text_request` is attached. It matters beyond this gene: the DNA repair rows on
  human Q7Z2Z1 and mouse Q8BQ33 are ISS transfers from this row (QuickGO, checked this session).

## Seed and node

Node **PANTHER:PTN001470787** (PTHR21556), from the QuickGO rows alone — PANTHER's PAINT slice and tree
could not be fetched, so the node's event, taxon and snapshot date are unknown. The rows give 64 receiving
proteins in 55 species, all dated 2020-05-04, with six terms and two seeds:

| term | seed |
|---|---|
| GO:0006260 DNA replication | ZFIN:ZDB-GENE-040728-1 (this gene) |
| GO:0007095 mitotic G2 DNA damage checkpoint signaling | ZFIN:ZDB-GENE-040728-1 (this gene) |
| GO:0033314 mitotic DNA replication checkpoint signaling | ZFIN:ZDB-GENE-040728-1 (this gene) |
| GO:0003682 chromatin binding | UniProtKB:Q7Z2Z1 (human TICRR) |
| GO:0005634 nucleus | UniProtKB:Q7Z2Z1 |
| GO:0030174 regulation of DNA-templated DNA replication initiation | UniProtKB:Q7Z2Z1 |

The "only seed" claim checks out against a table made from QuickGO in the
session and not committed (`ticrr-PTN001470787-members.tsv`): the three
process terms have zebrafish *ticrr* as their single seed. The members file also shows how deep the node
is — recipients include *Arabidopsis* (F4KHP4), maize, rice, grape, cucumber, *Marchantia*, *Amborella*,
the charophyte alga *Klebsormidium nitens*, *Trichoplax*, *Nematostella*, *Daphnia*, sea urchin and the
vertebrates. Verdicts (a PTHR21556 family review is drafted but not in the repository yet):

- **GO:0006260 — seed holds, spread holds.** The mutant phenotype and the pre-IC defect are exactly what
  the term says, the same step fails in frog and human, and the family is the Sld3 lineage, so replication
  is the oldest thing about it. SOUND.
- **GO:0007095 — seed holds for zebrafish, spread does not.** One fish IR-arrest phenotype, which the
  follow-up authors would not call direct, propagated to green algae and flowering plants. Vertebrate
  Treslin reaches the damage machinery through its C-terminal regions
  [source: PMID:35091422 "Chk1 binds to the very C-terminal 99 amino acids of Treslin"], and
  [source: PMID:35091422 "The C-terminal region of the TDIN is present in many metazoans but is absent from yeast and plants"]. Plant DNA damage signalling is organised around SOG1
  [source: PMID:32004947 "SUPPRESSOR OF GAMMA RESPONSE 1 (SOG1), one of the newly identified components of DDR in plant genome, appears to play central role in this signaling network."] and is in any case
  [source: PMID:30471728 "DDRs in plant cells are not understood in detail to allow comparison with those in yeast and mammalian cells."]. The evidence supports the term for vertebrates only; whether the node is too deep needs the
  tree, which could not be read, so it is UNRESOLVED, with no action proposed.
- **GO:0033314 — seed holds; spread undecided.** Supported in two vertebrates, and the mechanism proposed
  for human TRESLIN-MTBP (the firing factor counting unfired origins) could be inseparable from origin
  firing and therefore old. But the fish and human phenotypes differ in kind and nothing outside the
  vertebrates has been tested. UNRESOLVED, no action.
- The three human-seeded terms (chromatin binding, nucleus, regulation of initiation) are SOUND: they
  describe the shared origin-firing step rather than a vertebrate cell-cycle response.

Supporting observations, not recorded as structured claims
because PANTHER's alignment could not be read: the plant and algal members are about half the
length of the vertebrate proteins (Arabidopsis F4KHP4 948 aa, cucumber A0A0A0KVT3 1012 aa, maize
A0A1D6MFD2 950 aa, *Klebsormidium* A0A1Y1IP34 2588 aa being the exception, versus 1824-1985 aa for fish,
frog and human), and a scan of their sequences finds no counterpart of the E[ST]P.K CDK/TopBP1-binding
site that is present at the equivalent position in the vertebrate (Q6DRL4 977 "IIEESPIK", Q7Z2Z1 997
"VVEESPEK"), sea urchin and *Nematostella* sequences.

## What could not be checked

- The full text of PMID:20080954 (see above): which figures support the DNA repair row, whether any repair
  assay was done, and whether the S/M and G2/M phenotypes were separated.
- The PANTHER tree and PAINT slice for PTHR21556: node event, taxon, leaf counts, where the seed sits
  below the node, and whether PAINT records any IRD on the path. The gene review says so.
- ZFIN genotype records for the two alleles.
- Whether any plant or invertebrate Treslin homolog has been studied at all: searches of Europe PMC for
  Treslin/TICRR/Sld3 with plant, Arabidopsis, algae, *C. elegans* or *Drosophila* terms returned nothing
  about these proteins (the *C. elegans* hits are SLD-2/RECQL4 work, PMID:24535824 and PMID:42806161).
