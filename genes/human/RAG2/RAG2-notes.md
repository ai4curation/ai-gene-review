# RAG2 (V(D)J recombination-activating protein 2, P55895) — review notes

## Sources used

- `RAG2-goa.tsv` (QuickGO snapshot, 33 rows; **no experimental evidence code at
  all** — IBA 3, IEA 18, ISS 11, TAS 1).
- `RAG2-uniprot.txt` (P55895). Every FUNCTION / SUBUNIT / SUBCELLULAR LOCATION /
  DOMAIN statement in the entry carries `ECO:0000250` (By similarity); the only
  `ECO:0000269` tags on the entry are the three DISEASE lines
  (PubMed:18463379, PubMed:8810255, PubMed:9630231).
- `RAG2-deep-research-affinage.md` (Affinage, 33 PMIDs) — treated as leads only.
- Literature search this session: Europe PMC REST (`EXT_ID:`/`SRC:MED` core
  records, abstracts quoted below), Consensus semantic search, OLS4 for GO ids.
  All GO ids below were resolved against OLS (`go`) and are non-obsolete.

## Summary of core function

RAG2 is the non-catalytic but obligatory subunit of the lymphoid V(D)J
recombinase. With RAG1 it forms an (RAG1–RAG2)2 heterotetramer that binds
recombination signal sequences and introduces the paired double-strand breaks
that assemble Ig and TCR variable regions; RAG1 carries the active site, RAG2
supplies the chromatin-reading / licensing and complex-activating functions. The
C-terminal non-core region (acidic hinge + atypical PHD finger + zinc-binding
residues) reads H3K4me3, stabilises the post-cleavage complex and suppresses
transposition. Loss of function in humans causes T−B−NK+ SCID, Omenn syndrome
and milder combined immunodeficiency with granulomas.

**Verdict on the curation-gap question: this is a genuine curation gap, but a
narrow one.** Human-protein experimental evidence exists and is good enough for
`GO:0033151`, `GO:0097519`, `GO:0030183` and `GO:0033077`, but essentially the
whole *mechanistic* layer (PHD/H3K4me3 reading, DNA binding by RAG2, zinc
coordination, phosphoinositide binding, cell-cycle degradation, post-cleavage
complex, transposition suppression) was done on **mouse** protein. The ISS/IEA
rows are therefore mostly correct in substance; what is missing is the handful
of human IDA/IMP rows below.

## Human experimental evidence by GO aspect

### Molecular function

- No human experimental evidence was found for any MF term. The only
  human-protein biochemistry located is the cleavage assay in PMID:39560443,
  which assays the **complex**, not a RAG2-specific activity:
  `GO:0003677` DNA binding / `GO:0004520` DNA endonuclease activity would be
  `contributes_to`-style assertions on the complex rather than on RAG2
  [source: PMID:39560443 "We purified the first catalytically active recombinant human core RAG1-RAG2 complex and tested it in the presence of the co-factor human HMGB1 protein for the gel-based biochemical RAG DNA cleavage assay."].
  Curator note: RAG2 is not the catalytic subunit, so I would **not** add an
  endonuclease MF to RAG2 from this paper; it supports the complex (CC) instead.
- `GO:0140002` histone H3K4me3 reader activity — **human evidence absent**.
  Structures and binding assays are mouse (see non-human section). The human
  link is indirect: patient mutations fall in the reading surface
  [source: PMID:18033247 "a conserved tryptophan residue (W453) that constitutes a key structural component of the K4me3-binding surface and is essential for RAG2's recognition of H3K4me3 is mutated in patients with immunodeficiency syndromes."].
- `GO:0008270` zinc ion binding — no human experiment. A human SCID allele at a
  zinc-coordinating cysteine is reported, but the effect is **computational
  only**, so it is not IMP-grade evidence
  [source: PMID:37573280 "the replacement of cysteine with serine at the zinc-binding domain diminished the domain's affinity to zinc ion, resulting in the loss of the mutant protein's ability to bind to the recombination signal sequence (RSS)"].

### Biological process

