# IFNB1 (interferon beta, UniProtKB:P01574) — review notes

Reviewed for the [cGAS-STING project](../../../projects/CGAS_STING_PATHWAY.md) cohort
(issue 3955), where IFNB1 is the interferon output of the cytosolic DNA-sensing branch.

## Provider deep research

No provider deep-research file could be generated in this environment: no
`OPENAI_API_KEY`, `PERPLEXITY_API_KEY` or FutureHouse credentials are present, so
`just deep-research human IFNB1 --provider ...` cannot run. These notes are my own
synthesis from the fetched UniProt record, the 91 GOA rows and the cached
`publications/PMID_*.md` entries, and are deliberately **not** named
`-deep-research-*.md`. If a provider file is generated later it should be added
without rewriting this file.

`just phylo human IFNB1` also could not be run: the PANTHER 19.0 release cache
(`.cache/panther_release/PANTHER19.0.sqlite`) is absent and `just
fetch-panther-release` was not attempted here. No IBA row in this review carries
`REMOVE` or `MARK_AS_OVER_ANNOTATED`, so no tree evidence is required by the
`missing_tree_evidence` check; if a later revision disputes a PAINT node, the extract
must be generated first.

In place of the tree extract I resolved every `WITH/FROM` seed on the ten IBA rows,
which is enough to see that none of the nodes reaches outside the type I interferon
clade (MGI marker pages and the RGD gene report, retrieved 2026-12-03; UniProt REST for
the accessions):

| Seed | Gene | Relation to IFNB1 |
|---|---|---|
| MGI:107657 | mouse *Ifnb1* | one-to-one ortholog |
| RGD:2865 | rat *Ifnb1* | one-to-one ortholog |
| MGI:107668 | mouse *Ifna1* | type I IFN paralog |
| MGI:107664 | mouse *Ifna4* | type I IFN paralog |
| MGI:107662 | mouse *Ifna6* | type I IFN paralog |
| MGI:107659 | mouse *Ifna9* | type I IFN paralog |
| MGI:2448469 | mouse *Ifnz* (interferon zeta) | type I IFN paralog |
| UniProtKB:P01563 | human IFNA2 | type I IFN paralog |
| UniProtKB:Q9P0W0 | human IFNK (interferon kappa) | type I IFN paralog |
| UniProtKB:P01574 | human IFNB1 itself | the target; marks experimental grounding on the target, **not** circularity |

Both `Ifnb1` orthologs are among the seeds, so every IBA row here is anchored on the
direct ortholog as well as on paralogs, and no row is accepted purely on paralog
transfer. PANTHER nodes used: `PTN000190054` (cytokine activity, type I interferon
receptor binding, extracellular region) and `PTN002618644` (the immune-process rows).

## What the protein is

- 187-aa precursor: a 21-residue signal peptide plus a 166-residue secreted chain
  [source: file:human/IFNB1/IFNB1-uniprot.txt "SIGNAL 1..21"] (UniProt P01574) [source: file:human/IFNB1/IFNB1-uniprot.txt "CHAIN 22..187"]. The cloning paper states the
  same: [source: PMID:6157094 "The protein is 166 amino acids long and is preceded by a 21-amino acid signal sequence."]
- Single-copy, intronless gene on chromosome 9p21 "Human fibroblast interferon gene lacks introns." (PMID:6164984) (title), originally characterised as
  "fibroblast interferon" [UniProt `DE AltName: Full=Fibroblast interferon`].
- Classic four-helix-bundle cytokine fold, solved at 2.2 Å [UniProt `DR PDB; 1AU1`;
  PMID:9342320], a **monomer** [source: file:human/IFNB1/IFNB1-uniprot.txt "SUBUNIT: Monomer."] (UniProt), N-glycosylated at
  Asn-101 and stabilised by one disulfide, Cys-52–Cys-162.
- The disulfide is functionally essential: the natural Cys162→Tyr variant "does not
  form the essential disulfide bond; results in loss of antiviral activity"
  (UniProt `FT VARIANT 162`, from "A single amino acid change in IFN-beta1 abolishes its antiviral activity." (PMID:6171735)).
