# OCA6 (YDR067C) — S. cerevisiae — curation notes

Reviewer journal. Provenance recorded inline as `[PMID:xxxx "verbatim supporting text"]` or `[source URL]`.
This is a DARK / understudied gene: the primary deliverable is an honest `knowledge_gaps` section
plus carefully-reasoned `description`/`core_functions` grounded in domain, orthology, and literature.
OCA6-specific evidence is carefully separated from evidence about other OCA-family members.

## Identity

- UniProt: Q12454 (OCA6_YEAST), 224 aa, MW ~26 kDa.
- Systematic name: YDR067C; SGD: S000002474; standard name OCA6 = "Oxidant-induced Cell-cycle Arrest protein 6".
- UniProt RecName: "Putative tyrosine-protein phosphatase OCA6"; EC=3.1.3.48 (marked *Putative*).
- PANTHER family PTHR31126 (TYROSINE-PROTEIN PHOSPHATASE); subfamily PTHR31126:SF14 (TYROSINE-PROTEIN PHOSPHATASE OCA6-RELATED).
- CDD: cd17663 = **PFA-DSP_Oca6** (Plant-and-Fungi Atypical Dual-Specificity Phosphatase, Oca6 clade).
- Pfam: PF03162 (Y_phosphatase2 / Siw14-like); InterPro IPR004861 (Siw14-like), IPR029021 (PTP-like fold),
  IPR020422 (TYR_PHOSPHATASE_DUAL). Gene3D 3.90.190.10 (PTP superfamily fold). SUPFAM SSF52799.

## Domain / catalytic-motif analysis (done INLINE from OCA6-uniprot.txt sequence)

Full sequence (224 aa):
```
MTLVTPLQFS TVQPNLYRGS YPREINLPFL RTLRLKYILS LTPEPLSTDP   (1-50)
LMVKFCEENN IKTIHIKCQS ERKADKTKPK IKRKKKTVPI EYDVVVRCVK   (51-100)
FLIDKGHYPC YMHCTNGELI ISLVVACMRK FSYWSTVSIL NEFLVYNSSI   (101-150)
NIHERNFIEN FNSEIEVDDL DIKDKVPWIT VRYIARTATE SKDELRVDDA   (151-200)
NASEKVARVS SVSNSLPKLK FHSM                               (201-224)
```

- UniProt annotates a single PTP DOMAIN (residues 8–170) and ACT_SITE at **Cys114** ("Phosphocysteine intermediate",
  ECO:0000255 PROSITE-ProRule PRU00160 — i.e. a rule/profile prediction, NOT experimental).