- `GO:0033151` V(D)J recombination — **strongest human claim; IMP (and IDA for
  the WT arm).** 41 naturally occurring human RAG2 variants plus wild type were
  scored in a cellular recombination assay
  [source: PMID:29772310 "transduced with retroviruses encoding either wild-type or 41 naturally occurring RAG2 variants"],
  [source: PMID:29772310 "The RAG2 variants showed a wide range of recombination activity."].
  Independently, patient compound-heterozygous RAG2 alleles were measured
  directly: [source: PMID:18463379 "The mutations were associated with reduced function of RAG in vitro (3 to 30% of normal activity)."];
  and the original human disease paper
  [source: PMID:8810255 "This mutation resulted in a functional inability to form antigen receptors through genetic recombination and links a defect in one of the site-specific recombination systems to a human disease."].
  A further 182 clinically observed RAG missense alleles were functionally
  tested on a human RAG model
  [source: PMID:37854700 "We functionally tested 182 clinically observed RAG missense mutations."].
- `GO:0033151` — **IDA, human protein, human-specific mechanism.** Human RAG2 is
  required to solubilise human RAG1 and activate recombination, and the
  requirement is species-matched
  [source: PMID:34644584 "the human RAG1 aggregates in the nucleus in the absence of RAG2, exhibiting an extremely low V(D)J recombination activity"],
  [source: PMID:34644584 "RAG2 from mouse and zebrafish could not disrupt the aggregation of human RAG1 as efficiently as human RAG2 did, indicating a species-specific regulatory mechanism for RAG1 by RAG2."].
  This paper is also the best human `GO:0005515`-type interaction evidence
  (RAG1 binding with a functional readout) — IPI.
- `GO:0033077` T cell differentiation in thymus — **IMP (human cells).** Repair
  of the endogenous *RAG2* locus in patient-derived cells restores human T-cell
  development: [source: PMID:38096800 "V(D)J-recombinase activity was restored after gene correction of RAG2-SCID-derived HSPCs, resulting in the development of T-cell receptor (TCR) αβ and γδ CD3+ cells and single-positive CD4+ and CD8+ lymphocytes."];
  and in an artificial thymic organoid
  [source: PMID:33650026 "gene editing rescues the progressive T cell differentiation potential of RAG2-deficient cells to normal levels, with generation of a diversified T cell repertoire"].
- `GO:0030183` B cell differentiation — **IMP (human cells).**
  [source: PMID:38096800 "We confirmed the in vivo rescue of B-cell development with normal immunoglobulin M surface expression and a significant decrease in CD56bright natural killer cells."]
  Participation standard (CLAUDE.md): RAG2 itself performs a step of these
  processes (it is part of the nuclease that cuts the receptor loci), so
  `involved_in` is appropriate and these are not mere necessity annotations.

### Cellular component

- `GO:0097519` DNA recombinase complex — **part_of, IDA on human protein.** The
  human core RAG1–RAG2 complex has been purified and shown to be catalytically
  active [source: PMID:39560443 "We purified the first catalytically active recombinant human core RAG1-RAG2 complex"].
- `GO:0005634` nucleus — no dedicated human localisation paper found. Nuclear
  behaviour of human RAG1/RAG2 is shown incidentally in PMID:34644584 (human
  RAG1 aggregates "in the nucleus" and is dispersed by human RAG2) and a human
  RAG2 proximity-labelling interactome exists
  [source: PMID:41601259 "we use TurboID-mediated proximity labelling to map the human RAG interactome"],
  [source: PMID:41601259 "we identify 88 RAG1- and 146 RAG2-associated proteins, with only 23 shared proteins, indicating distinct sets of proximal proteins"].
  The TurboID list has no functional readout and should not be mined for GO
  interaction rows.

## Non-human evidence behind the ISS / IEA(Ensembl) rows

The ISS rows all project from mouse Rag2 (UniProtKB:P21784); rows 9 and 15
project from rat (UniProtKB:G3V6K7).

- `GO:0140002`, `GO:0003682` — mouse PHD structure and genome-wide binding:
  [source: PMID:18033247 "The high-resolution crystal structure of the mouse RAG2 PHD finger bound to H3K4me3 reveals the molecular basis of H3K4me3-recognition by RAG2."];
  [source: PMID:18025461 "We report here crystal structures of RAG2-PHD alone and complexed with five modified H3 peptides."];
  [source: PMID:20398922 "RAG2 binds at thousands of sites in the genome containing histone 3 trimethylated at lysine 4."]
