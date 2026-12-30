# PLG (plasminogen / plasmin / angiostatin) — curation notes

Human PLG, UniProtKB:P00747. Reviewed for the RGD_PATHWAY_ONTOLOGY campaign as part
of the fibrinolysis batch (`modules/fibrinolysis.yaml`), alongside PLAT, PLAU,
SERPINE1 and SERPINF2.

## Deep research

`just deep-research human PLG --provider perplexity` fails: the provider is no longer
available ("Provider 'perplexity' not available. Available: asta, openscientist,
claude_code"). The asta provider succeeded and its output is committed verbatim as
`PLG-deep-research-asta.md`, but it is not usable research for this gene: the provider
states it performs "No synthesis or second-stage model call", and its retrieval matched
the research template's own prompt text rather than plasminogen. The file returns 20
citations to generic annotation-tooling papers (CRONOS, LIPID MAPS, PhosphoSitePlus,
a Plasmodium druggable-genome paper) and mentions "plasmin" seven times in 54 KB. It is
marked `relevance: NONE` in the review's `references` and was not used. The research
below was done by hand from the cached publications and the UniProt record.

## What the protein is

One gene, several functional entities, which is the first thing to get right because
GOA rows and papers attach to different ones:

- **Plasminogen** (chain 20..810) is the circulating zymogen.
- **Plasmin** (chain 97..810; heavy chain A 97..580 plus light chain B 581..810) is the
  active serine protease, released by cleavage of the activation peptide (20..96).
- **Angiostatin** (chain 79..466) is a kringle-containing fragment with an activity that
  opposes the parent molecule's: it is antiangiogenic.

Five kringle domains plus a peptidase S1 domain; catalytic triad His622, Asp665, Ser760
(`FT ACT_SITE ... /note="Charge relay system"`). Secreted
[UniProtKB:P00747 `CC SUBCELLULAR LOCATION: [Plasmin]: Secreted`].

## Core function

Plasmin degrades fibrin. UniProt's curated FUNCTION is explicit and experimentally
tagged: [source: file:human/PLG/PLG-uniprot.txt "Protease which primary function is to degrade fibrin, the main component of blood clots"], with `ECO:0000269` PubMed support. It also
cleaves other clot components (thrombospondin-1, von Willebrand factor) and degrades ECM
components "including collagen, fibronectin and laminin", and in vitro cleaves complement
zymogens C1, C4 and C5. EC 3.4.21.7, "Preferential cleavage: Lys-|-Xaa > Arg-|-Xaa,
higher selectivity than trypsin. Converts fibrin into soluble products."

The zymogen is converted to plasmin by PLAT and PLAU, and PLAT's action "is enhanced by
fibrin at the surface of blood clots" — the feature that localises fibrinolysis to the
clot and the reason PLAT and PLG are reviewed together in this batch.

On the project's participation test, PLG is unambiguously entitled to `GO:0042730`
fibrinolysis: it is not the substrate of the process the way angiotensinogen is of
angiotensin maturation, it is the protease that performs the cleavage. (Fibrin, the
substrate, also carries the term, as the project's CLAUDE.md notes, because it templates
its own lysis — the cofactor case. Both are correct for different reasons.)

## Regulatory rows that belong to PLG's binding partners

The clearest finding of this review, and a pattern rather than a one-off. Plasminogen is
bound by a long list of partners, and four GOA rows attribute to PLG a *regulatory* role
that the cited paper demonstrates for the partner. Plasminogen is the thing regulated,
not the regulator, so the direction is reversed or the gene is wrong.

1. **`GO:0051918` negative regulation of fibrinolysis, IDA, PMID:14726399, BHF-UCL.**
   The paper's subject is nicked beta2-glycoprotein I (APOH), which plasmin itself
   generates: [PMID:14726399 "Several inhibitors of extrinsic fibrinolysis are known, but
   a negative feedback regulator has not been yet documented. We demonstrate that nicked
   beta(2)-GPI binds to Glu-plasminogen with K(D) of 0.37 x 10(-6) M"], and [PMID:14726399
   "Nicked beta(2)-GPI also suppressed plasmin generation up to 70% in the presence of
   tissue plasminogen activator, plasminogen, and fibrin. Intact beta(2)-GPI lacks these
   properties."]. The entity that negatively regulates is nicked beta2-GPI; plasminogen
   is its ligand and the thing suppressed.
   **The identical row is already on the right gene**: QuickGO returns exactly one
   annotation for APOH + `GO:0051918`, `APOH GO:0051918 IDA PMID:14726399`. That makes
   this a confident wrong-gene claim under the project's first category — the same
   curation group made both rows from the same paper, and the copy on PLG puts the
   regulator's term on its target.

2. **`GO:0051919` positive regulation of fibrinolysis, IDA, PMID:6438154, BHF-UCL.**
   The row asserts the opposite of what the cited paper concludes. Thrombospondin-1 is the
   regulator and it *inhibits*: [PMID:6438154 "TSP, when incubated with Plg before addition
   to 125I-fibrin plates significantly inhibited the generation of plasmin activity by
   tissue plasminogen activator (TPA) in a manner that was calcium dependent."], acting as
   "a noncompetitive inhibitor", and the authors' conclusion is that TSP "could serve as a
   prothrombotic influence, leading to increased deposition of fibrin." THBS1 carries the
   correctly-signed row from this very paper: QuickGO returns `THBS1 GO:0051918 IDA
   PMID:6438154`. TSP1's antiplasmin activity is independently in this same GOA file
   (PMID:7679575, "Characterization of the antiplasmin activity of human thrombospondin-1").
   So the same paper produced a negative-regulation row on the regulator and a
   positive-regulation row on its target.

3. **`GO:0043536` positive regulation of blood vessel endothelial cell migration, IGI,
   PMID:21106936, CAFA**, `WITH UniProtKB:P62328` (TMSB4X). The sign is inverted. In this
   paper angiostatin is used as an *antagonist*: [PMID:21106936 "Blocking antibodies and
   antagonists (oligomycin, IC(50) ∼1.8 μM; piceatannol, IC(50) ∼1.05 μM; and angiostatin,
   IC(50) ∼2.9 μg/ml) of ATP synthase inhibited the Tβ4-induced increase in cell surface
   ATP levels, as measured by luciferase assay, and the Tβ4-induced increase in HUVEC
   migration, as measured by transwell migration assay."]. UniProt curates angiostatin as
   antiangiogenic: [source: file:human/PLG/PLG-uniprot.txt "Has an antiangiogenic activity and inhibits neovascularization"].
   How the error arose is visible in the annotation pattern, and the pattern is a lead
   rather than the proof. TMSB4X holds `GO:0043536` by IDA (correct: Tbeta4 induces
   migration) plus three reciprocal IGI rows naming its antagonists —
   `P00747-PRO_0000028057` (angiostatin, correctly identified down to the PRO chain),
   P06576 (ATP5F1B) and P25705 (ATP5F1A). All three partners received the *positive* term
   from this paper. For the ATP synthase subunits that is defensible, since they are the
   machinery the migration requires and blocking them blocks it. For angiostatin it is
   not: it is the exogenous inhibitor, not part of the machinery. The uniform treatment of
   a mixed list is how the sign error entered.

4. **`GO:0051919` positive regulation of fibrinolysis, IDA, PMID:26667841, AgBase.** The
   paper is about Mycoplasma pneumoniae surface-displayed glycolytic enzymes "and Their
   Interactions with Human Plasminogen", investigating "The presence of surface-displayed
   glycolytic enzymes and their interaction with human plasminogen as an important host
   factor". Whatever enhancement of activation occurs is performed by the bacterial
   surface; plasminogen is named in the paper's own words as "an important host factor",
   i.e. the recruited substrate. Weaker than the three above — no comparator row exists,
   because the bacterial proteins are not in human GOA, and surface-bound plasminogen
   genuinely is activated faster — so this is recorded as a query, not a correction.

The cross-checking method here is the project's comparator check, run the way CLAUDE.md
warns it must be: each query named the term id and the accession together, and each
returned a non-zero hit count, so a negative result would have been informative rather
than an artefact of a malformed query.

## Other rows worth a note

- **`GO:0007596` blood coagulation, IMP, PMID:1986355, HGNC-UCL.** Real human PLG
  genetics — "Two types of abnormal genes for plasminogen in families with a predisposition
  [to thrombosis]" — on the right gene, but the term names the opposite arm of haemostasis.
  A thrombotic predisposition caused by defective plasminogen is a failure to lyse fibrin,
  not a coagulation defect. Treated as a lateral `MODIFY` to `GO:0042730` fibrinolysis,
  which the review accepts on four independent IDA rows. No source defect filed: the row is
  old, is on the right gene, and "blood coagulation" is arguably being used as a haemostasis
  umbrella.
- **`GO:2000048`** is an obsolete class ("obsolete negative regulation of cell-cell adhesion
  mediated by cadherin") carried by a TAS row. GO has retired it, so there is no change GO
  can act on; marked over-annotated rather than requested for removal.
- **`GO:0051702` biological process involved in interaction with symbiont**, IDA, from a
  parasite surface alpha-enolase paper, is kept as non-core. Unlike the regulatory rows
  above, this term describes the interaction itself, which plasminogen genuinely takes part
  in: UniProt records that it "Binds to OspC on the surface of B.burgdorferi cells, possibly
  conferring an extracellular protease activity on the bacteria that allows it to traverse
  host tissue."
- **46 bare `GO:0005515` rows** are removed under the project's protein-binding policy, and
  **27 `GO:0019899` enzyme binding** IPI rows are kept as non-core: they name real partners
  but no molecular function follows from them.
- The `GO:0004175`/`GO:0008236`/`GO:0006508` rows are the genus terms of activities and
  processes this review asserts more precisely elsewhere (`GO:0004252` on ten rows,
  `GO:0042730` on five), so they are marked too general rather than wrong.

## Lesson for the batch

A regulatory GO term on an abundant plasma zymogen deserves the question "which entity
does the regulating?" before anything else. Plasminogen binds dozens of partners, every
one of those papers is indexed under plasminogen, and a curator annotating the interaction
can readily put the partner's regulatory role on the plasminogen entry. Three of the four
cases here were settled not by reading the papers more closely but by asking whether the
partner already carried the row — twice it did, once with the opposite sign.
