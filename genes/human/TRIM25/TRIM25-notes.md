# TRIM25 (human, UniProt Q14258) — reviewer notes

Curation journal for `TRIM25-ai-review.yaml`. 95 seeded GOA rows adjudicated, one `NEW` row added
(96 rows total). All quotes below are verbatim from the cited source.

## 1. What the protein is

A 630-residue, interferon-inducible RING-type E3 ubiquitin ligase of the tripartite-motif family:
RING-type zinc finger (residues 13–54), two B-boxes, an antiparallel coiled coil (217–307) and a
C-terminal B30.2/PRY-SPRY domain (439–630) that recognises substrates
[source: file:human/TRIM25/TRIM25-uniprot.txt "ZN_FING 13..54"] and
[source: file:human/TRIM25/TRIM25-uniprot.txt "COILED 217..307"].
Catalysis needs the RINGs of two coiled-coil dimers to come together
[source: PMID:27425606 "RING dimerization is required for catalysis, TRIM25-mediated RIG-I ubiquitination, interferon induction, and antiviral activity."], and the RING engages the charged E2 as a dimer
[source: PMID:27425606 "We now show that the RING domain is a separate self-association motif that engages ubiquitin-conjugated E2 enzymes as a dimer."]. UniProt carries two EC numbers with experimental
evidence: 2.3.2.27 for ubiquitin transfer and 6.3.2.n3 for ISG15 transfer
[source: file:human/TRIM25/TRIM25-uniprot.txt "Reaction=ATP + [ISG15] + [protein]-lysine = AMP + diphosphate + [protein]-N-ISGyllysine.; EC=6.3.2.n3;"]. No EC-class conflict arises for any term
kept in this review.

It also binds RNA directly
[source: PMID:30342007 "Here, we characterize the RNA-binding activity of TRIM25 and find that the protein binds both single-stranded and double-stranded RNA."], mapped in that study to the SPRY domain and
a lysine-rich linker motif
[source: PMID:30342007 "Multiple regions of TRIM25 contribute to this functionality, including the C-terminal SPRY domain and a lysine-rich motif in the linker segment connecting the SPRY and coiled-coil domains."].

## 2. The one decision that shaped most of the review: which entity performs the step

TRIM25's own activities are ubiquitin (and ISG15) ligation plus RNA and substrate binding. Interferon
induction, MAVS engagement and the antiviral state are performed by RIG-I, MAVS and the downstream
kinases. Every process row was read that way, which is why:

- `GO:0002753` is accepted but `GO:0039529` stays negated (section 4);
- `GO:0003713 transcription coactivator activity` is marked over-annotated — reporter activation by
  an overexpressed signalling E3 says nothing about binding a DNA-binding transcription factor at a
  locus. It is not removed, because the cached text of PMID:23077300 lacks the Results and figures
  that this IDA rests on, which is the same reasoning the NF-kappa-B `GO:0043123` row from this
  screen already carried. The dependent `GO:0045893` IEA row is removed, having no evidence of its
  own beyond the mapping;
- `GO:0033280 response to vitamin D` is marked over-annotated — a protein whose abundance falls under
  a stimulus is being acted on, not participating
  [source: PMID:10425199 "Interestingly, the efp protein in primary osteoblasts is down-regulated by 1alpha,25-dihydroxyvitamin D(3) treatment that promotes the differentiation of the cells, whereas it is up-regulated by TGF-beta1 treatment that inhibits the differentiation of the cells."];
- `GO:0006979 response to oxidative stress` is kept, but on `PMID:31953436` rather than on its own
  citation, whose TRIM25 content is an induction statement
  [source: PMID:36075446 "Mechanistically, FOXO4 directly bound the promoter of TRIM25 and regulated its transcription, thereby activating the Nrf2 signaling."]. The participation evidence is the
  ligase-dead control [source: PMID:31953436 "This notion is supported by the failure of the ubiquitin ligase-defective mutant, TRIM25-2EA, to promote Keap1 ubiquitination and degradation."].

## 3. Do the core functions agree with the seven production GO-CAMs?