- Complex architecture (`GO:0097519`): mouse structures —
  [source: PMID:25707801 "Here we report the crystal structure of the mouse RAG1-RAG2 complex at 3.2 Å resolution."];
  [source: PMID:26548953 "We report cryo-electron microscopy structures of synaptic RAG complexes at up to 3.4 Å resolution, which reveal a closed conformation with base flipping and base-specific recognition of RSSs."]
- RAG2's own DNA-binding contribution (bears on row 2/4), mouse protein:
  [source: PMID:11684024 "Five of these were deficient in binding of the RAG1-RAG2 complex to its cognate DNA target sequence while interacting normally with RAG1."]
- Zinc finger requirement, mouse knock-in:
  [source: PMID:26692406 "Knock-in mice carrying a zinc finger mutation (C478Y) exhibit decreased V(D)J recombination efficiency and serious impairment in T/B-cell development due to RAG2 instability."]
- Phosphoinositide binding: the only primary source traced is the NMR/PHD paper,
  and even there the lipid claim is a statement about the domain surface, not a
  quantified binding assay in the abstract
  [source: PMID:15964836 "residues adjacent to an alpha-helix on the surface of the domain that participates in binding to the signaling molecules, phosphoinositides"].
- Genome-stability / post-cleavage-complex role of the C terminus (mouse):
  [source: PMID:21368836 "Here we show that the RAG2 carboxy (C) terminus, although dispensable for recombination, is critical for maintaining genomic stability."]
- Cell-cycle restriction (mouse/immature B line):
  [source: PMID:8146183 "In an immature B-cell line and in normal thymocytes, RAG-2 protein accumulates preferentially in the G0/G1 phases of the cell cycle and declines by at least 20-fold before cells enter S phase."]

## Per-row quick verdicts (all 33 rows of `RAG2-goa.tsv`, in file order)