- The catalytic P-loop of PTP/DSP enzymes (and of the PFA-DSP family specifically) is the **CX5R** signature:
  the nucleophilic Cys, then five residues, then an invariant Arg that binds the substrate phosphate.
  [CDD PFA-DSP family: "C x x x x x R" active site, 7 residue positions — https://www.ncbi.nlm.nih.gov/Structure/cdd/cddsrv.cgi?uid=350351]
- **Inline finding: OCA6 has NO intact CX5R motif.** Region around the predicted catalytic Cys is
  `...HYP C(110) YMH C(114) TNGELI I(120) I(121) S...`. Taking Cys114 as the nucleophile, positions 115–120 are
  `T-N-G-E-L-I`; the P-loop +6 position (where the invariant catalytic Arg must sit) is **Ile120, not Arg**.
  A regex scan of the whole protein for `C.{5}R` (CX5R) and `HC.{5}R` returns **zero matches** anywhere.
  All Cys are at 56,68,98,110,114,127; all Arg at 18,23,31,34,72,83,97,129,155,182,186,196,208 — none form a CX5R.
- Interpretation: the invariant P-loop arginine of the CX5R catalytic loop appears **absent/substituted** in OCA6.
  This is the classic signature of a **pseudophosphatase** (fold retained, catalytic machinery degenerate).
  This is my own sequence-level analysis; it should be treated as strong but not laboratory-confirmed.

- Independent literature corroboration of a degenerate motif in OCA6:
  the 2026 fungal pseudophosphatome analysis reports that the Oca family is a CC1/DUSP-type
  fungal pseudophosphatase group, and specifically that Oca1, Oca2 and Oca6 have substitutions
  in the core catalytic motif.
  [PMID:42222812 "CC1-Oca family showed that the Oca1, Oca2 and Oca6 contain residue substitution
  at the core catalytic motif"]
- CAVEAT: active-site substitutions do not prove inactivity in every PFA-DSP-family enzyme.
  PMID:42222812 notes that fungal pseudophosphatase active-site mutations can produce
  "loss of activity, retained activity, or lineage-specific functional divergence". The
  Oca-family evidence nevertheless weighs against a positive phosphatase annotation for
  OCA6: Oca1, from the same Oca1/Oca2/Oca6 substitution group, was experimentally inactive
  in PMID:21409566; PMID:42222812 and the newer PP-InsP review PMID:42347707 both classify
  Oca proteins with active-site substitutions as predicted pseudophosphatases; and no paper
  in the cache directly measures OCA6 catalytic activity.
- MOD_RES: Thr2 phosphorylated (large-scale phosphoproteomics) [PMID:18407956]. Peripheral to function.

## What is KNOWN about OCA6 specifically (with attribution)

1. **Subcellular location = cytoplasm.** Genome-wide GFP-fusion localization.
   [PMID:14562095 — "Global analysis of protein localization in budding yeast"; abstract-only cache].
   GOA carries this as HDA (cytoplasm) plus a UniProt IEA (SubCell) duplicate.
2. **Deletion reduces Brome mosaic virus (BMV) RNA replication in yeast.** OCA6 is one of ~100 host genes from a
   genome-wide single-gene-deletion screen whose loss altered BMV replication.
   [PMID:14671320 — "Systematic, genome-wide identification of host genes affecting replication of a
   positive-strand RNA virus"; abstract-only]. This is a low-specificity, high-throughput hit; the abstract does
   NOT describe an OCA6-specific mechanism ("nearly 100 genes whose absence inhibited or stimulated BMV RNA
   replication"). UniProt promotes this to `-!- FUNCTION: Required for replication of Brome mosaic virus (BMV)`
   with ECO:0000269, but it is a screen-level phenotype, not a demonstrated biochemical role.
3. **OCA6 is a member of the fungal OCA family of PFA-DSP-related atypical DSPs.**
   [PMID:21409566 — "novel PFA-DSP-related proteins in fungi (Oca1, Oca2, Oca4 and Oca6 in Saccharomyces
   cerevisiae)"; "The closest yeast homolog for these proteins was the PFA-DSP from S. cerevisiae
   ScPFA-DSP1/Siw14/Oca3."].
4. **OCA6 participates in caffeine/rapamycin stress responses, genetically linked to the OCA family.**
   [PMID:21409566 — "Oca1, Oca2, Siw14/Oca3, Oca4, and Oca6 were involved in the yeast response to caffeine and
   rapamycin stresses"; "overexpression of Siw14/Oca3 suppressed the caffeine sensitivity of oca1, oca2, oca4,
   and oca6 deleted strains, indicating a genetic linkage and suggesting a functional relationship for these
   proteins."]. So OCA6-null caffeine sensitivity is rescued by the *active* paralog Siw14 — consistent with OCA6
   working in a shared pathway rather than providing unique catalysis.
5. **SGD phenotype survey (large-scale):** oca6Δ shows decreased oxidative-stress resistance, decreased chemical
   resistance, abnormal chemical-compound accumulation, decreased competitive fitness, vacuolar morphology
   abnormalities. [SGD locus S000002474, https://www.yeastgenome.org/locus/S000002474 — SGD summarizes
   "biological role is unknown"; molecular function ND].
6. **OCA "complex".** Transcriptional profiles of oca1/oca2/oca3(SIW14)/oca5/oca6 deletion strains are highly
   similar and there is evidence for physical interactions among OCA proteins — hence the "OCA complex" framing.
   [web summary of high-throughput yeast complex/chemical-stress mapping; PMID:22282571 (Hillenmeyer et al. /
   related large-scale complex mapping) — NOT directly quoted from cache; treat as supporting, not primary].

## What is NOT known about OCA6 (knowledge gaps)

- **Is OCA6 catalytically active?** No direct assay of OCA6 phosphatase activity exists in the cache. The 2011
  paper measured Siw14 (active) and Oca1 (inactive), NOT OCA6. Sequence analysis (no CX5R Arg) and the
  pseudophosphatase-scanner classification both point to *likely catalytically dead / pseudophosphatase*, but this
  is inferred, not measured.
- **What is its physiological substrate?** The active family prototype Siw14/Oca3 is a 5-InsP7 inositol
  pyrophosphate phosphatase (not a protein-tyrosine phosphatase). Whether OCA6 has any residual activity on
  inositol pyrophosphates, on a phosphoprotein, or acts purely as a non-catalytic scaffold/regulator within the
  OCA complex is unknown.
- **Its specific role in the OCA complex / oxidative-stress response.** The "OCA" (oxidant-induced cell-cycle
  arrest) name derives from OCA1/YNL099C [PMID:11408586, Alic et al. 2001: YNL099C required for G1 arrest on
  linoleic-acid-hydroperoxide]. OCA6 was named by family membership; there is no direct demonstration that OCA6
  itself mediates oxidant-induced cell-cycle arrest. Whether OCA6 is a catalytic subunit, a regulatory subunit,
  or functionally redundant within the complex is unresolved.
- **Mechanism of the BMV-replication phenotype.** Whether OCA6 acts directly on viral replication or indirectly
  (via stress signaling / membrane lipid / inositol-pyrophosphate homeostasis) is unknown.

## Attribution discipline: OCA6 vs other OCA members

- **Siw14/Oca3**: the biochemically characterized active PFA-DSP (5-InsP7 phosphatase). Do NOT transfer its
  measured catalytic activity to OCA6.
- **Oca1/YNL099C**: founding OCA gene (oxidant-induced G1 arrest); shown catalytically inactive in vitro.
- **Oca2 and Oca4**: other OCA-clade pseudophosphatases in S. cerevisiae; Oca4 has lost its catalytic motif.
  **Oca5/YHL021C** carries the same historical OCA name but is not part of the PFA-DSP/OCA phosphatase-fold
  family — the clade census is SIW14 plus four OCA-clade genes, i.e. Oca1, Oca2, Oca4 and Oca6
  [PMID:42347707 "cerevisiae has SIW14 and four genes from the OCA clade"]. None of their specific data
  should be attributed to OCA6.
- OCA6-specific direct evidence is limited to: cytoplasmic localization (HTP), BMV-screen phenotype,
  caffeine-sensitivity/genetic-linkage as an oca6Δ member of the family, SGD phenotype survey, and the Thr2
  phosphosite. Everything else is family-level or orthology-based inference.

## Annotation review plan (6 GOA annotations) — SUPERSEDED 2026-09-28, see below

> **Superseded.** This is the *pre-decision* plan, written before PMID:42222812 and PMID:42347707 were
> cached. Items 1 and 2 were overridden by the delivered review: `GO:0016791` and `GO:0004725` are both
> `REMOVE`, not `KEEP_AS_NON_CORE`/`MARK_AS_OVER_ANNOTATED`. Read the "2026-09-28 IBA/new-literature
> re-review" and "2026-10-01 current GOA and PAINT refresh" sections below for the decisions that stand,
> and treat the cached-PMID list at the end of the "Deep research" section as similarly pre-dating
> PMID:42347707 and PMID:38287338.

1. GO:0016791 phosphatase activity (IBA, GO_REF:0000033) — family/fold supports a phosphatase-like domain; but
   catalytic Arg is degenerate. Keep as a cautious non-core general MF (KEEP_AS_NON_CORE) — IBA reflects the fold,
   and "phosphatase activity" is general enough to be defensible for the family; flag catalytic uncertainty in
   reason. (Do not promote to a specific PTP activity.)
2. GO:0004725 protein tyrosine phosphatase activity (IEA, GO_REF:0000120 = UniProtKB-EC from the *Putative* EC
   3.1.3.48) — this is the over-annotation. It asserts a *specific* protein-tyrosine-phosphatase catalysis that
   (a) is contradicted by the degenerate CX5R motif, and (b) is biochemically wrong even for the active family
   member (Siw14 is an inositol-pyrophosphate phosphatase, not a PTP). MARK_AS_OVER_ANNOTATED (specific PTP
   activity not supported; likely pseudophosphatase).
3. GO:0005737 cytoplasm (IEA, GO_REF:0000044 SubCell) — ACCEPT (or non-core); supported.
4. GO:0005737 cytoplasm (HDA, PMID:14562095) — ACCEPT; direct HTP localization evidence, this is the core CC.
5. GO:0003674 molecular_function (ND, GO_REF:0000015) — ACCEPT as ND placeholder (SGD's honest "unknown").
6. GO:0008150 biological_process (ND, GO_REF:0000015) — ACCEPT as ND placeholder.

Core function: uncertain molecular function within a PTP-superfamily / PFA-DSP fold, acting in the cytoplasm as
a member of the OCA family implicated in caffeine/rapamycin and oxidative-stress responses; likely a
pseudophosphatase (degenerate CX5R). Location cytoplasm is the one high-confidence attribute.

## Deep research (infra failure — documented, not fabricated)

Automated deep research could not be produced for OCA6:
- `just deep-research-falcon yeast OCA6 --fallback perplexity-lite` was run TWICE (initial + one retry per policy).
  Both runs HUNG with no output and were killed (~20 min then an 8-min bounded retry; SIGTERM exit 143).
- The perplexity-lite fallback returned HTTP 401 `insufficient_quota` (Perplexity API out of quota).

Per repository policy I did NOT fabricate a `-deep-research-{provider}.md` file. All findings in this review are
grounded directly in: the cached UniProt record (Q12454), the GOA TSV, cached PMIDs
(14562095, 14671320, 21409566, 42222812, 18407956, 11408586), SGD (S000002474), CDD (cd17663 / PFA-DSP family),
PANTHER (PTHR31126 / SF14), and the reviewer's own inline CX5R catalytic-motif analysis of the UniProt sequence.
The review therefore does not depend on an automated deep-research file.

## 2026-09-28 IBA/new-literature re-review

- OCA6 has one current IBA: broad `GO:0016791 phosphatase activity` transferred from
  `PANTHER:PTN001258896`.
- The current PTHR31126 PAINT cache shows that `PTN001258896` is the IBD node for the broad
  phosphatase activity assertion across bacterial, plant, protozoan, and fungal family members.
- New 2026 paper PMID:42222812 is now cached with PMC full text. It independently supports the
  pseudophosphatase interpretation by placing Oca1/Oca2/Oca6 in the CC1-Oca pseudophosphatase
  group with core catalytic-motif substitutions.
- The September 2026 FEBS Letters review PMID:42347707 is also cached with PMC full text.
  It independently frames the S. cerevisiae OCA clade as PFA-DSP-related predicted
  pseudophosphatases, including Oca6, due to active-site substitutions.
- The IBA should therefore be treated as a pseudoenzyme propagation failure for OCA6, not as a
  weak-source or short-donor-list problem.

## 2026-10-01 current GOA and PAINT refresh

> **Partly superseded 2027-01-02.** The last bullet of this section understates PMID:38287338
> as a combination-only effect. See "2027-01-02 correction: the laccase phenotype is a validated
> single-deletion hit" at the end of this file for the reading that stands; the rest of this
> section is unchanged.

- Forced a current GOA/UniProt refresh. OCA6 still has the same six GOA rows:
  one `GO:0016791` phosphatase-activity IBA, one EC/RHEA-derived `GO:0004725`
  protein tyrosine phosphatase IEA, cytoplasm via UniProt SubCell and SGD HDA,
  and SGD ND root rows for molecular function and biological process.
- Re-fetched the current `PTHR31126` PAINT slice. The only OCA6 IBA still comes
  from the broad `PANTHER:PTN001258896` phosphatase-activity node, and the
  failure mode remains target-side motif degeneration across a likely OCA6
  pseudophosphatase branch, not a short donor list, weak-source problem, or
  circular propagation problem.
- Searched PubMed/web for newer `OCA6`, `Oca6`, and `YDR067C` papers through
  2026-10-01. PMID:38287338 was the only newer direct OCA6 primary paper found:
  it shows that `oca6` deletion can combine with `pmt1`, `pmt2`, or `ski3`
  deletions to increase engineered laccase secretion, but does not establish
  OCA6's molecular substrate or a native biological process.

## 2026-11-01 two loose ends from review: the UniProt-side IBA drop, and what the donors are

Both were flagged across four review rounds and are recorded here rather than left as reviewer prose.
Neither changes any annotation action; both point the same way as the delivered `GO:0016791` `REMOVE`.

- **UniProt itself stopped carrying the assertion being removed.** The 2026-10-01 refresh dropped
  `DR   GO; GO:0016791; F:phosphatase activity; IBA:GO_Central.` from the flat file. The pre-refresh
  record (commit `f6de3cf549`) had three `DR GO` lines — `GO:0005737` HDA:SGD, `GO:0016791` IBA:GO_Central,
  `GO:0004725` IEA:UniProtKB-EC; the current `OCA6-uniprot.txt:150-151` has only the first and third. The
  GOA TSV still carries the `GO:0016791` IBA row (GOA date 20260529), so the earlier note that OCA6
  "still has the same six GOA rows" is true *of GOA* but reads as "nothing moved". It moved on the
  UniProt side. This is an independent signal, not evidence we generated, and it does not by itself
  justify the `REMOVE` — the degenerate CX5R loop plus PMID:42222812/PMID:42347707 do that.

- **The IBD donor set contains nothing from OCA6's own clade.** `PTN001258896`'s `WITH/FROM`
  (`interpro/panther/PTHR31126/PTHR31126-paint.tsv:3`) is four Arabidopsis loci — `AT1G05000`,
  `AT2G32960`, `AT3G02800`, `AT5G16480` — plus `SGD:S000005043` and `UniProtKB:I6WXK4`, `Q4QBX1`,
  `Q6K461`, `Q9HXC7`. The four plant donors cannot be OCA-clade members, but the reason needs stating
  carefully: it is **not** that land plants lack OCA-clade orthologs outright. The sentence that would
  support that also refutes it, because bryophytes *are* land plants [PMID:42347707 "Land plants and
  green algae lack orthologs in the OCA clade, suggesting gene loss; however, the early diverging
  bryophytes have three genes in the OCA clade"]. The argument only needs the angiosperm case, and the
  same paragraph states it directly: *A. thaliana* is an angiosperm, and the genes land plants have
  expanded are the catalytically **active** ones [PMID:42347707 "Land plants have expanded the number of
  genes encoding catalytically active PFA‐DSP enzymes to 4 or 5 genes in Arabidopsis and rice"]. The four
  Arabidopsis donors therefore sit in the *active* PFA-DSP sister clade, which is where the measured
  phosphatase activity lives, while OCA6 sits in the clade whose members have "substitutions or
  deletions in the critical active site residues" [PMID:42347707 "The PFA‐DSP family has a sister clade,
  the OCA clade, that shares overall sequence conservation and the CC1 structural fold; however, these
  proteins have substitutions or deletions in the critical active site residues"]. That is the correct
  framing per `projects/IBA_REVIEW.md`: the objection is to the **node placement** — the IBD sits above
  the PFA-DSP/OCA split, so descent carries it into a clade that lost the activity — and not to a short
  donor list, a weak source, or circularity.

- **Three of the five non-plant donors do resolve in-repo, and they strengthen the argument.** An
  earlier revision of these notes said none of them was resolvable from the cached files. That was
  wrong: three are listed in the committed `interpro/panther/PTHR31126/PTHR31126-entries.csv`, and
  reading a committed classification file is a lookup, not the kind of invented placement the
  CLAUDE.md restraint rule warns against.

  | Donor | Entry name | Subfamily |
  |---|---|---|
  | `UniProtKB:I6WXK4` | Triple specificity protein phosphatase PtpB (*M. tuberculosis*) | `PTHR31126:SF1` |
  | `UniProtKB:Q6K461` | Inositol diphosphatase DSP1 (*O. sativa*) | `PTHR31126:SF69` |
  | `UniProtKB:Q9HXC7` | Dual specificity protein phosphatase TpbA (*P. aeruginosa*) | `PTHR31126:SF72` |

  `UniProtKB:Q4QBX1` and `SGD:S000005043` genuinely are not resolvable from the cached files, so the
  original caution was right for those two and they are still left unidentified. Every donor that *can*
  be resolved is an active, catalytically intact phosphatase from outside the OCA clade — two bacterial
  and one rice enzyme — which is precisely the node-placement point. For contrast, in the same committed
  file OCA6 is `PTHR31126:SF14` (TYROSINE-PROTEIN PHOSPHATASE OCA6-RELATED), its yeast OCA-clade
  paralogs occupy `SF8` (Oca1), `SF74` (Oca2) and `SF70` (Oca4), and the active family prototype
  Siw14 sits at `SF48`. A donor set spanning bacteria, plants and fungi with no OCA-clade member in it
  is a fold-level seed, not a seed for the activity OCA6 is being asked to inherit.

- **The PAINT row states the depth problem in its own taxon field.** In
  `interpro/panther/PTHR31126/PTHR31126-paint.tsv`, the `GO:0016791` IBD at `PTN001258896` (line 3)
  carries an **empty** `taxon:` value, where the sibling rows in the same file are scoped: the
  `GO:0005737` IBD at `PTN000779481` has `taxon:2759` (Eukaryota) and the `GO:0052840` IBD at
  `PTN001258901` has `taxon:4751` (Fungi). An unscoped node whose seeds span bacteria
  (PtpB, TpbA), plants and fungi is annotated at fold level across the PTP/DSP superfamily, far above
  the PFA-DSP/OCA split. The contrast with `PTN001258901` is instructive: there the narrower activity
  (inositol diphosphate tetrakisphosphate diphosphatase) is placed at a fungal node seeded by a single
  SGD donor — the same family, annotated at a depth the evidence actually supports.

## 2027-01-02 correction: the laccase phenotype is a validated single-deletion hit

The 2026-10-01 literature-search bullet above described PMID:38287338 as showing only that
`oca6` deletion "can combine with `pmt1`, `pmt2`, or `ski3` deletions to increase engineered
laccase secretion". That understates the paper, and the delivered review YAML already carries
the corrected reading; this entry records the correction in the journal as well.

- `oca6`Δ was recovered as a single-deletion hit in its own right. The screen assayed a library
  of single-gene deletion mutants — [source: PMID:38287338 "we screened a library of 4,790 single gene, non-essential deletion mutants for effects on recombinant laccase expression and secretion"] —
  and OCA6 was among the positive hits carried forward to liquid culture.
- The single deletion was validated by plasmid-borne complementation, which is the strongest
  part of the evidence and was missing from the earlier summary:
  [source: PMID:38287338 "expression of OCA1, OCA6, and SND3 fully abrogated the gain of laccase activity in the mutant strains back to the reference strain levels"].
- The double-deletion result is an additional, separate finding, and the SKI3 arm of it is
  qualified in the paper itself: [source: PMID:38287338 "Deletion of SKI3 also led to an increase of the average activity, albeit not always in a significant manner"].
  The PMT1/PMT2 combinations are the significant ones.

**What this does and does not change.** It does not change any annotation action. The readout is
recombinant laccase production in an engineered secretion strain, so it still identifies neither
an Oca6 substrate nor a native biological process, and the `GO:0008150`/ND row is still declined
on that ground rather than on the strength of the phenotype. What it does change is the weight of
the reference: PMID:38287338 `reference_review.relevance` is raised LOW → MEDIUM in the review
YAML, since this is the only primary paper with an OCA6-specific validated phenotype and the only
one making an OCA6-specific mechanistic claim (the complex-membership claim, held as `DISPUTED`
against PMID:42347707).

**Still open, outside this note.** `projects/IBA_REVIEW/rereview-2026-09-20/oca6-current-goa.yaml`
also carries the combination-only framing in its `literature_search.result`. That sidecar is the
campaign record rather than a journal, so it needs restating rather than a superseded marker; it
sits outside the gene folder and is left for the branch owner along with the `main` reconciliation.

## 2027-01-02 clade wording in the review YAML

`description` and `core_functions[0].description` previously listed Siw14/Oca3 inside the group
OCA6 belongs to. That blurs the distinction the `REMOVE` turns on, since Siw14/Oca3 is the
catalytically active PFA-DSP and the OCA clade is its degenerate sister clade
[source: PMID:42347707 "The PFA‐DSP family has a sister clade, the OCA clade, that shares overall sequence conservation and the CC1 structural fold; however, these proteins have substitutions or deletions in the critical active site residues"],
with the yeast census being [source: PMID:42347707 "S. cerevisiae has SIW14 and four genes from the OCA clade"].
Both now read "the fungal OCA clade (Oca1, Oca2, Oca4 and Oca6), the sister clade of the
catalytically active PFA-DSP clade typified in this yeast by Siw14/Oca3", matching what this file
already said at the clade-census bullet. The oxidative-stress clause in `core_functions[0]` also
gained its missing citation
[source: PMID:42347707 "Saccharomyces strains with mutations in the SIW14 and the OCA genes are necessary for the oxidative stress response"];
the PMID:21409566 quote beside it covers caffeine and rapamycin only.
