# Casp4 / caspase-11 (mouse, UniProt P70343) — review notes

Curation journal for `Casp4-ai-review.yaml`. Status DRAFT. All 98 GOA rows reviewed, covering 40
distinct GO terms; every row carries its own review block, and all rows sharing a term share a verdict.

## What the gene is

The mouse gene symbol is `Casp4` and UniProt names the protein caspase-4 after its human ortholog, but
the protein the literature calls **caspase-11** is this one, and the two names are used
interchangeably in the papers cited here. It is a 373-residue inflammatory cysteine protease of the
peptidase C14A family (EC 3.4.22.64) and the effector of the **non-canonical inflammasome**.

Unlike caspase-1, which a sensor complex recruits, caspase-11 is its own receptor. Its N-terminal CARD
binds the lipid A moiety of LPS that has reached the cytosol, with no upstream sensor and independently
of TLR4 [source: PMID:25119034 "Human caspase-4 and the mouse homologue caspase-11 (hereafter referred to as caspase-4/11) and also human caspase-5, directly bound to LPS and lipid A with high specificity and affinity."] [source: PMID:25119034 "LPS binding was mediated by the CARD domain of the caspase."]. Binding drives the zymogen
into large homo-oligomers — what GO calls the non-canonical inflammasome — and discriminates agonist
from non-agonist acylation: penta- and hexa-acylated lipid A activate, tetra-acylated lipid A does not
[source: PMID:24031018 "caspase-11 responds to penta- and hexa-acylated lipid A, whereas tetra-acylated lipid A is not detected"]. The partly active enzyme then cuts itself at Asp285; the resulting p10 form carries a
beta sheet that builds a hydrophobic exosite for the gasdermin-D C-terminal domain, so gasdermin-D is cut
after Asp276 largely independently of the consensus tetrapeptide [source: PMID:32109412 "The p10-form autoprocessed caspase-4/11 binds the GSDMD-C domain with a high affinity."]. Knock-in mice confirm both
steps are required [source: PMID:30135078 "These data clearly show that caspase-11 processing at Asp285 is functionally required for LPS-mediated GSDMD cleavage and pyroptosis."].

Mouse caspase-11 does **not** itself process pro-IL-1 beta and, unlike human caspase-4, does not cleave
pro-IL-18 [source: file:mouse/Casp4/Casp4-uniprot.txt "In contrast, it does not directly process IL1B"] [source: file:mouse/Casp4/Casp4-uniprot.txt "In contrast to its human ortholog, does not cleave IL18"]. Cytokine output is indirect: gasdermin-D pores
and the potassium efflux through them license canonical NLRP3 and NLRP6 inflammasomes, and caspase-1
does the cleaving [source: PMID:26173909 "we show that active caspase-11 leads to a drop of intracellular potassium levels, which is necessary to activate NLRP3"]. Its physiological role is defence against
bacteria that reach the cytosol, which is why Shigella disables it with OspC3 [source: PMID:34671164 "ADP-riboxanation of the arginine blocked autoprocessing of caspase-4/11 as well as their recognition and cleavage of GSDMD."].

## Sources read

- `Casp4-uniprot.txt` (P70343): the long FUNCTION block, CATALYTIC ACTIVITY, ACTIVITY REGULATION, three
  SUBUNIT blocks, SUBCELLULAR LOCATION, TISSUE SPECIFICITY, INDUCTION, DOMAIN, two PTM blocks,
  POLYMORPHISM (the 129-substrain splice variant), DISRUPTION PHENOTYPE and SIMILARITY. The DE, keyword
  and `DR GO` lines are not cited as support anywhere.
- `publications/PMID_*.md` for all 19 PMIDs cited by GOA rows, restored from git for validation
  (`git cat-file -e HEAD:publications/PMID_<n>.md`, then `git show`, since the sparse checkout hides the
  directory). Full text is cached for 7 of them (22895188, 23348507, 24031018, 30135078, 30392956,
  30589883, 30692621); the other 12 are abstract-only, which each `reference_review` states. Where a
  curator read a full text we could not, the row is deferred to rather than overruled.
- QuickGO REST for the complete current annotation set of human CASP4 (UniProtKB:P49662, 104 rows) and
  for term ancestry (`ontology/go/terms/<ids>/ancestors?relations=is_a,part_of`), which confirmed that
  `GO:0016540` protein autoprocessing is under `GO:0006508` proteolysis and `GO:0051604` protein
  maturation, that `GO:0141201` is under `GO:0012501`, and that `GO:0160074`, `GO:0061702` and
  `GO:0072558` are all under `GO:0032991`.