| # | term | ev | action | reason |
|---|------|----|--------|--------|
| 1 | GO:0033151 V(D)J recombination | IBA | ACCEPT | Core; now also supported by human IMP/IDA (29772310, 18463379, 34644584). |
| 2 | GO:0043565 sequence-specific DNA binding | IBA | MODIFY | Sequence specificity resides in RAG1's nonamer-binding domain; RAG2 contributes general DNA contacts — demote to `GO:0003677`. |
| 3 | GO:0097519 DNA recombinase complex | IBA | ACCEPT | Human purified core RAG1–RAG2 complex is catalytically active (39560443). |
| 4 | GO:0003677 DNA binding | IEA | ACCEPT | Supporting, not core; mouse mutagenesis shows direct RAG2 contribution (11684024). |
| 5 | GO:0005634 nucleus | IEA | ACCEPT | Uncontroversial; human nuclear behaviour seen in 34644584. |
| 6 | GO:0005654 nucleoplasm | IEA | KEEP_AS_NON_CORE | Redundant with nucleus; ARBA-derived, no human assay. |
| 7 | GO:0006310 DNA recombination | IEA | KEEP_AS_NON_CORE | Parent of the specific V(D)J term. |
| 8 | GO:0006325 chromatin organization | IEA | MARK_AS_OVER_ANNOTATED | Derived automatically from the H3K4me3-reader MF; reading a mark is not organising chromatin, and RAG2 is not reported to remodel it. |
| 9 | GO:0002313 mature B cell differentiation involved in immune response | IEA | MARK_AS_OVER_ANNOTATED | Rat projection; RAG2 acts in precursor V(D)J assembly, not antigen-driven mature-B differentiation (CSR/GC stage). |
| 10 | GO:0002331 pre-B cell allelic exclusion | IEA | KEEP_AS_NON_CORE | Real (mouse) but a downstream consequence of RAG-induced breaks; secondary. |
| 11 | GO:0003682 chromatin binding | IEA | ACCEPT | Mouse ChIP shows thousands of H3K4me3 sites (20398922); non-core but genuine. |
| 12 | GO:0005546 PtdIns(4,5)P2 binding | IEA | UNDECIDED | Rests on one PHD-surface statement (15964836); species and assay not established from abstracts; needs full text. |
| 13 | GO:0005547 PtdIns(3,4,5)P3 binding | IEA | UNDECIDED | Same as row 12. |
| 14 | GO:0008270 zinc ion binding | IEA | ACCEPT | Atypical PHD zinc coordination; mouse C478Y knock-in (26692406) and UniProt BINDING sites. |
| 15 | GO:0033085 negative regulation of T cell differentiation in thymus | IEA | MARK_AS_OVER_ANNOTATED | Rat projection with the wrong sign — RAG2 enables thymic T-cell differentiation (38096800, 33650026). |
| 16 | GO:0033151 V(D)J recombination | IEA | ACCEPT | Duplicate of row 1. |
| 17 | GO:0035091 phosphatidylinositol binding | IEA | UNDECIDED | Parent lipid term; the defensible level if any lipid row is retained. |
| 18 | GO:0043325 PtdIns(3,4)P2 binding | IEA | UNDECIDED | Same as row 12. |
| 19 | GO:0080025 PtdIns(3,5)P2 binding | IEA | UNDECIDED | Same as row 12. |
| 20 | GO:0140002 histone H3K4me3 reader activity | IEA | ACCEPT | Well established in mouse (18033247, 18025461); human patient alleles hit the reading surface. |
| 21 | GO:0140002 histone H3K4me3 reader activity | ISS | ACCEPT | Duplicate of row 20. |
| 22 | GO:0005654 nucleoplasm | TAS | KEEP_AS_NON_CORE | Reactome pathway assertion, no primary human localisation experiment. |
| 23 | GO:0002331 pre-B cell allelic exclusion | ISS | KEEP_AS_NON_CORE | As row 10. |
| 24 | GO:0003682 chromatin binding | ISS | ACCEPT | As row 11. |
| 25 | GO:0005546 PtdIns(4,5)P2 binding | ISS | UNDECIDED | As row 12. |
| 26 | GO:0005547 PtdIns(3,4,5)P3 binding | ISS | UNDECIDED | As row 12. |
| 27 | GO:0008270 zinc ion binding | ISS | ACCEPT | As row 14. |
| 28 | GO:0030183 B cell differentiation | ISS | ACCEPT | Human IMP now available (38096800) — upgradeable. |
| 29 | GO:0033077 T cell differentiation in thymus | ISS | ACCEPT | Human IMP now available (38096800, 33650026) — upgradeable. |
| 30 | GO:0033151 V(D)J recombination | ISS | ACCEPT | As row 1. |
| 31 | GO:0035091 phosphatidylinositol binding | ISS | UNDECIDED | As row 17. |
| 32 | GO:0043325 PtdIns(3,4)P2 binding | ISS | UNDECIDED | As row 12. |
| 33 | GO:0080025 PtdIns(3,5)P2 binding | ISS | UNDECIDED | As row 12. |

Nothing here warrants REMOVE: the questionable rows are either redundant,
mis-signed projections, or unverified-but-plausible lipid rows.

## Affinage check

Checked out (PMID verified, abstract matches the stated finding):
PMID:2360047 (RAG1+RAG2 synergy, ≥1000-fold), 8146183 (Thr-490 CDK
phosphorylation, G0/G1 accumulation, ≥20-fold decline), 9019407 (stable
RAG1–RAG2–DNA cleavage complex, cation-dependent nicking/hairpinning),
11684024 (five basic RAG2 residues deficient in DNA binding, normal RAG1
interaction), 15964836 (noncanonical PHD by NMR; disease mutations in the PHD),
18033247 (PHD–H3K4me3 structure; W453 mutated in patients), 18025461 (H3K4me3 +
H3R2me2 dual recognition; Tyr substitution; five residues mutated in SCID),
20398922 (RAG2 at thousands of H3K4me3 sites, RAG1 restricted to RSSs),
21368836 (core-Rag2 genomic instability, Rag2c/c p53−/− thymic lymphomas),
25707801 (3.2 Å Y-shaped heterotetramer, RAG2 at the arm tips),
26548953 (3.4 Å synaptic cryo-EM, base flipping, 12/23 asymmetry).

Problems:

