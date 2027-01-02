# CLEC7A (Q9BXN2) — curation notes

Journal for the GO annotation review of human CLEC7A (Dectin-1; CD369; beta-glucan
receptor; CLECSF12; BGR). 111 seeded GOA rows reviewed plus one proposed row.
Provenance is inline as `[source: PMID:nnnn "verbatim text"]`; every quote in the review file
was checked against the cached `publications/` entry, the cached `reactome/` entry or
the named file in this folder with the repository's own matcher
(`uv run python -m ai_gene_review.validation.quote_check
genes/human/CLEC7A/CLEC7A-ai-review.yaml` → **317 quotes, all verified, none
baselined, none unchecked**).

## 1. What the protein is

A 247-residue single-pass type II membrane glycoprotein. The cytoplasmic
N-terminus runs to residue 44
(`TOPO_DOM 1..44`) [source: file:human/CLEC7A/CLEC7A-uniprot.txt "Cytoplasmic"],
the signal-anchor helix occupies 45-65
(`TRANSMEM 45..65`) [source: file:human/CLEC7A/CLEC7A-uniprot.txt "Helical; Signal-anchor for type II membrane protein"],
and everything from 66 outward is extracellular
(`TOPO_DOM 66..247`) [source: file:human/CLEC7A/CLEC7A-uniprot.txt "Extracellular"],
including the single C-type lectin domain
(`DOMAIN 127..242`) [source: file:human/CLEC7A/CLEC7A-uniprot.txt "C-type lectin"]
with curated beta-glucan contacts inside it
(`BINDING 146..153`) [source: file:human/CLEC7A/CLEC7A-uniprot.txt "(1,3-beta-D-glucosyl)n"].
The distinguishing feature sits in the tail
(`MOTIF 15..18`) [source: file:human/CLEC7A/CLEC7A-uniprot.txt "ITAM-like"],
and Reactome states what makes it unusual
[source: Reactome:R-HSA-5607750 "In contrast to traditional ITAM sequences which consists of dual YXXL sequences, CLEC7A's ITAM (hemi-ITAM) has only a single YXXL motif (Ariizumi et al. 2000)."].

**Calcium.** No calcium-ion-binding term was proposed, although UniProt carries three
divalent-metal sites. They are all `ECO:0000250|UniProtKB:Q6QLQ4` transfers, and the
provider research records that the murine structural work finds the classical
calcium-coordinating residues absent and recognition calcium-independent
[source: file:human/CLEC7A/CLEC7A-deep-research-claude-code.md "The same study found that the classical calcium-coordinating residues are absent from the long loop region."].
This is the sharpest contrast with the landed CLEC4E review, where two resolved calcium
sites and an EPN motif made `GO:0005509` a core function.

## 2. The hemITAM, and what it licenses

This is the question the batch asked for CLEC7A, so it is answered explicitly.

- **CLEC7A's own (`molecular_function`).**
  1. `GO:0001872 (1->3)-beta-D-glucan binding` — the lectin domain reads the ligand with
     no partner present, and the Y238X allele abolishes binding
     [source: PMID:19864674 "The mutated form of dectin-1 was poorly expressed, did not mediate beta-glucan binding, and led to defective production of cytokines (interleukin-17, tumor necrosis factor, and interleukin-6) after stimulation with beta-glucan or Candida albicans."].
  2. `GO:0001874 (1->3)-beta-D-glucan immune receptor activity` — "Combining with
     (1->3)-beta-D-glucans to initiate an innate immune response" (definition read live
     from QuickGO). Both halves of that definition are performed by this gene product,
     because the receptor carries its own activation motif
     [source: Reactome:R-HSA-5607750 "Despite its unusual ITAM, CLEC7A upon ligation with beta-glucan containing particles undergoes tyrosine phoshorylation by SRC kinases (Kerrigan & Brown 2010)."]
     and recruits the kinase itself
     [source: file:human/CLEC7A/CLEC7A-uniprot.txt "upon beta-glucan binding, recruits SYK via its ITAM motif and promotes a signaling cascade that activates some CARD domain-BCL10-MALT1 (CBM) signalosomes, leading to the activation of NF-kappa-B and MAP kinase p38 (MAPK11, MAPK12, MAPK13 and/or MAPK14) pathways which stimulate expression of genes encoding pro-inflammatory cytokines and chemokines"].
  3. `GO:1990782 protein tyrosine kinase binding` — the SYK contact itself, assayed in
     primary human macrophages (see §4).
