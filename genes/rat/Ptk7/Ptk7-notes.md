# Ptk7 (A0A8I6ALM9): evidence and exact-input prediction review

PTK7 is an inactive receptor kinase scaffold, not a tyrosine kinase or ATP-binding enzyme. The ProtNLM name captures this distinction correctly. Its function paragraph, however, transfers Off-track functions from fly, including R1–R6 photoreceptor targeting to the lamina, to a rat protein. Homology makes the donor biologically related but does not make the fly-specific developmental statement correct in rat.

## Input identity and functional boundary

The 1,079-residue rat sequence retains seven immunoglobulin-like domains, a membrane helix and a complete pseudokinase domain. Comparison with human PTK7 Q13308 maps 257/271 identical residues across the kinase-like domain. Human L828, Y877 and ALG948–950, implicated in the obstructed nucleotide pocket, map to identical rat L837, Y886 and ALG957–959. The N-terminal signal-peptide region is less conserved (12/30 identities), and the selected record does not call a signal peptide; this leaves initiation/topology details to verify without erasing the strong full-domain ortholog relationship. The emitted function donor Q6AWJ9 is Drosophila Off-track, not an unrelated cadherin.

## Biological evidence

- [PMID:32619402 — Structural Insights into Pseudokinase Domains of Receptor Tyrosine Kinases.](https://pubmed.ncbi.nlm.nih.gov/32619402/): Human PTK7 structural analysis identifies a sterically obstructed ATP-binding site; the implicated PTK7 residues are retained in the selected rat sequence.

> ATP binding to PTK7 and ROR2 is prevented by projection of a tyrosine side-chain from the β5/αD hinge region

- [PMID:24703874 — PTK7-Src signaling at epithelial cell contacts mediates spatial organization of actomyosin and planar cell polarity.](https://pubmed.ncbi.nlm.nih.gov/24703874/): Cell experiments show PTK7 recruits or organizes active Src at junctions rather than catalyzing Src-like phosphorylation itself.

> PTK7 interacts with the
> tyrosine kinase Src and stimulates Src signaling along cell-cell contacts.


> PTK7-Src signaling module for spatial regulation of ROCK activity, actomyosin
> contractility, and epithelial PCP.

- [PMID:21132015 — Protein tyrosine kinase 7 has a conserved role in Wnt/β-catenin canonical signalling.](https://pubmed.ncbi.nlm.nih.gov/21132015/): PTK7 depletion reduces canonical Wnt reporter output in the tested cells; the positive sign is experimentally grounded and context-specific.

> PTK7-deficient cells exhibit weakened β-catenin/T-cell factor transcriptional activity on Wnt3a stimulation.

- [PMID:20643356 — Epidermal wound repair is regulated by the planar cell polarity signaling pathway.](https://pubmed.ncbi.nlm.nih.gov/20643356/): Mouse genetic interactions implicate PTK7 in wound repair without establishing an autonomous wound-specific catalytic activity.

> Mice carrying mutant alleles of PCP genes Vangl2, 
> Celsr1, PTK7, and Scrb1, and the transcription factor Grhl3, interact 
> genetically, exhibiting failed wound healing

- [PMID:20704721 — The novel mouse mutant, chuzhoi, has disruption of Ptk7 protein and exhibits defects in neural tube, heart and lung development and abnormal planar cell polarity in the ear.](https://pubmed.ncbi.nlm.nih.gov/20704721/): Histology of Ptk7/chuzhoi mutant lungs identifies thickened interstitial mesenchyme and defective septation.

> thickened interstitial mesenchyme and reduced sepatation in chuzhoi mutants.


> Chuzhoi mutants exhibit defects in the heart including double outlet right ventricle (DORV) with a ventricular septal defect (VSD), or parallel arterial trunks.

- [PMID:15229603 — PTK7/CCK-4 is a novel regulator of planar cell polarity in vertebrates.](https://pubmed.ncbi.nlm.nih.gov/15229603/): The original mouse Ptk7 mutant study directly supports neural-tube closure and cochlear-polarity roles.

> disrupts neural tube closure and stereociliary bundle
> orientation

- [PMID:17910947 — Identification of twinfilin-2 as a factor involved in neurite outgrowth by RNAi-based screen.](https://pubmed.ncbi.nlm.nih.gov/17910947/): The donor paper is a neuronal RNAi screen; its abstract foregrounds twinfilin-2 and does not enumerate the PTK7 result.

> Phenotype-based screening of differentiating SH-SY5Y cells following
> retinoic acid (RA) stimulation

- [PMID:20837484 — The Wnt/planar cell polarity protein-tyrosine kinase-7 (PTK7) is a highly efficient proteolytic target of membrane type-1 matrix metalloproteinase: implications in cancer and embryogenesis.](https://pubmed.ncbi.nlm.nih.gov/20837484/): Human cell experiments connect PTK7 to actin organization and invasion; direction depends on context and receptor shedding.

> The enforced expression of membrane PTK7 in cancer cells
> leads to the actin cytoskeleton reorganization and the inhibition of cell
> invasion.

## Exact non-GO claims

The complete emitted record is preserved in [Ptk7-protnlm-source.json](Ptk7-protnlm-source.json). Assessments below address the selected protein product; evidence on longer products is identified explicitly.

### Protein name

> Inactive tyrosine-protein kinase 7

CNN (CS 2). “Inactive tyrosine-protein kinase 7” identifies the supported PTK7 pseudokinase lineage. Human structural evidence and conservation of the rat pocket-occluding residues independently support inactivity; the label is not accepted merely because another annotation uses it. [PMID:32619402](https://pubmed.ncbi.nlm.nih.gov/32619402/); [sequence analysis](Ptk7-bioinformatics/RESULTS.md).

### Function

> Acts as a calcium-dependent, homophilic cell adhesion molecule that regulates neural recognition during the development of the nervous system. Component of the repulsive Plexin signaling response to regulate motor axon guidance at the embryonic stage. Also component of a receptor complex that is required in the adult visual system to innervate the lamina layer; specific targeting of R1-R6 axons

NPI (CS 0; TAXON_CONSTRAINT_VIOLATION) for the composite statement, specifically its claim that rat PTK7 targets fly R1–R6 axons to the lamina. Q6AWJ9 is the homologous fly receptor Off-track, so this is a lineage-specific developmental overtransfer rather than a random unrelated-protein match. Generic adhesion, Plexin interaction and axon guidance are separately UNC for this rat product: homologous developmental signaling makes them plausible, but the fly paragraph does not establish each mechanism in rat. The demonstrated mammalian PTK7-Src-ROCK polarity mechanism is a different, independently supported claim. [Donor record](Ptk7-otk-prediction-donor.json); [PMID:24703874](https://pubmed.ncbi.nlm.nih.gov/24703874/).

No GO or EC term was emitted in this record; the name, function and location assessments above constitute its prediction review.

## Family integration

The selected PTHR45080:SF21 assignment is consistent with PTK7 ancestry. Family-wide tyrosine kinase activity cannot be applied to the conserved inactive PTK7 branch. Its ALG motif and pocket-occluding residues explain catalytic divergence, whereas the Off-track relationship illustrates a separate boundary: conserved receptor ancestry does not imply conserved fly-specific neural anatomy. No unsupported ancestral-node placement is asserted.

## Evidence limits

Both decisive primary publications are available with full text. The structural experiment concerns human PTK7, and the junctional studies use cultured canine epithelial cells and mouse auditory epithelium; transfer to rat is explicitly ortholog-based. The exact N-terminus and each narrow developmental or stimulus annotation are not independently assayed here. The genuine Falcon report correctly identifies pseudokinase function but supplies a 2021 meeting citation for the structural work; the review instead cites the verified 2020 Molecular Cell paper (DOI:10.1016/j.molcel.2020.06.018). Donor tracing is preserved in the Q13308 and Q8BKG3 QuickGO snapshots. PMID:17910947 and PMID:15229603 are abstract-only in the cache; their gene-specific screen or apical-basal details remain unresolved without claiming a curator error.

Exact sequence mapping: [Ptk7-bioinformatics/RESULTS.md](Ptk7-bioinformatics/RESULTS.md). Global alignments can place nonhomologous alternative tails opposite gaps or distant residues; only conserved segments and explicitly retained feature intervals support functional transfer.

## Donor annotation audit

The [human](Ptk7-Q13308-donor-goa.json) and [mouse](Ptk7-Q8BKG3-donor-goa.json) QuickGO snapshots preserve the source terms, qualifiers and primary references. Three ISO annotations explicitly negate kinase or ATP-binding activity; those negations are retained. The positive non-receptor-kinase IBA and transferase UniRule are separate conflicting claims.

The kidney screen’s [original XML](Ptk7-PMC4804176-fulltext.xml), DOI [10.1038/ncomms11103](https://doi.org/10.1038/ncomms11103), includes a table omitted from the ordinary publication text extraction. Reproducible [table extraction](Ptk7-bioinformatics/extract_kidney_table.py) shows [moderate cystic kidneys in all three Ptk7 mutants](Ptk7-bioinformatics/kidney-table.md). This is sufficient to retain kidney development as non-core.

The coronary-vasculature annotation traces to PMID:25807483. Its available full-text extraction does not expose a Ptk7-specific row; Europe PMC returned 404 for the full-text XML and the PMC page was blocked by browser verification. This narrow phenotype remains UNDECIDED, without inferring a curator error. The accessible chuzhoi paper independently establishes heart and ventricular-septum defects, so those broader annotations are retained.

PMID:17910947 is a kinase RNAi screen whose accessible abstract highlights twinfilin-2; this is not evidence that the PTK7 annotation is misattributed. Its PTK7 neurite/retinoic-acid result remains unverified. The apical-basal term similarly traces to an abstract-only original PTK7 paper and remains distinct from the clearly established planar-polarity axis.

## Re-review 2026-10-10

GOA refresh: no new rows, no retired rows (37 rows). Pure re-audit; no action changed.

- Kinase-activity rows checked against the pseudokinase evidence. The three NOT rows (GO:0004714, GO:0016301 from mouse MGI:1918711; GO:0005524 from human Q13308) stay ACCEPT. Added the donors' own primary evidence: [source: PMID:15019986 "Mouse PTK7 was shown to be phosphorylated neither by itself nor by other protein tyrosine kinases."] (source of the MGI NOT IDA rows) and [source: PMID:24107129 "CCK4 (colon carcinoma kinase 4)/PTK7 (protein tyrosine kinase 7) [56], BubR1 [35], IRAK3/IRAK-M [57] and MviN [28] were not catalytically active in vitro in previously published studies, consistent with our observations that they do not bind ATP."] (source of the human NOT ATP binding IDA row).
- GO:0004715 IBA (REMOVE) and GO:0016740 IEA (REMOVE) retained: the objection is target-lineage catalytic loss, not donor count. Added a propagation_review (PROPAGATION_BAD / PSEUDO_OR_SUBACTIVITY_LOSS) naming PANTHER:PTN001231168 and FB:FBgn0262081, plus the falcon statement that PTK7 "is a **pseudokinase**, not an active tyrosine kinase".
- GO:0060976 coronary vasculature development (ISO, UNDECIDED): confirmed via QuickGO that the mouse donor row is MGI IMP from PMID:25807483; the cached full text does not mention Ptk7, so it stays UNDECIDED. Added the reference and a quote describing the screen.
- Added propagation_review blocks to the remaining UNDECIDED/MODIFY ISO rows (GO:0010976, GO:0071300 from human PMID:17910947 screen; GO:0045198 from mouse PMID:15229603; GO:0016020 granularity).
- No stale UniProt quotes (checker: 0).

Open questions (UNDECIDED rows needing full text): PMID:17910947 (neurite outgrowth / RA response), PMID:15229603 (apical-basal polarity), PMID:25807483 supplementary data (coronary vasculature). The core-function MF GO:0060090 molecular adaptor activity is not carried by any GOA row; it is left as a core-function statement rather than a NEW row.

## 2026-10-21 — Full re-review, independent of the ProtNLM2 predictions

Scope: re-examined all 37 GOA rows, the description and core functions against the cached literature, the mouse/human
donor GOA snapshots, the PANTHER family files and a new sequence analysis. ProtNLM2 output was not consulted or used.

### Identity of the benchmark accession (gene-model problem)

- Rat Ptk7 (RGD:1310472, ENSRNOG00000039976) has two unreviewed UniProt products and no Swiss-Prot entry:
  A0A8I6ALM9 (1079 aa; Ensembl canonical transcript Ptk7-202, ENSRNOT00000118183; the product RGD/GOA annotate) and
  A0A8I6AKN3 (1062 aa; Ptk7-201, ENSRNOT00000108486).
- New analysis [source: file:rat/Ptk7/Ptk7-bioinformatics/RESULTS-rereview.md "A0A8I6ALM9 36-1079 aligns to A0A8I6AKN3 19-1062 with 1044 identities (identical over the whole block)."]:
  the two rat products differ only at the N-terminus. A0A8I6AKN3 starts with the conserved PTK7 signal peptide
  (SignalP 1..22, same as mouse Q8BKG3 1..22); A0A8I6ALM9 instead begins with an unrelated arginine-rich 35-residue
  segment and has no signal peptide call. A0A8I6ALM9 is therefore an alternative 5' gene model of the same gene; it
  keeps all seven Ig-like domains, the TM helix and the full pseudokinase domain (and the human pocket-occluding
  residues, per the earlier RESULTS.md). Gene-level annotations still apply; the product-level caveat is whether a
  signal-peptide-less product exists in vivo and adopts type I topology. Recorded as a suggested question/experiment.

### Evolutionary placement: PANTHER 19.0 misclassifies rat Ptk7

- Current UniProt record: PTHR45080:SF21 (INACTIVE TYROSINE-PROTEIN KINASE 7), the subfamily of human Q13308, mouse
  Q8BKG3 and chicken Q91048 (interpro/panther/PTHR45080/PTHR45080-entries.csv).
- Official PANTHER 19.0 rat classification file (fetched by the new script): A0A8I6ALM9 -> PTHR24418:SF399
  (MEGAKARYOCYTE-ASSOCIATED TYROSINE-PROTEIN KINASE) [source: file:rat/Ptk7/Ptk7-bioinformatics/RESULTS-rereview.md "Column 4 assignment for A0A8I6ALM9 in PTHR19.0_rat: PTHR24418:SF399 (MEGAKARYOCYTE-ASSOCIATED TYROSINE-PROTEIN KINASE)."].
  This confirms the conflict already recorded in projects/PROTNLM_EVALUATION/family-curation/PANTHER-classification-conflicts-2026-10-02.md.
  MATK/Csk-family kinases are SH3-SH2-kinase proteins; rat Ptk7 has no SH2/SH3 domain. The placement is wrong.
- This explains both rat IBA rows, which come from PTHR24418 nodes rather than the PTK7 lineage:
  GO:0004715 from PTN001231168 (IBD seed FB:FBgn0262081 = Drosophila Csk, confirmed via UniProt REST) and
  GO:0005886 from PTN002521457 (Src/Tec/Csk seeds), both in interpro/panther/PTHR24416|PTHR24418 PAINT files.
  It also means rat does not receive the PTHR45080 PTK7-node IBAs that human PTK7 gets (PTN000701324, Amniota:
  GO:0005911 cell-cell junction, GO:0060828 regulation of canonical Wnt signaling). I did not add those as NEW
  rows: rat already carries cell-cell junction and a more specific positive-regulation-of-canonical-Wnt term.
- Family review interpro/panther/PTHR45080/PTHR45080-review.yaml already flags "Rat parent placement remains
  unresolved"; my analysis resolves it in favour of PTHR45080:SF21 (rat 36-1079 vs mouse 19-1062: 1012 identities).
  Recorded as a source_defect (resource GO_CENTRAL, PTHR24418:SF399 -> PTHR45080:SF21, CONFIRMED) on the
  GO:0004715 row.

### Annotation changes

- GO:0004715 IBA: REMOVE kept; reason rewritten (wrong family placement + pseudokinase on the target; donor node not
  disputed); failure modes WRONG_ORTHOLOG_OR_PARALOG + PSEUDO_OR_SUBACTIVITY_LOSS; source_defect added.
- GO:0005886 IBA: ACCEPT kept (term true for PTK7 on independent evidence) but propagation_review added flagging the
  wrong route (PTN002521457).
- GO:0003401 axis elongation, GO:0060026 convergent extension, GO:0090103 cochlea morphogenesis, GO:0001736 planar
  polarity: support switched/added to the actual MGI source PMID:20704721 (chuzhoi) with verbatim quotes, e.g.
  [source: PMID:20704721 "We demonstrate that the phenotype of chuzhoi mutant embryos is consistent with a defect in convergent extension"]
  and [source: PMID:20704721 "chuzhoi mutants exhibit disruption of planar cell polarity in the inner ear"]; previously these
  rested only on the MDCK/auditory Src paper. Convergent extension also cites
  [source: PMID:15229603 "the Xenopus homologue of PTK7 is required for neural convergent extension and neural tube closure"].
- GO:0007507 heart development and GO:0003281 ventricular septum development: the MGI source is PMID:25807483 (not
  chuzhoi). Correction of the 2026-10-10 entry: the cached full text DOES name Ptk7
  [source: PMID:25807483 "WNT/planar cell polarity (Ptk7,Prickle 1,Fuz)"]. Both rows stay KEEP_AS_NON_CORE with this quote
  added; reference_review for PMID:25807483 updated (VERIFIED, MEDIUM).
- GO:0060976 coronary vasculature development: stays UNDECIDED; the paper assays Ptk7 but the coronary phenotype is
  not in the cached text.
- All other rows unchanged in action after re-checking: NOT kinase/RTK/ATP-binding ACCEPT; transferase IEA REMOVE;
  membrane and anchoring junction MODIFY; the PMID:17910947 (neurite/RA) and PMID:15229603 apical-basal rows stay
  UNDECIDED (abstract-only; not overruling curators); kidney, lung mesenchyme, wound healing, neural tube closure,
  cell migration, canonical Wnt KEEP_AS_NON_CORE. Developmental rows all carry acts_upstream_of_or_within and are
  treated as organismal consequences, not core participation.
- Description rewritten to include the pseudokinase/Src mechanism, mouse phenotypes and the gene-model caveat.
  Core function (molecular adaptor activity; planar polarity; actin organization; plasma membrane / cell-cell
  junction) unchanged.
- ProtNLM-related file references kept, marked relevance NONE (not used as support).

### Relative to review next

Mouse Ptk7 (Q8BKG3, MGI:1918711): same PANTHER subfamily PTHR45080:SF21, one-to-one rodent ortholog, and the MGI
source of most experimental donor rows. No review exists in genes/ (searched by symbol and accession).

### Modules

modules/wnt_signaling.yaml (non-canonical PCP branch; ROR/RYK pseudokinase co-receptor variant) is the relevant
module; PTK7 is not yet named in it.