- Secreted; no catalytic activity, no EC number on the record, and the family is
  type-I interferon [source: file:human/IFNB1/IFNB1-uniprot.txt "SIMILARITY: Belongs to the type-I (or alpha/beta) interferon family."] (UniProt) (`DR PANTHER; PTHR11691:SF73; INTERFERON BETA`; `DR Pfam; PF00143; Interferon`).

## Core molecular function: the IFNAR1/IFNAR2 agonist

IFN-beta is the ligand. It binds the high-affinity IFNAR2 chain and the low-affinity
IFNAR1 chain to assemble a ternary signalling complex:

- UniProt states it plainly: "Signals via binding to high-affinity (IFNAR2) and
  low-affinity (IFNAR1) heterodimeric receptor, activating the canonical Jak-STAT
  signaling pathway" [UniProt `CC FUNCTION`].
- Direct interaction evidence on the human protein: cross-linking to IFNAR1
  [source: PMID:7813427 "The IFNAR chain interacts with both IFN-alpha 2 and IFN-beta, as demonstrated by cross-linking."], and IFNAR2 identified as the IFN-beta-specific
  receptor-associated phosphoprotein [source: PMID:8969169 "IFNAR2.2 is present in Daudi cells as a cell surface protein of approximately 90-100 kDa, which is tyrosine-phosphorylated and associated with IFNAR1, upon stimulation of cells with IFN-beta."].
- Purified-protein biophysics on the IFNAR2 interface, including the point that
  IFN-alpha2 and IFN-beta compete for the same epitope but with distinct binding
  centres [source: PMID:10556041 "Although IFNalpha2 and IFNbeta bind competitively to the same functional epitope, mutational analysis revealed distinct centers of binding for these IFNs on ifnar2."].

So the informative MF term is `GO:0005132` type I interferon receptor binding, not the
parent `GO:0005126` cytokine receptor binding: the three IPI rows name IFNAR1
(UniProtKB:P17181) and IFNAR2 (UniProtKB:P48551) themselves, which is this row's own
evidence for the deeper term. `GO:0005125` cytokine activity is the agonist-activity
term and stays.

## IFN-beta versus IFN-alpha at a shared receptor

A recurring theme in the cited 1994–1999 papers is that IFN-beta is not
interchangeable with IFN-alpha even though both use IFNAR1/IFNAR2:

- IFN-beta, but not IFN-alpha or IFN-omega, drives tyrosine phosphorylation of a
  ~100 kDa IFNAR1-associated protein [source: PMID:8027027 "IFN-beta, but not IFN-alpha or IFN-omega, induced tyrosine phosphorylation of an alpha subunit-associated protein with an apparent molecular mass of approximately 100 kDa (p100)."].
- That p100 is IFNAR2L, and IFN-beta selectively induces the IFNAR1–IFNAR2L
  association [source: PMID:8798579 "IFNbeta selectively induces the association of the alpha subunit of the Type I IFNR with p100, a tyrosyl phosphoprotein, to transduce IFNbeta-specific signals."].
- The ratio of the beta-specific phosphoprotein to IFNAR1 phosphorylation is much
  higher with IFN-beta [source: PMID:7813427 "The ratio of beta-PTyr to IFNAR tyrosine phosphorylation is much higher with IFN-beta than with IFN-alpha 2 or 8."].
- Functionally, Ewing sarcoma lines are far more sensitive to IFN-beta, which alone
  adds Ser727 phosphorylation of STAT1 via p38 and induces apoptosis
  [source: PMID:10918594 "All four cell lines were much more sensitive to the antiproliferative effects of IFN-beta than of IFN-alpha."].

The downstream cascade is JAK-STAT: TYK2 and JAK1 plus the ISGF3 components are
phosphorylated on IFN-beta treatment [source: PMID:8027027 "All Type I IFNs studied were found to induce tyrosine phosphorylation of the alpha subunit of the Type I IFN receptor, the p135tyk2 and JAK-1 tyrosine kinases, and the ISGF3 alpha components."].