- **Not CLEC7A's, and in no slot here.** The phosphotransfer is SYK's; IL1B
  transcription is the CARD9-BCL10-MALT1 signalosome's; pro-IL-1beta cleavage is
  caspase-8's; the oxidant chemistry is the NADPH oxidase complex's. The division is
  stated exactly as the paper draws it
  [source: PMID:22267217 "Whereas the CARD9-Bcl-10-MALT1 scaffold directed IL1B transcription, the recruitment of MALT1-caspase-8 and ASC into this scaffold was crucial for processing of pro-IL-1β by caspase-8."].
- **`contributes_to_molecular_function` is empty, deliberately.** CLEC4E needed it
  because Mincle's 19-residue tail has no motif and the transmitting tyrosines belong to
  FCER1G; CLEC7A does not, because the phosphorylated tyrosine is in its own tail. And a
  parent term in `contributes_to` beside its own child in `molecular_function` is
  incoherent — `GO:0001874 is_a GO:0038187 is_a GO:0038023` (ancestor chart read live
  from QuickGO), and a sibling commit in this PR removed exactly such a pairing from
  CLEC4E. The split is therefore carried in prose and in row reasons, not in two
  ontology slots, which is also what the CD209 review concluded.
- **Why the process rows are still CLEC7A's.** A `positive regulation of X production`
  term names the regulator, not the producer of X. The regulating event here is ligand
  binding plus hemITAM presentation, which the receptor performs; so the cytokine,
  NF-kappaB, MAPK, respiratory-burst and Th17 rows are kept on this gene without
  needing a `contributes_to` hedge.

## 3. Defence versus exploitation versus attachment, row by row

CD209's review found that almost all of its pathogen binding was exploitation and
proposed no defence term at all. CLEC7A is the opposite case, and the evidence is human
and genetic rather than inferential.

| Bucket | Evidence | Rows | Action |
|---|---|---|---|
| **Defence — fungi** | human loss of function causes fungal disease [PMID:19864674]; Y238X associates with invasive aspergillosis [PMID:20807886] | `GO:0061760`, `GO:0016046` ×2, `GO:0032491` ×3, `GO:0001879`, `GO:0071226` ×3, `GO:0045087` | ACCEPT (core) |
| **Defence — the output programme** | cytokine release defective in Y238X carriers [PMID:19864674] — that paper reports no burst measurement at all, so the burst rows rest instead on dectin-1 blockade reducing oxidative killing in human DCs [PMID:19358895], anti-dectin-1 blocking ROS in human PMN [PMID:17230442], and vimentin inducing superoxide in human monocytes [PMID:23674515] | `GO:0002720`, `GO:0002732`, `GO:1900017`, `GO:0032731`, `GO:0032733` ×3, `GO:0032735`, `GO:0032747`, `GO:0032755` ×3, `GO:0032760` ×3, `GO:0032729`, `GO:0032930`, `GO:0060267`, `GO:2000318` | ACCEPT (core) |
| **Recognition, uptake redundant in vivo** | blockade reduces uptake in vitro, but uptake and killing are normal in Y238X homozygotes [PMID:19864674] | `GO:0006910` ×3 core; `GO:0050766` ×2 | ACCEPT / KEEP_AS_NON_CORE |
| **Host-derived (DAMP) ligands** | extracellular vimentin binds directly and drives superoxide [PMID:23674515] | the `GO:0005515` VIM row | REMOVE (no fitting term; see §4) |
| **Epithelial and keratinocyte side roles** | IL-8/CCL2 from IECs, migration/proliferation/wound closure in KCs | `GO:0032757`, `GO:0071639`, `GO:0008284`, `GO:0030335`, `GO:0090303` | KEEP_AS_NON_CORE |
| **T-cell arm, ligand unidentified** | binds T lymphocytes at a separate site [PMID:11567029] | `GO:0042110`, `GO:0051251` | KEEP_AS_NON_CORE |
| **Not answerable from the cited evidence** | protozoa are not in the cited paper | `GO:0042832` | UNDECIDED + source defect (CHECK) |