**Yes, on the molecular function, without exception.** All seven models
(`gocams/5e72450500004019/`, `62b4ffe300005697/`, `62b4ffe300006376/`, `63f809ec00000152/`,
`6438950a00000074/`, `64d5781900001969/`, `693b3c0900000008/`) give TRIM25's activity as
`GO:0061630 ubiquitin protein ligase activity`, and four of the five `core_functions` entries here
use that same term; the other two use `GO:0039552 RIG-I binding` (the substrate-recognition half of
the same reaction) and `GO:0003723 RNA binding`.

On the paired biological process, agreement is also exact, model by model:

| GO-CAM | process the curator chose | this review |
|---|---|---|
| 62b4ffe300005697, 62b4ffe300006376, 6438950a00000074, 64d5781900001969 | `GO:0002753` | ACCEPT, and it is `directly_involved_in` on two core functions |
| 5e72450500004019 (SARS-CoV-2/host) | `GO:0140374` | ACCEPT, `directly_involved_in` on three core functions |
| 693b3c0900000008 (SQSTM1) | `GO:0010507` | KEEP_AS_NON_CORE |
| 63f809ec00000152 (NRF2/FOXO4) | `GO:0070936` part_of `GO:0006979` | both KEEP_AS_NON_CORE |

Two deliberate differences, both stated in the rows themselves:

1. **Location.** Six models place the activity in `GO:0005737 cytoplasm`; the NRF2 model places it in
   `GO:0010494 cytoplasmic stress granule`. Project policy forbids cytoplasm as a core location in a
   eukaryote, so `core_functions.locations` is `GO:0005829 cytosol` throughout and the three
   `GO:0005737` rows are `TOO_GENERAL`. I did **not** promote the stress granule to a core location
   either: the cached direct evidence is a stimulus-induced redistribution
   [source: PMID:23950712 "Riplet and TRIM25 localizations within G3BP speckles were detected in the stimulated cells"] from a cytosolic pool, so the granule rows are kept as non-core. If the 2024
   G3BP1 co-condensation work (not cached here) is taken into account, the NRF2 model's choice may
   well be the better one for a stress-granule-specific activity; this is the weakest point of
   disagreement and is flagged as such rather than argued hard.
2. **`GO:0070936` reference.** The NRF2 model cites `PMID:36075446` for K48-linked ubiquitination.
   That paper's cached abstract contains no ubiquitination experiment at all. The term is kept —
   `PMID:28060952` shows TRIM25 making K48 chains on a different substrate
   [source: PMID:28060952 "TRIM25 increases the modification of both the short and long ZAP isoforms by K48- and K63-linked polyubiquitin, although ubiquitination of ZAP does not directly affect its antiviral activity."] — but a `CHECK`-level `WRONG_REFERENCE` defect is filed naming
   `PMID:31953436` as the candidate. Note that even that paper does not type the chains; it maps the
   acceptor lysine [source: PMID:31953436 "biochemistry data showed that an obvious suppression of the ubiquitination level of Keap1 was found when expression of Keap1-K615R mutant instead of other Lys mutants"].

One curator choice I examined and then followed rather than overruled: `PMID:16352599` is attached
twice to `GO:0061630` although what it established is ISG15 ligase activity. I kept both rows and
added `GO:0061662 ISG15 ligase activity` as a separate `NEW` row, so the GO-CAM term is undisturbed.

## 4. The RIG-I controversy, and why both the positive and the negative row are kept

The biochemistry is not in doubt
[source: PMID:17392790 "The carboxy-terminal SPRY domain of TRIM25 interacts with the N-terminal CARDs of RIG-I; this interaction effectively delivers the Lys 63-linked ubiquitin moiety to the N-terminal CARDs of RIG-I, resulting in a marked increase in RIG-I downstream signalling activity."].
What is in doubt is necessity for endogenous RIG-I
[source: PMID:31335993 "In this study, we show that deletion of Trim25 does not affect the IFN response to either influenza A virus (IAV), influenza B virus, Sendai virus or several RIG-I agonists."],
[source: PMID:31335993 "With most of the current TRIM25 literature based on exogenous expression, these findings provide critical evidence that Riplet, and not TRIM25, is required endogenously for the ubiquitination of RIG-I."].