1. **No species labelling anywhere.** Affinage's narrative reads as a RAG2
   (human) mechanism, but the structures (25707801, 26548953), the PHD work
   (18033247, 18025461), the in vivo genome-stability and C-terminus work
   (21368836, 12531919, 26833222) and the cell-cycle work (8146183, 8986717)
   are mouse or murine-protein in vitro. For a review whose question is
   "is there human experimental evidence?", this is the one thing the report
   needed to say and does not.
2. **PMID:2360047 is presented as foundational RAG2 biology without noting it is
   the murine cDNA**; the abstract itself makes no species statement
   ("RAG-2 is conserved between species that carry out V(D)J recombination"),
   so it cannot carry a human annotation.
3. **Misses every human-protein paper.** None of PMID:39560443 (first
   catalytically active purified *human* core RAG1–RAG2), PMID:34644584 (human
   RAG2 disaggregates human RAG1; species-specific), PMID:29772310 (41 human
   RAG2 variants assayed), PMID:38096800 / PMID:33650026 (gene correction in
   human RAG2-SCID cells), PMID:18463379, PMID:8810255, PMID:9630231 or
   PMID:41601259 appears in its citation list — including the three papers
   UniProt itself uses for the human DISEASE lines.
4. "Mutations clustered in the PHD finger underlie human immunodeficiencies
   including SCID [PMID:15964836, PMID:18033247, PMID:18025461]" is right about
   the clustering, but the supporting experiments on those alleles were done on
   **mouse** Rag2 (PMID:20234091), which the report does not cite.
5. Its localization grounding lists `GO:0005829 cytosol` for RAG2. Cytoplasmic
   RAG2 is only the regulated-export/degradation intermediate (mouse;
   PMID:12205088, PMID:25625798); as a steady-state CC claim for human RAG2 it
   is unsupported and should not be imported.

## Open questions

- Full text of PMID:15964836 (and any companion) is needed to settle the five
  phosphoinositide rows: which lipids, which species' protein, and whether the
  assay was anything more than a lipid-blot of the isolated PHD.
- PMID:39560443 could support a human `contributes_to` MF on the complex; GO
  practice for the non-catalytic subunit of a nuclease should be checked against
  how mouse Rag2 is handled before adding anything.
- Does the human RAG2 TurboID dataset (PMID:41601259) contain a partner worth a
  focused IPI row, or is it a screen only? Needs full text.
- Rows 9 and 15 are rat Ensembl-Compara projections with no traced rat
  experiment; if the review removes them, the rat source should be identified
  first.

## Review addendum (automated review pass, 2026-12-12)

Deviations from the verdicts proposed earlier in these notes, and why:

