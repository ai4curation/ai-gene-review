# DHX58 / LGP2 (human, UniProt Q96C10) — curation notes

Session notes for the GO annotation review. 55 seeded GOA rows plus 2 proposed rows.
Companion files: `DHX58-uniprot.txt`, `DHX58-goa.tsv`, `DHX58-phylo.yaml`,
`DHX58-deep-research-claude-code.md` (provider content; cited, never edited).

## 1. What the gene is, in one paragraph

LGP2 is the third RIG-I-like receptor and the only one without CARDs, so it cannot engage
MAVS and signals nothing by itself
[source: file:human/DHX58/DHX58-uniprot.txt "Acts as a regulator of RIGI and IFIH1/MDA5 mediated antiviral signaling. Cannot initiate antiviral signaling as it lacks the CARD domain required for activating MAVS/IPS1-dependent signaling events."]. It keeps the DExD/H helicase core (residues 11–188 and
350–514) and the zinc-binding RLR C-terminal regulatory domain (539–669), binds duplex RNA with
the highest affinity of the three receptors, and hydrolyses ATP in an RNA-stimulated way
[source: PMID:19211564 "Wild type LGP2 exhibited significant ATP hydrolysis activity in the absence of poly(I-C), and the activity was enhanced by addition of RNA"].

## 2. The direction-of-effect problem, and how it was resolved

This is the whole difficulty of the gene. GOA carries **all four signs**: negative and positive
regulation of the RIG-I pathway, negative and positive regulation of the MDA-5 pathway, and
negative and positive regulation of type I interferon production. They are not a curation error.

The variable that sorts them is **partner plus dose plus mechanism**:

- **Negative toward RIG-I, ATPase-independent, protein-contact mediated.**
  [source: PMID:17190814 "We identified an analogous RD within LGP2 that interacts in trans with RIG-I to ablate self-association and signaling."]; [source: PMID:17020950 "Results indicate that LGP2 can inhibit antiviral signaling independently of dsRNA or virus infection intermediates by engaging in a protein complex with IPS-1."]; RNA-binding-dead LGP2 still inhibits
  [source: PMID:19278996 "Surprisingly, full-length LGP2 containing mutations that abolish dsRNA binding retained the ability to inhibit RIG-I signaling."]; so does ATPase-dead LGP2
  [source: PMID:19211564 "neither enzymatic activity nor RNA binding was required for negative regulation of antiviral signaling by LGP2, supporting an RNA-independent interference mechanism."]; and the
  knockout agrees [source: PMID:17475874 "Lgp2-/- mice exhibited resistance to lethal vesicular stomatitis virus infection, a virus whose replicative RNA intermediates are recognized specifically by RIG-I rather than by MDA5 to trigger the production of type I IFN"].
- **Positive toward MDA5, ATPase-dependent, filament-nucleation mediated.**
  [source: PMID:25127512 "LGP2 increases the initial rate of MDA5-RNA interaction and regulates MDA5 filament assembly, resulting in the formation of more numerous, shorter MDA5 filaments that are shown to generate equivalent or greater signaling activity in vivo than the longer filaments containing only MDA5."]; [source: PMID:41558484 "Our cryo-EM structure demonstrates that LGP2 forms filament-like assemblies with MDA5 along the internal region of dsRNA, promoting MDA5 filament nucleation."]; [source: PMID:40973847 "LGP2, a key regulator of MDA5 signaling, recognizes MDA5 motors and blocks their movement, thereby promoting filament assembly through a translocation-directed mechanism."]; and the ATPase requirement
  [source: PMID:25127512 "LGP2 with defective ATP hydrolysis and RNA binding, as with mutations to conserved helicase domain motif IIa (MIIa) or motif III (MIII) fail to enhance MDA5-mediated signaling."]; [source: PMID:20080593 "Lgp2(-/-) and Lgp2 (K30A/K30A) mice were highly susceptible to encephalomyocarditis virus infection."].
- **The asymmetry is stated outright in one sentence of full text**:
  [source: PMID:19208642 "in vivo analysis suggests that RD as well as DExH box domain can individually inhibit RIG-I-dependent signaling, but an intact LGP2 is necessary to augment MDA5-dependent signaling."]