## Antiviral role

- Type I IFN blocks HPV DNA replication through the induced ISG IFIT1/P56
  [source: PMID:19008854 "Ectopic expression of P56 inhibited HPV DNA replication and its ablation in IFN-treated cells alleviated the inhibitory effect of IFN on HPV DNA replication."]. IFN-beta is the regulator here, not the effector: P56 does the
  work. `GO:0045071` negative regulation of viral genome replication is a regulation
  term, so it fits the ligand.
- In MS patients, IFN-beta-1a treatment lowered HHV-6 replication in vivo
  [source: PMID:12120696 "The findings indicated that IFN beta treatment significantly reduced HHV-6 replication as evident by decreased cell-free DNA in treated MS specimens."].
- IFN-beta transduction of macrophages confers HIV-1 resistance
  [source: PMID:10640778 "This results in resistance to infection by a macrophage-tropic HIV type 1, as shown by the drastic reduction in the HIV DNA copy number per cell and in p24 release."].
- IFN-beta production is itself the output of innate sensing — RIG-I/MAVS
  [source: PMID:31390091 "RIG-I-MAVS antiviral signaling represents an important pathway to stimulate interferon production and confer innate immunity to the host."] and
  TLR3 after poly(I:C) uptake [source: PMID:21266579 "When Raftlin was silenced, poly(I:C) failed to enter cells and induction of IFN-β production was inhibited."], and is
  held in check by negative feedback at the translational level
  [source: PMID:33581076 "4EHP suppresses IFN-β production by effecting the miR-34a-induced translational silencing of Ifnb1 mRNA."] and by ISG56
  [source: PMID:19416887 "Overexpression of ISG56 inhibited Sendai virus-triggered activation of IRF3, NF-kappaB, and the IFN-beta promoter"].

The rows that record *induction* of IFNB1 (`GO:0043330`, `GO:0071360`, `GO:0098586`)
describe the gene as the regulated output of sensing rather than as the agent of the
response, so they are kept as non-core rather than accepted as the core function.

## Immunomodulatory outputs (real, but not the core function)

- B cells / plasma cells: pDC-derived type I IFN plus IL-6 drives plasma-cell
  differentiation [source: PMID:12932356 "Two pDC cytokines act sequentially, with IFN-alphabeta generating non-Ig-secreting plasma blasts and IL-6 inducing their differentiation into Ig-secreting plasma cells."].
- B-cell proliferation is **bidirectionally** modulated, so the bare process term
  `GO:0042100` is the wrong shape and should be a regulation term: interferons
  "enhance human B-cell proliferation induced by cross-linking of surface Ig" yet
  "INF-alpha and -beta but not IFN-gamma inhibit phorbol myristate acetate-mediated
  B-cell mitogenesis" [PMID:3135963].
- Th2: type I IFN reverses human Th2 commitment by suppressing GATA3
  [source: PMID:20554961 "IFN-alpha/beta blocked Th2 cytokine secretion through the inhibition of GATA3 during Th2 development and in fully committed Th2 cells."];
  explicitly human-specific ("operative in human but not mouse CD4(+) T cells").
- NK cells: reviewed for LCMV, where type I IFN is required for NK cytotoxicity
  [source: PMID:11987821 "the importance of IFN-alpha/beta for induction of NK cell cytotoxicity"].
- MHC class I: RSV-induced IFN-beta raises class I MHC on respiratory epithelium
  [source: PMID:8805651 "The class I MHC increasing activity within supernatants from A549 cells was due, in large part, to IFN-beta, and to a lesser extent to IL-1 alpha."].
- Antiproliferative/apoptotic action on tumour cells runs through induced
  effectors — IRF-1 and caspase-7 [PMID:10918594], and IP6K2
  [source: PMID:11337497 "IP6K2 is post-transcriptionally induced by IFN-beta in ovarian carcinoma cells."].