So: `NOT|involved_in GO:0039529` is ACCEPTed; `GO:0002753` (its parent) is ACCEPTed, which is
consistent because denying a descendant leaves the parent standing, and because TRIM25
K63-ubiquitinates MDA5 independently
[source: file:human/TRIM25/TRIM25-uniprot.txt "Mediates 'Lys-63'-linked polyubiquitination of IFIH1"].
`GO:0140374` is ACCEPTed on the same paper's own caveat
[source: PMID:31335993 "Despite this, loss of TRIM25 results in greater susceptibility to IAV infection in vivo, suggesting that it may have an alternative role in host antiviral defense."] plus the ZAP arm
[source: PMID:28060952 "The factor contributing most to the antiviral function of ZAP is TRIM25, an E3 ubiquitin and ISG15 ligase."]. `GO:0039552 RIG-I binding` is ACCEPTed: binding and modifying the
CARDs is exactly what survives the RIPLET findings.

This is consistent with the landed `genes/human/RIGI/` review, whose description already credits
"lysine-63-linked polyubiquitin supplied by TRIM25 and RNF135 (Riplet)" and which removes its own
bare TRIM25 protein-binding rows for the same policy reason.

## 5. Protein-binding rows (15 bare `GO:0005515`)

Policy applied exactly: `MODIFY` where the cited paper itself supports an informative term,
`REMOVE` where it does not (stating that removal does not dispute the interaction), `UNDECIDED`
where the cached text does not show the recorded interaction at all.

- **4 MODIFY → `GO:0039552 RIG-I binding`** — the four papers that actually assay the TRIM25–RIG-I
  association: `PMID:20818395` (GST-2CARD pull-down of V5-TRIM25), `PMID:34452305`, `PMID:34471099`,
  `PMID:35075101`. The term is already ACCEPTed on its own IPI row, so the replacements point at a
  claim this review holds. Checked live on 2026-12-31: `GO:0039552` is current, 1,704 annotations.
- **9 REMOVE** — viral antagonists (influenza NS1, SFTSV NSs, MERS-CoV N, SARS-CoV-2 N ×4), the
  ZFHX3 substrate, and G3BP1. The G3BP1 row is the best-characterised of them
  [source: PMID:34799561 "FP measurements were used to confirm binding between the purified NTF2 domain of G3BP2 and several identified peptides originating from TRIM25, DDIT3, UBAP2L, Caprin-1, USP10, and PRRC2B"] and is still uninformative as an annotation; `GO:0019904 protein domain specific binding`
  was considered and judged to add nothing.
- **2 UNDECIDED** — `PMID:24478431` (RIG-I partner: the abstract shows NSs binding each protein, not
  a TRIM25–RIG-I experiment; `genes/human/RIGI/` leaves the mirror row undecided for the same reason)
  and `PMID:34110264` (the cached abstract never mentions TRIM25).

For an E3, GO has no molecular-function term meaning "binds its own substrate" — that relationship
belongs on the ligase activity as `has input` in GO-CAM — which is why the substrate-partner rows
are removed rather than rewritten.

## 6. IBA rows, PANTHER and the phylogeny

**There are no IBA rows.** The 95 seeded rows are TAS (35), IDA (16), IPI (16), IEA (12), EXP (6),
IMP (6), HDA (2) and ISS (2) — the GOA file holds 97 rows, of which two exact duplicate
`GO:0061630` IDA rows are collapsed in the seeded review. They are assigned by Reactome, UniProt,
IntAct, Ensembl, HPA, ARUK-UCL, BHF-UCL, ParkinsonsUK-UCL and GOC. No `GO_REF:0000033` row exists, so no node placement had to be
argued with and no tree evidence was owed.

`just paint-losses human TRIM25` was run and reports: *"No IRD or IKR loss on this gene's lineage."*

`TRIM25-phylo.yaml` is listed in the task's input files but **does not exist in the gene folder**
(the folder holds only the review, GOA, UniProt and deep-research files). With no IBA rows that is
harmless — `just phylo` writes per-IBA-row extracts — but it is recorded here as an input-generation
gap rather than passed over. Nothing in this review cites it.