The *mycobacteria* case was watched for and left alone: the caspase-8 inflammasome paper
reports mycobacterial as well as fungal ligands, but no row asserts a mycobacterial
process and no cached source measures a human outcome, so nothing was added or removed
on that account. The *Leishmania* question is raised in `suggested_questions` rather
than asserted either way — this review deliberately does not say from memory that a
protozoan role exists or that it does not. A 2025 report in the provider research, in
which Dectin-1-deficient mice are *protected* from bleomycin-induced lung fibrosis via a
commensal fungus and RAF1, is the clearest reason to keep the defence reading
pathogen- and tissue-scoped rather than global; it is recorded as a question.

## 4. Protein binding: 20 rows, and every destination

Policy applied exactly: `GO:0005515` is never `MARK_AS_OVER_ANNOTATED`; MODIFY where the
cited paper supports an informative function; otherwise REMOVE, stating that removal
does not dispute the interaction; UNDECIDED where it cannot be adjudicated.

- **1 MODIFY.** The SYK row (P43405, PMID:31875558) → `GO:1990782 protein tyrosine
  kinase binding`. The paper is about LACC1 and NOD2, and CLEC7A appears only because
  the Dectin-1 pathway was used as a negative control — but that control is exactly the
  experiment needed, and it is in the cached **full text**
  [source: PMID:31875558 "Upon either NOD2 or Dectin-1 stimulation, LACC1 did not associate with either Dectin-1 or Syk, whereas Dectin-1 and Syk associated with each other upon Dectin-1 stimulation (Figure S4E)."].
  Primary human monocyte-derived macrophages, stimulation-dependent, reciprocal. Term
  checked live (current, 219 human annotations); comparator check run positive-control
  first — the QuickGO annotation search `goId=GO:1990782&taxonId=9606` returns 219 hits,
  among them **GP6**, the ITAM-coupled platelet collagen receptor that recruits SYK, plus
  CD247, BLNK and BANK1. `GO:0030971 receptor tyrosine kinase binding` was rejected (SYK
  is non-receptor) and `GO:0019901 protein kinase binding` as the less informative parent.
- **19 REMOVE.** Sixteen distinct partners from three large-scale screens: BNIP3L ×2
  (PMID:21516116, PMID:25416956), SYNE4 ×2, TMEM79 ×2 (PMID:25416956, PMID:31515488),
  and one row each for PTTG1IP, IL1RL1, BNIP3, OCLN, KTN1, JAGN1, Q9BRL5 (no gene symbol
  in the UniProt block — none invented here), FAM3A, ADAM33, SMIM3, TMPRSS4 and NINJ2,
  plus vimentin. Each row's own reason names the partner, says why no molecular function
  of CLEC7A follows from the pair, and states that removal does not dispute the
  interaction. The topology observation — the only globular domain is extracellular,
  while Y2H scores in the yeast nucleus — is recorded as corroboration, never as the
  reason.
- **Upgrades declined, with reasons.**
  - *Vimentin (P48616).* The best-characterised contact on the record and still
    removed, because no informative term fits. GO has **no** vimentin-binding term —
    queried live: QuickGO's ontology search for "vimentin" returns only `GO:0045098`
    type III intermediate filament and the obsolete `GO:0045099`, and nothing for
    "vimentin binding". `GO:0019215 intermediate filament binding` is defined as binding
    "an intermediate filament ... that occurs in the cytoplasm" — the wrong entity for a
    surface receptor engaging vimentin released into a necrotic core. `GO:0038187`
    requires a *pathogen*-associated pattern, and vimentin is host-derived. The gap is
    filed as a `suggested_questions` entry asking GO for a DAMP-receptor activity term.
  - *`GO:0042287 MHC protein binding`* (NAS, not a `GO:0005515` row) was **not** modified
    to anything, and not removed: see §6.
  - No interaction row was converted into a glucan or PRR term, because none of the
    partners is a ligand of the lectin domain.

## 5. The seven IBA rows and the tree

`just paint-losses human CLEC7A` → **"No IRD or IKR loss on this gene's lineage."** No
`propagation_review.paint_losses` entries were therefore needed, and — unlike both
CLEC4E and CD209 in this batch — **no family-id discrepancy arose**: UniProt
cross-references `PTHR47218`, the same family the extract uses, so the
"is not a leaf of PTHR22803" quirk did not appear and no family id had to be withheld.

