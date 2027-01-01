# Hmox1 (mouse, UniProt P14901) — review notes

Curation journal for `Hmox1-ai-review.yaml`. Status DRAFT. All 108 GOA rows reviewed, grouped into 59
distinct GO terms; every row carries its own review block, and all rows sharing a term share a verdict.

## What the gene is

Heme oxygenase 1, the inducible isozyme of the rate-limiting enzyme of heme catabolism: a 289-residue,
tail-anchored single-pass type IV membrane protein of the endoplasmic reticulum whose helical catalytic body
(1-266) faces the cytosol and whose C-terminal helix (267-289) anchors it and drives the oligomers its
stability and activity need [source: file:mouse/Hmox1/Hmox1-uniprot.txt "Single-pass type IV membrane protein"] [source: file:mouse/Hmox1/Hmox1-uniprot.txt "The transmembrane domain is necessary for its oligomerization."]. It cleaves the alpha-methene bridge of
heme b with three O2 and three pairs of electrons from NADPH-cytochrome P450 reductase, releasing carbon
monoxide and ferrous iron and leaving biliverdin IXalpha (EC 1.14.14.18, Rhea:21764). In macrophages it
performs the bulk of heme-iron recycling, acting on heme delivered to the cytosol by SLC48A1/HRG1
[source: PMID:31571584 "Our results establish a direct role for SLC48A1 in transporting heme from the phagolysosomal compartments to the cytosol for degradation by HMOX1."]; Hmox1-null mice are anaemic and hypoferremic while
loading hepatic and renal iron [source: PMID:9380735 "Hmox1-deficient adult mice developed an anemia associated with abnormally low serum iron levels, yet accumulated hepatic and renal iron that contributed to macromolecular oxidative damage, tissue injury, and chronic inflammation"]. Because its three products are cytoprotective,
its strong stress induction (heme, cadmium, arsenite, phorbol ester, hypoxia, heat, cytokines, infection)
protects against oxidants, apoptosis and ferroptosis, restrains inflammatory cytokine output, modulates
autophagy, lowers blood pressure through CO and supports angiogenesis. A cleaved soluble form enters the
nucleus and activates oxidant-responsive transcription factors without catalysing anything [source: PMID:17430897 "HO-1 protein, whether it was enzymatically active or not, mediated activation of oxidant-responsive transcription factors, including activator protein-1."].

## Sources read

- `Hmox1-uniprot.txt` (P14901): both FUNCTION blocks, CATALYTIC ACTIVITY, SUBUNIT, SUBCELLULAR LOCATION,
  INDUCTION, DOMAIN, PTM, SIMILARITY, the CHAIN/TOPO_DOM/TRANSMEM features and the four heme b BINDING sites
  with the His25 axial ligand. The DE, EC, keyword and `DR GO` lines are not cited as support anywhere.
- `publications/PMID_*.md` for all 10 PMIDs cited by GOA rows plus 17 donor papers behind the ISO/ISS/IEA
  rows, restored from git for validation (`git cat-file -e HEAD:publications/PMID_<n>.md`, then `git show`,
  since the sparse checkout hides the directory). Full text is cached for three (9380735, 31571584, 32973183);
  the other 24 are abstract-only, which each `reference_review` states. Where a curator read a full text we
  could not, the row is deferred to rather than overruled.
- QuickGO REST for GO term ancestors and children, and for the complete annotation sets of human HMOX1
  (UniProtKB:P09601, 110 rows) and rat Hmox1 (UniProtKB:P06762, 92 rows), to see what each ISO/ISS/IEA row
  actually rests on.
- PubMed eutils (through the PubMed MCP) for the metadata and abstracts of rat and human donor papers that
  are not cached in `publications/`.

### QuickGO queries run

- `ontology/go/terms/<ids>/ancestors?relations=is_a,part_of` for the terms each `TOO_GENERAL` call depends on.
  Confirmed: GO:0042168 is an ancestor of both GO:0042167 and GO:0006788; GO:0008285 is an ancestor of
  GO:0048662 and GO:1904706; GO:0042802 is an ancestor of GO:0042803. Two results changed planned calls:
  - GO:0045766 is **not** under GO:0001525 (its ancestors are the regulation branch, GO:0045765 and
    GO:1904018), so the angiogenesis row became a lateral MODIFY rather than a refinement.
  - GO:0042167 and GO:0006788 are siblings under GO:0033015, neither an ancestor of the other, so both are
    accepted rather than one being called general.
- `ontology/go/terms/GO:0019899/children`: no child covers binding a flavoprotein redox partner (the children
  are kinase, phosphatase, protease, GTPase, polymerase binding and the like), which is why the enzyme-binding
  row is kept rather than MODIFYed.
- `annotation/search?geneProductId=UniProtKB:P09601` and `...=UniProtKB:P06762`, listing every human and rat
  row with its evidence code and PMID. Each propagated mouse row's reason names the donor evidence traced this
  way.

### PubMed searches

