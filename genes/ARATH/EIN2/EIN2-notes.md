# EIN2 re-review notes

## 2026-09-11 — source-aware re-review

Read all 63 annotation entries (62 source rows plus the pre-existing NEW adaptor
proposal), all 32 original publication caches, the UniProt record and the existing
Falcon synthesis. The publication fetch completed 32/32; it did not upgrade
abstract-only records. A Falcon refresh with perplexity-lite fallback was started
concurrently; its result is recorded below when available. Several files marked
full-text contain only selected sections, so the presence of that flag was not
used as evidence of seeing all experiments.

Substantive corrections:

- ABA positive regulation is retained as a non-core, tissue-dependent function.
  The abstract explicitly states: “In contrast, the ethylene response pathway
  positively regulates some aspects of ABA action that involve root growth in the
  absence of ethylene.” [PMID:10899978, *Regulation of abscisic acid signaling by
  the ethylene response pathway in Arabidopsis.*] Opposite effects during
  germination do not invalidate the positive root-growth annotation.
- Auxin transport and negative defense regulation change from REMOVE to
  UNDECIDED. The PubMed record for [PMID:9032965](https://pubmed.ncbi.nlm.nih.gov/9032965/)
  verifies the pir2/ein2 identity but does not settle the transport assay. The
  [publisher preview for PMID:16732289](https://www.nature.com/articles/ng1806)
  supplies only the abstract and captions. Ethylene-independent mlo resistance
  does not refute all EIN2 defense-regulatory effects. No wrong-gene claim is made.
- Root hair differentiation is retained as a non-core developmental process:
  the acquired specialized feature is hair positioning, supported by “combinatorial
  action of the auxin influx carrier AUX1, ETHYLENE-INSENSITIVE2 (EIN2) , and GNOM
  genes” [PMID:17084699, *Vectorial information for Arabidopsis planar polarity is
  mediated by combined AUX1, EIN2, and GNOM activity.*]. QuickGO defines
  GO:0048765 as acquisition of specialized root-hair cell features.
- Cell division is retained as non-core rather than replaced by histogenesis:
  “blocking ethylene signalling using a variety of ethylene insensitive mutants
  such as ein2 enhances the cell division defect of pxy.” [PMID:23166504,
  *Plant vascular cell division is maintained by an interaction between PXY and
  ethylene signalling.*] A tissue-limited experiment still supports its process.
- The two IBA metal-homeostasis removals change to UNDECIDED. The local
  `interpro/panther/PTHR11706/PTHR11706-paint.tsv` verifies the iron and manganese
  homeostasis IBDs at PTN000194431. It does not provide an alignment/tree-based
  demonstration of loss in the EIN2 clade. Removed unsupported source labels and
  confident divergence metadata; recorded the traced node as unresolved.
- A newly verified and automatically cached primary study is directly relevant:
  “The results obtained clearly support the participation of ET and NO, through
  EIN2, in the regulation of the Fe acquisition genes FRO2 and IRT1.”
  [PMID:33573082, *Comparative Study of Several Fe Deficiency Responses in the
  Arabidopsis thaliana Ethylene Insensitive Mutants ein2-1 and ein2-5.*]
  DOI 10.3390/plants10020262 was resolved through Europe PMC. The mutants retain
  iron-deficiency gene induction but show altered hormone responses. This supports
  regulatory participation, not direct transport, and means an ethylene role
  cannot be used to categorically exclude iron-homeostasis biology. The same
  source's Introduction explicitly reports that heterologous EIN2 metal transport
  has not been detected; the IEA transport removals are retained as unsupported
  family-domain transfers, not claims of experimentally proven loss in all contexts.
- Existing mRNA/P-body MODIFY decisions now cite exact targeted evidence from
  PMID:26496607, which states that ethylene induces EIN2 to associate with 3' UTRs
  and target EBF1/2 mRNA to P-bodies. Interactome abstracts are not represented as
  demonstrating 3'-UTR specificity. Nuclear localization in the translation-paper
  rows is corroborated explicitly with PMID:22936567. The inaccessible cytoplasm
  experiment in PMID:25843012 remains UNDECIDED.
- Fungus-to-oomycete MODIFY is retained for PMID:17513501 because the source
  explicitly calls Pythium irregulare an oomycete. The partial cached text does
  not independently verify the EIN2 mutant panel, which is retained from GOA.

QuickGO API definitions checked on this date: GO:0002229, GO:0035591,
GO:0003730, GO:0000932, GO:0048765. No GOA-sourced fields were changed.
The adaptor synthesis is supported by CTR1/EIN2 interactions (PMID:23132950),
EIN2 association with RNA and P-body factors (PMID:26496607), and EIN2/ENAP1
interaction (PMID:27694846), matching the definition's coordination of signaling
partners. Nuclear chromatin and translational functions remain the core outputs.

Removed fabricated summaries presented as quotations of the Falcon report,
replaced ellipsis fragments with contiguous primary-source quotations, and added
findings only for source statements actually inspected. IEA decisions can use
mapping rationale; there is no requirement to fabricate a literature snippet for
a GO_REF. Unavailable or context-incomplete evidence remains visible in UNDECIDED
rows and source-specific reasons. Primary-source support is intentionally preferred
to quoting the secondary research report merely to satisfy a warning.

During this session a concurrent automated refresh temporarily downgraded
PMID:30630869 from partial full text to abstract-only. The coordinating reviewer
restored the prior generated cache from version control, preserving its inspected
Discussion passage and the corresponding EIN2 support. No publication text was
manually composed.

Validation: `just validate ARATH EIN2` passed after the source restoration, with
three intentionally retained warnings: fungus annotations differ because one
reference is about an oomycete and another cannot be verified; cytoplasm actions
differ because some sources establish P-bodies, another broad cytoplasm, and one
is inaccessible; no secondary research-report quotation is forced into an
annotation. `just validate-history` passed for this session's generated record.

Research refresh completed successfully with Falcon/Edison Scientific Literature
in 516.68 seconds (provider metadata); fallback was not needed. The generated
report and its artifact are preserved without manual edits. Its mechanistic
summary agrees with the primary-source core functions used here. It also points
to a 2024 preprint questioning aspects of obligatory EIN2 cleavage and candidate
HAF2/chromatin extensions. Those are research leads rather than independently
verified new evidence in this pass; no contradictory annotation removal or new
molecular activity was inferred from them. The unresolved protease/processing
question remains explicit in the review.


## PR 2996 follow-up — generic binding policy

Rechecked the four GO:0005515 IPI rows against their accessible primary-source statements: ETP1/ETP2-dependent turnover (PMID:19196655), ER-localized ETR1 interaction (PMID:19769567), ECIP1 interaction with yeast two-hybrid and pull-down support (PMID:21631530), and ENAP1-dependent chromatin regulation (PMID:27694846). Changed MARK_AS_OVER_ANNOTATED to REMOVE for the uninformative generic MF annotation and retained all four actual interaction findings/snippets. Removal does not deny the experimental associations. These interactions do not independently establish a distinct molecular activity for their particular rows: being a degradation substrate is not ubiquitin ligase activity, ETR1/ECIP1 binding alone does not establish adaptor mechanism, and ENAP1 association does not confer histone acetyltransferase activity. Existing specific signaling/RNA/chromatin functions remain intact.

Preserved all 63 original annotation identities. No new research jobs, cache refreshes, or renders were run.

## 2026-10-06 — Resolution of three UNDECIDED rows (PR #4389)

The original sources for three acts_upstream_of_or_within rows are abstract-only in the
cache. Each row was resolved with independent primary literature (found via Europe PMC,
cached with `just fetch-gene-pmids ARATH EIN2`; all quotes checked against the cache):

- GO:0009926 auxin polar transport (IMP, PMID:9032965) → KEEP_AS_NON_CORE. Negi et al. 2008
  measured radiolabelled IAA transport directly [source: PMID:18363780 "ein2-5 and etr1-3 have less acropetal IAA transport, and transport is no longer regulated by ACC."], with the effect
  attributed to "ethylene altering AUX1-mediated IAA uptake". EIN2 is not a transporter. The
  Fujita & Syono abstract itself argues the NPA root effect is not due to transport blockage
  [source: PMID:9032965 "the hypothesis that the inhibitory effect of NPA on root elongation is due to high-level accumulation of auxin as a result of blockage of auxin transport is not applicable to A. thaliana"].
- GO:0010182 sugar mediated signaling pathway (TAS, PMID:12663220) → KEEP_AS_NON_CORE.
  [source: PMID:14523448 "The ethylene-insensitive etr1 and ein2 mutants have glo phenotypes"];
  [source: PMID:33658715 "Glucose-activated TOR kinase directly phosphorylates EIN2 to prevent its nuclear localization."], with glucose-TOR transcriptional reprogramming "largely compromised
  in the ein2-5 mutant". Glucose-TOR-EIN2 is decoupled from canonical ethylene signalling.
- GO:0031348 negative regulation of defense response (IMP, PMID:16732289) → KEEP_AS_NON_CORE,
  deferring to the curator's full-text experiment. The cached Consonni abstract says mlo
  resistance "does not involve the signaling molecules ethylene, jasmonic acid or salicylic
  acid", so the IMP evidence must be in the uncached full text. Corroboration: [source: PMID:31819723 "both ein2-1 and ein3-1 mutants showed enhanced disease resistance against F. graminearum"]
  and, downstream of EIN2, [source: PMID:19717619 "our data provide evidence that EIN3/EIL1 directly target SID2 to downregulate PAMP defenses"]. EIN2 also positively regulates necrotroph
  defence and ISR, so the role is context-dependent and non-core.

No UNDECIDED or PENDING rows remain in the EIN2 review.

## 2026-12-24 — review follow-up (PR #9557)

- Cytoplasm rows brought into line with `projects/CYTOPLASM.md`: the IEA row and the two EXP rows
  whose own evidence does not resolve a compartment are now TOO_GENERAL, as is the PMID:26496608
  row, whose only P-body quote came from PMID:26496607. The PMID:26496607 row keeps MODIFY to
  P-body because its own abstract states that localisation, so one same-term action difference
  remains and is intended.
- The transport REMOVE rows now also quote the curated UniProt caution they rely on
  [source: file:ARATH/EIN2/EIN2-uniprot.txt "Probably not involved in iron uptake"].
- A TM6 methionine residue claim was tried and withdrawn: the positions did not resolve against
  the real sequences and the residue validator rejected them. The observation stays in
  `interpro/panther/PTHR11706/PTHR11706-bioinformatics/RESULTS.md` as an alignment-column note.

## 2026-12-24 — corrections to the entries above

Two statements in the 2026-09-11 entry above were reversed by later work and are left in
place as the record of what was thought then:

- The mRNA/P-body rows are no longer MODIFY. Both `GO:0003729` rows are ACCEPT on their own
  interactome-capture evidence, and the 3'-UTR specificity is a NEW `GO:0003730` row citing
  PMID:26496607, which is the paper that demonstrates it.
- The PMID:25843012 cytoplasm row is no longer UNDECIDED; it is TOO_GENERAL under
  `projects/CYTOPLASM.md`, since this review asserts the ER membrane location that entails it.

A quote on the PMID:27729395 row was also replaced: it had begun after the negation in
"As no prior experimental RNA binding evidence exists...", so the fragment read as asserting
the opposite of the source. It now quotes the capture sentence instead.