All seven rows are kept: six ACCEPT (`GO:0001872`, `GO:0038187`, `GO:0006910`,
`GO:0009986`, `GO:0002720`, `GO:0045087`) and one MODIFY (`GO:0043122` → `GO:0043123`,
a sign refinement, not a removal). No propagation was judged wrong, and the reason is
structural rather than charitable:

[source: file:human/CLEC7A/CLEC7A-phylo.yaml "GO:0038187 (pattern recognition receptor activity): PAINT node PTN000514167 is a speciation node at Mammalia, with 14 leaves in 11 species and 1 subfamily."]

PTHR47218 is a 17-leaf, **single-subfamily** family whose only human member is CLEC7A,
so propagation inside it runs between CLEC7A orthologues. This is the point the batch
flagged: CD209's `GO:0038187` row was seeded entirely by the Dectin-2 cluster of
PTHR22802 — of which CLEC7A's wider relatives are members — and landed on a gene
*outside* the clade the seeds span. Here propagation runs the other way, from CLEC7A's
own lineage toward CLEC7A:

[source: file:human/CLEC7A/CLEC7A-phylo.yaml "They all sit in one branch below the node: their common ancestor is PTN000514169, a speciation node at Euarchontoglires, covering 8 leaves, 2 steps below the PAINT node; CLEC7A is inside that clade. CLEC7A is itself a seed: its own experimental annotation is among the evidence for the node."]

Leakage risk tracks family depth, but node placement decides whether it is realised; here
depth is shallow (6 speciation steps, 0 duplications, path length 0.76) *and* the
placement is inside the seed clade, so the risk is not realised. Four rows have one seed
only (MGI:MGI:1861431) — that is **not** weak support for a one-subfamily family, and
CLEC7A's appearance in its own WITH/FROM on the other three is expected, not circular.
No source anywhere in this review is marked `CIRCULAR_OR_REDUNDANT`. Each IBA row
carries a `propagation_review` naming `PANTHER:PTN000514167` as the source entity with a
per-source comment, rather than a bare enum block.

The one MODIFY argues with a term, not a placement, and says so; the phylo summary is
quoted on that row with `reference_id: file:human/CLEC7A/CLEC7A-phylo.yaml`, including
the sentence that runs in the node's favour
[source: file:human/CLEC7A/CLEC7A-phylo.yaml "By the tree the seed is an ortholog across later duplications of CLEC7A."].

## 6. The two NAS rows and two source defects

`GO:0042287 MHC protein binding` and `GO:0042832 defense response to protozoan` both hang
on PMID:11567029, whose cached record is abstract-only. That abstract reports a
T-lymphocyte ligand at a separate site
[source: PMID:11567029 "The human receptor also binds T-lymphocytes at a site distinct from the beta-glucan binding site, indicating that this receptor can recognize both endogenous and exogenous ligands."]
and never names MHC or any protozoan. Under the project's wrong-reference rule, "the
abstract does not mention it" is a **query at most**: the unread pages could contain
either claim. Both rows are therefore `UNDECIDED`, each with a `FIND_SUPPORT` full-text
request carrying `claims_to_check`, and each with a `source_defects` entry
(`WRONG_STATEMENT`, `GOA_EBI`, `requested_change: CHECK`, `confidence: SUSPECTED`,
`cause: CONTEXT_NOT_ASSAYED`) that asks the curators to check rather than to delete.
Neither is `REMOVE`, and the MHC claim is explicitly *not* called incompatible with the
protein — unlike CD209's peptide-antigen-binding row, an MHC contact here would sit at
the separate T-cell-ligand site the same paper describes, so chemistry does not exclude
it. The provider research flagged both rows and this review agrees with the flag while
stopping short of its implication.

## 7. Two more rows flagged rather than removed