Even so, the batch's propagation caution was taken seriously: eight rows here are electronic
propagations from the mouse (Q61510) or rat (D4A9N5) orthologs, and each was traced to the donor
annotation and its underlying paper before being judged — which is how the vitamin-D row
(rat IEP, `PMID:10425199`) and the two retrovirus rows (mouse IDA, `PMID:18248090`) came to be
marked as over-annotations, while the oestrogen and replication-fork rows were kept.

## 7. The 2008 TRIM screen: a paper whose two arms disagree

`PMID:18248090` supplies, via mouse, both `GO:0044790 suppression of viral release by host` and
`GO:0046597 host-mediated suppression of symbiont invasion`. Its overexpression arm restricts
retroviruses, but its knockdown arm points the other way
[source: PMID:18248090 "Downregulation of TRIM proteins 25, 31 and 62 inhibited HIV and MLV release in HEK293 cells, suggesting that these proteins play a role in efficient virus release"], and the
authors flag the problem themselves
[source: PMID:18248090 "The inhibitory effects observed above could be the result of overexpression of these proteins in HEK293 cells."]. Both terms are therefore `MARK_AS_OVER_ANNOTATED`. The broader
`GO:0140374` row from the same paper is ACCEPTed, because rows on one term reinforce one another and
that term is independently established — the weakness is stated in the row's own `reason` rather
than expressed as a divergent action, which would have produced an `inconsistent_review_actions`
warning for no gain.

## 8. Do I agree that TRIM25 should not be modelled in `nlr_signaling`?

**Yes — I agree with the not-modelled decision, and this review strengthens two of its three
reasons rather than weakening any.** (The assessment record is
`history/modules/nlr_signaling/2026-10-25T033830Z-claude-code-5ae3c3.yaml` on the orphan branch
`nlr-signaling-trim25-espf-assessment`; it was read, not merged, rebased or built on.)

Taking its three reasons in turn, having read `PMID:42711665` in full:

1. **"E3 ligases acting on the module's components are not modelled as parts."** This is a module
   design decision on stronger host-intrinsic evidence (XIAP, LUBAC on RIPK2), and nothing in a
   single-gene review can overturn it. Consistency cuts the same way: TRIM25's best-established
   function, RIG-I CARD ubiquitination, is likewise not modelled as a part of `rig_i_signaling.yaml`,
   and I see no reason the weaker NLRP3 link should be admitted where the stronger RIG-I one is not.

2. **"Every TRIM25 loss-of-function experiment runs in an EspF-expressing background."** Verified
   directly, and it is exactly right. The siRNA arm is in doxycycline-inducible EspF THP-1 cells
   [source: PMID:42711665 "To determine the role of TRIM25 in EspF-induced NLRP3 inflammasome activation, we silenced TRIM25 expression with TRIM25-specific small-interfering RNA (siRNA) and assessed NLRP3 inflammasome activation after LPS primed nigericin stimulation in Dox-inducible EspF expressing THP-1 cells."], and both ubiquitination assays co-transfect the effector
   [source: PMID:42711665 "(I) Wild-type (WT) and TRIM25-deficient HEK293T cells were co-transfected with mCherry-EspF, Flag-NLRP3, and HA-tagged ubiquitin (HA-Ub)."]. The paper's own conclusion is
   scoped to the effector
   [source: PMID:42711665 "Collectively, these data demonstrate that TRIM25 is required for EspF-induced NLRP3 inflammasome activation in macrophages."], and its model is a scaffolding one in which the
   bacterial protein creates the TRIM25–NLRP3 proximity
   [source: PMID:42711665 "Consistent with our scaffold model, cells infected with Ms_EspF exhibited a significantly higher number of TRIM25-NLRP3 interaction foci compared to those infected with Ms_Vec (Figure 5(G,H))."]. What is established is effector-driven amplification, not regulation of
   the uninfected pathway — and the figure legend's [source: PMID:42711665 "ns, not significant"] alongside a two-way ANOVA
   over ±Dox arms suggests the −Dox (LPS + nigericin alone) comparison was not significant, i.e. a
   *tested absence* of a TRIM25 requirement for canonical NLRP3 activation. I flag that as a reading
   of a legend rather than of a panel, since the figures themselves are not in the cached text.

