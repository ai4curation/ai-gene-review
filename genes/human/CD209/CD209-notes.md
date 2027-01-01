# CD209 (Q9NNX6) — curation notes

Journal for the GO annotation review of human CD209 (DC-SIGN, DC-SIGN1, CLEC4L). 63 seeded
GOA rows reviewed plus three proposed rows. Provenance is inline as
`[source: PMID:nnnn "verbatim text"]`; every quote in this file and in the review was checked
against the cached `publications/` entry, the cached `reactome/` entry or the named file in
this folder with the repository's own quote matcher
(`uv run python -m ai_gene_review.validation.quote_check`).

## 1. What the protein is

A 404-residue type II single-pass membrane C-type lectin. The cytoplasmic end is short and
carries the trafficking information
(`TOPO_DOM 1..37`) [source: file:human/CD209/CD209-uniprot.txt "Cytoplasmic"],
with three endocytosis motifs in it
[source: file:human/CD209/CD209-uniprot.txt "Endocytosis signal"];
a signal-anchor helix follows
(`TRANSMEM 38..58`) [source: file:human/CD209/CD209-uniprot.txt "Helical; Signal-anchor for type II membrane protein"],
and everything from 59 outward is extracellular
(`TOPO_DOM 59..404`) [source: file:human/CD209/CD209-uniprot.txt "Extracellular"],
including the single carbohydrate-recognition domain
(`DOMAIN 263..378`) [source: file:human/CD209/CD209-uniprot.txt "C-type lectin"].
Between the anchor and the domain sit seven approximate 23-residue repeats that oligomerise
the protein
[source: file:human/CD209/CD209-uniprot.txt "The tandem repeat domain, also called neck domain, mediates oligomerization."].

The specificity motif is read two independent ways. UniProt curates six calcium ligands
(347, 349, 351, 354, 365, 366), and the PANTHER 19.0 alignment reads positions 347-349 as a
substitution of the galactose-specific QPD triad of ASGR1
[source: file:human/CD209/CD209-phylo.yaml "in the PANTHER 19.0 family alignment CD209 has E347 at anchor UniProtKB:P07306 Q240 (substituted), P348 at P241 (retained) and N349 at D242 (substituted)."],
i.e. an EPN motif, which is the mannose-type signature. The cloning paper already had the
monosaccharide competition
[source: PMID:1518869 "gp120 binding is high affinity (kd, 1.3-1.6 nM) and inhibited by mannan, D-mannose, and L-fucose; once bound, gp120 is internalized rapidly."] —
note that **L-fucose inhibited in 1992**, three decades before the NMR work that put fucose
in the principal calcium site. The dual specificity is not a late addition.

Avidity is architectural, not affinity-based, and this is the single most useful fact for
reading the annotation set
[source: PMID:12609975 "While no E2 interaction with distant monomeric CRDs on biosensor chips could be detected, binding is observed if CRDs are closely seeded (Kd = 48 nm) and if the CRD is part of the oligomeric-soluble extracellular domain of DC-SIGN (Kd = 30 nm)."],
with a second tier of clustering on the cell
[source: PMID:14709546 "During development of human monocyte-derived DCs, DC-SIGN becomes organized in well-defined microdomains, with an average diameter of 200 nm."].

## 2. Defence versus exploitation versus attachment: the decision made per row

CD209 binds an extraordinary range of pathogens, and the temptation is to read that as host
defence. It is not what the evidence shows. The review sorted every pathogen-related row
into one of three buckets and said so in the row's own `reason`:

| Bucket | What the cited evidence shows | Rows | Action |
|---|---|---|---|
| **Attachment only** | the receptor binds the particle or its envelope glycoprotein; no infection outcome measured | `GO:0046790` ×2, `GO:0019062` ×2, the three spike protein-binding rows MODIFYed to glycan or virion terms | KEEP_AS_NON_CORE (or MODIFY for the bare-binding rows) |
| **Exploitation — entry** | expressing the receptor makes a cell infectable | `GO:0001618` ×3 (Lassa, JEV, ARBA), `GO:0046718`, `GO:1903902` | KEEP_AS_NON_CORE |
| **Exploitation — ferrying** | the particle is carried intact and handed to a permissive cell | `GO:0075733` ×2, `GO:0043657` | KEEP_AS_NON_CORE |
| **Not a step CD209 performs at all** | the named step belongs to the virus | `GO:0019079` viral genome replication | REMOVE |