- UniProt REST to resolve the WITH/FROM MGI gene identifiers, since QuickGO rejects RGD and MGI ids and
  MGI's own site is blocked: MGI:1931465 = Pycard/ASC (Q9EPB4), MGI:2653833 = Nlrp3 (Q8R4B8),
  MGI:97295 = Casp2 (P29594). The two allele identifiers (MGI:2159366, MGI:5468949) have no UniProt
  cross-reference and are left unresolved; their rows cite them as mutant identifiers rather than
  guessing which allele they name. The rat donor RGD:621757 was followed the same way to
  UniProtKB:Q3MHS1 and UniProtKB:E9PSM0, whose annotation sets were then listed through QuickGO.
- The human ortholog reviews at HEAD (`genes/human/CASP4`, status COMPLETE, and `CASP1`, `CASP5`,
  `GSDMD`, `PYCARD`, `NLRP3`) for consistency of verdicts on shared terms.

## Limits of this review

- **No provider deep research.** There is no `Casp4-deep-research-*.md` and none was generated.
- **No PANTHER tree.** `data.pantherdb.org` is blocked, so `just phylo mouse Casp4` was not run and no
  `Casp4-phylo.yaml` exists. No IBA row is overruled and no node placement is asserted anywhere. The
  three doubtful IBA claims (apoptotic process, positive regulation of neuron apoptotic process, NLRP1
  inflammasome complex) are kept as non-core with the doubt recorded, rather than marked
  over-annotated, which would need the tree.
- **MGI's website is blocked** and QuickGO rejects both RGD and MGI identifiers, so the three rat
  orthology rows could only be chased through UniProt's cross-reference index; none of the three terms
  appears on either rat entry today, which is why one row is UNDECIDED.
- **Twelve of the nineteen cited papers are abstract-only in the cache.** No row rests on a quote the
  cache does not contain; where an abstract could not confirm a curator's localisation data
  (PMID:16670335), the row is judged on policy and on independent evidence, not faulted.
- Mouse `Nlrp3` and the `Aim2` genes were reviewed in parallel by another worker; those folders were not
  touched.

## Action summary

| Action | Rows | Terms |
|---|---|---|
| ACCEPT | 53 | 14 |
| KEEP_AS_NON_CORE | 23 | 13 |
| TOO_GENERAL | 9 | 5 |
| MODIFY | 7 | 5 |
| REMOVE | 3 | 1 |
| MARK_AS_OVER_ANNOTATED | 2 | 2 |
| UNDECIDED | 1 | 1 |

Evidence codes across the 98 rows: IDA 35, ISO 19, IEA 14, IBA 8, IMP 8, ISS 4, IPI 3, IGI 3, RCA 2,
TAS 1, EXP 1. The 23 propagated rows (ISO and ISS) were each checked against the current human CASP4
set or chased through the rat entries.

### The calls worth explaining

- **REMOVE (3 rows, 1 term).** All three are bare `GO:0005515` protein binding from one paper, removed
  under the sanctioned protein-binding policy with the partner named: Serpinb1c (Q5SV42), Serpinb1b
  (Q8VHP7) and Serpinb1a (Q9D154). SERPINB1 restrains inflammatory caspases through a C-terminal
  CARD-binding motif that blocks CARD oligomerisation (PMID:30692621), and that is a real interaction —
  nothing about it is in doubt, only the uninformative term. The informative half of the claim is
  carried by `GO:0050700` CARD domain binding.
- **MODIFY (7 rows, 5 terms).** `GO:0008233` peptidase activity (RCA) and `GO:0008234` cysteine-type
  peptidase activity (IEA) are refined to `GO:0004197` cysteine-type endopeptidase activity, which the
  review accepts on eight other rows. The three `GO:0008289` lipid binding rows (IDA, ISO, ISS) become
  `GO:0001530` lipopolysaccharide binding: the lipid is lipid A, shown in the same experiment the
  propagated rows trace back to. `GO:0050727` regulation of inflammatory response becomes the signed
  `GO:0050729`, and `GO:2000494` positive regulation of the IL-18-mediated signalling pathway becomes
  `GO:0032741` positive regulation of interleukin-18 production, because the row's own evidence
  (PMID:30392956) measures cytokine maturation and never touches the receptor. The human CASP4 review
  makes each of these corrections too (on the rows it has).