No keyword searching was needed: every mouse GOA row's PMID was already in `publications/` (checked with
`git cat-file -e`), and the donor PMIDs came from the QuickGO annotation listings above rather than from a
search. The PubMed MCP was used only to fetch metadata and abstracts for the uncached donor papers, by id.
No reference title read `TODO: Fetch title`, so no titles needed filling.

## Limits of this review

- **No provider deep research.** There is no `Hmox1-deep-research-*.md` and none was generated; everything
  here comes from the cached publications, the UniProt record, QuickGO and PubMed metadata.
- **No PANTHER tree.** `data.pantherdb.org` is blocked, so `just phylo mouse Hmox1` was not run and no
  `Hmox1-phylo.yaml` exists. No IBA row is overruled (all seven are ACCEPTed or kept as non-core), so no tree
  evidence was required; the node placements behind GO_REF:0000033 (PTN007456885, PTN002582051, PTN000076492)
  were not inspected. `just paint-losses` was likewise not run.
- **reactome.org and MGI are blocked.** No Reactome event is cited by this gene's GOA rows. MGI allele pages
  could not be read, so MGI:2388322 and MGI:2429784 are cited as the mutant identifiers the rows give rather
  than described.
- **Abstract-only cache for 24 of the 27 cited papers.** No row is UNDECIDED: in every case the cached
  abstract, the UniProt record or a traced donor row carried enough to judge the claim, and where it did not
  settle a doubt (the rows below) the verdict says so explicitly rather than being asserted.
- **Uncached donor papers are named by bare PubMed id in this file, not as `PMID:`**, to mark that they are
  not in the review's reference list: they have no `publications/` entry, so nothing is quoted from them and
  they support no claim; their abstracts were read only to see what each donor row rests on. They are: rat
  donors PubMed 12511545, 12215473, 15226268, 12225959, 11854317, 12044160, 17020887, 16319139, 12396617,
  19177228, 15734876, 20925964, 19885007, 19889059, 25780042, 24815159, 22093310, 22709785, 12593860,
  17234154, 12114196, 14970910, and the human donor PubMed 1575508. Only their PubMed metadata and abstracts
  were read.
- **One upstream oddity recorded here and not filed.** The human HMOX1 row set includes an IDA for GO:0004392
  keyed to PubMed 1575508, a paper on heme oxygenase-**2**. That is a row on the human entry, not on any mouse
  row under review, so no `source_defects` entry was made; the mouse heme oxygenase activity rows rest on
  independent evidence.

## Action summary

| Action | Rows | Terms |
|---|---|---|
| KEEP_AS_NON_CORE | 56 | 37 |
| ACCEPT | 36 | 9 |
| MARK_AS_OVER_ANNOTATED | 7 | 5 |
| TOO_GENERAL | 4 | 3 |
| REMOVE | 3 | 3 |
| MODIFY | 2 | 2 |

### The calls worth explaining

- **ACCEPT (9 terms).** The enzymatic core and where it happens: heme oxygenase activity, heme binding, heme
  oxidation, heme catabolic process, intracellular and organismal iron homeostasis, protein
  homodimerization activity, and the endoplasmic reticulum and its membrane. The ER row is accepted rather
  than refined or called general, per the organelle policy: the organelle term remains informative beside the
  membrane term, and each propagated row was traced to direct human ER evidence [source: PMID:22419571 "we determined that heme-oxygenase 1 is membrane-bound and faces the cytosol in non-activated macrophages in vivo"].
- **REMOVE (3 rows).** One is the bare `GO:0005515` protein binding IPI, removed under the sanctioned
  protein-binding policy; the partner is FLVCR2/MFSD7C (UniProtKB:Q91X85) and the interaction is not doubted
  [source: PMID:32973183 "In contrast, interaction between HMOX1 and MFSD7C was enhanced by heme treatment."]. The
  other two are wrong-reaction assertions reaching mouse by automated rat transfer: `GO:0004630` D-type
  glycerophospholipase activity (a hydrolase; the donor row is keyed to a Dahl-rat arteriole study,
  PubMed 12511545) and the obsolete `GO:0052869` arachidonate omega-hydroxylase activity (P450 chemistry; the
  donor row is keyed to a cardiac P450 induction study, PubMed 19889059, whose abstract measures no heme
  oxygenase). Both carry a `propagation_review` and a `CHECK` source defect to RGD.
- **MODIFY (2 rows).** Both are lateral corrections, not refinements. `GO:0001525` angiogenesis becomes
  `GO:0045766` positive regulation of angiogenesis: the enzyme is not part of the vessel-building machinery,
  and the donor evidence is dependence of angiogenesis on HO-1 expression [source: PMID:12239590 "Our results demonstrated for the first time, that prolactin-mediated angiogenesis and cell proliferation was dependent on HO-1 gene expression."]. `GO:0043065` positive regulation of apoptotic process becomes `GO:0043066`
  negative regulation: the MGI row's own paper reports the opposite sign [source: PMID:20705711 "In HO-1(-/-) PTC, however, we observed significantly higher levels of basal autophagy, impaired progression of autophagy, and increased apoptosis after cisplatin."], with a PROBABLE `CHECK` defect to MGI.