- **Dose is the second axis.** [source: PMID:25127512 "Titration of LGP2 by plasmid transfection reveals that low amounts of LGP2 result in enhanced MDA5-mediated signaling, while higher levels of LGP2 inhibit MDA5 signaling"], and the authors' own word for this is bifunctional
  [source: PMID:25127512 "This requirement distinguishes positive regulation by LGP2 from negative regulation, which is independent of enzymatic activity, suggesting that LGP2 may be a bifunctional protein"]. Since LGP2 is interferon- and virus-inducible, dose maps onto time: the
  activating arm operates at resting levels, the inhibitory arm after induction.
- **The minority signs are each carried by one good study.** Positive toward RIG-I rests on
  [source: PMID:20080593 "we generated mice lacking LGP2 and found that LGP2 was required for RIG-I- and MDA5-mediated antiviral responses"]. Negative toward MDA5 rests on
  [source: PMID:21187438 "Overexpression of laboratory of genetics and physiology 2, a RIG-I-like receptor that interacts with viral RNA but lacks the caspase activation and recruitment domains required for signaling through MAVS, significantly decreased IFN-β production and increased rotavirus titers in infected IECs."] together with
  [source: PMID:21187438 "rotavirus was sensed by both RIG-I and MDA5, alone and in combination"], which is
  what licenses the MDA-5 row as well as the RIG-I row from the same experiment.

**Decision rule applied.** Core direction per partner: negative for RIG-I (GO:0039536, four rows,
all ACCEPT), positive for MDA5 (GO:1900245, two rows, both ACCEPT). Minority direction per partner:
kept but non-core (GO:1900246 and GO:0039534). The two type I interferon production terms are
downstream readouts of both arms and are kept non-core on both signs. Nothing was removed for
having "the wrong sign".

**One sign correction was made**, and it is a lateral MODIFY: the GO:0002753 IMP row from
PMID:19211564 is repointed to GO:0039536, because the experiment behind it is an inhibition assay
[source: PMID:19211564 "Expression of LGP2 has only little effect on the response to poly(I-C) but strongly interferes with Sendai virus signaling."] and Sendai virus is RIG-I-sensed. UniProt renders the
same experiment as
[source: file:human/DHX58/DHX58-uniprot.txt "No effect on cytoplasmic pattern recognition receptor signaling pathway in response to virus"]
on five MUTAGEN features, i.e. the mutant still inhibits; that is recorded as a
`WRONG_TERM` source defect against UniProt.

**consistency_exception: tried and not used.** The intent was to declare each kept minority-sign row
as a deliberate contradiction. `action_consistency.yaml` has no rule for a positive/negative sibling
pair (they are neither the same term nor ancestor/descendant), so no conflict is detected and all 13
exceptions were reported as **stale** by `just validate`. They were therefore removed and the
evidence for each context folded into the row's own `reason`. The one genuine detected conflict on
this gene, ACCEPT (IBA) versus MODIFY (IMP) on GO:0002753, turns out to be raised by a *different*
check (`inconsistent_review_actions` in `validator.py`, not the rules table), which
`consistency_exception` does not suppress either; that divergence is argued in prose on both rows and
leaves the review's single substantive warning. **Suggestion for the maintainers:** a rule for
`positive regulation of X` beside `negative regulation of X` (sibling under the same `regulation of
X`) would make `consistency_exception` usable for exactly the case it was designed for.

## 3. IBA rows and the paralogue-leakage check

`just paint-losses human DHX58` → "No IRD or IKR loss on this gene's lineage." Nothing argued with.

PTHR14074 is exactly the kind of family the leakage prediction targets: it reaches back to
Archaea-Eukaryota, spans 153 leaves and 7 subfamilies, and contains RIGI (`PTHR14074:SF16`) and
IFIH1 (`PTHR14074:SF14`) as paralogues of DHX58 (`PTHR14074:SF7`), plus FANCM. So every IBA row was
read against `DHX58-phylo.yaml` before a verdict.

**The finding is that PAINT scoped this gene well, which is the opposite of the predicted defect.**