3. **The comparator check (TRIM31, TRIM50, TRIM62 absent from the module and from
   `canonical_nlrp3_inflammasome.yaml`).** The triggering paper itself documents that these are the
   same-role comparators
   [source: PMID:42711665 "Beyond TRIM25, multiple TRIM family members have been shown to regulate NLRP3 in opposing directions."], which is precisely the shape CLAUDE.md warns is a convention rather than a
   gap. I did not re-run that query; I did run the analogous positive control for the one term I do
   propose (section 9), and it returned positives, so the method is sound here.

**What my review adds.** The record ended by saying a TRIM-family ubiquitin-regulation layer, if
built, "would need a `genes/human/TRIM25` review first". Here it is, and the answer it gives is:
TRIM25's annotated biology is a ligase with a long and heterogeneous substrate list, each substrate
giving a different, largely cell-line-specific process output (RIG-I/MDA5, ZAP, KEAP1, p62, ZFHX3,
gp78, G3BP1/2). A 2026 review of the family states the general caution that applies
[source: PMID:42746740 "In vitro validation is critical, given the indirect nature of such correlations and the difficulty in capturing E3–substrate interactions, which are necessarily transient for catalytic throughput."]. That shape argues **against** threading TRIM25 into inflammasome modelling on one
effector-dependent paper, and in favour of leaving NLRP3 out of this gene's annotations entirely —
which is what I did: no NLRP3-related term is proposed or kept here, and `GO:0042981`-style
inflammasome process terms are not in GOA for this gene. I deliberately did not widen this into a
family review.

## 9. The one `NEW` row, and the one gap I declined to fill

**Added: `GO:0061662 ISG15 ligase activity` (IDA, `PMID:16352599`).**
Participation: TRIM25 performs the transfer itself
[source: PMID:16352599 "Here, we report the identification of the ubiquitin-protein isopeptide ligase (E3) EFP (estrogen-responsive finger protein) as the ISG15 E3 ligase for 14-3-3sigma protein."],
[source: PMID:16352599 "Furthermore, the ISGylation enzyme activity of EFP was RING domain-dependent."],
corroborated by auto-ISGylation
[source: PMID:17069755 "Moreover, we demonstrate that Efp protein could be conjugated with not only ubiquitin but also ISG15."] and by Reactome's PCNA model
[source: Reactome:R-HSA-5653754 "The complex of ISG15 E2 conjugating enzyme UBE2L6 (UBCH8) and ISG15 E3 conjugating enzyme TRIM25 (EFP) doubly ISGylates monoubiquitinated PCNA (MonoUb:K164-PCNA) on lysine residues K164 and K168."].
Comparator check, run by term id so a negative could not be a filtering artefact. Verbatim query:
`https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0061662&limit=100`.
63 annotations returned (non-zero positive control). Human: HERC5 ×4 IDA and ×7 TAS, ARIH1 ×7 TAS;
mouse Herc6 IMP; mammalian orthologs by IEA. Same role, so TRIM25's absence is a gap. `GO:0061662`
is a **sibling** of `GO:0061630` (both children of `GO:0061659`), checked live on 2026-12-31, so it
adds coverage rather than redundancy. The deep-research file suggested this check
[source: file:human/TRIM25/TRIM25-deep-research-claude-code.md "The current GO annotations represent ISG15 work (PMID:16352599) under ubiquitin protein ligase activity. A curator may want to check whether an ISG15-specific term fits better."].

**Declined: `GO:0070534 protein K63-linked ubiquitination`.** This is the chemistry TRIM25 is known
for and the step viral antagonists are aimed at, and GOA carries it for TRIM25 in no species. It is
nevertheless *not* proposed, because it is a descendant of `GO:0016567 protein ubiquitination`, which
the gene already carries and which this review ACCEPTs, and CLAUDE.md rejects proposing a term that
is a descendant of one the gene already carries. Recorded as a `suggested_questions` entry for a
curator instead. (Checked live: `GO:0070534` is current, not obsolete.)