The ferrying bucket is where the "opposite of defence" reading is sharpest
[source: PMID:34015061 "Using pseudovirus and cells derived from monocytes or T-lymphocytes, we demonstrate that while virus capture by the CLRs examined does not allow direct cell infection, DC/L-SIGN, among these receptors, promote virus transfer to permissive ACE2+ Vero E6 cells."],
and UniProt's own account of HIV-1 says the same thing
[source: file:human/CD209/CD209-uniprot.txt "Bound HIV-1 remains infectious over a prolonged period of time and it is proposed that bound HIV-1 is not degraded but protected in non-lysosomal acidic organelles within the DCs close to the cell membrane thus contributing to the HIV-1 infectious potential during transport by DCs from the periphery to lymphoid organs."].

**No defence-response term was proposed**, and that is a deliberate decision rather than an
omission. The best-documented bacterial ligand, mycobacterial ManLAM, has an outcome that
runs the other way: Reactome records it driving RAF1 and immunosuppressive cytokine output
[source: Reactome:R-HSA-5621606 "The interaction of ManLAM and CD209 leads to the activation of serine/threonine kinase RAF1 and increases the production of the immunosuppressive cytokine interleukin 6 (IL6), IL10 and IL12 in the presence of Toll like receptor stimulation (Geijtenbeek et al. 2003, Gringhuis et al. 2007 & 2009)."],
and the provider research reached the same conclusion
[source: file:human/CD209/CD209-deep-research-claude-code.md "Many viruses exploit the receptor for attachment. That is best viewed as pathogen subversion, not evolved function."].
A `suggested_questions` entry asks explicitly whether there is any pathogen for which
DC-SIGN engagement is protective; until there is, a `GO:0042742`-style term would assert the
opposite of what was measured.

The one host-side arm of the pathogen biology that *is* the host's is antigen uptake and
presentation, and that is accepted as core (`GO:0019882`, plus the MHC class II replacement
on the `GO:0042129` row).

Two reports disagree on whether SARS-CoV-2 enters through CD209 itself. Thépaut et al. say
no (quote above); Amraei et al. say yes
[source: PMID:34341769 "The results showed that both CD209L and CD209 were able to facilitate SARS-CoV-2 S-pseudotyped virus entry (Figure 3D)."].
Both are kept, both references are marked `DISPUTED`, and the virion-binding and
virus-receptor rows are written to say which rests on which. The likely resolution — receptor
density and cell background — is a `suggested_experiments` entry, not a verdict here.

## 3. The nine bare protein-binding rows

Every `GO:0005515` row was adjudicated under the protein-binding policy. Seven had an
evidence-backed informative term reachable from the cited paper; two did not.

| Reference | Partner | Action | Replacement | Why that term |
|---|---|---|---|---|
| PMID:12609975 | HCV E2 | MODIFY | `GO:0005537` D-mannose binding | binding mapped to high-mannose N-glycans and competed with mannan |
| PMID:16246332 | ITGAM (Mac-1), CEACAM1 | MODIFY | `GO:0004895` cell adhesion receptor activity | both contacts required for the cell-cell interaction |
| PMID:16282604 | CEACAM1 | MODIFY | `GO:0042806` fucose binding | Lewis x dependence plus the FUT9 requirement |
| PMID:25416956 | VAC14 | REMOVE | — | all-by-all Y2H, no functional follow-up |
| PMID:29892012 | VAC14 | REMOVE | — | same pair, mutation-scoring framework |
| PMID:32766577 | SARS-CoV-2 S | MODIFY | `GO:0005537` D-mannose binding | Endo H-sensitive, PNGase F-abolished = oligomannose |
| PMID:32915505 | SARS-CoV-2 S | MODIFY | `GO:0042806` fucose binding | NMR, both ends of the complex, residue-resolved |
| PMID:34015061 | SARS-CoV-2 S | MODIFY | `GO:0046790` virion binding | pseudovirions and authentic virus captured |
| PMID:34341769 | SARS-CoV-2 S | MODIFY | `GO:0001618` virus receptor activity | binding plus a pseudotype entry assay |

The two removals say in their own `reason` that removal does not dispute the interaction.
VAC14 is a scaffold of the PI(3,5)P2 regulatory complex, i.e. cytosolic and endosomal-membrane
facing, with no described relation to lectin recognition, adhesion or cargo delivery by this
receptor; CD209's only globular domain is extracellular while a two-hybrid interaction is
scored in the yeast nucleus. That topology point is stated as a caveat, not as the reason.