- **`GO:0045429` positive regulation of nitric oxide biosynthesis** (IDA,
  PMID:19358895) → `MARK_AS_OVER_ANNOTATED` with a full-text request. The only sentence
  about nitric oxide in the cached abstract runs the other way
  [source: PMID:19358895 "In fact, a consistent decrease in superoxide anion, but not nitric oxide production, was manifested when the Syk pathway was inhibited."].
  That negative is about Syk dependence rather than about dectin-1 blockade, so the full
  text could still hold a dectin-1-dependent result, and an experimental annotation is
  not overruled from an abstract — hence marked, not removed. UniProt curates *reactive
  oxygen* species, not reactive nitrogen species, as the output.
- **`GO:0097190` apoptotic signaling pathway** (IMP, PMID:22267217) →
  `MARK_AS_OVER_ANNOTATED` with a full-text request. The paper's own framing is the
  opposite of apoptosis
  [source: PMID:22267217 "In contrast to activation of the canonical caspase-1 inflammasome, which requires additional activation of cytosolic receptors, activation of the noncanonical caspase-8 inflammasome was independent of pathogen internalization."];
  the caspase-8 recruited here matures pro-IL-1beta rather than executing death. Most
  likely the row follows the word "caspase-8" rather than a cell-death measurement.

## 8. Quotes re-pointed during the audit

Every `supporting_text` was re-read against the sentence it sits under. Three rows were
re-pointed and two caveated:

1. **`GO:0050850`, `GO:0070884`, `GO:0070886`** (calcium / calcineurin-NFAT, all ISS)
   originally leaned on the UniProt FUNCTION quote, which names NF-kappaB and p38 and
   **not** calcium — a quote that did not establish its claim. A quote that does bear on
   the branch was substituted
   [source: file:human/CLEC7A/CLEC7A-deep-research-claude-code.md "PLCγ2 | Ca²⁺ flux; ERK, JNK, NFAT and NF-κB activation"],
   with the limitation stated in each row: the study behind it (Xu et al. 2009) is not in
   `publications/` and is mouse work, which is part of why the rows are non-core.
2. **`GO:0032747`** (IL-23, ISS): its quotes carry the human IL-17/IL-17A defect, not
   IL-23 production. Kept, with the gap now stated in the row's own reason.
3. **`GO:0032743`** (IL-2, three rows): the IDA paper's cached abstract names IL-12,
   IL-6 and TNF-alpha and not IL-2; the clearest Dectin-1-to-IL-2 demonstration is in
   Syk-deficient *mouse* dendritic cells. Kept as non-core with the limit stated rather
   than dropped.
4. Two `DR   InterPro` quotes (on the `GO:0001872` and `GO:0071226` IEA rows) were
   replaced with the `FT DOMAIN` feature after validation flagged them as family labels
   rather than evidence for a function claim; IPR042808 is still named in each reason,
   where the point belongs.

Rows where the quote is the best available but imperfect — the `GO:0001872` IDA rows on
PMID:22267217 and PMID:24721111, and the `GO:0009986` IDA row on PMID:24721111 — say so
in their own reasons rather than dropping the citation.

## 9. Isoforms

No row's evidence resolves to a **single** isoform, so the `isoform:` field is used
nowhere, and that is a considered choice rather than an omission. The honest
isoform-level facts are in `functional_isoforms`:

- `CLEC7A_GLUCAN_BINDING_SPLICE_CLASS` (Q9BXN2-1, Q9BXN2-2) — the stalk-bearing and
  stalk-less surface forms, the only two of ten that bind glucan
  [source: PMID:11567029 "The two major isoforms differ by the presence of a stalk region separating the carbohydrate recognition domain from the transmembrane region and are the only isoforms that are functional for beta-glucan binding."],
  with B recorded as predominant
  [source: file:human/CLEC7A/CLEC7A-uniprot.txt "MISCELLANEOUS: [Isoform 2]: Predominant isoform."].
  No `isoform_specific_terms` are listed, because this class contains the canonical
  protein and is what the gene-level annotations are already about.
- `CLEC7A_ISOFORM_E` (Q9BXN2-5) — loses residues 36-114 including the signal anchor, so
  it has no membrane anchor
  [source: PMID:16870151 "In the present study, we demonstrated that hDectin-1E was not secreted and it mainly resided in the cytoplasm."],
  and binds RANBP9
  [source: file:human/CLEC7A/CLEC7A-uniprot.txt "SUBUNIT: [Isoform 5]: Interacts with RANBP9."].