- **MARK_AS_OVER_ANNOTATED (2 rows).** `GO:0005886` plasma membrane (MGI orthology): no plasma-membrane
  row exists in the current human set, the mouse record lists no such location, and the membrane work is
  done by gasdermin-D. `GO:0043025` neuronal cell body (rat orthology): untraceable donor, and UniProt
  records very low levels, if any, of the protein in mouse brain.
- **UNDECIDED (1 row).** `GO:0097110` scaffold protein binding, a rat orthology transfer whose donor row
  and paper could not be identified at all (QuickGO rejects RGD ids; neither rat entry carries the term
  today; MGI is blocked). The claim is not implausible — ASC recruits the enzyme in the NLRP6 pathway —
  but which scaffold the rat annotation names is exactly what cannot be read.
- **Cytoplasm.** The three `GO:0005737` rows (IBA, IDA, IEA) are `TOO_GENERAL` under
  `projects/CYTOPLASM.md`: the review asserts `GO:0005829` cytosol on five rows with both `is_active_in`
  and `located_in`, cytosolic LPS is the ligand, and a propagated row stops at cytoplasm by
  construction, so none is MODIFYed. Cytosol, not cytoplasm, is what `core_functions.locations` names.
- **The organelle rows are kept, not accepted and not dismissed.** Mitochondrion (`GO:0005739`),
  endoplasmic reticulum (`GO:0005783`) and ER membrane (`GO:0005789`) all rest on UniProt statements
  tagged `ECO:0000250` — by similarity to human P49662 — where they are experimentally supported and
  belong to the ER-stress arm of caspase-4/11 biology. Following `projects/ORGANELLES.md`, the organelle
  claim is retained at the level those papers resolve, demoted to non-core because no step of the LPS
  pathway is shown to happen there, and no `NEW` sub-compartment row is proposed on a single propagated
  line of evidence.
- **The IL-1 beta rows are accepted even though the enzyme does not cleave the cytokine.** Their
  qualifier is `acts_upstream_of_or_within`, their genetic partners are Pycard and Nlrp3 — exactly the
  machinery that does the cleaving — and the mechanism is established (potassium efflux through
  gasdermin-D pores licensing NLRP3). The review asserts no IL-1 processing activity for this protein.
- **An oocyte phenotype kept with its mechanism disowned.** `GO:0035234` ectopic germ cell programmed
  cell death rests on a real knockout result (PMID:11536012) whose proposed mechanism — failed cytokine
  processing by caspase-11 — is one UniProt contradicts. The rows are kept as non-core: the genetic
  result stands whatever its mechanism, and the curator read a full text we could not.
- **No source defects filed.** The LPS-binding IDA row from PMID:37001519 cites a paper about Nur77
  whose abstract says Nr4a1-null macrophages have impaired NLRP3 but not caspase-11 activation. Under
  the wrong-gene depth rule that is at most a query, not a confident mis-attribution: the claim is
  certainly true of caspase-11, the screen was run in macrophage lysates where it is the known
  comparator, and the full text was not read. It is recorded as a `suggested_questions` entry instead.

## Core functions

Three, all in the cytosol:

1. `GO:0001530` lipopolysaccharide binding — the receptor step, `in_complex` `GO:0160074` non-canonical
   inflammasome complex, feeding `GO:0032497` and `GO:0160075`.
2. `GO:0004197` cysteine-type endopeptidase activity — autoprocessing at Asp285 and cleavage of
   gasdermin-D, feeding `GO:0070269`, `GO:0141201`, `GO:0016540`, `GO:0051604` and `GO:0042742`.
3. `GO:0004197` cysteine-type endopeptidase activity — indirect licensing of the canonical
   inflammasomes, feeding `GO:1900227`, `GO:0032731` and `GO:0050729`. Separated from the second because
   the mouse enzyme processes neither pro-IL-1 beta nor pro-IL-18 itself.

## Validation

`just validate mouse Casp4` passes (`✓ Valid`, the two warnings being the environment's `UV_NATIVE_TLS`
deprecation notices from the sub-validators), and
`python -m ai_gene_review.validation.quote_check genes/mouse/Casp4/Casp4-ai-review.yaml` reports
**436 quotes verified, 0 not found**. `just backfill-record-sections genes/mouse/Casp4` reports 0 added
and 0 fixed, with 0 mismatched and 0 unplaceable, so every UniProt quote's `record_section` was already
correct. No cited reference carried a `TODO: Fetch title` stub.