- Neuronal homeostasis, autophagy and Lewy-body suppression are transferred by ISS
  from mouse Ifnb1 (UniProtKB:P01575) and are described in UniProt as "By
  similarity" [source: file:human/IFNB1/IFNB1-uniprot.txt "Plays a role in neuronal homeostasis by regulating dopamine turnover and protecting dopaminergic neurons"] (UniProt `CC FUNCTION`). No human
  experiment supports them, so they stay non-core.

## Two defective GOA rows

1. **`GO:0008811` chloramphenicol O-acetyltransferase activity, IMP,
   PMID:19176627, AgBase (2016-03-23).** Human IFN-beta is a 187-residue secreted
   four-helix cytokine with no EC number and no acyltransferase domain on its UniProt
   record; EC 2.3.1.28 is a bacterial drug-resistance enzyme. The cited paper is
   about bICP0 inhibiting IRF7 trans-activation of the **IFN-beta promoter**
   [source: PMID:19176627 "bICP0 inhibits the ability of IRF7 to trans-activate the IFN-beta promoter in the absence of IRF3 expression."], i.e. a promoter-reporter
   experiment. The most likely mechanism is that a CAT reporter driven by the IFNB1
   promoter was read as an activity of IFNB1 itself; I have not read the full text,
   so the reporter identity is a candidate explanation and not an established one.
   The falsity of the claim does not depend on it. → `REMOVE` plus a `WRONG_TERM`
   source defect against AgBase, `DELETE_ROW`, `CONFIRMED`.

2. **`GO:0005576` extracellular region, IDA, PMID:21873635, UniProt.**
   PMID:21873635 is Gaudet *et al.*, "Phylogenetic-based propagation of functional
   annotations within the Gene Ontology consortium" — the methods paper that
   `GO_REF:0000033` cites. It contains no localisation experiment on IFN-beta, and
   an IDA cannot come from it. The location claim is true and is independently
   supported, including by the existing `GO_REF:0000033` IBA `is_active_in` row,
   so the row is kept but the reference/evidence pair is reported. →
   `WRONG_REFERENCE` against UniProt, `CHECK`, `CONFIRMED` that the reference is
   wrong (the alternatives — repoint to `GO_REF:0000033` with IBA, which duplicates
   an existing row, or delete the row — are for the curator).

A third, weaker case: **`GO:0005132`, NAS, PMID:2414376**. That paper is about
sequence identity between the IFN-alpha1 and IFN-beta1 genes and the Met-47 allele;
its abstract makes no receptor statement. The claim is true and well supported
elsewhere, and the full text is a short paper whose discussion could mention the
shared receptor, so this is filed as a `SUSPECTED` query (`CHECK`), not a
correction, and the row is accepted.

The `GO:0005515` protein binding IPI row (PEX19, PMID:32296183) is removed under the
project's protein-binding policy. Worth noting for the record that HuRI is a
yeast two-hybrid map [source: PMID:32296183 "yeast two-hybrid (Y2H) represents the only binary PPI assay that can be operated at sufficient throughput to systematically screen the human proteome for binary PPIs."] and PEX19 is a cytosolic peroxisomal
chaperone, so the pairing with a secreted cytokine is unlikely to be physiological;
removal of the uninformative term does not turn on that, however.

## On `GO:0035458` cellular response to interferon-beta

IFNB1 carries four IDA rows for the cellular response to *itself*. Strictly, the
ligand is the stimulus and the responding cell's JAK-STAT machinery does the work.
A comparator check shows this is a deliberate, systematic GO convention rather than a
slip: in human, IL6 itself carries `GO:0071354` cellular response to interleukin-6
with nine IDA rows plus IBA/IEA/IMP/ISS/NAS, and `GO:0035458` is carried by IFNAR1 and
IFNAR2 as well as IFNB1 (QuickGO annotation search by `goId`, taxon 9606, 2026-12-03;
the same query returns positives for all three terms, so the result is not an empty
filter). The rows are therefore kept, as non-core, with the ligand/responder point
recorded in the reason rather than used to overrule the curators.

## Pharmacology (context, not annotation)