**The two `GO:0005737` rows are isoform-driven in origin but not isoform-resolvable.**
UniProt places isoforms 5, 6 *and* 7 in the cytoplasm (each `ECO:0000305`), and the IEA
row maps the SL-0086 keyword those three statements produce. A single-valued `isoform:`
field cannot say "5, 6 and 7", and writing one of them would assert something false, so
the origin is recorded in each row's reason and in `functional_isoforms` instead. Per the
cytoplasm policy neither row is ACCEPTed, neither is MODIFYed (the IDA paper's abstract
resolves no compartment; the IEA row is propagated and stops at cytoplasm by
construction), neither is TOO_GENERAL (nothing this review asserts sits under cytoplasm
in GO — plasma membrane, cell surface and external side of plasma membrane do not), and
`GO:0005737` appears in no `core_functions.locations` and no `isoform_specific_terms`.
Both are `KEEP_AS_NON_CORE`.

**ER policy:** no ER row exists in this GOA file and none was added. A type II
signal-anchored surface receptor transits the ER, and transit is not residence; the
Y2H partners KTN1 and JAGN1 are ER proteins, which is a reason for caution, not a
location.

## 10. The one proposed row, and the ones declined

**Proposed: `GO:0009897 external side of plasma membrane` (IC).** Added beside the
plasma-membrane and cell-surface rows rather than replacing them. Two independent lines:
the curated topology (a single signal-anchor helix, no cleavable signal peptide, no
retention signal, ectodomain 66-247), and accessibility on intact human cells
[source: PMID:17230442 "Dectin-1 was expressed on the surface of PMN from all subjects tested (n=29) and in an intracellular compartment that co-sedimented with azurophilic granules in Percoll density gradients."],
plus surface transport of the recombinant full-length protein
[source: PMID:11745369 "Whereas recombinant full-length DECTIN-1 and LOX-1 are transported to the cell surface, CLEC-1 proteins accumulate in perinuclear compartments."]
and a response that needs no internalisation
[source: PMID:12719478 "Here we show that Dectin-1 mediates the production of TNF-alpha in response to zymosan and live fungal pathogens, an activity that occurs at the cell surface and requires the cytoplasmic tail and immunoreceptor tyrosine activation motif of Dectin-1 as well as Toll-like receptor (TLR)-2 and Myd88."].
Term checked live: current, 692 human annotations. Comparator check (positive confirmed
first, since the query returns a non-zero count): both landed sibling reviews in this PR,
CLEC4E and CD209, carry `GO:0009897` and name it in `core_functions.locations`.

**Declined, with reasons:**

- `GO:0001891 phagocytic cup` and `GO:0030670 phagocytic vesicle membrane`. The
  "phagocytic synapse" and the signalling phagosomal fragment are real (both in the
  provider research), but CLEC4E's equivalent rows rest on mouse imaging, the human
  papers are not in this repository's cache, and both terms are descendants of terms this
  gene already carries. Raised in `suggested_experiments` territory rather than asserted.
- `GO:2001078 (1->6)-beta-D-glucan binding`. The term exists and is current (checked
  live), and the 2001 abstract does say
  [source: PMID:11567029 "beta-1,3- and/or beta-1,6-linked glucans"] — but
  the glycan-array evidence argues against pure beta-1,6 chains as ligands
  [source: file:human/CLEC7A/CLEC7A-deep-research-claude-code.md "Microarrays detected binding exclusively to 1,3-linked glucose oligomers, with a minimum length of a 10- or 11-mer"].
- `GO:0005509 calcium ion binding`. See §1: the sites are similarity transfers and
  recognition is calcium-independent.
- `GO:0042742 defense response to bacterium`. UniProt's FUNCTION line mentions
  [source: file:human/CLEC7A/CLEC7A-uniprot.txt "pathogenic bacteria and fungi"], but no cited source measures a bacterial outcome for
  this receptor, and a UniProt phrase is not an assay.
- `GO:2001200 positive regulation of dendritic cell differentiation` as a replacement for
  the `GO:1903431` row. GO has no "dendritic cell maturation" term (ontology search run
  live), and the differentiation terms name commitment from precursors, not the marker
  up-regulation that was assayed.