**`GO:0042806` fucose binding is new to this gene**, and it is the one genuinely novel MF the
review adds. It has ligand-side evidence
[source: PMID:16282604 "Here, we demonstrate that CEACAM1, the major carrier of Lex residues in human granulocytes, is specifically recognized by DC-SIGN via Lex residues mediating the internalization of CEACAM1 into immature DCs."]
and receptor-side evidence at residue resolution
[source: PMID:32915505 "The most affected residues belong to the calcium binding site, directly involved in interactions with the bound Fuc (N365, D366, N367, K368)."],
and Reactome states the dual specificity plainly
[source: Reactome:R-HSA-5621606 "CD209 (DC-SIGN) interacts with pathogens through either mannose or fucose containing glycans."].
Checked live: the term is current, with 11 human annotations including CLEC17A and SELP by
IDA and ASGR1, ASGR2 and CLEC10A by IBA — all lectins reading fucosylated glycans, so CD209
joins a populated and apt class.

## 4. Why all three glycan terms are kept

`GO:0005537` and `GO:0042806` are both descendants of `GO:0030246` (checked against QuickGO's
ancestor chart, which returns `GO:0030246` and `GO:0048029` for each), so the obvious move
would be to call carbohydrate binding `TOO_GENERAL`. The review does not, and the reason is
biological rather than procedural: the receptor's physiological ligands are multivalent
oligosaccharides, not free monosaccharides, and a single recognition domain binds them
undetectably (PMID:12609975, quoted in §1). Carbohydrate binding is therefore the only one of
the three that is literally true of what the tetramer engages, while the two monosaccharide
terms name what the structures and competition assays resolve. All three are core, each with
its own `core_functions` entry.

## 5. Which entity performs the step — the LSP1-KSR1-CNK-RAF1 problem

CD209 has no ITAM. Its cytoplasmic tail is 37 residues of endocytosis motifs. Everything
downstream of binding is a partner's work
[source: PMID:17462920 "We demonstrated that pathogens trigger DC-SIGN on human DCs to activate the serine and threonine kinase Raf-1, which subsequently leads to acetylation of the NF-kappaB subunit p65, but only after TLR-induced activation of NF-kappaB."]
[source: PMID:24867235 "Crosstalk between TLR and DC-SIGN signalling results in TLR-induced MK2-mediated phosphorylation of LSP1, associated with DC-SIGN, upon fucose binding."],
and crucially neither branch produces anything by itself: both need a TLR engaged at the same
time. The receptor modulates another receptor's output.

The split recorded in the review:

- **CD209's own (`enables`, `molecular_function`).** Glycan binding in all three terms,
  calcium ion binding, pattern recognition receptor activity (the definitional act of that
  term is *combining with* the PAMP, which the lectin domain does with no partner present),
  and cell adhesion receptor activity.
- **The partners'.** RAS activation, RAF1 phosphorylation and kinase activity, p65
  acetylation, MK2 phosphorylating LSP1, IKK-epsilon suppressing CYLD, Bcl3 translocation.
  These appear in **no slot** for CD209. In particular they are *not* recorded as
  `contributes_to_molecular_function`: that slot is for a complex-level activity a subunit
  partakes in, and CD209 is not a subunit of RAF1's kinase activity. It holds a scaffold
  beside it.
- **Consequences for actions.** `GO:0035556 intracellular signal transduction` is
  `MARK_AS_OVER_ANNOTATED` — true in direction, but it names a process whose every step
  another product executes, and at a generality that names none of them. The specific,
  defensible claim is proposed instead as `GO:0002752 cell surface pattern recognition
  receptor signaling pathway`, which names the initiating step and nothing more. **No
  cytokine-production, IL-10-regulation or NF-kappaB-regulation term is proposed**, although
  the evidence for the IL-10 output is real, because those steps are the partners'.

This follows the reading worked out for CLEC4E in this PR, including its conclusion that
putting a parent term in `contributes_to_molecular_function` while its child sits in
`molecular_function` is incoherent. `GO:0038187` *is_a* `GO:0038023`, so the same trap applies
here. The division of labour is therefore carried in prose and in row reasons, not in a pair
of ontology slots, and `suggested_questions` asks whether GO should have a term for the
DC-SIGN signalosome.

## 6. The four IBA rows and the tree

`just paint-losses human CD209` reports **no IRD or IKR on this lineage**. It also notes
`PTHR22803: Q9NNX6 is not a leaf of this tree; losses not checked` — UniProt cross-references
family PTHR22803 while the tree containing Q9NNX6, and from which all four IBA rows descend,
is PTHR22802. This is the same discrepancy the CLEC4E review hit for Q9ULY5. It could not be
settled from the files here, so no family id is asserted either way.