**Declined: refining `GO:0006511` to `GO:0043161`.** The ZFHX3 row's own evidence does reach the
proteasome [source: PMID:22452784 "In 22Rv1 cells cotransfected with ERα and ATBF1D or ATBF1F and treated with 1 μM of E2, we also added MG132 at 0–40 μM for four hours or at 20 μM for 0–8 hours, and dose- and time-dependent protein protection from estrogen-induced degradation was detected again for both ATBF1D and ATBF1F"], and mouse Trim25 already carries `GO:0043161` by ISO. The second `GO:0006511`
row (`PMID:24810856`) rests on a cycloheximide chase with no proteasome-inhibitor arm, so a MODIFY
would not be carried by that row's own evidence, and rows sharing a term must share an action. Both
are `KEEP_AS_NON_CORE`; the refinement is left here as a curation suggestion.

## 10. Source defects filed

| Where | Type | Resource | Confidence | Substance |
|---|---|---|---|---|
| `GO:0003713` row | `WRONG_TERM`, `CHECK` | ARUK-UCL | PROBABLE | A transient-overexpression reporter screen cannot establish transcription coactivator activity. Results/figures not in the cached text, hence PROBABLE — and hence `CHECK` rather than a deletion request. |
| `GO:0070936` row | `WRONG_REFERENCE`, `CHECK` | UniProt | SUSPECTED | `PMID:36075446`'s abstract has no ubiquitination experiment; `PMID:31953436` named as a candidate, not an established correction. |
| `TRIM25-uniprot.txt` reference review | `WRONG_STATEMENT`, `CHECK` | UniProt | PROBABLE | `CC FUNCTION` says the K63 ubiquitination *of ZAP* is required for ZAP's optimal mRNA binding; both cited papers say TRIM25 is required while ZAP's own ubiquitination is not [source: PMID:28202764 "TRIM25 mediated ZAP ubiquitination, but the ubiquitination of ZAP itself did not seem to be required for its antiviral activity."]. |

## 11. Disagreements with the provider deep-research file

Recorded in its `reference_review` (`correctness: MISCITED`), not by editing the file:

1. §3.3 states
   [source: file:human/TRIM25/TRIM25-deep-research-claude-code.md "Another study found the coiled coil essential"] and attributes it, with its own hedge,
   to `PMID:30342007`. That paper maps RNA binding to the SPRY domain and a lysine-rich linker motif,
   not the coiled coil; the coiled-coil contribution comes from other work.
2. Its reference 19 carries a self-flag that the PMID was matched to the claim partly from memory.
   **The hedge was unnecessary**: `PMID:31335993` was fetched and checked here and is Hayman et al.,
   "RIPLET, and not TRIM25, is required for endogenous RIG-I-dependent antiviral responses" — exactly
   the claim. It is now cited on the negated `GO:0039529` row.

Otherwise the report is accurate and its self-marking of which sources were read in full ([C]/[S]/[U])
made both points checkable, which is worth saying.

## 12. Housekeeping

- `just validate human TRIM25` → `✓ Valid (with 2 warnings)`; both warnings are the known
  content-free sub-validator stderr notices (a deprecated `UV_NATIVE_TLS` message). No
  `cytoplasm_policy`, `protein_binding_policy`, `inconsistent_review_actions`, `ec_class_conflict`
  or `obsolete_authored_term` warning.
- `uv run python -m ai_gene_review.validation.quote_check genes/human/TRIM25/TRIM25-ai-review.yaml`
  → **260 quotes verified, 0 not found, 0 missing source, 0 unchecked.**
- PMIDs fetched with `just fetch-pmid`: 10425199, 17069755, 30342007, 28060952, 29125140, 31335993
  (6). Every PMID appearing anywhere in the review or in these notes has a `publications/` entry.
- Every GO id authored here (`GO:0061662`, `GO:0039552`, `GO:0070534`, `GO:0043161`, and the
  `core_functions` ids) was checked against live QuickGO on 2026-12-31, not against the offline term
  cache. `cache/go/terms.csv` was not touched.
- Nothing outside `genes/human/TRIM25/` was edited, and no `git` command was run.