| Term | IBD node | Taxon / subfamilies | DHX58 a seed? | Verdict |
|---|---|---|---|---|
| GO:0039536 neg. reg. RIG-I | PTN002679418 | Euteleostomi, **1 subfamily (SF7 only)** | yes | ACCEPT |
| GO:0003725 dsRNA binding | PTN000362754 | Deuterostomia, 4 subfamilies | yes | ACCEPT |
| GO:0003727 ssRNA binding | PTN000362754 | Deuterostomia, 4 subfamilies | yes | KEEP_AS_NON_CORE |
| GO:0008270 zinc binding | PTN000362754 | Deuterostomia, 4 subfamilies | yes | ACCEPT |
| GO:0002753 cytoplasmic PRR pathway | PTN000362756 | RLR duplication node | yes | ACCEPT |
| GO:0140374 antiviral innate immune response | PTN000362756 | RLR duplication node | **no** | ACCEPT |
| GO:0005737 cytoplasm | PTN002679410 | **family root**, 7 subfamilies | yes | TOO_GENERAL |

The LGP2-specific claim — negative regulation of RIG-I — is the one PAINT confined to a node
containing only the DHX58 subfamily, seeded by human and mouse LGP2 alone. The shared claims sit at
family nodes, where they belong.

**GO:0140374 is the one row with the leakage shape** and the only IBA where DHX58 is not a seed:
[source: file:human/DHX58/DHX58-phylo.yaml "Seeds: 3 of 3 resolved to leaves of this tree. They sit in 2 of the 2 branches below the node, so the node is their common ancestor; 2 of them share DHX58's own branch below it (PTN000362755). By the tree the seeds are 3 paralogs of DHX58."] — the three seeds
are human MDA5, mouse Mda5 and human RIG-I. It was examined on that basis and **kept**, because the
claim is independently true of LGP2 ([source: PMID:20080593 "In particular, LGP2 was essential for type I IFN production in response to picornaviridae infection."]) and because GO:0140374 names a defense
response mediated through innate immunity without requiring the annotated product to engage MAVS.
What the missing CARDs remove is the MAVS-engagement step, which this term does not assert.

**No row was judged to be paralogue propagation that the missing CARDs make wrong.** That is a
negative result, reported as such. The place where the CARD loss *does* bite is the signalling-
pathway row, and it bites on the evidence rather than the tree: the GO:0002753 IMP measured
inhibition, not transmission (section 2).

## 4. ATPase and helicase rows

- **ATP hydrolysis (GO:0016887), three rows — all ACCEPT, core.** Directly measured
  [source: PMID:19211564 "Results indicate that all targeted motifs are required for ATP hydrolysis, but a subset is involved in RNA binding."], and it clears the "measured activity is not automatically
  function" bar twice over: the mouse K30A knock-in reproduces the null interferon defect
  [source: PMID:20080593 "the present data suggest that LGP2 facilitates viral RNA recognition by RIG-I and MDA5 through its ATPase domain."], and paramyxovirus V proteins have evolved to disable it
  [source: PMID:19403670 "The V protein interaction was found to disrupt ATP hydrolysis mediated by both MDA5 and LGP2."].
- **RNA helicase activity (GO:0003724), two rows — both MODIFY → GO:0008186
  `ATP-dependent activity, acting on RNA`.** GO:0003724 asserts unwinding of an RNA helix. No
  unwinding assay on LGP2 has been reported in either direction
  [source: file:human/DHX58/DHX58-deep-research-claude-code.md "I found no report of LGP2 separating RNA strands."]; what is reported is end loading plus translocation
  [source: PMID:41558484 "we reveal that LGP2 initially binds to the ends of double-stranded RNA (dsRNA) and subsequently translocates along the RNA via ATP hydrolysis"]. Same replacement as the sibling
  IFIH1 review uses for the identical problem.
- **EC check.** GO:0003724 and GO:0008186 are both EC class 3.6, and EC 3.6.4.13 is on the UniProt
  record, so `ec_class_conflict` cannot fire and does not. The EC assignment itself is queried as a
  `CHECK`-level source defect, because the two papers UniProt cites for it measured hydrolysis.
- **Hydrolase activity (GO:0016787)** — MODIFY to GO:0016887, the descendant the gene already
  carries experimentally.
- **ATP binding (GO:0005524)** — ACCEPT. A different kind of claim from an unwinding activity, and
  independently confirmed on LGP2 by the K30 mutagenesis.

## 5. Protein binding (15 rows, all REMOVE)

Partners: RIGI, three paramyxovirus P/V proteins, DDX60, NKRF, EIF2AK2, EIF6, DHX30, STAU2, AGO2,
DICER1, PUM1, PUM2, IFI16. All removed as uninformative; removal disputes no interaction.

