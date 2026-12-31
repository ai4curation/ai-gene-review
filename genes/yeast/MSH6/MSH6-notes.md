# MSH6 (Q03834, YDR097C, *Saccharomyces cerevisiae*) — curation notes

Reviewed for issue 3963 (yeast DNA-repair candidate reviews, mismatch-repair arm).
Sister reviews in flight: MSH2 (#9673), MLH1 (#9921). PMS1 and MSH3 are not yet
reviewed.

No `-deep-research-*` provider file beyond SGD could be generated: `just deep-research
yeast MSH6 --provider perplexity` failed in this environment with `Provider 'perplexity'
not available. Available: claude_code`, so the only provider source is the machine-fetched
SGD curated description (`MSH6-deep-research-sgd.md`). Everything below is my own reading
of the cached publications and the UniProt record.

## Identity and nomenclature

- 1242 aa, UniProtKB Q03834, SGD:S000002504, ORF YDR097C, synonym **PMS3**
  [source: file:yeast/MSH6/MSH6-uniprot.txt "Name=MSH6; Synonyms=PMS3; OrderedLocusNames=YDR097C;"].
- The `PMS3` synonym matters for reading the older literature: Kramer *et al.* 1989
  assayed heteroduplex correction in `pms1`, `pms2` and `pms3` strains
  [source: PMID:2685551 "Low-efficiency repair also characterized pms3 strains, except that correction of single-nucleotide loops occurred with an efficiency close to that of PMS wild-type strains"]. That paper predates the 1996 cloning of *MSH6* but is a legitimate
  citation for *MSH6* loss-of-function, which is why SGD's IMP row on `GO:0006298` citing
  a 1989 paper is **not** a wrong-reference case.
- PANTHER PTHR11361 (DNA MISMATCH REPAIR PROTEIN MUTS FAMILY MEMBER), subfamily
  PTHR11361:SF148 (DNA MISMATCH REPAIR PROTEIN MSH6)
  [source: file:yeast/MSH6/MSH6-uniprot.txt "PANTHER; PTHR11361:SF148; DNA MISMATCH REPAIR PROTEIN MSH6; 1."].

## Core biology

**MutSα.** Msh6 heterodimerises with Msh2 to form MutSα, the mispair-recognition
factor of post-replicative mismatch repair. Alani co-overexpressed and purified the pair
[source: PMID:8816473 "109-kDa Msh2 and 140-kDa Msh6 proteins were cooverexpressed in S. cerevisiae and shown to interact in an immunoprecipitation assay"], and the purified
complex is selective for the substrates MutSα is held to handle in vivo
[source: PMID:8816473 "Purified Msh2p-Msh6p selectively bound to duplex oligonucleotide substrates containing a G/T mismatch and a +1 insertion mismatch but did not show specific binding to +2 and +4 insertion mismatches"]. UniProt states the division of
labour inside the dimer explicitly
[source: file:yeast/MSH6/MSH6-uniprot.txt "Heterodimerizes with MSH2 to form MutS alpha, which binds to DNA mismatches thereby initiating DNA repair"].

**Which mispairs are Msh6's.** The genetics splits MSH2-dependent repair into two
overlapping branches [source: PMID:8600025 "one that recognized single-base mispairs and requires MSH2 and MSH6, and a second that recognizes insertion/deletion mispairs and requires a combination of either MSH2 and MSH6 or MSH2 and MSH3"]. In vivo correction of
defined heteroduplexes agrees [source: PMID:9520271 "In msh6 mutants, repair efficiency of most base/base mismatches was reduced to a similar extent as in msh3 msh6 double mutants"].
So base-base mispairs are the Msh6-specific substrate class and single-nucleotide loops
are shared with Msh3 — a point the meiotic data below reproduce exactly.

**The mispair-binding domain is Msh6's.** UniProt places a "Mispair-binding domain" at
305..421 [source: file:yeast/MSH6/MSH6-uniprot.txt "REGION 305..421"] and the
mutagenesis series pins the recognition chemistry to residues in it: Phe337 substitutions
grade from partially functional to null [source: file:yeast/MSH6/MSH6-uniprot.txt "F->K: Completely abolishes mismatch repair."], and `msh6-F337A` is recognition-defective as a
complex [source: PMID:10347163 "the MSH2-msh6-F337A complex displayed a mismatch recognition defect"]. Glu339 is substrate-selective rather than globally required
[source: file:yeast/MSH6/MSH6-uniprot.txt "E->A: Defective in repairing 8-oxo-G-A mismatches."].
This is why the two mispair-binding GO rows are `contributes_to` on a complex activity
yet still say something specifically about *Msh6*: Msh6 supplies the recognition
residues.

**ATP.** Both subunits bind ATP but behave differently
[source: file:yeast/MSH6/MSH6-uniprot.txt "MSH6 binds and hydrolyzes ATP rapidly, whereas MSH2 catalyzes ATP at a substantially slower rate"], and mispair occupancy feeds back on
Msh6's own ATPase [source: file:yeast/MSH6/MSH6-uniprot.txt "Binding to a mismatched base pair suppresses MSH6-catalyzed ATP hydrolysis, but not the activity of MSH2"]. Studamire
*et al.* separated the two subunits' ATPase contributions genetically and biochemically
[source: PMID:9819445 "Complexes defective in the Msh6p ATPase, however, displayed weak ATPase activities that were unaffected by the presence of DNA substrate"] [source: PMID:9819445 "Mutations in either subunit resulted in a mismatch repair defect"]. ATP also switches the complex off DNA
[source: PMID:9545323 "Addition of ATP or the nonhydrolyzable ATPgammaS reduces binding of the MSH2-MSH6 complex to the DNA substrates markedly"] and onto MutLα
[source: PMID:9545323 "Here, we show that MSH2-MSH6 forms a ternary complex with MLH1-PMS1 on a mismatch containing DNA substrate. The formation of this ternary complex requires ATP"].
PCNA then resolves that intermediate [source: PMID:11237611 "the replication processivity factor proliferating cell nuclear antigen (PCNA), which plays a critical role in MMR at step(s) prior to DNA resynthesis, disrupted preformed ternary complexes"].

**PCNA coupling.** The N-terminal ~270 residues are disordered
[source: file:yeast/MSH6/MSH6-uniprot.txt "Disordered"] and carry a PIP box at 27..34
[source: file:yeast/MSH6/MSH6-uniprot.txt "The PIP box serves as a PCNA(POL30)-recognition and -binding motif"]. Shell *et al.* showed the region is a tether rather than a folded
module [source: PMID:17531814 "the Msh6 NTR is a natively disordered domain that forms an extended tether between Msh6 and PCNA"] and that it does more than bind PCNA
[source: PMID:17531814 "we have demonstrated genetically that the NTR of Msh6 has an important role in MMR that is partially redundant with PCNA binding"]. Abolishing the PIP-box
contact alone is only a partial defect
[source: file:yeast/MSH6/MSH6-uniprot.txt "FF->AA: Abolishes interaction with PCNA (POL30), but only causes a moderate mismatch repair defect."], and conversely *strengthening* the
PCNA–Msh6 contact is deleterious [source: PMID:20967232 "PCNA was evolved for higher binding affinity for Pol32, Rad30, Rad27, Msh6, and Ung1"] [source: PMID:20967232 "increases in PCNA-partner interaction affinities led to severe in vivo phenotypic defects"]. The DisProt `nucleic acid binding`
annotation (`GO:0003676`, EXP) comes from this same paper's characterisation of the
unstructured N-terminal tether.

**Meiosis.** Tetrad analysis gives the same substrate split as the mitotic genetics
[source: PMID:16702432 "Efficient repair of the base-base mismatch required Msh2p, Msh6p, Mlh1p, and Pms1p, but not Msh3p"] and shows Msh6 is dispensable for the four-base loop
[source: PMID:16702432 "Efficient repair of the four-base loop required Msh2p, Msh3p, Mlh1p, and Pms1p, but not Msh4p, Msh5p, Msh6p"]. Note that Msh6 is not part of the meiotic
crossover MutS branch [source: PMID:9374523 "No hetero-oligomers are observed between the mismatch repair MutS proteins (Msh2p and Msh6p) and either Msh4p or Msh5p"], so
`GO:0000710 meiotic mismatch repair` is the right meiotic term and no MSH4/MSH5-style
crossover term belongs here.

**Localisation.** Nuclear by GFP-fusion screening
[source: PMID:14562095 "we describe the construction and analysis of a collection of yeast strains expressing full-length, chromosomally tagged green fluorescent protein fusion proteins"] and by UniProt [source: file:yeast/MSH6/MSH6-uniprot.txt "SUBCELLULAR LOCATION: Nucleus"]. Abundant: [source: file:yeast/MSH6/MSH6-uniprot.txt "Present with 5330 molecules/cell in log phase SD medium"]. The same Tkach screen that scores nucleus also
scores cytoplasm; see the cytoplasm note below.

## Secondary and context-dependent roles

- **Holliday junctions.** MutSα binds four-way junctions at least as tightly as mispairs
  [source: PMID:10066781 "the Saccharomyces cerevisiae MSH2/6 complex binds to Holliday junctions and has an affinity and specificity for them that is at least as high as it has as for mispaired bases"] and stimulates their cleavage by phage resolvases
  [source: PMID:10066781 "The MSH2/6 complex enhanced the cleavage of Holliday junctions by T4 endonuclease VII and T7 endonuclease I"]. Real in vitro binding; the authors
  themselves frame the in vivo role as a prediction from genetics, and UniProt hedges it
  [source: file:yeast/MSH6/MSH6-uniprot.txt "May also be involved in resolution of recombination intermediates"]. Kept non-core.
- **Interstrand cross-link repair.** MutSα works with Mph1-Mgm101 in a Pso2-independent
  branch [source: PMID:22912599 "Co-disruption of MPH1, MGM101, MSH6, or MSH2 with PSO2 produces a lesion-specific increase in ICL sensitivity"] and the module does mechanistic work
  there rather than merely being required [source: PMID:22912599 "We find that Mph1-Mgm101-MutSα directs the ICL-induced recruitment of Exo1 to chromatin"]. That
  recruitment is what makes this participation and not substrate-like necessity, so the
  IGI row is kept, non-core.
- **CAG/CTG repeat tracts.** MutSα-dependent fork pausing at trinucleotide repeats
  [source: PMID:27045900 "We found that replication fork stalling was dependent on the integrity of the mismatch-repair system, especially the Msh2p-Msh6p complex"] with Msh2
  enrichment on the tract requiring MSH6 [source: PMID:27045900 "this enrichment being dependent on MSH3 and MSH6"]. The outcome in that paper is *more* repeat instability, i.e. the
  opposite of the quality-control framing in the `GO:0043111` definition, retrieved from
  OLS on 2026-12-29: "Any process that stops, prevents, or reduces the frequency, rate or
  extent of DNA replication by impeding the progress of the DNA replication fork.
  Replication fork arrest is one of the 'quality control' processes ensuring that
  DNA-dependent DNA replication occurs correctly. DNA replication fork arrest during
  DNA-dependent DNA replication is not known to occur outside of cases where a replication
  error needs to be prevented or corrected." The term also comments "See also the
  biological process term 'site-specific replication termination ; GO:0071170' and its
  children". Treated as an over-annotation: the observation is sound, the GO claim
  overstates it.
- **Why that differs from MTERF1.** `genes/human/MTERF1` proposes `GO:0043111` as a core
  `NEW` row, so the two readings have to be reconciled. MTERF1 blocks TWINKLE at one
  defined mtDNA site and in one direction only — the programmed, site-specific barrier the
  definition's cross-reference to site-specific replication termination points at, and the
  function the protein exists to perform. MutS alpha has no site and no programme: it
  pauses forks wherever a non-B-form structure traps the mispair-recognition machinery,
  and the pausing costs fidelity rather than protecting it. Same term, opposite kind of
  claim.

## Reference checks worth recording

- **PMID:23267104** (Meier, Sit & Quake 2013) is titled "Proteome-wide protein
  interaction measurements of bacterial proteins of unknown function" and its abstract is
  entirely about *Streptococcus pneumoniae* TIGR4, yet IntAct cites it for two yeast
  Msh6 interactions. This looked like a wrong-reference case and is not one: the paper
  benchmarks its microfluidic platform ("The benchmark experiments of the microfluidic
  chip revealed a larger overlap with classic protein-interaction assay techniques than
  with Y2H and AP-MS techniques"), and the benchmark set is yeast. Checked against
  IntAct directly — PSICQUIC `pubid:23267104` returns 276 interactions, of which 79 are
  `species:559292`, including `uniprotkb:Q03834`–`uniprotkb:P25847` (MSH2) and
  `uniprotkb:Q03834`–`uniprotkb:P15873` (POL30), both by `psi-mi:"MI:0946"(miniaturized
  immunoprecipitation)`. No source defect raised. This is the pattern CLAUDE.md warns
  about: an abstract that foregrounds another organism is a lead, not proof.
- **PMID:2685551** (1989, pre-dates *MSH6* cloning) is likewise legitimate via the *PMS3*
  synonym, as above.
- No reference in this set is retracted or mis-titled; the seven bare `GO:0005515` rows
  all cite real, correctly identified interaction studies. They are removed as
  uninformative under the protein-binding policy, not as false.

## Annotation decisions (summary)

| Claim | Call |
|---|---|
| `GO:0030983` mismatched DNA binding, `GO:0032137`, `GO:0032138` | ACCEPT — the core MF, with Msh6 supplying the recognition residues |
| `GO:0006298` mismatch repair (6 rows), `GO:0000710` meiotic MMR | ACCEPT — core |
| `GO:0032301` MutSalpha complex (3 rows) | ACCEPT — core |
| `GO:0005524` ATP binding, `GO:0016887` ATP hydrolysis activity | ACCEPT — mechanistically central, not redundant with each other |
| `GO:0140664` ATP-dependent DNA damage sensor activity | ACCEPT — apt for MutS homologs |
| `GO:0005634` nucleus (4 rows) | ACCEPT — core location |
| `GO:0003690` double-stranded DNA binding | KEEP_AS_NON_CORE — real homoduplex engagement during scanning, but the informative claim is mispair binding |
| `GO:0003676` nucleic acid binding | TOO_GENERAL — entailed by the mispair-binding terms |
| `GO:0000400` four-way junction DNA binding | KEEP_AS_NON_CORE |
| `GO:0036297` interstrand cross-link repair | KEEP_AS_NON_CORE |
| `GO:0005737` cytoplasm | KEEP_AS_NON_CORE — eukaryote, never core (projects/CYTOPLASM.md); the screen does not resolve it |
| `GO:0043111` replication fork arrest | MARK_AS_OVER_ANNOTATED |
| `GO:0005515` protein binding (8 rows) | REMOVE — uninformative, interactions themselves not disputed |

Totals over the 38 GOA rows: 24 ACCEPT, 4 KEEP_AS_NON_CORE, 1 TOO_GENERAL,
1 MARK_AS_OVER_ANNOTATED, 8 REMOVE.

## Phylogeny (`MSH6-phylo.yaml`, PANTHER 19.0)

All five IBA rows survive the tree check; none is overruled, so no `missing_tree_evidence`
citation is owed.

- `GO:0006298` and `GO:0032301` sit at **PTN000145560**, a Eukaryota speciation node whose
  133 leaves are 119 MSH6-subfamily sequences — effectively the eukaryotic MSH6 clade
  root, with MSH6 itself among the seeds.
- `GO:0140664` sits at the same node on a single seed (human MSH6, P52701). A short donor
  list is not weak support; by the tree that seed is a one-to-one ortholog.
- `GO:0005634` sits at PTN000145481 (615 leaves, 15 subfamilies, post-Archaea-Eukaryota
  duplication) and `GO:0003690` at the family root PTN002260779 (752 leaves, bacterial
  MutS included). Both claims hold family-wide; nucleus is the one to watch, since yeast
  *MSH1* in the same family is mitochondrial, but that is an MSH1 question, not an MSH6
  one. `GO:0003690` carries one fact that points the other way and is worth stating: all
  10 seeds sit in one of the node's two branches, their MRCA (PTN000145481) three steps
  below the PAINT node, which is the usual `TOO_DEEP` signal. It does not change the call
  here — that clade already covers 615 of the root's 752 leaves, and MSH6 is inside it with
  9 of the 10 seeds on its own branch, so the inference reaching MSH6 does not depend on
  the IBD having been placed at the root rather than at PTN000145481.
- No PAINT losses lie on the path to MSH6 for any of the five rows.

## Open questions carried into the review

- Which contacts the Msh6 N-terminal tether makes besides PCNA — the genetics says the
  region does more than the PIP box, and no partner is known [PMID:17531814].
- Whether Msh6's own ATP hydrolysis (as opposed to ATP binding) is required for the
  MutSα→MutLα hand-off, which the ATPγS result leaves open [PMID:9545323].
- Whether the Holliday-junction binding has any in vivo consequence in yeast.