- **MARK_AS_OVER_ANNOTATED (7 rows, 5 terms).**
  - *An enzyme typed as a structural component.* `GO:0005198` structural molecule activity (IEA and ISO): the
    human IMP behind them is the oligomerisation paper, whose result is already expressed accurately on the
    homodimerization rows [source: PMID:19556236 "these data suggest that oligomerization, driven by TMS-TMS interactions, is crucial for the stabilization and function of HO-1 in the ER"].
  - *The wrong direction from one paper.* `GO:0048661` positive regulation of smooth muscle cell
    proliferation (IEA and ISO): the human IDA source reports growth inhibition only [source: PMID:17600318 "the HO-1 inhibitor, ZnPP-IX, partly reversed the growth-inhibitory effects of BMP4, and overexpression of HO-1 in PASMCs inhibited serum-stimulated [3H]-thymidine incorporation"], and the negative-direction rows from the
    same paper are kept.
  - *The wrong apoptotic pathway.* `GO:0008630` intrinsic apoptotic signaling pathway in response to DNA
    damage: the rat IDA (PubMed 11854317) describes CO-dependent germ-cell apoptosis with Fas ligand
    upregulation after cadmium, not a DNA-damage-triggered intrinsic pathway.
  - *Target mistaken for participant.* `GO:0035556` intracellular signal transduction: the rat IDA
    (PubMed 12225959) shows MAPK pathways driving ho-1 transcription, i.e. the gene as the signalling target.
  - *No GTPase anywhere.* `GO:0007264` small GTPase-mediated signal transduction, from the same mis-keyed-
    looking rat row set as the phospholipase removal above.
- **TOO_GENERAL (4 rows, 3 terms).** `GO:0042168` heme metabolic process, `GO:0042802` identical protein
  binding and `GO:0008285` negative regulation of cell population proliferation, each a confirmed strict
  ancestor of a term this review asserts elsewhere. None of these calls doubts its row's evidence.
- **KEEP_AS_NON_CORE (56 rows, 37 terms).** The stress responses (oxidative stress, peroxide, heat, hypoxia,
  nicotine, arsenite, cadmium, cisplatin, oestrogen, arachidonate, cytokines), the cytoprotective and
  anti-inflammatory regulation (five apoptosis terms, ferroptosis, mast-cell cytokine production and
  degranulation, inflammatory cytokine production, the two autophagy directions), the vascular terms
  (angiogenesis regulation, sprouting migration and endothelial proliferation, blood pressure, smooth muscle
  proliferation), the secondary locations (cytosol, nucleus, plasma membrane, caveola, perinuclear region),
  enzyme binding, erythrocyte homeostasis, liver regeneration and regulation of polymerase II transcription.
  All are consequences of the core chemistry or conditional pools of the protein rather than the function it
  evolved to perform.
- **Both autophagy directions kept.** `GO:0016239` and `GO:0016242` come from the same mouse IMP and the paper
  supports both: HO-1-null cells show more basal autophagy but impaired progression of the response
  [source: PMID:20705711 "These findings demonstrate that HO-1 inhibits autophagy"], which is why MGI made both rows
  with the cautious `acts_upstream_of_or_within` qualifier.

### Source defects filed (4)

| Row | Resource | Type | Change | Confidence |
|---|---|---|---|---|
| GO:0004630 D-type glycerophospholipase activity | RGD | WRONG_TERM | CHECK | SUSPECTED |
| GO:0052869 arachidonate omega-hydroxylase activity | RGD | WRONG_GENE_PRODUCT | CHECK | SUSPECTED |
| GO:0048661 positive regulation of smooth muscle cell proliferation | UNIPROT | WRONG_TERM | CHECK | SUSPECTED |
| GO:0043065 positive regulation of apoptotic process | MGI | WRONG_TERM | CHECK | PROBABLE |

All four are queries rather than confirmed errors: each rests on an abstract plus the protein's known
enzymology, not on a full text, and each names what should be checked rather than asserting the fix.

## Core functions

Four, all turning on the same reaction: heme catabolism (heme oxygenase activity, heme catabolic process and
heme oxidation, at the ER membrane), substrate recognition (heme binding), self-assembly in the ER membrane
(protein homodimerization activity, which the enzyme's stability and activity require), and heme-iron
recycling (heme oxygenase activity feeding intracellular and organismal iron homeostasis). No location names
cytosol or cytoplasm; the ER membrane is where the activity is shown to happen.

## Validation

`just validate mouse Hmox1` passes, and `just validate-quotes` reports 394 quotes verified with 0 not found,
0 missing sources and 0 unchecked. `just backfill-record-sections genes/mouse/Hmox1` reports nothing to fix,
so every UniProt quote's `record_section` matches the cited file.