All four rows are ACCEPTed, and the tree was read before any verdict. They differ enormously
in how much the node itself carries:

- **`GO:0009897` external side of plasma membrane** — the strongest. CD209 is among its own
  seeds
  [source: file:human/CD209/CD209-phylo.yaml "CD209 is itself a seed: its own experimental annotation is among the evidence for the node. By the tree the other seeds are 1 ortholog across later duplications and 2 paralogs of CD209."].
  That is expected and is **not** circular; nothing in this review is marked
  `CIRCULAR_OR_REDUNDANT`.
- **`GO:0006955` immune response** — hangs from a near-root duplication node of a 655-leaf
  family whose biggest subfamily is chondroitin sulfate proteoglycan 2. CD209 is nevertheless
  inside the clade the seeds span
  [source: file:human/CD209/CD209-phylo.yaml "They sit in 2 of the 5 branches below the node, so the node is their common ancestor; 6 of them share CD209's own branch below it (PTN002736276). By the tree the seeds are 1 ortholog across later duplications and 8 paralogs of CD209."].
  Not `TOO_GENERAL`: checked live, nothing else this review asserts is a descendant of
  `GO:0006955` — antigen processing and presentation sits under immune system process, and
  `GO:0002752` under activation of immune response and positive regulation of innate immune
  response.
- **`GO:0038187` pattern recognition receptor activity** — seeded entirely by the Dectin-2
  cluster (CLEC4E, CLEC4D, CLEC6A and two mouse paralogues), with CD209 **outside** the seed
  clade
  [source: file:human/CD209/CD209-phylo.yaml "They all sit in one branch below the node: their common ancestor is PTN001866951, a duplication node after Theria before Eutheria, covering 53 leaves, 12 steps below the PAINT node; CD209 is outside that clade. By the tree the seeds are 5 paralogs of CD209."].
  Kept on CD209's own literature, with that stated in `reason` and recorded as
  `failure_modes: [WRONG_ORTHOLOG_OR_PARALOG]` and
  `source_status: SUPPORTS_SOURCE_BUT_NOT_TARGET`. The provider research reached the same
  reading
  [source: file:human/CD209/CD209-deep-research-claude-code.md "That term is still well supported, but by direct literature on CD209 more than by the tree."].
- **`GO:0005537` D-mannose binding** — **this is the mouse-SIGNR propagation the coordinator
  asked about.** All five seeds are the rodent *Cd209a-e* cluster (SIGNR1-4; MGI:2157942 =
  Cd209a/Q91ZX1, MGI:1916415 = Cd209b/Q8CJ91, MGI:2157945 = Cd209c/Q91ZW9, MGI:2157947 =
  Cd209d/Q91ZW8, MGI:2157948 = Cd209e/Q91ZW7, resolved against UniProt), and CD209 is outside
  the clade they span
  [source: file:human/CD209/CD209-phylo.yaml "They all sit in one branch below the node: their common ancestor is PTN001105118, a duplication node after Euarchontoglires before Murinae, covering 14 leaves, 2 steps below the PAINT node; CD209 is outside that clade. By the tree the seeds are 5 orthologs across later duplications of CD209."].
  The ligand-specificity hazard is real and documented
  [source: file:human/CD209/CD209-deep-research-claude-code.md "Among mouse homologues, only SIGNR3 was found to share binding to both high-mannose and fucose-terminated glycans, together with endocytosis"].
  **But the verdict goes the other way from the coordinator's prior**: the propagation is
  weakly grounded and the claim it makes is nonetheless true of the human protein, on the EPN
  motif, the calcium ligands, the mutagenesis series and three independent competition or
  glycosidase experiments. So no mouse-SIGNR-derived propagation was judged *wrong* for the
  human protein on this gene. The node is also shallow (6 steps, 1 duplication, path length
  0.138), so depth-tracked leakage risk is low here even though paralogue-cluster seeding is
  not.

Each IBA row carries a `propagation_review` with the PANTHER node as a named source entity
and a per-source comment, not a bare enum block.

## 7. The PMID:12421943 problem — three rows, three different answers