- **No NEW rows for GO:0033151, GO:0033077 or GO:0030183.** The validator rejects
  `action: NEW` for any term already present in GOA ("Use a non-NEW review action for
  annotations already present in GOA"), and all three are present as IEA/ISS/IBA rows. The
  human experimental evidence intended for those NEW rows (PMID:29772310 for V(D)J
  recombination, PMID:38096800 for thymic T cell and B cell differentiation) is instead
  recorded in the `reason` and `supported_by` of the corresponding existing rows, which were
  accepted. A curator who wants the evidence codes upgraded from IEA/ISS to IMP will have to
  do that at the GOA source rather than through this file.
- **GO:0043565 sequence-specific DNA binding → MODIFY, not REMOVE.** Proposed replacement is
  GO:0003677 DNA binding. RAG2 has no sequence-specific DNA contact of its own; the heptamer
  and nonamer are read by RAG1. The IBA row is kept and refined rather than removed, per the
  repo rule on IBA rows, with a `propagation_review` recording that the PANTHER tree extract
  could not be generated in this environment.
- **GO:0097519 DNA recombinase complex → ACCEPT with a source defect.** *(Superseded — see
  "Independent review fixes" below: the row is now MODIFY with an NTR replacement.)* The
  annotation is right in spirit (RAG2 is part of the RAG heterotetramer), but the term's own
  definition describes a RecA/RAD51-type strand-exchange filament, which the RAG complex is
  not. Recorded as a GOC `WRONG_TERM` defect on the term's `definition` slot with
  `requested_change: CHECK`, confidence SUSPECTED, and a `proposed_new_terms` entry for a
  V(D)J recombination activating complex under GO:0032993.
- **Ten phosphoinositide rows → UNDECIDED, not ACCEPT.** The binding is real but every piece
  of evidence traced here is murine or By-similarity; UniProt's DOMAIN text is ECO:0000250
  throughout. One OPEN `full_text_request` is attached to the GO:0035091 IEA row asking which
  species' protein and which assay PMID:15964836 used.
- **Remaining validation warnings:** one environment artifact (a deprecated `UV_NATIVE_TLS`
  variable in the reference-validation subprocess), and "No annotations reference available
  deep research files". *(The second was cleared in the independent-review pass below, by
  citing the record's murine structural summary on the one row that relies on it.)*

## Independent review fixes

An independent reviewer read the first pass; the points raised and what was changed:

- **GO:0097519 DNA recombinase complex: ACCEPT → MODIFY.** ACCEPTing the row while arguing in
  the same `reason` that the term's definition (a RecA/RAD51-type strand-exchange filament)
  does not describe the RAG heterotetramer put the action at odds with the reason. The row is
  now `MODIFY` with `proposed_replacement_terms: [{id: NTR, label: V(D)J recombination
  activating complex}]`, which is how the schema names a term that does not exist yet (the
  label must begin with the `proposed_name` of the `proposed_new_terms` entry, and the
  validator checks that). The replacement is a lateral definitional correction, not a
  refinement to a descendant. `core_functions[0].in_complex` no longer names GO:0097519;
  the complex is described in prose in that core function's `description` until the proposed
  term exists, since `core_functions` has no `proposed_in_complex` slot. The GOC
  `WRONG_TERM`/`definition` source defect is unchanged, and a `propagation_review` was added,
  which the IBA-MODIFY check requires.
- **GO:0170053 nuclease activator activity: IDA → IGI with RAG1 (UniProtKB:P15918), and the
  quotes replaced.** The "enhances RAG1 cleavage activity hundreds of fold" sentence is
  PMID:34644584's Introduction citing earlier (largely murine) work, not a result of that
  study, so it was dropped from `supported_by`. The row now quotes Results: the 293T-CJ
  reporter comparison with and without RAG2 ("In the absence of RAG2 ... the recombination
  level increased more than 1100 fold"), the authors' own conclusion that RAG2 stimulates RAG
  activity by overcoming RAG1 aggregation, and the interaction-interface mutant. Those
  readouts score RAG2's effect on RAG1 rather than a nuclease assay on RAG2, so IGI with RAG1
  is the fitting code. The row was not dropped: the activation is large, human, and
  mechanistically tied to RAG1 binding. PMID:39560443 is the one in vitro human cleavage assay
  available here, but it has no RAG1-only arm, so it is cited as context only.
- **`core_functions[0]`: `contributes_to_molecular_function` GO:0004520 removed.** Asserting
  both GO:0170053 and `contributes_to` DNA endonuclease activity mixes two incompatible models
  of a non-catalytic subunit, and no annotation row backed the second. The activator model was
  kept, because it is the one this review's evidence measures, and the choice is now stated in
  the core function's `description`.
- **GO:0005654 nucleoplasm: reasons corrected on both rows.** The claim that nucleoplasm is "no
  more informative than nucleus" was wrong — it is a more specific child. Both rows stay
  `KEEP_AS_NON_CORE`, now on the right ground: the ARBA row is a machine-learning refinement
  and the Reactome row is a traceable-author statement, and neither rests on an assay that
  resolves the nucleoplasm from chromatin, so neither should become the review's core location
  claim.
- **Deep-research warning cleared honestly.** The Affinage record's species-labelled summary of
  the murine RAG1-RAG2 crystal structure (the (RAG1-RAG2)2 heterotetramer architecture) is now
  cited on the GO:0097519 MODIFY row, where that architecture is exactly what makes the term's
  definition fail. Its `reference_review` was updated to say so; nothing else in the review
  rests on the record, and no claim about the human protein is taken from it.

Validation after the fixes: valid, with only the environment's deprecated `UV_NATIVE_TLS`
warning from the reference-validation subprocess. The deep-research warning is gone.