- A term for the CARD9-BCL10-MALT1-caspase-8-ASC scaffold. Checked live: GO's
  inflammasome-assembly terms are NLRP3 (`GO:0044546`), NLRP1 (`GO:1904784`), NLRP6
  (`GO:0140739`), AIM2 (`GO:0140970`), CARD8 (`GO:0140633`), canonical (`GO:0140632`) and
  non-canonical (`GO:0160075`, the caspase-4/5/11 route) — none of them this scaffold, so
  `GO:0031334` stays where it is and the gap is a question.

Nothing was proposed for the receptor-SYK pair as a complex: that relationship is
expressed on this gene as `GO:1990782`, and whether GO should carry a complex term is a
`suggested_questions` entry.

## 11. MODIFY decisions

| Row | From | To | Why |
|---|---|---|---|
| IDA PMID:11567029 | `GO:0030246` carbohydrate binding | `GO:0001872` | row's own evidence assays glucan binding; descendant already on the gene |
| TAS PMID:11567029 | `GO:0016020` membrane | `GO:0005886` | which membrane, answered by topology and by UniProt's location statement |
| ISS GO_REF:0000024 | `GO:0038187` | `GO:0001874` | donor Q6QLQ4 carries the deeper term by IDA (PMID:12719478) |
| IBA + ISS | `GO:0043122` regulation of canonical NF-kappaB | `GO:0043123` | sign refinement; every piece of evidence is activation, and the RAF1/RelB exception is non-canonical |

The CD209 review kept its `GO:0030246` row rather than modifying it; the difference is
stated in the row's reason. There the specific terms were monosaccharide terms that
DC-SIGN's multivalent oligosaccharide ligands do not reduce to, so the parent was the
only literally true term. Here the specific term names the polysaccharide itself.

## 12. The deliberate residual warning

`just validate human CLEC7A` → **valid, 3 warnings**. The first two have no content
behind them (a `UV_NATIVE_TLS` deprecation notice echoed through the term and reference
validators). The third is real and deliberate:

> Inconsistent review actions for term GO:0038187 (pattern recognition receptor
> activity): ACCEPT (IBA, IDA, IEA); MODIFY (ISS)

It is kept, flagged, and argued in the ISS row's own reason. `consistency_exception`
cannot silence it — the rules table covers only ACCEPT, KEEP_AS_NON_CORE, REMOVE,
TOO_GENERAL and NEW pairings, and `inconsistent_review_actions` does not consult
exceptions at all — so the per-context evidence is folded into the row instead. The two
alternatives were weighed and rejected: modifying all four rows would assert that an
ARBA association and the 2001 characterisation each reach `GO:0001874` on their own
evidence, which they do not; and proposing `GO:0001874` as a `NEW` row would add a term
that is effectively the conjunction of two the gene already carries.

## 13. Counts

| Action | Rows |
|---|---|
| ACCEPT | 58 |
| KEEP_AS_NON_CORE | 19 |
| REMOVE | 19 |
| MODIFY | 6 |
| TOO_GENERAL | 5 |
| MARK_AS_OVER_ANNOTATED | 2 |
| UNDECIDED | 2 |
| NEW | 1 |
| **Total** | **112** (111 seeded + 1 proposed) |

`TOO_GENERAL` was used for `GO:0001775` cell activation, `GO:0001878` response to yeast,
`GO:0008037` cell recognition, `GO:0010628` positive regulation of gene expression and
`GO:0045321` leukocyte activation — each an ancestor of a term accepted or kept
elsewhere here, each imprecise on its own, and in no case a statement that the claim is
false. `GO:0016046` detection of fungus and `GO:0045087` innate immune response were
*not* marked TOO_GENERAL despite having accepted descendants, because each still says
something the descendant does not (filamentous fungi; non-fungal innate ligands).

## 14. PMIDs fetched for this review

`just fetch-pmid` was run for **11745369, 12423684, 12719478, 19864674 and 20807886**
(5 fetched). Full text came back for 12719478 and 19864674; the other three are
abstract-only, which is stated wherever they are quoted. Already present: 11567029,
16870151, 17182550, 17230442, 19358895, 22267217, 23674515, 24721111 and 25251945
(abstract-only), and 21516116, 25416956, 31515488 and 31875558 (full text). Every PMID
cited anywhere in the review file, including prose mentions in `reason`, has a file under
`publications/`.