Ryan et al. characterises **DCAL-1/CLECL1**, on chromosome 12
[source: PMID:12421943 "The DCAL-1 locus is within a cluster of C-type lectin-like loci on human chromosome 12p12-13 just 3' to the CD69 locus."],
and uses CD209 as a negative control
[source: PMID:12421943 "In contrast, coincubation with soluble DC-specific ICAM-3-grabbing nonintegrin (CD209) fusion protein as a control had no effect on CD4(+) T cell proliferation or IL-4 and IFN-gamma secretion."].
Three CD209 IDA rows cite it. Because the cache is abstract-only, the project rule forbids a
confident wrong-gene claim, so all three defects are queries — but the rows get three
different actions, because the claims differ in how independently certain they are:

- **`GO:0005886` plasma membrane → ACCEPT.** Certain from topology and from eight other rows.
  Source defect: `WRONG_REFERENCE`, `CHECK`, `SUSPECTED`.
- **`GO:0042102` positive regulation of T cell proliferation → KEEP_AS_NON_CORE.** True of the
  gene from Geijtenbeek et al.
  [source: PMID:10721994 "Since antibodies against DC-SIGN inhibit DC-induced proliferation of resting T cells, our findings predict that DC-SIGN enables T cell receptor engagement by stabilization of the DC-T cell contact zone."],
  so the fix is a reference re-point, not a removal. Source defect: `WRONG_REFERENCE`,
  `REPOINT` to PMID:10721994, `PROBABLE`.
- **`GO:0097323` B cell adhesion → UNDECIDED.** Not independently certain, and B cells are
  DCAL-1's own story in the paper
  [source: PMID:12421943 "B cells also express high levels of DCAL-1 on their cell surface."].
  A `full_text_request` (`FIND_SUPPORT`) is attached with two claims to check. Source defect:
  `WRONG_GENE_PRODUCT`, `CHECK`, `SUSPECTED`, with DCAL-1/CLECL1 (UniProtKB:Q8IZS7, verified
  against UniProt — an earlier draft had the wrong accession) named **as a candidate only**.

This is the sharpest illustration in the review of why "which action" and "which source
defect" are separate questions.

## 8. Three proposed rows

- **`GO:0005509 calcium ion binding`** (IDA, PMID:32915505). Three independent kinds of
  evidence on the human protein: six curated Ca2+ ligand positions, the NMR amides that
  respond to ligand being the calcium-site residues, and mutagenesis at four of those
  positions each abolishing binding. Reactome states the two-ion architecture
  [source: Reactome:R-HSA-5621615 "CD209 binding to ICAM3 is calcium dependent, and CD209 CRD (carbohydrate recognition domain) binds two Ca2+ ions, one essential for tertiary structure and the other for coordinating ligand binding (Feinberg et al. 2001, Svajger et al. 2010)."].
  Term checked live: current, 4,939 human annotations; parents are metal ion binding and
  cation binding, so not redundant with anything kept.
- **`GO:0006898 receptor-mediated endocytosis`** (IMP, PMID:11859097). Participation: the
  commitment signals are in CD209's own tail
  [source: file:human/CD209/CD209-uniprot.txt "LL->AA: Loss of antigen internalization by endocytosis."].
  Comparator check with the positive control confirmed first (964 human annotations, so the
  query can return a positive):
  `https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO:0006898&geneProductId=UniProtKB:P22897,UniProtKB:Q9UJ71,UniProtKB:P07306,UniProtKB:Q9H2X3,UniProtKB:Q9NNX6&limit=100`
  returns ASGR1 (IDA PMID:29069408, TAS PMID:8439566) and MRC1 (IDA PMID:20035344, IBA
  GO_REF:0000033) and nothing for CD209 — same-role endocytic lectins carry it, so the
  absence is a gap.
- **`GO:0002752 cell surface pattern recognition receptor signaling pathway`** (IDA,
  PMID:17462920). See §5 for the participation argument. Comparator check (161 human
  annotations for the term, 15,837 across taxa):
  `https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO:0002221&geneProductId=UniProtKB:Q9ULY5,UniProtKB:Q9BXN2,UniProtKB:Q6EIG7,UniProtKB:Q8WXI8,UniProtKB:Q9H2X3,UniProtKB:P22897,UniProtKB:Q9UJ71,UniProtKB:Q9NNX6&limit=100`
  returns CLEC7A on `GO:0002752` (IDA PMID:19358895, IEA GO_REF:0000117) and CLEC4E on the
  parent `GO:0002221` (IMP PMID:24101491), and nothing for CD209.

Nothing else was proposed. In particular no IL-10, cytokine or NF-kappaB regulation term, and
no defence-response term (§2).

## 9. Localisation