The one row where MODIFY was seriously considered is **RIGI (PMID:17190814)**, because that paper
does establish an informative activity: LGP2's repressor domain binds RIG-I and ablates its
self-association. The candidate term was GO:0030547 `signaling receptor inhibitor activity`
(type-correct, since GO:0038187 `is_a` GO:0038023). The comparator query returned 88 human
annotations — a confirmed positive control — and every one is a secreted or surface antagonist of a
plasma-membrane receptor (DKK1–4, IL1RN, AGRP, FST, LY6/LYPD, WFIKKN1/2, PCSK9) or an intracellular
inhibitor of a channel receptor (FKBP1A). No cytosolic PRR regulator uses it. Read as a convention,
not a gap, so the row was removed and the informative statement left to GO:0039536.

The **DICER1** row was also a MODIFY candidate, and here the informative term is real but belongs to
a different paper, so it became a `NEW` row instead (section 6).

## 6. The two NEW rows, and one NEW row deliberately not proposed

Both proposed rows come from [source: PMID:29351913 "We show that LGP2 associates with Dicer and inhibits cleavage of dsRNA into siRNAs both in vitro and in cells."], with matched loss of function
[source: PMID:29351913 "genetic loss of LGP2 uncovers dsRNA-mediated RNAi albeit less strongly than complete loss of the IFN system"].

- **GO:0008428 `ribonuclease inhibitor activity` (MF, IDA).** Participation: LGP2 does the
  inhibiting. Comparator by term id: 14 human annotations, all protein inhibitors of ribonucleases
  (RNH1 by IDA ×6, ABCE1, TMBIM6, BRAT1, UBE3D) — same role.
- **GO:1900369 `negative regulation of post-transcriptional gene silencing by regulatory ncRNA`
  (BP, IMP).** Comparator by term id: 28 human, 2,181 all-taxa; the human set is LIN28A/B, BCDIN3D,
  DND1, ZC3H10 (IDA), FMR1, ELAVL1 (IMP) — inhibitors of the silencing machinery, i.e. LGP2's role.
  Term parents read: it sits under regulation of gene expression, so it names the regulator.
- **Not proposed: GO:0010494 `cytoplasmic stress granule`.** Endogenous LGP2 colocalises with the
  stress-granule marker TIAR in NDV-infected HeLa cells
  [source: PMID:25340845 "We also confirmed that LGP2 localized in the avSG"]. The comparator query
  (positive control: 685 human annotations to the term) returns **zero** for RIGI, IFIH1, DHX58 and
  EIF2AK2. The sibling `genes/human/RIGI` review nevertheless proposes the term for RIG-I, on two
  independent colocalisation studies plus a UniProt experimental subcellular location. LGP2 has one
  confirmatory sentence in a paper about PUM1/PUM2 and UniProt records only Cytoplasm, so it is not
  proposed here; the family-level inconsistency is raised as a `suggested_question` instead. This is
  an explicit, reasoned divergence from the sibling review rather than an oversight.

All author-supplied term ids (GO:0008186, GO:0008428, GO:1900369, GO:0016887, GO:0039536,
GO:0003725, GO:0005829, GO:0140374, GO:1900245) were checked against **live QuickGO** on
2026-12-29/31: all current, none obsolete. The offline `cache/go/terms.csv` was not trusted for
this.

## 7. Localisation

- **Cytoplasm (GO:0005737), both rows TOO_GENERAL.** Eukaryote; the review asserts `located_in`
  cytosol (IDA) and names cytosol as the location of all three core functions, which is an
  `is_active_in`-strength claim, so both the `located_in` and the `is_active_in` cytoplasm rows are
  entailed. Neither is MODIFY: both are propagated and stop at cytoplasm by construction. Cytoplasm
  appears nowhere in `core_functions.locations`.
- **Cytosol (GO:0005829) ACCEPT**, and it is the location of all three core functions. Caveat
  recorded on the row: nothing in the cache says "cytosol" verbatim; the call rests on the HPA
  immunofluorescence behind GO_REF:0000052 plus the absence of any targeting sequence.
