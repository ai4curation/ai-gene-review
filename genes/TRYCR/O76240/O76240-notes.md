# Curation notes: Trypanosoma cruzi AdoMetDC (O76240)

Deep research via `just deep-research TRYCR O76240 --provider perplexity
--fallback perplexity-lite --timeout 600 --alias AdoMetDC` failed before any
usable report was written. The primary provider hit a template-variable error
and the fallback reported that only the `claude_code` provider was available, so
the review uses the manual fallback recorded in `O76240-deep-research-manual.md`.

## Fetch and identity

The project lists the gene by the literature name `AdoMetDC`. UniProt has no
gene symbol on the reviewed T. cruzi entry, and `just fetch-gene TRYCR
AdoMetDC` therefore could not resolve it. The curated species-level Swiss-Prot
entry is `O76240` (`DCAMC_TRYCR`) and has the recommended name
S-adenosylmethionine decarboxylase proenzyme, so this review follows the same
accession-keyed convention as TRYCR/NETNES. Four CL Brener TrEMBL entries
represent two catalytic and two prozyme loci/alleles (`Q4DQQ5`, `Q4CWQ0`,
`Q4DQQ6`, `Q4CWP9`), but the GOA rows for the reviewed species-level protein
are on `O76240`.

## Literature

PMID:9677309 and PMID:10413038 are independent cloning/biochemical papers. The
cache has abstracts only, but both abstracts explicitly state the evidence
needed by the two EXP rows: E. coli expression, autocatalytic processing into
alpha and beta chains, and AdoMet decarboxylation stimulated by putrescine.

PMID:19523496 was added because it directly demonstrates the feature that
UniProt recorded only by similarity: T. cruzi AdoMetDC is allosterically
activated by heterodimerization with the inactive AdoMetDC paralog prozyme
[source: PMID:19523496 "The T. cruzi AdoMetDC/prozyme heterodimer is 110-fold more active than homodimeric AdoMetDC."]. That paper frames dcAdoMet as the
aminopropyl donor for spermidine formation from putrescine [source: PMID:19523496 "AdoMetDC catalyzes the decarboxylation of S-adenosylmethione to form dcAdoMet, which then serves as the amino propyl donor for the formation of spermidine from putrescine (Scheme 1)."].

## Process terms

`GO:0008295 spermidine biosynthetic process` is accepted because AdoMetDC makes
the donor for spermidine synthase and the T. cruzi prozyme paper explicitly
states that route. `GO:0006597 spermine biosynthetic process` was left as
`MARK_AS_OVER_ANNOTATED`: the catalytic reaction could supply a downstream
spermine branch if one is active, but these T. cruzi papers demonstrate the
AdoMetDC -> dcAdoMet -> spermidine route and do not show conversion to
spermine. The PTHR11570 family review marks the Eukaryota-level spermine
biosynthesis IBD as SOUND, but that assessment is lineage-general and supported
by Spe4 in budding yeast rather than a trypanosomatid spermine synthase.

## PAINT

O76240 is in PTHR11570:SF0, while the catalytically inactive trypanosomatid
prozyme paralog is PTHR11570:SF2. The PAINT file has Eukaryota-level IBD rows
for GO:0004014, GO:0005829, GO:0006597 and GO:0008295 at PTN000170807, and an
IKR loss of GO:0004014 at PTN000902589. Direct PANTHER 19 tree lookup resolved
that PTN000902589 is the Trypanosomatidae SF2 prozyme node and PTN000902591 is
the sibling Trypanosomatidae SF0 catalytic node used as O76240's GOA
TreeGrafter graft; both sit below PTN000170868, so the GO:0004014 loss is not
on the catalytic path. `just paint-losses TRYCR O76240` reported that O76240 is
not a leaf of the tree, so it could not check the reviewed species-level
accession against the lineage. The PANTHER membership table does include O76240
in catalytic SF0, and if T. cruzi gets terminal PAINT IBA export, this protein
should receive at least GO:0004014, GO:0008295 and GO:0005829 from the
PTHR11570 PAINT nodes.