IFN-beta is a licensed MS drug [source: file:human/IFNB1/IFNB1-uniprot.txt "Alleviates the exacerbations of multiple sclerosis (MS)"] (UniProt `CC PHARMACEUTICAL`) (Avonex/Betaseron/Rebif). The pivotal
trials are cited on the record [PMID:8469318, PMID:8469319] but are not GO
annotations and are not added here.

## Review follow-up (2026-12-06): ontology checks behind the four requested changes

PR #7521 drew a `CHANGES_REQUESTED` review. Working through it changed two of the
four items, so the checks are recorded here.

**`GO:0045087` innate immune response is genuinely entailed by the accepted
`GO:0060337`.** The review asked whether the `TOO_GENERAL` verdict had any kept
descendant behind it, on the reading that `GO:0060337`'s parents (`GO:0019221`,
`GO:0071357`) do not sit under the immune branch. They do not, but the path runs
one level further up than the immediate parents: `GO:0060337` is_a `GO:0071357`
cellular response to type I interferon is_a `GO:0034340` response to type I
interferon, and `GO:0034340` has two is_a parents — `GO:0034097` response to
cytokine **and `GO:0045087` innate immune response**. QuickGO's is_a/part_of
ancestor closure for `GO:0060337` accordingly contains `GO:0045087`, `GO:0006955`,
`GO:0006952` and `GO:0006950` (checked 2026-12-06 via
`QuickGO/services/ontology/go/terms/GO:0060337/ancestors`, with direct parents
read from OLS4 `hierarchicalParents`). The verdict stands; the reasons now state
the chain so the next reader does not have to re-derive it. The three cosmetic
cases were re-pointed at the nearest kept child instead: `GO:0051607` → `GO:0006952`
→ `GO:0006950`, and `GO:0002250`/`GO:0006959` directly under `GO:0006955`.

**`GO:0005615` extracellular space is obsolete, so the `GO:0005576` rows cannot be
refined.** The review asked for extracellular space as the resolved compartment,
citing GO_Central's use of it for the sibling interferon IFNL4. GO obsoleted
`GO:0005615` on 2026-03-06 with `replaced_by GO:0005576` and the comment "This
term was obsoleted because it represents the same concept as extracellular region;
GO:0005576" (QuickGO, checked 2026-12-06); its name is now "obsolete extracellular
space". Extracellular region is therefore as precise as GO can express this
location, authoring a `NEW GO:0005615` row would trip the `obsolete_authored_term`
check, and no human review in the corpus carries a `NEW GO:0005615` row. The
IFNL4 GOA row predates the merge. This is noted on the EXP `GO:0005576` row.

The other two items were real and are fixed: the AgBase `source_defects.slot`
is now `GO_ID` (it was `Evidence_Code`, which would have told AgBase their evidence
code was a GO term), and the `description` no longer calls IFN-beta the only type I
interferon outside the IFNA cluster — IFN-epsilon and IFN-kappa are too; the claim
that survives is single-gene, non-clustered.

**InterPro2GO.** The per-gene `GO:0005126` → `GO:0005132` MODIFY is now also an
`INTERPRO` source defect, since `IPR000471` is a family-level signature (current
name "Interferon type I", checked against the InterPro API; the review previously
called it "Interferon alpha/beta/delta", an older name) and every member is a type
I interferon ligand. Its other two mappings, `GO:0006952` and `GO:0005576`, are not
disputed.

**UniProt's experimentally cited FUNCTION references** are now in `references`:
PMID:10049744 (IFN-beta-selective IFNAR1/IFNAR2c co-immunoprecipitation),
PMID:7665574 (only IFNAR2L reconstitutes JAK/STAT and antiviral response),
PMID:6171735 (single amino-acid change abolishing antiviral activity) and
PMID:9342320 (the 2.2 A crystal structure behind the fold, disulfide and
glycosylation sentences). All four are abstract-only in the cache; PMID:6171735
has no abstract text at all, so its substitution is quotable only from the UniProt
feature lines.