Plasma membrane is kept at that granularity on all nine rows rather than refined to the
external side — it names a specific compartment, and GO's "which membrane?" problem belongs to
bare `GO:0016020`, which is accordingly the one MODIFY here, on this row's own evidence
[source: PMID:1518869 "A type II membrane orientation (N-terminal cytoplasmic) is predicted both by the cDNA sequence and by the reactivity of C-terminal peptide-specific antiserum with the surface of clone 11 transfected cells."].
`GO:0009986 cell surface` is `TOO_GENERAL` because `GO:0009897` is among its descendants
(checked live) and is asserted on two rows; the HDA experiment behind it is not disputed.

**Cytoplasm** (`GO:0005737`, NAS) is `TOO_GENERAL` under the project policy — never ACCEPT in
a eukaryote, never in `core_functions.locations`. It is not MODIFY because the row's own
evidence resolves no compartment, and endosome membrane, which GO places under cytoplasm, is
asserted on two rows with a qualifier that entails this row's.

**Endosome membrane** is kept as non-core and is not transit: the receptor is followed there
with its cargo
[source: PMID:11859097 "Detailed analysis using ratio fluorescence imaging and electron microscopy showed that DC-SIGN-ligand complexes are targeted to late endosomes/lysosomes."].
No ER row exists on this gene and none was added, which is the right outcome under the ER
policy for a secretory-pathway protein that only passes through.

**Extracellular region** rests on the Secreted keyword for isoforms 6-12, which is ECO:0000305
curator inference from the splicing out of the transmembrane exon rather than an observation
of soluble protein. Kept as non-core and recorded as a knowledge gap.

Two Reactome events (R-HSA-9922480, R-HSA-9922491) have cached summaries that do not name
CD209. The Reactome ContentService participant list was checked for both and each contains
`UniProt:Q9NNX6`, so neither row is mis-keyed; R-HSA-9918501 was checked the same way.

## 10. Tooling notes

- `just validate-quotes` with no arguments does **not** scan `*-ai-review.yaml` — its `genes/`
  globs cover predictions-review, regulatory-evidence and reference-findings only. The file
  was scanned explicitly:
  `uv run python -m ai_gene_review.validation.quote_check genes/human/CD209/CD209-ai-review.yaml`
  → **211 quotes, all verified, none baselined**.
- Every authored term was checked against QuickGO live, not the offline cache: `GO:0042806`,
  `GO:0005509`, `GO:0006898`, `GO:0002752`, `GO:0019886`, `GO:0042102`, `GO:0005886`,
  `GO:0005537`, `GO:0004895`, `GO:0001618`, `GO:0046790`, `GO:0030246`, `GO:0038187`,
  `GO:0009897`, `GO:0045121`. All current; none carries a `replacements` entry.
- `knowledge_gaps` takes `provenance`, not `supported_by`, for its quotes — a first draft used
  the wrong slot and failed schema validation.
- No `consistency_exception` was needed. The action combinations in this review that the rules
  table covers are all in its `OK` rows: `TOO_GENERAL` ancestor-of `ACCEPT` (cell surface over
  external side of plasma membrane) and `TOO_GENERAL` ancestor-of `KEEP_AS_NON_CORE`
  (cytoplasm over endosome membrane). `MODIFY`, `MARK_AS_OVER_ANNOTATED` and `UNDECIDED` are
  not in the table at all.
- PMIDs fetched for this review: 11859097, 11799126, 17462920, 24867235 (all four needed for
  the signalling and endocytosis arguments) and 20035344 (cited in prose as MRC1's comparator
  evidence).

## 11. Counts

| Action | Rows |
|---|---|
| ACCEPT | 28 |
| KEEP_AS_NON_CORE | 16 |
| MODIFY | 10 |
| REMOVE | 4 |
| NEW | 3 |
| TOO_GENERAL | 2 |
| MARK_AS_OVER_ANNOTATED | 2 |
| UNDECIDED | 1 |
| **Total** | **66** (63 seeded + 3 proposed) |

Source defects: 6 — three on the PMID:12421943 rows (`WRONG_REFERENCE`/CHECK on plasma
membrane, `WRONG_REFERENCE`/REPOINT on positive regulation of T cell proliferation,
`WRONG_GENE_PRODUCT`/CHECK on B cell adhesion), one `WRONG_REFERENCE`/CHECK on the
PMID:1518869 heterophilic-adhesion TAS, one `WRONG_TERM`/REPOINT on viral genome replication,
and one `WRONG_TERM`/DELETE_ROW on peptide antigen binding.

`just validate human CD209` → valid.