- **Golgi (GO:0005794) KEEP_AS_NON_CORE.** HPA reports Golgi apparatus and cytosol as *main*
  locations and nucleoplasm as additional, with IF reliability Approved (queried live from the HPA
  JSON for ENSG00000108771; not cited as a source because it is not a cached file). Per the
  organelle policy an HPA Golgi IDA is endogenous but pattern-based: a line for the root, never for
  a sub-compartment. Kept at the root, non-core, because LGP2 is soluble with no TM or signal
  feature, fits none of the four recognised non-resident Golgi pools, has no known Golgi partner,
  and no functional study places any activity there
  [source: file:human/DHX58/DHX58-deep-research-claude-code.md "GOA carries an immunofluorescence-based Golgi annotation. I found no functional study supporting a role there."]. No sub-compartment
  proposed.
- HPA's nucleoplasm call is not in GOA and no nuclear term was proposed.

## 8. Source defects raised

| Resource | Type | Confidence | What |
|---|---|---|---|
| UNIPROT | WRONG_TERM | PROBABLE | GO:0002753 IMP from PubMed:19211564 → GO:0039536 (the experiment is an inhibition assay) |
| UNIPROT | WRONG_EVIDENCE_CODE | SUSPECTED | IDA on human Q96C10 from PubMed:21525357, a mouse LGP2-transgenic study; CHECK, species of transgene not stated in the abstract |
| UNIPROT | WRONG_TERM | SUSPECTED | EC=3.6.4.13 asserted from two papers that measured ATP hydrolysis, not unwinding; CHECK |
| UNIPROT | WRONG_STATEMENT | PROBABLE | CC:FUNCTION [source: file:human/DHX58/DHX58-uniprot.txt "Shows a preference to 5'-triphosphorylated RNA"] contradicted by [source: PMID:19208642 "we tested RNA binding selectivity of LGP2 RD and found a strong preference for dsRNA over single-stranded RNA (ssRNA), while 5′-triphosphates had no significant effect on RNA binding."] (recorded on the UniProt file's `reference_review`) |
| INTERPRO | WRONG_TERM | PROBABLE | IPR006935 → GO:0003677 DNA binding is wrong for the RLR members of the signature; CHECK, scope rather than delete |

All five are queries or scope requests, not assertions that a curator got the gene wrong; none rests
on an unread Results section in a way that could overturn it.

## 9. Things I could not settle

- Whether LGP2 unwinds any duplex. Recorded as a BIOLOGY knowledge gap with a paired experiment.
- What sets the arm switch at endogenous concentrations. Recorded as the second BIOLOGY gap. Note
  that a third Lgp2-null strain disagrees with both others
  [source: PMID:22841161 "the RLR LGP2 was not essential for induction of innate immune defenses, but rather was required for controlling antigen-specific CD8(+) T cell survival and fitness during peripheral T cell-number expansion in response to virus infection"], which is also the only well-characterised
  LGP2 role with no GO row at all; it is left unannotated because the molecular basis is unknown and
  the evidence is mouse.
- Whether a GO molecular function term should exist for nucleating a partner receptor's filament on
  a shared nucleic-acid ligand. Raised as `proposed_new_terms` and used as the third core function's
  `proposed_molecular_function`, since GO:0038187 does not fit a receptor that cannot signal.

## 10. Housekeeping

- `just validate human DHX58`: valid, 3 warnings (two are relayed `uv` deprecation notices; one is
  the deliberate GO:0002753 ACCEPT/MODIFY divergence, argued on both rows).
- `uv run python -m ai_gene_review.validation.quote_check genes/human/DHX58/DHX58-ai-review.yaml`:
  **181 quotes verified, 0 not found, 0 unchecked.** Note that `just validate-quotes` with no
  arguments does **not** scan `genes/*/*/*-ai-review.yaml`; the file must be named explicitly.
- `just backfill-record-sections genes/human/DHX58`: 24 `record_section` values added, 0 mismatched.
- PMIDs fetched this session (13): 20080593, 25127512, 19208642, 17020950, 16116171, 17475874,
  29351913, 22841161, 41558484, 40973847 — plus the three re-checked as already cached. Every PMID
  cited anywhere in the review, including in `reason` prose, has a file under `publications/`.
- Support pass: four quote-to-claim mismatches found and fixed after the rows were written, on the
  Golgi, cytosol, interactome-screen and DNA-binding rows; see each row's `reason`, which declares
  what its quotes do and do not establish.
